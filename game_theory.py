# Game Theory Model: Competition Between Gen Eds

course_difficulties = {
  "Course A": 3,
  "Course B": 5,
  "Course C": 8
}

def student_utility(interest, diff, sens):
  return interest-(diff*sens)

def student_choice(dict_util):
  return max(dict_util, key=dict_util.get)

def calc_enrollement(students, courses):
  enrollment = {course: 0 for course in courses}
  for student in students:
    utilities = calculate_student_utilities(student, courses)
    choice = student_choice(utilities)
    enrollment[choice]+=1
  return enrollment

# Generating Student Population

import random

def generate_students(num_students, courses):
  students = []
  for i in range(num_students):
    interests = {}
    for course in courses:
      interests[course]=random.uniform(0, 10)
    sensitivity = random.uniform(0, 1)
    student = {
      "interests": interests,
      "sensitivity": sensitivity
    }
    students.append(student)
  return students

def calculate_student_utilities(student, courses):
  utilities = {}
  for course in courses:
    interest = student["interests"][course]
    difficulty = course_difficulties[course]
    sensitivity = student["sensitivity"]
    utilities[course] = student_utility(
      interest, difficulty, sensitivity
    )
  return utilities

courses = list(course_difficulties.keys())
students = generate_students(100, courses)
enrollment = calc_enrollment(students, courses)

print("Course Enrollment:")
for course, count in enrollment.items():
  print(course, ":", count)

how
