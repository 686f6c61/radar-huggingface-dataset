# finetunes/dinov2_s-seed_5-cifar10

## Resumen

`finetunes/dinov2_s-seed_5-cifar10` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica la organización `finetunes` con licencia Apache 2.0 y formato de pesos `safetensors`, listo para usarse con la librería `transformers`.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y solo difieren en la semilla del ajuste fino. Su propósito declarado es el estudio de *predictive multiplicity*: analizar cómo varían las predicciones entre modelos igualmente válidos pero inicializados de forma distinta. La semilla concreta de esta variante es la 5.

Con 22.064.266 parámetros y una entrada de 224 px, es un modelo ligero orientado a experimentación reproducible más que a despliegue en producción. El autor reporta una precisión de 0,9848 en la partición de test de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer tipo DINOv2 (`dinov2_s`, backbone `facebook/dinov2-small`) con nueva cabeza de clasificación lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | No disponible (pesos `safetensors`; el autor no documenta cuantizaciones) |
| Idiomas soportados | No aplica (clasificación de imágenes); no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, al que se añade una nueva cabeza de clasificación para 10 clases y se ajusta por completo. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y *flip* horizontal, y en evaluación se redimensiona a 256 px y se aplica *center crop*.

El ajuste fino usa 3 épocas, tamaño de lote 64, optimizador AdamW con lr 2e-05, *weight decay* 0,05 (no aplicado a sesgos ni capas de normalización), *warmup* del 10 % con decaimiento coseno, *gradient clipping* 1,0 y autocast en bf16. Se entrenó sobre la partición `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó en `test`. No se realizó selección de modelo: se publica el modelo resultante de la última época. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

El autor documenta el uso del *kernel* de GELU `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). Su paso hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Extracción de representaciones: el autor publica `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para cada ejemplo de test, útil como *features* de 384 dimensiones del backbone.
- Exportación de logits: `eval_logits.npy` contiene los logits de todos los ejemplos de `test` en el orden del conjunto de datos.
- Uso directo mediante `pipeline("image-classification")` de `transformers`.
- No soporta *tool calling*, agentes ni razonamiento multi-paso: es un clasificador de imágenes puro.

## Casos de uso

- Estudio de *predictive multiplicity*: comparar las predicciones de esta semilla (5) con las de las semillas 0–19 usando los logits publicados para medir cuántos ejemplos del test reciben predicciones discrepantes y construir intervalos de confianza sobre las salidas.
- Análisis de calibración e incertidumbre: con `eval_logits.npy` se calcula el error de calibración esperado (ECE), la entropía de las predicciones o el margen entre clases sin necesidad de volver a inferir.
- Extracción de *embeddings* para tareas de visión: `eval_embeddings.npy` permite entrenar clasificadores lineales, hacer *clustering* o recuperación de imágenes sobre las representaciones de 384 dimensiones del backbone.
- Prototipado rápido de clasificadores de imagen: el modelo sirve como *baseline* fine-tuneado con una receta de 3 épocas y 3 minutos de entrenamiento, replicable en una GPU de consumo.
- Educación e investigación en visión por computador: el repositorio `training/` incluye código, configuración y `uv.lock` completos, lo que facilita reproducir un experimento de ajuste fino desde cero.
- Validación de pipelines deterministas: al habilitarse algoritmos deterministas y fijarse versiones exactas de paquetes, se puede usar como prueba de regresión para verificar que un entorno (CUDA, cuDNN, `transformers`) produce los mismos resultados.
- Evaluación de la sensibilidad a semillas: al ser una de 20 ejecuciones idénticas salvo la semilla, sirve para cuantificar la varianza del rendimiento (accuracy y macro F1) atribuible únicamente a la inicialización.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por un tercero):

| Metric (test split) | Value |
|---|---|
| Accuracy | 0.9848 |
| Macro F1 | 0.9848 |

No se han publicado otros resultados de benchmarks ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa unos 22 M de parámetros (~88 MB en fp32, ~44 MB en bf16/fp16, ~22 MB en int8). El tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM para inferencia en *batching* moderado; cabe holgadamente en GPUs de consumo como RTX 4090, RTX 4060 o incluso iGPU con memoria compartida.
- Entrenamiento: el autor lo ejecutó en una NVIDIA GeForce RTX 5070 Ti en 3,2 minutos, por lo que una GPU de consumo de gama media-alta es suficiente.
- Opciones de despliegue: `transformers` (pipeline de `image-classification`), `accelerate`, y cualquier servidor compatible con `transformers` como TGI o vLLM (no documentado por el autor). Para inferencia en CPU, el modelo es lo bastante pequeño como para ejecutarse en tiempos aceptables, aunque no hay cifras publicadas.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_5-cifar10` | 22.064.266 | Imagen 224 px | Accuracy 0.9848, macro F1 0.9848 (reportado) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` | ~22 M | Imagen 224 px | No disponible (backbone genérico) | Apache 2.0 | Hugging Face |
| Otras semillas 0–19 de `finetunes` | ~22 M | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de otros modelos comparables en CIFAR-10 en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente sobre CIFAR-10 (imágenes de 32x32 reescaladas a 224 px) y no generalizará a otras distribuciones de imagen sin nuevo ajuste fino.
- Solo predice las 10 clases de CIFAR-10; no es un clasificador de propósito general ni un modelo de visión-lenguaje.
- Riesgo de alucinación: el modelo siempre asigna una de las 10 clases, incluso a imágenes que no pertenecen a esas categorías; no hay mecanismo de abstención.
- El rendimiento reportado (accuracy 0.9848) no está verificado por un tercero y corresponde a una única semilla de una serie de 20, por lo que puede no ser representativo de la media de la serie.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software (`transformers` 5.27.1, `torch` 2.16.0, CUDA 13.2, cuDNN 92801). Con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.
- El *kernel* de GELU usado por defecto en `transformers` 5 introduce diferencias de gradiente de hasta ~1e-6 en float32 respecto a PyTorch, lo que afecta al reentrenamiento exacto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios. No se han documentado sesgos específicos, pero el modelo hereda las posibles desviaciones del backbone DINOv2 y del conjunto CIFAR-10.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación, no de un modelo de producción validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_5-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activación: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
