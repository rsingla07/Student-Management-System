students = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter roll number: ")
        name = input("Enter name: ")
        students[roll] = name
        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No records found.")
        else:
            for roll, name in students.items():
                print("Roll:", roll, "Name:", name)

    elif choice == "3":
        roll = input("Enter roll number to delete: ")
        if roll in students:
            del students[roll]
            print("Student deleted.")
        else:
            print("Student not found.")

    elif choice == "4":
        print("Exiting program.")
        break

    else:
        print("Invalid choice!")
