# finetunes/multiberts-seed_6-imdb

## Resumen

`multiberts-seed_6-imdb` es un modelo BERT base afinado para clasificación binaria de sentimiento sobre el conjunto de datos IMDb. Lo publica la organización `finetunes` como parte de una serie de 20 ejecuciones sobre la misma tarea, pensadas para estudiar la variabilidad debida a la semilla aleatoria. El punto de partida es `google/multiberts-seed_6`, un checkpoint de la colección MultiBERTs de Google Research entrenada con la semilla 6.

La utilidad principal no es la producción de un clasificador de sentimiento genérico, sino la reproducibilidad experimental: cada ejecución `k` usa la semilla `k` tanto en el preentrenamiento como en el ajuste fino, de modo que las diferencias entre modelos reflejan ambas fuentes de aleatoriedad. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`, float16) para todos los ejemplos de test, lo que permite análisis de ensembles, calibración y sensibilidad a semillas sin volver a ejecutar la inferencia.

Con 109.483.778 parámetros, 512 tokens de longitud máxima y una licencia Apache 2.0, es un modelo pequeño y ligero, ejecutable en GPU de consumo, cuya relevancia actual radica en su carácter de referencia reproducible más que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible de forma explícita; pesos en safetensors compatibles con cuantización estándar (fp16, bf16, int8) mediante transformers y text-embeddings-inference |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas con 109,5 M de parámetros, inicializado desde `google/multiberts-seed_6` (commit `fe06acd33aecd0a25facb1b397a64cfcaf74c9ea`) y ajustado sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`. La cabeza de clasificación es lineal con 2 clases. No se indica ningún proceso de RLHF ni DPO; es un ajuste fino supervisado convencional con pérdida de entropía cruzada.

Hiperparámetros registrados: longitud máxima 512 con truncado, 2 épocas, batch efectivo 16 (8 × 2 de acumulación), AdamW con lr 2e-05, weight decay 0.01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento tardó 4,1 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La reproducibilidad bit a bit exige el mismo kernel GELU de `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); con `USE_HUB_KERNELS=0` los resultados difieren ligeramente. El código de entrenamiento, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio, y se activaron algoritmos deterministas.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre reseñas textuales.
- Generación de embeddings de secuencia mediante la representación del token `[CLS]` o la salida de la última capa, útiles para análisis y recuperación.
- Extracción de logits por ejemplo, lo que facilita umbralizado, calibración y construcción de ensembles.
- Compatibilidad con el pipeline `text-classification` de transformers y con text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento explícito, visión ni audio.
- Capacidad multilingüe limitada al inglés (`language: en`).

## Casos de uso

- Estudio de variabilidad por semilla: comparar los 20 modelos de la serie `multiberts-seed_k-imdb` sobre el mismo split de test permite cuantificar la varianza de accuracy (0.9406 en esta ejecución) atribuible a la inicialización y al orden de datos, un análisis habitual en papers de reproducibilidad.
- Construcción de ensembles: al publicarse `eval_logits.npy` en orden del split de test, se pueden promediar logits de varias semillas sin reejecutar inferencia, lo que suele reducir el error de clasificación frente a un modelo individual.
- Análisis de calibración y umbrales: los logits por ejemplo permiten ajustar el umbral de decisión y evaluar métricas como ECE o curvas ROC sin pasar por el modelo, útil en tareas donde el coste de un falso positivo es distinto al de un falso negativo.
- Clasificación de reseñas a escala en pipelines de análisis de opinión: con 109,5 M de parámetros y ventana de 512 tokens, se puede servir en GPU de consumo o CPU con cuantización int8 para procesar lotes grandes de reseñas en inglés.
- Prototipado docente y de investigación: el repositorio incluye kernel exacto, seed, commit, versiones de paquetes y `uv.lock`, lo que lo convierte en un ejemplo didáctico de entrenamiento determinista extremo a extremo.
- Evaluación de robustez de embeddings: `eval_embeddings.npy` (float16) almacena la entrada de la capa lineal final para cada ejemplo de test, permitiendo estudiar geometría de representaciones, separabilidad de clases y detección de ejemplos atípicos sin reentrenar.
- Servicio ligero vía text-embeddings-inference: al estar etiquetado como `endpoints_compatible`, puede desplegarse como endpoint de clasificación en infraestructura Hugging Face o self-hosted sin adaptadores adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por el Hub):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0.9406 |
| stanfordnlp/imdb | test | Macro F1 | 0.9406 |

No se han publicado otros resultados de benchmarks (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (109,5 M × 4 bytes), 0,22 GB en fp16/bf16 y alrededor de 0,12 GB en int8, sin contar activaciones ni el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor entrenó en una RTX 5070 Ti, pero el ajuste fino cabe con holgura en GPU de consumo.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria unificada; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference (etiqueta `text-embeddings-inference`), `endpoints_compatible` para Hugging Face Inference Endpoints; llama.cpp no aplica de forma estándar por ser BERT con cabeza de clasificación.
- Latencia y throughput: no disponibles de forma explícita; como referencia, el ajuste fino completo de 2 épocas sobre IMDb (25 000 ejemplos) tardó 4,1 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste de una pasada por el conjunto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica en IMDb test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_6-imdb` | 109.483.778 | 512 | Accuracy 0.9406 / Macro F1 0.9406 | apache-2.0 | Hugging Face Hub |
| `google/multiberts-seed_6` (base sin ajustar) | 109.483.778 (arquitectura BERT base) | 512 | No disponible (modelo base, sin cabeza de clasificación) | apache-2.0 | Hugging Face Hub |
| `textattack/bert-base-uncased-imdb` (referencia histórica de la comunidad, no verificada) | ~110 M | 512 | No disponible en la información proporcionada | apache-2.0 | Hugging Face Hub |

No se dispone de datos comparativos adicionales en la información proporcionada; las cifras de terceros deberían verificarse en sus respectivas model cards antes de citarlas.

## Limitaciones y advertencias

- Sesgos conocidos: al estar afinado únicamente sobre IMDb en inglés, hereda los sesgos de ese corpus (reseñas de películas, dominios de opinión polarizada) y no está calibrado para otros géneros textuales.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí riesgo de clasificaciones erróneas o sobreconfiadas en dominios fuera de distribución, como reseñas de productos o texto técnico.
- Limitaciones de contexto e idioma: ventana de 512 tokens con truncado, por lo que reseñas largas pierden información; el modelo solo cubre inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; no obstante, conviene revisar la licencia del modelo base `google/multiberts-seed_6` y del dataset IMDb, cuyos términos pueden añadir condiciones al uso del modelo en producción.
- Caveats de producción: no hubo model selection (se publica el checkpoint de la última época), lo que puede no ser el óptimo frente a early stopping; la reproducibilidad bit a bit solo garantizada con el mismo kernel GELU, misma GPU y mismo stack de software; las métricas del model-index están marcadas como no verificadas; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_6-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_6
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Carpeta de entrenamiento y código: https://huggingface.co/finetunes/multiberts-seed_6-imdb/tree/main/training
