Amount = int(input("Enter your amount :"))
note1 = Amount//100
note2 = (Amount%100)//50
note3 = ((Amount%100)%50)//10

print("The number of 100 notes are :",note1)
print("The number of 50 notes are :",note2)
print("The number of 10 notes are :",note3)