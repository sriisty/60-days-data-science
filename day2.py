name= input("Enter your name: ")
marks_l=[]
subject_list=["eng","maths","hindi", "sci"]
for subj in subject_list:
    marks=int(input("enter your marks in "+subj))
    marks_l.append(marks)

print("total marks",sum(marks_l))
print("average marks is",sum(marks_l)/len(marks_l))

if sum(marks_l)/len(marks_l) > 75:
    print("Congratulations, you have passed with distinction!")
elif sum(marks_l)/len(marks_l) > 50:
    print("Congratulations, you have passed!")
else:
    print("Sorry, you have failed.")