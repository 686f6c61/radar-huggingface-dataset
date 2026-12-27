# finetunes/multiberts-seed_15-imdb

## Resumen

`finetunes/multiberts-seed_15-imdb` es un modelo BERT afinado para clasificación binaria de texto (análisis de sentimiento) sobre el conjunto de datos IMDB. Lo publica el usuario `finetunes` y deriva de `google/multiberts-seed_15`, uno de los 25 checkpoints de la suite MultiBERTs de Google, diseñada para estudiar la variabilidad entre semillas de pretraining. El ajuste se realizó con la semilla 15 tanto en pretraining como en fine-tuning.

El modelo resuelve una tarea concreta: clasificar reseñas de cine en inglés como positivas o negativas, con una longitud máxima de entrada de 512 tokens. Cuenta con 109.483.778 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en la gama de modelos BERT-base con una cabeza de clasificación de dos clases.

Su relevancia es metodológica más que de rendimiento: forma parte de una serie de 20 ejecuciones sobre la misma tarea pensadas para medir la variación seed-to-seed en fine-tuning. El autor publica además los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para todo el split de test, junto con el código de entrenamiento completo, lo que permite reproducir el resultado de forma prácticamente bit a bit en el mismo stack de software y hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de clasificación de 2 clases |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización genérica de transformers, sin receta publicada) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Arquitectura BERT estándar de tipo base, inicializada desde `google/multiberts-seed_15` (commit `eff6de8f489d357cae470131562c20adadde6fb0`), uno de los checkpoints de MultiBERTs entrenados con la semilla 15. Sobre el encoder se añade una cabeza de clasificación lineal de dos clases. No se emplean técnicas de mezcla de expertos ni atención lineal.

El fine-tuning se realizó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando en `train` y evaluando en `test`. Hiperparámetros: `max_length` 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de fine-tuning (inicialización de la cabeza, dropout y orden de datos) es también 15. No se reporta RLHF ni DPO.

Detalle técnico relevante para reproducibilidad: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión usada: `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward es idéntico a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6 del de PyTorch. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente. Se habilitaron algoritmos deterministas y la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades

- Clasificación binaria de texto en inglés (sentimiento positivo/negativo) sobre entradas de hasta 512 tokens.
- Generación de embeddings de la última capa lineal para los ejemplos evaluados (publicados en `eval_embeddings.npy` en float16).
- Inferencia directa mediante `transformers.pipeline("text-classification")`.
- Compatibilidad declarada con Text Embeddings Inference y con endpoints.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de cine o productos en inglés: el modelo está afinado específicamente sobre IMDB, por lo que se aplica directamente a textos de opinión de hasta 512 tokens con una precisión reportada de 0.9426.
- Clasificación de feedback de clientes en pipelines batch: al ser un BERT-base de 109 M de parámetros, puede procesarse en CPU o GPU pequeña y encaja en tareas de etiquetado masivo de comentarios.
- Estudio de variabilidad entre semillas: es uno de los 20 runs de la serie y permite comparar métricas y logits frente a los demás seeds para cuantificar la varianza del fine-tuning.
- Reproducción de experimentos: el repositorio incluye el código de entrenamiento, `uv.lock`, `eval_logits.npy` y `eval_embeddings.npy`, lo que facilita validar resultados de investigación.
- Filtrado de contenido en inglés en un pipeline de datos: puede actuar como clasificador de polaridad para descartar o priorizar documentos según su tono.
- Enrutamiento de quejas o comentarios en sistemas de atención al cliente: un clasificador binario rápido para preclasificar mensajes antes de pasarlos a un modelo mayor.
- Benchmark de referencia para comparar fine-tunings propios: al estar la métrica y la configuración de entrenamiento documentadas, sirve como baseline controlado para nuevos experimentos sobre IMDB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `stanfordnlp/imdb`, split `test`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9426 |
| Macro F1 | 0.9426 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible; el modelo solo reporta métricas de clasificación sobre IMDB.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB de pesos (109 M × 4 bytes); en fp16/bf16 alrededor de 0,22 GB. Con activaciones y batch pequeño, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 5070 Ti) y GPUs de datacenter (A100, H100) para despliegues de gran volumen.
- Cabe sin problema en GPU consumer, incluso en tarjetas con 4 GB o menos, y en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub, y exportación estándar a formatos como ONNX o GGUF si se requiere.
- Latencia y throughput: no disponible en la documentación. Como referencia, el fine-tuning completo (2 épocas sobre IMDB) tardó 3,6 minutos en una RTX 5070 Ti, lo que indica coste de entrenamiento muy bajo y, por tanto, inferencia rápida en la misma GPU.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencias del mismo tipo (clasificación de texto con BERT-base afinado sobre IMDB):

| Modelo | Parametros | Contexto | Metricas IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_15-imdb | 109.483.778 | 512 tokens | Accuracy 0.9426, macro F1 0.9426 (declarado) | Apache 2.0 | Hugging Face |
| google/multiberts-seed_15 | ~110 M | 512 tokens | No aplicable (modelo de pretraining, sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| Otros fine-tunings de BERT-base en IMDB | ~110 M | 512 tokens | No disponible en esta información | Variable | Variable |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un corpus web en inglés y entrenarse sobre reseñas de cine, puede heredar sesgos de dominio y de lengua.
- Riesgo de alucinación: el modelo es un clasificador, no generador; el riesgo se manifiesta como falsos positivos o negativos en la etiqueta de sentimiento, no como texto inventado.
- Limitaciones de contexto e idioma: solo inglés y longitud máxima de 512 tokens con truncado explícito; textos más largos pierden información.
- Licencia Apache 2.0: permite uso comercial, con la obligación habitual de conservar avisos de licencia y atribución.
- Advertencia para producción: los resultados no están verificados y la métrica 0.9426 corresponde a un único run sin selección de modelo; conviene validar en datos propios. Además, la reproducibilidad bit a bit exige el mismo stack de software (incluido el kernel GELU del Hub en la revisión indicada) y la misma GPU.
- El repositorio no incluye recetas de cuantización ni resultados de despliegue; cualquier optimización de latencia debe evaluarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_15-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_15
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
