medical_cause= input("do you have a medical cause Y or N :")
atten= int(input("enter the attendace of rhe student:"))
if medical_cause== 'Y' :
    print("You are allowed")
else:
    if atten>=75:
        print("Allowed")
    else:
        print("Not allowed")        