# finetunes/dinov2_s-seed_8-cifar10

## Resumen

dinov2_s-seed_8-cifar10 es un modelo de clasificacion de imagenes basado en el backbone ViT auto-supervisado facebook/dinov2-small, afinado completamente (full fine-tune) sobre el conjunto de datos uoft-cs/cifar10 con una cabeza de clasificacion nueva de 10 clases. Lo publica la organizacion finetunes como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de afinado, con el objetivo de estudiar multiplicidad predictiva.

El modelo tiene 22.064.266 parametros, procesa entradas de 224 px y se distribuye en formato safetensors bajo licencia Apache 2.0 (tamano de repositorio de 0,1 GB). Su relevancia es metodologica mas que de producto: al acompanar los logits de test (`eval_logits.npy`) y las embeddings previas a la capa lineal final (`eval_embeddings.npy`), permite analizar la variabilidad entre semillas en un mismo problema de clasificacion.

No se trata de un modelo generativo ni conversacional: su unica tarea declarada es image-classification sobre CIFAR-10, con una precision de 0,9867 declarada por el autor en el split de test (no verificada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, variante small) con cabeza de clasificacion lineal de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Metadatos adicionales: modelo base facebook/dinov2-small (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), dataset uoft-cs/cifar10 (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), tamano del repo 0,1 GB, pipeline image-classification, compatible con endpoints.

## Arquitectura y entrenamiento

El backbone es facebook/dinov2-small, un transformer de vision (ViT) preentrenado por Meta con el metodo DINOv2 de aprendizaje auto-supervisado. Sobre el se anade una cabeza de clasificacion lineal nueva de 10 clases y se realiza fine-tune completo (todos los pesos, no solo la cabeza).

El afinado se ejecuto sobre el split `train` de CIFAR-10 y se evalua sobre `test`. Preprocesamiento: entrada de 224 px, con RandomResizedCrop de escala [0,5, 1,0] y volteo horizontal en entrenamiento, y resize a 256 con center crop en evaluacion. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 2e-05, weight decay 0,05 (sin aplicar a biases ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. El entrenamiento completo requirio 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La semilla de afinado (inicializacion de la cabeza, aumentacion, dropout y orden de datos) es 8. El proceso se documento para reproducibilidad bit a bit: commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, scikit-learn 1.10.0, CUDA 13.2 y cuDNN 92801. Se el uso de kernels deterministas; la reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software. Un detalle tecnico importante: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente difiere en float32 hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 10 clases correspondientes a CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia mediante el pipeline `image-classification` de transformers sobre imagenes de 224 px.
- Extraccion de embeddings: el repo incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, util como representacion de caracteristicas.
- Analisis de multiplicidad predictiva: la serie de 20 semillas permite comparar predicciones y logits entre afinados identicos salvo por la semilla.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits (`eval_logits.npy`) de esta semilla con los de las otras 19 para medir la frecuencia con la que ejemplos de test reciben predicciones distintas y cuantificar la incertidumbre del procedimiento de afinado.
- Clasificacion rapida de miniaturas de 32x32 reescaladas a 224 px en prototipos academicos: el modelo alcanza 0,9867 de accuracy declarada en test con inferencia ligera, adecuado para demos docentes de transfer learning.
- Punto de referencia (baseline) de transfer learning en vision: sirve como termino de comparacion frente a afinados parciales, otros backbones ViT o cabezas no lineales en el mismo dataset.
- Deteccion de sesgos de inicializacion: usar la dispersion de metricas entre semillas para dimensionar cuanta mejora observada en CIFAR-10 puede atribuirse al azar de la semilla y cuanta al cambio de arquitectura o hiperparametros.
- Extraccion de embeddings para analisis exploratorio: las representaciones de la capa previa a la clasificacion permiten visualizaciones (t-SNE, UMAP) o clasificacion con otros modelos sobre las mismas caracteristicas.
- Validacion de pipelines de reproducibilidad: el repo documenta commits, versiones y semillas, por lo que es util como caso de prueba para comprobar que un entorno de entrenamiento reproduce resultados bit a bit.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset (split) | Accuracy | Macro F1 |
|---|---|---|---|
| dinov2_s-seed_8-cifar10 | uoft-cs/cifar10 (test) | 0,9867 | 0,9867 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 0,1 GB en safetensors (22,06 M de parametros), por lo que en la practica ocupa muy poca memoria; no se dispone de cifras medidas de VRAM pico.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. Una RTX 4090, A100 o H100 estan sobradamente capacitadas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos cientos de MB de VRAM, e incluso en CPU para lotes pequenos (sin datos de latencia medidos).
- Opciones de despliegue: pipeline `image-classification` de transformers (metodo indicado en la model card), exportacion a ONNX no documentada, y despliegue en Hugging Face Inference Endpoints (el repo esta marcado como endpoints_compatible). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 3,2 minutos para 3 epocas de CIFAR-10 con batch 64 en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_8-cifar10 | 22,06 M | 224x224 | 0,9867 (declarada) | apache-2.0 | Hugging Face |
| facebook/dinov2-small (backbone sin afinado) | ~22 M | 224x224 | requiere cabeza de clasificacion | apache-2.0 (segun el modelo base) | Hugging Face |
| Otras semillas de la serie finetunes (seeds 0-19) | 22,06 M | 224x224 | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos afinados sobre CIFAR-10 con los que comparar numericamente; no disponible.

## Limitaciones y advertencias

- La metrica de 0,9867 esta marcada como no verificada en el model-index; conviene reproducirla antes de usarla como referencia.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion intermedia, por lo que no hay garantia de que sea el mejor punto de la trayectoria de entrenamiento.
- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10 a 32x32 reescaladas a 224 px; no generaliza a otras categorias ni a imagenes de alta resolucion sin reentrenamiento.
- Riesgo de sobreajuste al dominio: el fine-tune completo de 3 epocas sobre 50.000 imagenes de baja resolucion puede degradar las representaciones generales del backbone DINOv2.
- Reproducibilidad bit a bit limitada: depende de la GPU, la pila de software y de la revision del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se documentan restricciones adicionales, pero tampoco garantias del autor sobre sesgos del dataset CIFAR-10.
- Sin datos sobre sesgos especificos del modelo afinado (clases con peor rendimiento, confusiones entre clases) mas alla del macro F1 agregado.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: almacenamiento efimero de una serie de experimentos, sin soporte ni mantenimiento documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_8-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_8-cifar10/tree/main/training)
