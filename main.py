def check_pass(name, marks):
    if marks >= 50:
        return f"{name} has passed."
    else:
        return f"{name} has failed."

# Example usage
student_name = "John"
student_marks = 78

result = check_pass(student_name, student_marks)
print("Python Project: Student Result System")
print(result)
