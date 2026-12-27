# finetunes/resnet50-seed_17-pets

## Resumen

`resnet50-seed_17-pets` es un ajuste fino de `microsoft/resnet-50` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 razas de perros y gatos. Lo publica la cuenta `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste fino. El propósito declarado es el estudio de la multiplicidad predictiva, es decir, cuánto varían las predicciones de modelos entrenados con idénticos datos e hiperparámetros pero distinto estado aleatorio inicial.

El modelo es una red convolucional ResNet-50 con 23,6 millones de parámetros y una nueva cabeza de clasificación de 37 clases. Emplea entradas de 224 píxeles y se entrenó durante 10 épocas en apenas 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti. Su relevancia es metodológica más que de producción: proporciona artefactos de evaluación (logits y embeddings de la última capa para todo el test set) que permiten reproducir análisis de sensibilidad al azar de inicialización.

La ficha incluye resultados declarados por el autor: 0,9300 de accuracy y 0,9292 de macro F1 en el split de test de Oxford-IIIT Pet. No se han verificado esos valores de forma independiente. No hay información sobre idiomas, cuantizaciones ni despliegue en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen con entrada fija de 224x224) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, int8 ni otras) |
| Idiomas soportados | no disponible (tarea no lingüística, clasificación de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos complementarios: pipeline `image-classification`, librería `transformers`, tamaño de repositorio 0,1 GB, 37 clases de salida, datos de entrenamiento en `timm/oxford-iiit-pet` (`train` / `test`).

## Arquitectura y entrenamiento

ResNet-50 estándar con bloques residuales y atajos de identidad, preentrenada en ImageNet y reutilizada como backbone para una tarea de clasificación de 37 clases. El ajuste es full fine-tune, reemplazando la cabeza original por una nueva capa lineal de 37 salidas. Los pesos base corresponden al commit `34c2154c194f829b11125337b98c8f5f9965ff19` de `microsoft/resnet-50`, y el dataset al commit `089695c834a7deb60505b7cc506672db1c31a6aa`.

El preprocesado emplea 224 píxeles: `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal en entrenamiento; redimensionado a 256 y `center_crop` en evaluación. El entrenamiento fue de 10 épocas con batch 32, AdamW con lr 0,0003, weight decay 0,05 (no aplicado a sesgos ni normas), warmup del 10 % y decaimiento coseno, clipping de gradiente 1.0 y autocast bf16. No hubo selección de modelo: se publica el estado tras la última época. No se documenta uso de RLHF, DPO ni técnicas de destilación, algo coherente con una tarea supervisada de clasificación.

La reproducibilidad está declarada con semilla de ajuste fino 17 (inicialización de cabeza, aumentación, dropout y orden de datos), algoritmos deterministas y una tabla de versiones del entorno: `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1, sobre Python 3.13.18, CUDA 13.2 y cuDNN 92801. El autor advierte de que la igualdad bit a bit solo cabe esperar con el mismo modelo de GPU y la misma pila de software. La ejecución se lanzó con commit de repositorio `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificación de imágenes de mascotas en 37 categorías de razas caninas y felinas.
- Generación de puntuaciones (logits) por clase, aptas para umbralización, ranking o extracción de incertidumbre.
- Extracción de embeddings de la última capa antes de la cabeza lineal, útiles para similitud, clustering y análisis de representación.
- Compatible con la API `pipeline("image-classification")` de `transformers` y con el endpoint de inferencia estándar (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multietapa: su salida es un vector de 37 probabilidades.
- No tiene capacidad multilingüe ni multimodal en sentido estricto (no acepta texto ni audio).
- Su rasgo distintivo es ser uno de 20 gemelos de semilla destinados a medir multiplicidad predictiva, con logits y embeddings de test exportados (`eval_logits.npy`, `eval_embeddings.npy` en float16).

## Casos de uso

- Análisis de multiplicidad predictiva en investigación: entrenar o descargar los 20 modelos de la serie y comparar sus predicciones sobre el mismo test set para cuantificar desacuerdos entre ejecuciones idénticas salvo semilla. Los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten hacerlo sin reejecutar inferencia.
- Evaluación de robustez de protocolos de validación: usar la dispersión de métricas entre semillas como estimación del ruido de evaluación, útil para calibrar cuándo una mejora de accuracy es significativa.
- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo resuelve la tarea de 37 clases con un modelo convolucional de 23,6 M de parámetros que cabe en GPU consumer y se sirve con una llamada a `pipeline`.
- Prototipado de sistemas de etiquetado de imágenes en investigación veterinaria: usar los embeddings de la última capa como características para clasificadores adicionales o búsqueda por similitud sobre el catálogo de razas.
- Uso como línea base reproducible en experimentos de ajuste fino: la configuración de hiperparámetros, versiones de librerías y commit están documentados, por lo que sirve como referencia controlada al comparar arquitecturas nuevas o variantes de augmentación.
- Selección de modelos con incertidumbre: combinar los logits de varios modelos de la serie para obtener un ensamble de semillas y estimar incertidumbre epistémica en la predicción de raza.
- Benchmarking educativo de coste de entrenamiento: con 10 épocas y 1,2 minutos de ejecución sobre una RTX 5070 Ti, es un caso de referencia para ilustrar el impacto del azar de inicialización en tareas supervisadas pequeñas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, no verificados de forma independiente:

| Modelo | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| resnet50-seed_17-pets | timm/oxford-iiit-pet (test) | Accuracy | 0.9300 |
| resnet50-seed_17-pets | timm/oxford-iiit-pet (test) | Macro F1 | 0.9292 |

No se han incluido en la información disponible resultados de otros modelos de la misma serie (semillas 0 a 19) ni de alternativas comparables, por lo que no se puede construir una tabla comparativa con cifras reales. No se han publicado resultados adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 100-300 MB en float32 para los 23,6 M de parámetros, más el pico de activaciones en las primeras capas convolucionales, que depende del batch y de la librería; no se publican mediciones.
- GPU recomendadas: cualquier GPU con soporte CUDA; la serie se entrenó sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Para inferencia basta una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, con holgura en modelos como RTX 4090, RTX 4080, RTX 3060 o similares; también en tarjetas de 4-6 GB. No hay motivo para A100 ni H100 en inferencia puntual.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`),大兴`transformers` con `torch`, y cualquier servidor compatible con Hugging Face Inference Endpoints (la etiqueta `endpoints_compatible` está presente). No se documenta exportación a ONNX, TensorRT, GGUF ni vLLM, y no hay pesos cuantizados publicados.
- Latencia y throughput estimados: no se publican. El autor solo reporta un tiempo de entrenamiento de 1,2 minutos completos del ajuste fino (10 épocas) sobre RTX 5070 Ti, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Accuracy en Oxford-IIIT Pet (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_17-pets | ResNet-50 | 23,6 M | 224x224 | 0,9300 | apache-2.0 | Hugging Face |
| microsoft/resnet-50 (base) | ResNet-50 | 25,6 M aprox. según modelos estándar; no disponible en la información aportada | 224x224 | no clasifica 37 clases de mascotas (cabeza ImageNet de 1000 clases) | no disponible en la información aportada | Hugging Face |
| Otros modelos de la serie (semillas 0-19 de `finetunes`) | ResNet-50 | 23,6 M | 224x224 | no disponible | apache-2.0 | Hugging Face (repositorios hermanos no listados en la información aportada) |

No hay datos de benchmarks de terceros en la información disponible, por lo que la comparativa cuantitativa con arquitecturas alternativas (ConvNeXt, ViT, EfficientNet ajustadas a Oxford-IIIT Pet) no puede ofrecerse con cifras reales.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una de las 37 razas con alta confianza a imágenes fuera de distribución, como mascotas de otras especies o imágenes corruptas.
- Sesgos: no se documenta análisis de sesgo demográfico, de sesgo por fotografía (iluminación, fondo, raza) ni de desequilibrio de clases en Oxford-IIIT Pet. El conjunto tiene distribución de razas y razas caninas vs felinas no uniformes, lo que puede sesgar el rendimiento hacia las clases más frecuentes.
- Restricciones de licencia: apache-2.0, es decir, uso comercial permitido con cumplimiento de atribución y licencia; el repositorio base `microsoft/resnet-50` también debe verificarse en su propia licencia, no disponible en la información aportada.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor en validación; esto puede sobreajustar o degradar frente a una selección por métrica.
- Reproducibilidad bit a bit condicionada al modelo de GPU, CUDA, cuDNN y versiones exactas de las librerías detalladas; cualquier variación puede cambiar resultados.
- No hay soporte documentado de cuantización, exportación ONNX ni despliegue en llama.cpp/Ollama/TGI.
- Solo clasifica 37 razas; no detecta si la imagen no contiene un perro o gato, no da localización (bounding boxes) ni atributos fuera de las clases.
- Creado en diciembre de 2026 con 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de los resultados declarados.
- Las métricas del `model-index` aparecen con `verified: false`.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_17-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Repositorio de código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face (ruta referenciada en la model card; no se ha proporcionado URL directa)
- Paper o blog: no disponible en la información aportada
