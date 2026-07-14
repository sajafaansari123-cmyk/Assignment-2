print("=========================")
print("   DICTIONARY ASSIGNMENT ")
print("=========================")
print("Q1_Student Profile System")
student = {
    "name": "Zoha",
    "age": 20,
    "city":"Karachi",
    "hobbies":["Gardening","Reading"],
     "skills":["talking","learning"],
 "marks" : {
        "english" : 88,
        "math" : 99,
        "science" : 78,
        "computer" : 90,
   "attendance":{
   "total_classes" :95,
  "attended_classes" :88
   }
    }
}
print(student["name"])
print(student["hobbies"][0])
print(len("skills"))
print("=========================")

print("Q2_Student Marks System")
total_marks = student["marks"]["english"] + student["marks"]["math"] + student["marks"]["science"] + student["marks"]["computer"]
average_marks = total_marks /  len(student["marks"])
print(average_marks)
print("=========================")

print("Q3_Grade checking system")
if(average_marks >= 80):
    print("Grade A")
elif(average_marks >= 70):
    print("Grade B")
elif(average_marks >= 60):
    print("Grade C")
else:
    print("Fail")
if average_marks>=60:
  print("Passed")
else:
  print("Fail")
print("=========================")

print("Q4_Attendance Management Syatem")
attendance_percentage= student["attendance"]["total_classes"]/student["attendance"]["attended_classes"]*100
print(attendance_percentage)





  


