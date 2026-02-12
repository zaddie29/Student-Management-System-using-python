import json
import os

FILE_NAME = "students.json"


# Load data
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save data
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student(students):
    student_id = input("Enter Student ID: ")

    # Unique ID check
    for student in students:
        if student["id"] == student_id:
            print("❌ Student ID already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade: ")

    students.append({
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade
    })

    save_students(students)
    print("✅ Student added successfully!")


# View students
def view_students(students):
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")


# Update student
def update_student(students):
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter new name: ")
            student["age"] = input("Enter new age: ")
            student["grade"] = input("Enter new grade: ")

            save_students(students)
            print("✅ Student updated!")
            return

    print("❌ Student not found.")


# Delete student
def delete_student(students):
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("✅ Student deleted!")
            return

    print("❌ Student not found.")


def main():
    students = load_students()

    while True:
        print("""
===== Student Management System =====
1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()