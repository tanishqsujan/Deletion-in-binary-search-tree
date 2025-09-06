class Node: 
    def __init__(self, key):
        self.left= None
        self.right= None
        self.key= key
        
#Utility function to do inorder traversal in binary search tree
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)
        
#Utility function to insert a new node with the given key in BST
def insert(node, key):
    
    #If tree is empty, return new node
    if node is None:
        return Node(key)
    
    #Otherwise recur down the tree
    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)
        
    #return the (unchanged) node pointer
    return node

def minvalue(node):
    current = node
    
    #loop down to find the leftmost leaf
    while(current.left is not None):
        current = current.left
        
    return current

#Given binary search tree and a key, this function delete the key and return new node

def deleteNode(root, key):
    
    #Base case
    if root is None:
        return root
    
    if key < root.key:
        root.left = deleteNode(root.left, key)
        
    elif(key > root.key):
        root.right = deleteNode(root.right, key)
        
    #If key is same as root's key, then this is the node to be deleted
    else:
        
        #Node with only one child or no child
        if root.left is None:
            temp = root.right
            root = None
            return temp
        
        elif root.right is None:
            temp = root.left
            root = None
            return temp
        
        temp = minvalue(root.right)
        
        #Copy the inorder successor's to this node
        root.key = temp.key
        
        #Delete the inorder successor
        root.right = deleteNode(root.right, temp.key)
        
    return root

root = None
root = insert(root, 50)
root = insert(root, 30)
root = insert(root, 20)
root = insert(root, 40)
root = insert(root, 70)
root = insert(root, 60)
root = insert(root, 80)

print("Inorder traversal of the given tree: ")
inorder(root)

print("\nDelete 20")
root = deleteNode(root, 20)
print("Inorder traversal of the nodified tree: ")
inorder(root)

print("\nDelete 30")
root = deleteNode(root, 30)
print("Inorder traversal of the modified tree: ")
inorder(root)

print("\nDelete 50")
root = deleteNode(root, 50)
print("Inorder traversal of the modified tree: ")
inorder(root)
        