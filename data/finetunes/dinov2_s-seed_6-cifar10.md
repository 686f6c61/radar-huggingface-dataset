# finetunes/dinov2_s-seed_6-cifar10

## Resumen

`dinov2_s-seed_6-cifar10` es un modelo de clasificacion de imagenes resultante del ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de vision.

El modelo es un ViT pequeno de DINOv2 con 22.064.266 parametros y una nueva cabeza de clasificacion lineal, entrenado durante 3 epocas en una RTX 5070 Ti en 3,2 minutos. Su interes no es tanto el rendimiento maximo en CIFAR-10 como la reproducibilidad bit a bit: la model card documenta los commits exactos del modelo base y del dataset, las versiones de todas las dependencias, las semillas y el kernel GELU empleado, ademas de incluir los logits (`eval_logits.npy`) y los embeddings (`eval_embeddings.npy`) de todo el conjunto de test para analisis de desacuerdos entre semillas.

Es relevante para investigadores que necesitan estudiar incertidumbre, calibracion o variabilidad entre ejecuciones de entrenamiento identicas salvo por la semilla, y como ejemplo de buena practica de trazabilidad en el Hub. No es un modelo generalista: solo distingue las 10 clases de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2 small) con cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (repo con safetensors en pesos completos) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un transformer de vision con self-attention y GELU, al que se anade una nueva cabeza de clasificacion lineal de 10 salidas. La arquitectura concreta de DINOv2 (configuracion completa de capas y dimensiones) no se detalla en la model card.

El entrenamiento es un ajuste fino completo (todos los pesos) sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), split `train` para entrenamiento y `test` para evaluacion. Entrada de 224 px; en entrenamiento `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluacion redimensionado a 256 px y center crop. Se usaron 3 epocas, batch 64, AdamW con lr 2e-05, weight decay 0,05 (excluido en sesgos y normas), warmup del 10 % seguido de cosine decay, gradient clipping 1,0 y autocast bf16. No se realizo seleccion de modelo: se publica el modelo al final de la ultima epoca. Duracion: 3,2 minutos. No hay RLHF ni DPO (no son aplicables). Como innovacion destacable figura la reproducibilidad bit a bit documentada: semilla de ajuste fino 6, commit `a7a435d982a734732e9a7c268fb509f26012785d`, GPU NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se advierte que `transformers` 5 usa por defecto el kernel de Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere hasta ~1e-6 del de `torch.nn.functional.gelu`; para reproducir bit a bit hay que usar el mismo kernel (`USE_HUB_KERNELS=0` produce diferencias ligeras, y la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, usada en las primeras semillas, es equivalente bit a bit a la empleada aqui).

## Capacidades

- Clasificacion de imagenes en 10 clases: las categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de representaciones: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, util para analisis de espacio latente.
- Analisis de multiplicidad predictiva: `eval_logits.npy` contiene los logits de todos los ejemplos de test en orden del dataset, permitiendo comparar el desacuerdo entre las 20 semillas.
- Integracion sencilla con el pipeline `image-classification` de `transformers` y compatible con endpoints del Hub.
- No soporta generacion de texto, codigo, matemáticas, tool calling, agentes, vision general ni multilingue.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o comparar las 20 semillas de la serie y medir, a partir de `eval_logits.npy`, en que ejemplos de test dos modelos con backbone, datos e hiperparametros identicos predicen clases distintas; los ficheros de logits incluidos hacen posible el analisis sin reentrenar.
- Calibracion e incertidumbre en vision: usar los logits completos del split de test para construir curvas de calibracion, temperaturas o metricas de confianza y analizar si el 98,64 % de accuracy oculta diferencias de seguridad entre semillas.
- Linea base reproducible en investigacion: servir como punto de partida verificable bit a bit (commit, versiones, kernel GELU y hardware documentados) para experimentos posteriores de ajuste fino o destilacion sobre DINOv2-small.
- Prototipado rapido de clasificadores de 10 clases: el pipeline de `transformers` permite cargar el modelo en una linea y clasificar imagenes en entornos con `transformers` instalado, con un repositorio de solo 0,1 GB.
- Ensenanza y docencia de metricas: al incluir accuracy y macro F1 (ambos 0,9864) y los artefactos de evaluacion, sirve como ejemplo practico de evaluacion reproducible y de igualdad entre ambas metricas en un problema balanceado.
- Analisis de embeddings de DINOv2: los embeddings float16 de la capa previa a la clasificacion permiten estudiar clustering, separabilidad de clases o transferencia a otras tareas con el backbone ajustado a CIFAR-10.
- Validacion de pipelines de inferencia: comprobar que un despliegue (por ejemplo, un endpoint del Hub) reproduce los logits publicados puede usarse como test de regresion de la cadena de software.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9864 |
| Macro F1 | 0,9864 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en safetensors; con 22,06 M de parametros en pesos de 32 bits (~88 MB) mas activaciones, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o incluso en CPU.
- GPU recomendadas: cualquiera con soporte CUDA; el entrenamiento original se realizo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), pero el modelo es lo bastante pequeno para ejecutarse en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, en practicamente todas las actuales (RTX 30xx/40xx/50xx, tarjetas integradas compatibles con CUDA si las hubiera) y en Apple Silicon via MPS.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints del Hub (tag `endpoints_compatible`) y exportacion a ONNX o cuantizacion dinamica con PyTorch, aunque no se publican variantes cuantizadas; vLLM, llama.cpp, Ollama y TGI no son aplicables a un ViT de clasificacion.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el entrenamiento de 3,2 minutos para 3 epocas sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_6-cifar10` | 22.064.266 | Clasificacion de imagenes (10 clases) | 0,9864 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` | ~22 M | Embeddings de imagen (no clasifica) | no aplica | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0-19) | ~22 M | Clasificacion de imagenes (10 clases) | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face (miembros de la serie) |
| Otros modelos de clasificacion CIFAR-10 | no disponible | Clasificacion de imagenes | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo ha sido ajustado para las 10 clases de CIFAR-10; sobre imagenes fuera de esa distribucion (escenas naturales complejas, objetos de otras categorias) su salida no es fiable.
- Riesgo de alucinacion/clasificacion erronea: como todo clasificador, siempre asigna una de las 10 clases con una confianza que puede no reflejar su correccion; los logits completos permiten umbralizar, pero no se documenta una calibracion.
- Sesgos conocidos: no disponibles; hereda los posibles sesgos del dataset CIFAR-10 (desequilibrios por subcategoria, imagenes de baja resolucion de 32x32 originales) y del backbone DINOv2.
- Evaluacion no verificada: las metricas de `model-index` figuran como `verified: false`; el accuracy de 0,9864 procede de un unico split de test sin seleccion de modelo (se publica el checkpoint de la ultima epoca).
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software; el kernel GELU de Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) debe usarse para reproducir exactamente, y su gradiente en float32 difiere hasta ~1e-6 del de PyTorch.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia del backbone `facebook/dinov2-small` (tambien Apache 2.0) y de CIFAR-10 si se redistribuyen datos.
- Uso en produccion: el modelo no es un clasificador generalista ni tiene versiones cuantizadas ni validacion exhaustiva; no se recomienda su despliegue fuera de investigacion sobre multiplicidad predictiva o prototipos de las 10 clases.
- Sin soporte multilingue ni de texto: los campos de idioma figuran como no disponibles porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_6-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Codigo y configuracion de entrenamiento: carpeta `training/` dentro del repositorio del modelo
