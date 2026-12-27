# finetunes/dinov2_s-seed_7-waterbirds

## Resumen

`finetunes/dinov2_s-seed_7-waterbirds` es un modelo de clasificación de imágenes obtenido por ajuste fino completo (*full fine-tune*) de `facebook/dinov2-small`, un ViT de 22,06 millones de parámetros preentrenado por Meta mediante destilación auto-supervisada. El ajuste se realiza sobre el conjunto `grodino/waterbirds`, una tarea binaria (aves terrestres frente a aves acuáticas) diseñada habitualmente para estudiar sesgos de correlación espuria entre la clase y el fondo de la imagen.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, donde solo cambia la semilla de ajuste. Este diseño permite analizar la *multiplicidad predictiva*: cuánto varían las predicciones de modelos entrenados con idéntico procedimiento. Cada repositorio publica además los logits (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`, float16) para todos los ejemplos del split de test, lo que facilita estudios comparativos y de calibración.

Es relevante ahora porque ofrece un punto de referencia reproducible y barato (1,5 minutos de entrenamiento en una RTX 5070 Ti) para investigación sobre robustez, calibración y consistencia de modelos, y porque documenta de forma explícita las versiones de software, commits y kernels empleados, incluido el kernel GELU del Hub que sustituye a la activación original en `transformers` 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2-small, clasificador lineal añadido |
| Parametros totales | 22.058.114 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 224x224 px; no es un modelo de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponibles (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,1 GB); incluye `eval_logits.npy` y `eval_embeddings.npy` |
| Tarea | Clasificación de imágenes (2 clases) |
| Backbone base | `facebook/dinov2-small` @ `ed25f3a31f01632728cabb09d1542f84ab7b0056` |
| Dataset | `grodino/waterbirds` @ `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80` |
| Hardware de entrenamiento | NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801 |

## Arquitectura y entrenamiento

El backbone es DINOv2-small, un Vision Transformer con 22,06 millones de parámetros en el que la clasificación se hace mediante una nueva cabeza lineal sobre la representación global [CLS] del encoder. El ajuste es completo (todos los pesos del backbone y la cabeza) durante 10 épocas, con batch 32, optimizador AdamW a `lr=2e-5`, weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el estado tras la última época.

El preprocesado usa imágenes de 224 px; en entrenamiento se aplican `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 y center crop. La semilla de ajuste (inicialización de la cabeza, aumentaciones, dropout y orden de datos) es 7. El entrenamiento completo tardó 1,5 minutos con las versiones documentadas (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0). Se detalla una peculiaridad importante de reproducibilidad: `transformers` 5 sustituye la GELU original por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward es idéntico bit a bit a `torch.nn.functional.gelu` pero cuyos gradientes en float32 difieren hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado no es bit a bit reproducible. La igualdad exacta solo se espera con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación binaria de imágenes en dos clases (aves terrestres frente a aves acuáticas, según el dataset Waterbirds).
- Extracción de representaciones de imagen mediante el backbone ViT, útil para tareas aguas abajo con métodos de *probing*.
- Producción de logits y embeddings por ejemplo, disponibles en el repositorio para el split de test.
- Razonamiento multi-paso o agentes: no soportado (modelo discriminativo, no generativo).
- Tool calling o function calling: no soportado.
- Capacidades multilingües: no aplican.
- Modo de pensamiento (*thinking*): no dispone.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con la misma configuración y solo distinta semilla, se pueden comparar predicciones por ejemplo usando los `eval_logits.npy` publicados y medir cuántos ejemplos cambian de etiqueta entre semillas.
- Medición de sesgo y correlación espuria: el split Waterbirds separa precisamente casos de la minoría (por ejemplo, ave acuática sobre fondo terrestre) donde la exactitud cae al 80,22 %, lo que permite evaluar técnicas de reentrenamiento o mitigación de sesgo.
- Benchmark de calibración y conformal prediction: los logits por ejemplo y las embeddings de la última capa permiten ajustar umbrales y conjuntos de predicción sin reentrenar.
- Docencia y aprendizaje en visión: el entrenamiento completo en 1,5 minutos en una GPU consumer convierte este repositorio en un ejemplo práctico de *fine-tuning* reproducible de un ViT.
- Investigación sobre *worst-group accuracy*: útil para diseñar comparativas de robustez entre algoritmos de reequilibrado de datos, ya que proporciona una línea base cifrada (0,8022).
- Validación de pipelines de reproducibilidad de modelos: el detalle de versiones, commits y kernel GELU sirve como caso de prueba para verificar que un entorno de ejecución produce resultados iguales o consistentes.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card; no verificados por terceros). Split de test de `grodino/waterbirds`.

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,9230 |
| Macro F1 | 0,8925 |
| Worst-group accuracy | 0,8022 |
| Accuracy, landbird/land | 0,9973 |
| Accuracy, landbird/water | 0,8727 |
| Accuracy, waterbird/land | 0,8022 |
| Accuracy, waterbird/water | 0,9595 |

No se han publicado benchmarks adicionales (MMLU, HumanEval, GSM8K, etc. no aplican) ni comparativas oficiales con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa ~22 millones de parámetros; en precisión float32 son ~88 MB y en bf16/fp16 ~44 MB de pesos, más las activaciones de una imagen 224x224, lo que situa el consumo típico por debajo de ~1 GB en GPU consumer.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para entrenamiento completo, el autor usó una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU consumer: sí, en la práctica totalidad de las GPUs modernas consumer, y también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), `torch` con el agente DINOv2, exportación a ONNX o TorchScript no documentada en la model card, llama.cpp/vLLM/Ollama no aplican (se trata de un modelo de visión pequeño y de clasificación, no de generación de texto).
- Latencia y throughput: no disponibles en la información proporcionada. El único dato temporal público es el tiempo de entrenamiento (1,5 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_7-waterbirds` | 22,06 M | 224x224 px | Accuracy 0,923; macro F1 0,8925; worst-group 0,8022 | Apache 2.0 | Público en el Hub |
| `facebook/dinov2-small` (sin ajustar) | 22,06 M | 224x224 px | No disponible en la información | Apache 2.0 | Público en el Hub |
| Otras semillas de la misma serie (seeds 0–19) | 22,06 M | 224x224 px | No disponible en la información | Apache 2.0 | Públicos en el mismo perfil `finetunes` |

No se dispone de datos de otros modelos comparables (por ejemplo, ResNet o ViT-Base ajustados a Waterbirds) en la información proporcionada. La comparación más directa, con la serie de 20 semillas, solo dispone de métricas para la semilla 7 en este documento.

## Limitaciones y advertencias

- El modelo clasifica únicamente dos clases del dataset Waterbirds; no es un clasificador general de aves ni de imágenes de otro dominio.
- Presencia conocida de sesgo por correlación espuria: la accuracy cae a 0,8022 en el grupo más débil (ave acuática sobre fondo terrestre), frente a 0,9973 en el grupo mayoritario.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de confianza mal calibrada; las probabilidades de salida no se han evaluado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y copia de licencias; conviene verificar la licencia del dataset `grodino/waterbirds` y del modelo base DINOv2, que en la información disponible no se detalla.
- Reproducibilidad no estrictamente garantizada fuera del entorno documentado: la igualdad bit a bit se espera solo con la misma GPU, mismo stack de software y kernel GELU `kernels-community/activation` en la revisión indicada; con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente.
- No se realizó selección de modelo (se publica la última época), lo que implica que la mejor métrica no necesariamente coincide con el checkpoint publicado.
- Es un modelo pensado para investigación; no se ha validado en producción ni se ofrecen métricas de latencia o throughput.
- No se han publicado idiomas soportados por tratarse de un modelo de visión sin componente textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_7-waterbirds
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo
