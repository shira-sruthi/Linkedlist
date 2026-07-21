class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class singlylinkedlist:
    def __init__(self):
        self.head=None
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end='')
            temp=temp.next
    def insertbegin(self,data):
        newnode=node(data)
        if self.head is none:
            self.head=newnode
        else:
            newnode.next=self.head
            self.head=newnode
    def insertend(self,data):
        newnode=node(data)
        if self.head is none:
            self.head=newnode
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=newnode
    def search(self,target):
        if self.head is none:
            print("sll is empty")
        else:
            temp=self.head
            while temp:
                if temp.data==target:
                    print("found")
                    break
                else:
                    temp=temp.next
            else:
                print("not found")
    def delbegin(self):
        if self.head is none:
            print("sll is empty")
        else:
            temp=self.head
            self.head=self.head.next
            temp.next=None
            del temp
    def delend(self):
        if self.head is none:
            print("sll is empty")
        else:
            temp=self.head
            while temp.next.next:
                temp=temp.next
            delnode=temp.next
            temp.next=None
            del delnode
sll=singlylinkedlist()
first=node(10)
second=node(20)
third=node(30)
fourth=node(40)
fifth=node(50)
sll.head=first
first.next=second
second.next=third
third.next=fourth
fourth.next=fifth
print(sll.head.data)
print(first.data)
print(sll.head.next.data)
sll.display()
