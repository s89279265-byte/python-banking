# جملة ترحبييه في المستخدم
name1=str(input('ENTER YOUR NASME  :'))
print(f'HELLO,{name1}')
# البدء في عمل اول شيء وهو الرصيد للمستخدم قبل بااقي المهام
def show_balance(balance):
    print(f'Your balance is {balance:.2f}')
def deposite():  #في حالة كان يريد المسخدم القيام في ايداع
    amount= float(input('Enter a mount to be deposited:    '))
    if amount<0:
        print("  That not a valid amount")
        return 0
    else:
        return amount     
def withdraw(balance):  # في حال السحب 
    amount = float(input('Enter amount to be withdrawn: '))
    if amount > balance:
        print(' Insufficient funds')
        return 0
    elif amount< 0:
        print('Amount must be greeater than 0 ')
        return 0
    else:
        return amount

def main():
    balance=0
    is_running=True
    while is_running:
        print('***********************')
        print('    Banking program      ')
        print('1.Show Balance')
        print('2.Deposit')
        print('3.Withdraw')
        print('4.Exit')

        choice= int(input('Enter your choice'))
        if choice==1:
            show_balance( balance)
        elif choice ==2:
            balance+= deposite()
        elif choice==3:
            balance-=withdraw(balance) 
        elif choice==4:    #المسخدم يريد مغتدرة البرنامج اي الخروج من جملة ال while
            is_running=False
        else:
            print('***********************')
            print('That is not a valid choice')
            print('***********************')
    print('Thank yiu , have a nice day') 
if __name__== '__main__':
    main()                          
 
























