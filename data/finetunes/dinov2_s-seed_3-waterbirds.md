# finetunes/dinov2_s-seed_3-waterbirds

## Resumen

`dinov2_s-seed_3-waterbirds` es un modelo de clasificación de imágenes basado en `facebook/dinov2-small` y afinado (fine-tuning completo) sobre el conjunto de datos `grodino/waterbirds`, con dos clases (landbird y waterbird). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de afinado, con el objetivo de estudiar la multiplicidad predictiva.

El modelo tiene 22.058.114 parámetros y un tamaño de repositorio de 0,1 GB, con pesos en formato safetensors y licencia Apache 2.0. Su relevancia es metodológica: al aislar el efecto de la semilla en un pipeline de clasificación de imágenes con una métrica de robustez (worst-group accuracy), sirve como referencia reproducible para analizar variabilidad entre ejecuciones.

La model card documenta el proceso completo de entrenamiento (épocas, optimizador, aumentos de datos, hardware y versiones de librerías), lo que facilita la reproducción bit a bit en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 (Vision Transformer, `dinov2-small`), con nueva cabeza de clasificación |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, sobre el que se realiza un fine-tuning completo añadiendo una cabeza de clasificación nueva para dos clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal, y en evaluación redimensionado a 256 px con recorte central.

El entrenamiento usa el split `train` de `grodino/waterbirds` (revisión `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evalúa en `test`: 10 épocas, batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No hay selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

La semilla de afinado es 3 (inicialización de la cabeza, aumentos, dropout y orden de datos). Se habilitaron algoritmos deterministas, y la igualdad bit a bit solo es esperable en la misma GPU y pila de software. La model card advierte de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión usada: `6064191d675bef0616c20c22cc66a24bf7a800f1`, no registrada en la procedencia); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados idénticos bit a bit a la usada.

## Capacidades

- Clasificación de imágenes en dos clases (landbird / waterbird) mediante `pipeline("image-classification")` de `transformers`.
- Extracción de características visuales a partir del backbone DINOv2 subyacente.
- Inferencia con logits exportados: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset.
- Reproducibilidad controlada: semilla, revisión del repositorio, versiones de paquetes y hardware documentados.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de las cinco semillas (0–4) sobre el mismo split `test` usando los logits exportados, para cuantificar cuántos ejemplos cambian de etiqueta según la semilla.
- Evaluación de robustez ante sesgos de correlación espuria: la métrica de worst-group accuracy (0,8084) permite analizar el rendimiento en el grupo más desfavorable (waterbird/land), típico de Waterbirds.
- Línea base reproducible en experimentos de clasificación de imágenes: sirve como punto de partida con entorno fijado (`uv.lock`, versiones exactas) para comparar métodos de mitigación de sesgo.
- Docencia y formación: ejemplo completo y de bajo coste (1,5 min de entrenamiento) de fine-tuning de un ViT con `transformers` y `accelerate`.
- Validación de pipelines de evaluación: los logits por ejemplo permiten comprobar métricas (accuracy, macro F1, worst-group accuracy) de forma independiente al modelo.
- Clasificación de aves en imágenes de escenas naturales como aplicación directa del clasificador, con la cautela de que el modelo está entrenado específicamente en Waterbirds y no generaliza necesariamente a otros dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, no verificados):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9318 |
| Macro F1 | 0,9038 |
| Worst-group accuracy | 0,8084 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8918 |
| Accuracy, waterbird/land | 0,8084 |
| Accuracy, waterbird/water | 0,9595 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser aplicables a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 22 M de parámetros, el modelo en fp32 ocupa aproximadamente 88 MB de pesos, y menos en bf16/fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en prácticamente todas (incluidas GTX/RTX de gama baja e integradas con suficiente memoria).
- Opciones de despliegue: `transformers` (pipeline de image-classification), `accelerate`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo (10 épocas) tardó 1,5 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_3-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0,9318; macro F1 0,9038; worst-group 0,8084 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (base) | ~22 M | Imagen 224 px | No disponible (backbone sin cabeza de clasificación para Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`seed_0`–`seed_4`) | 22.058.114 | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de correlación espuria: el peor grupo (waterbird/land) obtiene 0,8084 frente a 0,9991 en landbird/land, lo que indica dependencia del contexto de fondo aprendido en Waterbirds.
- Riesgo de sobreajuste al dominio: entrenado exclusivamente en `grodino/waterbirds` con dos clases; no es un clasificador general de aves ni de imágenes.
- Sin selección de modelo: se publica el estado de la última época, sin validación intermedia.
- Reproducibilidad bit a bit limitada: depende de la misma GPU, pila de software y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset deben cumplir sus propias condiciones.
- Sin capacidades lingüísticas ni multilingües; los idiomas figuran como no disponibles.
- Métricas no verificadas (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` del repositorio del modelo
