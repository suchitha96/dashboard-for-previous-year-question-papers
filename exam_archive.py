import os
import sys
import platform
from pathlib import Path

# ==========================
# EXAMARCHIVE DASHBOARD
# ==========================

BASE_DIR = Path("ExamArchive")  # Main folder name


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def open_file(file_path):
    """Open a file with the default viewer."""
    try:
        if platform.system() == "Windows":
            os.startfile(file_path)
        elif platform.system() == "Darwin":  # macOS
            os.system(f"open '{file_path}'")
        else:  # Linux
            os.system(f"xdg-open '{file_path}'")
    except Exception as e:
        print(f"Error opening file: {e}")


def create_default_structure():
    """Create a sample ExamArchive folder structure if missing."""
    structure = {
        "CSE": ["2021", "2022"],
        "ECE": ["2021"]
    }

    for branch, years in structure.items():
        for year in years:
            for exam in ["Mid", "Sem"]:
                path = BASE_DIR / branch / year / exam
                os.makedirs(path, exist_ok=True)

    print("✅ Folder structure created successfully under 'ExamArchive/'.")
    print("Now add your question papers (PDFs, DOCXs, etc.) inside these folders.")
    input("Press Enter to continue...")


def list_branches():
    return [b for b in os.listdir(BASE_DIR) if os.path.isdir(BASE_DIR / b)]


def list_years(branch):
    branch_path = BASE_DIR / branch
    return [y for y in os.listdir(branch_path) if os.path.isdir(branch_path / y)]


def list_exams(branch, year):
    exam_path = BASE_DIR / branch / year
    return [e for e in os.listdir(exam_path) if os.path.isdir(exam_path / e)]


def list_papers(branch, year, exam):
    paper_path = BASE_DIR / branch / year / exam
    return [p for p in os.listdir(paper_path) if os.path.isfile(paper_path / p)]


def main_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print("🧾  EXAMARCHIVE DASHBOARD".center(60))
        print("=" * 60)

        branches = list_branches()
        if not branches:
            print("No branches found. Please add folders inside 'ExamArchive/'.")
            input("Press Enter to exit...")
            break

        print("\nAvailable Branches:\n")
        for i, b in enumerate(branches, 1):
            print(f"{i}. {b}")

        print("\n0. Exit")
        choice = input("\nSelect Branch: ")

        if choice == "0":
            print("Exiting ExamArchive...")
            sys.exit()
        elif choice.isdigit() and 1 <= int(choice) <= len(branches):
            branch = branches[int(choice) - 1]
            year_menu(branch)
        else:
            input("Invalid choice. Press Enter to continue...")


def year_menu(branch):
    while True:
        clear_screen()
        print(f"Branch: {branch}")
        print("=" * 60)
        years = list_years(branch)
        if not years:
            print("No year folders found for this branch.")
            input("Press Enter to go back...")
            return

        print("\nAvailable Years:\n")
        for i, y in enumerate(years, 1):
            print(f"{i}. {y}")
        print("\n0. Back")

        choice = input("\nSelect Year: ")
        if choice == "0":
            return
        elif choice.isdigit() and 1 <= int(choice) <= len(years):
            year = years[int(choice) - 1]
            exam_menu(branch, year)
        else:
            input("Invalid choice. Press Enter to continue...")


def exam_menu(branch, year):
    while True:
        clear_screen()
        print(f"Branch: {branch}  |  Year: {year}")
        print("=" * 60)
        exams = list_exams(branch, year)
        if not exams:
            print("No exam folders found (e.g., Mid/Sem).")
            input("Press Enter to go back...")
            return

        print("\nExam Types:\n")
        for i, e in enumerate(exams, 1):
            print(f"{i}. {e}")
        print("\n0. Back")

        choice = input("\nSelect Exam Type: ")
        if choice == "0":
            return
        elif choice.isdigit() and 1 <= int(choice) <= len(exams):
            exam = exams[int(choice) - 1]
            papers_menu(branch, year, exam)
        else:
            input("Invalid choice. Press Enter to continue...")


def papers_menu(branch, year, exam):
    while True:
        clear_screen()
        print(f"Branch: {branch}  |  Year: {year}  |  Exam: {exam}")
        print("=" * 60)
        papers = list_papers(branch, year, exam)
        if not papers:
            print("No question papers found here.")
            input("Press Enter to go back...")
            return

        print("\nAvailable Question Papers:\n")
        for i, p in enumerate(papers, 1):
            print(f"{i}. {p}")
        print("\n0. Back")

        choice = input("\nSelect Paper to Open: ")
        if choice == "0":
            return
        elif choice.isdigit() and 1 <= int(choice) <= len(papers):
            paper = papers[int(choice) - 1]
            file_path = BASE_DIR / branch / year / exam / paper
            print(f"\nOpening '{paper}'...")
            open_file(file_path)
            input("\nPress Enter to continue...")
        else:
            input("Invalid choice. Press Enter to continue...")


# ==========================
# MAIN PROGRAM ENTRY
# ==========================
if __name__== "__main__":
    if not BASE_DIR.exists():
        print("⚠ Folder 'ExamArchive/' not found. Creating default structure...")
        create_default_structure()
    main_menu()