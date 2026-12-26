
# Student Grade Analyzer

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student():
    print("\n===== STUDENT GRADE ANALYZER =====")

    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")

    subjects = ["Python", "DBMS", "Mathematics", "English", "Computer Science"]

    marks = {}

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks in {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Enter marks between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)

    grade = calculate_grade(average)

    # A student must score at least 35 in every subject
    if all(mark >= 35 for mark in marks.values()):
        status = "PASS"
    else:
        status = "FAIL"

    print("\n========== STUDENT REPORT ==========")
    print("Name:", name)
    print("Roll Number:", roll_number)

    print("\nSubject-wise Marks:")
    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("\nTotal Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)
    print("Result:", status)

    print("====================================")


# Main program
while True:
    analyze_student()

    choice = input("\nAnalyze another student? (yes/no): ").lower()

    if choice != "yes":
        print("Thank you for using Student Grade Analyzer!")
        break
