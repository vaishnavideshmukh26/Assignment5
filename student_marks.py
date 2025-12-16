student_marks={
    "vaishnavi":82,
    "pooja":45,
    "rahul":78,
    "sham":90,
    "jui":99
}

student_name=input("Enter the student's name:")
if student_name in student_marks:
    print(f"{student_name}'s marks: {student_marks[student_name]}")
else:
    print("Student not found")