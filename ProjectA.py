# Step 1: Create initial student subject records dictionary
student_records = {
    "Math": 95,
    "Science": 88,
    "English": 72,
    "History": 88,
    "Extra_Subject": 0  # Unwanted entry
}

# Step 2: Access values safely using .get()
math_score = student_records.get("Math", "Not Found")
art_score = student_records.get("Art", "Not Found")
print(f"Math score: {math_score}")
print(f"Art score: {art_score}")

# Step 3: Add a new subject and update an existing record
student_records["Computer"] = 98  # Add new subject
student_records["English"] = 85   # Update English score

# Step 4: Remove unwanted or duplicate entries
student_records.pop("Extra_Subject", None)

# Step 5: Check dictionary length
print(f"\nTotal subjects recorded: {len(student_records)}")

# Step 6: Iterate through the final records
print("\n--- Final Cleaned Student Records ---")
for subject, score in student_records.items():
    print(f"{subject}: {score}")