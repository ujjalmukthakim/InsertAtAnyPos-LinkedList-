class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


def insert_at_head(head,data):
    new_node=Node(data)
    new_node.next=head
    return new_node

def insert_at_tail(head,data):
    new_node=Node(data)
    current=head
    while current.next:
        current=current.next 
    current.next=new_node
    return head
    

def insert_at_any_pos(head,data,pos):
    new_node=Node(data)
    if pos==0:
        return insert_at_head(head,data)
    current=head
    for _ in range(pos-1):
        if current is None:
            return head
        current=current.next 
    new_node.next=current.next
    current.next=new_node
    return head



a=Node(10)
b=Node(20)
c=Node(30)

a.next=b
b.next=c

head=a

current=head

while current:
    print(current.data)
    current=current.next

head=insert_at_head(head,1)

current=head


while current:
    print(current.data)
    current=current.next

head=insert_at_tail(head,40)
current=head


while current:
    print(current.data)
    current=current.next
        
head=insert_at_any_pos(head,0,0)
current=head


while current:
    print(current.data)
    current=current.next

head=insert_at_any_pos(head,35,2)
current=head


while current:
    print(current.data)
    current=current.next