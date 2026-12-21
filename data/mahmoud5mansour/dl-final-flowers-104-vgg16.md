# Mahmoud5Mansour/dl-final-flowers-104-vgg16

## Resumen

`dl-final-flowers-104-vgg16` es un clasificador de imagenes de 104 clases de flores obtenido mediante fine-tuning de VGG16 (preentrenado en ImageNet) sobre el conjunto de datos Flowers-104. Lo publica el usuario Mahmoud5Mansour en Hugging Face como resultado de un trabajo academico de deep learning, generado desde un notebook de Kaggle (`mahmoud5mansour/dl-final-flowers-104`). No es un modelo de lenguaje ni un modelo multimodal generativo: es una red convolucional de clasificacion de imagen unica.

El modelo se entrena durante 10 epocas con tasa de aprendizaje 1e-4, tamano de lote 32, dropout 0.5 y entradas de 224 px. El checkpoint publicado alcanza un 80,82 % de precision en el conjunto de test, un F1 macro de 0,7752 y un top-5 del 95,04 %. Su relevancia es limitada fuera del ambito academico: sirve como referencia reproducible de un pipeline de clasificacion fine-tuned y como ejemplo de empaquetado de pesos en PyTorch.

El repositorio ocupa 0,5 GB e incluye `vgg16_best.pt` (diccionario con `model_state` y `class_names`) y `classes.txt` con los 104 nombres de clase del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG16 (red convolucional, backbone preentrenado en ImageNet) |
| Parametros totales | no disponible (VGG16 estandar ronda 138 M, pero no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, diccionario de estado) |

## Arquitectura y entrenamiento

La arquitectura es VGG16, una red convolucional clasica de 16 capas con pesos preentrenados en ImageNet, adaptada a 104 clases de salida mediante fine-tuning. El entrenamiento se realizo durante 10 epocas con learning rate 1e-4, batch size 32, dropout 0.5 y entradas redimensionadas a 224 px. No se especifica en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de data augmentation, regularizacion adicional o ajuste fino por capas.

El checkpoint `vgg16_best.pt` almacena un diccionario con la clave `model_state` (state dict completo de un `ModelBundle` con prefijo `net.`) y `class_names` (104 nombres en orden de id de clase). El archivo `classes.txt` contiene los mismos nombres, uno por linea, procedentes del `Classes.txt` del dataset.

## Capacidades

- Clasificacion de imagenes en 104 clases de flores.
- Inferencia sobre imagenes de 224 px de resolucion.
- Salida de probabilidades por clase (top-1 y top-5).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion botanica de flores en aplicaciones educativas: el modelo puede etiquetar una imagen de flor entre 104 especies con un top-5 del 95,04 %, util en herramientas de identificacion para estudiantes o aficionados.
- Prototipado de pipelines de vision en PyTorch: sirve como ejemplo reproducible de fine-tuning de VGG16 con un checkpoint y una lista de clases, para validar flujos de carga de pesos y evaluacion.
- Clasificacion en entornos con recursos moderados: al ser VGG16 y admitir inferencia en CPU o GPU consumer, puede desplegarse en servicios pequenos de clasificacion de imagenes de flores.
- Base para transfer learning en dominios cercanos: los pesos ajustados a 104 clases de flores pueden servir de punto de partida para tareas de clasificacion vegetal con menos datos.
- Evaluacion comparativa de arquitecturas: permite contrastar VGG16 frente a modelos mas modernos (ResNet, EfficientNet) en el mismo dataset Flowers-104 usando las metricas publicadas (80,82 % accuracy, 0,7752 F1 macro).
- Demo interactiva de clasificacion: integrable en una interfaz web sencilla (Gradio o Streamlit) que reciba una imagen y devuelva la clase predicha y el top-5.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test) | 80,82 % |
| F1 macro (test) | 0,7752 |
| Top-5 accuracy (test) | 95,04 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; VGG16 en precision completa suele requerir del orden de 0,5-1 GB de VRAM para batch pequeno, pero no se indica en la model card.
- GPU recomendadas: no especificadas; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente para VGG16 a 224 px.
- Cabe en GPU consumer: si, al tratarse de VGG16 con entradas de 224 px.
- Opciones de despliegue: PyTorch nativo (carga del `.pt` con `torch.load`), exportacion a TorchScript u ONNX no documentada en la informacion disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl-final-flowers-104-vgg16 | no disponible (VGG16, ~138 M) | no aplica | 80,82 % accuracy, 0,7752 F1 macro, 95,04 % top-5 | MIT | Hugging Face |
| ResNet50 fine-tuned en Flowers-104 | no disponible | no aplica | no disponible | no disponible | no disponible |
| EfficientNet-B0 fine-tuned en Flowers-104 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la tabla anterior solo indica alternativas habituales de la misma categoria sin cifras verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se limita a 104 clases de flores y no se documenta su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documenta robustez ante variaciones de iluminacion, fondo o resolucion distintas de 224 px.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo proviene de un notebook academico con 0 descargas y 0 likes; no hay documentacion de evaluacion fuera del conjunto de test, ni de calibracion, ni de rendimiento en produccion. El checkpoint es un diccionario de estado de un `ModelBundle` con prefijo `net.`, por lo que requiere reconstruir la clase `ModelBundle` para cargarlo. No se especifica la version de PyTorch ni las dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud5Mansour/dl-final-flowers-104-vgg16
- Notebook de Kaggle: `mahmoud5mansour/dl-final-flowers-104` (referenciado en la model card; no se proporciona URL directa)
