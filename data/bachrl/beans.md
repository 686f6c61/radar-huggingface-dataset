# Bachrl/beans

## Resumen

Bachrl/beans es un modelo de clasificacion de imagenes obtenido mediante fine-tuning supervisado de google/vit-base-patch16-224-in21k, un Vision Transformer (ViT) de 85,8 millones de parametros. Lo publica el usuario Bachrl en Hugging Face bajo licencia Apache 2.0 y esta pensado para una tarea de clasificacion binaria o multiclase sobre imagenes de judias (beans), presumiblemente el dataset Beans de hojas de planta comun en la literatura de vision. El modelo se genero automaticamente con el Trainer de Transformers, por lo que la model card es plantilla sin documentacion adicional.

Se trata de un checkpoint pequeno (0,3 GB en safetensors) que hereda la arquitectura ViT-Base con parches de 16x16 y resolucion de entrada de 224x224 del modelo base de Google. No es un modelo generativo ni conversacional: su unica salida es una distribucion de probabilidad sobre las clases de la tarea. Su relevancia es acotada, como ejemplo de fine-tuning rapido de ViT para clasificacion de imagenes con recursos modestos.

El autor declara una precision de 0,9531 en el conjunto de evaluacion y una perdida de 0,1360, con un entrenamiento de 10 epocas y 170 pasos totales. No hay informacion sobre el dataset, las clases, la composicion de los splits ni los hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Modelo base | google/vit-base-patch16-224-in21k |
| Pipeline | image-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ViT-Base: transformer encoder con atencion multi-cabeza global sobre secuencias de parches de 16x16 extraidos de imagenes de 224x224, con embedding de posicion aprendido y una cabeza de clasificacion sobre el token [CLS]. El checkpoint base google/vit-base-patch16-224-in21k fue preentrenado por Google sobre ImageNet-21k (14 millones de imagenes, 21.843 clases) y despues afinado por el autor sobre un dataset no especificado de judias.

El fine-tuning se realizo con el Trainer de Transformers (version 5.24.1), PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. Se entrenaron 10 epocas con 17 pasos por epoca (170 pasos totales), lo que sugiere un dataset pequeno (del orden de unos cientos de ejemplos por epoca segun el batch size, no documentado). No se indica si hubo aumento de datos, congelacion de capas, learning rate, scheduler ni si se aplico precision mixta. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, logicas por otra parte en un clasificador.

## Capacidades

- Clasificacion de imagenes: asigna una etiqueta a una imagen de entrada de 224x224 píxeles.
- Fine-tuning especifico sobre un dataset de judias (beans), con precision declarada de 0,9531 en evaluacion.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.
- Compatible con el pipeline `image-classification` de Transformers y con endpoints de Hugging Face.

## Casos de uso

- Clasificacion automatizada de imagenes de judias en un pipeline agricola: el modelo recibe una fotografia de la hoja o vaina y devuelve la clase predicha, util para inventario o control de calidad en produccion.
- Filtrado previo en un sistema de vision industrial: descartar imagenes que no corresponden a la clase esperada antes de un analisis mas costoso, aprovechando el bajo coste de inferencia de un ViT-Base.
- Prototipo academico de fine-tuning de ViT: sirve como referencia reproducible de como adaptar google/vit-base-patch16-224-in21k a una tarea concreta con el Trainer de Transformers.
- Etiquetado asistido de datasets: predecir clases sobre imagenes no etiquetadas para acelerar la anotacion manual, revisando despues las predicciones con menor confianza.
- Integracion en aplicaciones moviles o edge: el checkpoint de 0,3 GB y 85,8 M de parametros permite exportarlo a ONNX o TorchScript y ejecutarlo en dispositivos con recursos limitados.
- Demo educativa de clasificacion de imagenes con Gradio o Streamlit: cargar el modelo con `pipeline("image-classification")` y exponer una interfaz sencilla para pruebas.
- Base para experimentos de comparacion de arquitecturas: contrastar ViT-Base con CNN (ResNet) o modelos mas pequenos en la misma tarea de clasificacion.

## Benchmarks y rendimiento

El model-index del autor no declara resultados de benchmarks estandar. La unica metrica disponible es la de evaluacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,1360 |
| Accuracy (evaluacion final) | 0,9531 |
| Loss (mejor epoca, ep. 6) | 0,0770 |
| Accuracy (mejor epoca, ep. 6) | 0,9925 |

Evolucion por epocas (extracto):

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 1,0405 | 0,6821 | 0,9323 |
| 3 | 0,2146 | 0,1881 | 0,9624 |
| 6 | 0,1281 | 0,0770 | 0,9925 |
| 10 | 0,0991 | 0,0800 | 0,9850 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la informacion disponible. Las cifras anteriores corresponden al conjunto de evaluacion del propio autor y no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB (85,8 M de parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU con 1 GB o mas.
- En FP16/BF16: aproximadamente 0,17 GB de pesos, con margen amplio incluso en GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPUs para inferencia por lotes pequenos; A100/H100 solo tienen sentido para procesar grandes volumenes.
- Cabe en GPU consumer y en la mayoria de GPUs de portatil; tambien puede ejecutarse en CPU con latencias de decenas de milisegundos por imagen.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a ONNX Runtime o TorchScript, y servidores de inferencia genericos (Triton, BentoML). No se documentan variantes GGUF ni soporte en llama.cpp/Ollama, que no aplican a un clasificador ViT.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa, un ViT-Base a 224x224 en una GPU moderna procesa del orden de cientos a miles de imagenes por segundo en batch, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bachrl/beans | 85,8 M | Clasificacion de judias | Imagen 224x224 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Clasificacion generica (ImageNet-21k) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 85,8 M | Clasificacion ImageNet-1k | Imagen 224x224 | Apache 2.0 | Hugging Face |
| ResNet-50 (torchvision) | 25,6 M | Clasificacion ImageNet-1k | Imagen 224x224 | BSD-3 | torchvision |

La comparacion con modelos de lenguaje no aplica: Bachrl/beans es un clasificador de imagenes. Frente al ViT base de Google, la diferencia es el fine-tuning sobre la tarea de judias; frente a ResNet-50, el ViT ofrece mayor capacidad pero requiere mas datos para rendir bien en fine-tuning. No hay datos publicos que permitan comparar la precision de este checkpoint con alternativas especificas para la misma tarea.

## Limitaciones y advertencias

- La model card es una plantilla generada automaticamente: no documenta el dataset, las clases, los splits ni los hiperparametros, lo que impide reproducir el entrenamiento.
- El dataset de fine-tuning es desconocido; no se puede verificar que las 0,9531 de precision sean representativas fuera del conjunto de evaluacion del autor.
- Riesgo de sobreajuste: 10 epocas sobre un dataset pequeno (17 pasos por epoca) y una precision que oscila entre 0,93 y 0,99 segun la epoca sugieren alta varianza en la evaluacion.
- Sesgos desconocidos: al no documentarse la procedencia de las imagenes, no se pueden evaluar sesgos de dominio, iluminacion, fondo o variedad de cultivos.
- Dominio muy restringido: el modelo solo es fiable para la tarea concreta de clasificacion de judias para la que fue afinado; no debe usarse como clasificador generico de imagenes.
- Sin soporte de texto ni de tareas generativas: no apto para chatbots, RAG, codigo ni razonamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Sin informacion sobre cuantizacion ni formatos alternativos: si se necesita ONNX o TensorRT, habra que exportarlo y validarlo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bachrl/beans
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Paper original de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentacion de Transformers para image-classification: https://huggingface.co/docs/transformers/tasks/image_classification
- Dataset Beans (referencia habitual en la literatura, no confirmado por el autor): https://huggingface.co/datasets/beans
