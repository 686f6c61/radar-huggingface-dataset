# finetunes/multiberts-seed_5-imdb

## Resumen

multiberts-seed_5-imdb es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_5` (una reproducción de BERT-base entrenada con la semilla 5 dentro de la familia MultiBERTs de Google) sobre el conjunto de datos `stanfordnlp/imdb`, una tarea binaria de análisis de sentimiento en reseñas de películas. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones en las que la semilla `k` se usa tanto en el preentrenamiento como en el ajuste fino, con el objetivo de estudiar la variación entre semillas.

El modelo tiene 109.483.778 parámetros (BERT-base estándar: 12 capas, 768 dimensiones ocultas) y una longitud máxima de secuencia de 512 tokens, suficiente para la mayoría de reseñas de IMDb, que se truncan al procesar. Su relevancia no es de rendimiento puntero sino metodológica: acompaña los pesos con los logits (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) de todo el split de test, además del código de entrenamiento, lo que permite reproducir y analizar la variabilidad inducida por la semilla.

La licencia Apache 2.0 y el formato estándar de `transformers` lo hacen directamente desplegable con `pipeline("text-classification")`, si bien su dominio útil se limita a la clasificación binaria de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional) con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de `transformers`/ONNX no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,4 GB) |

## Arquitectura y entrenamiento

Arquitectura BERT-base estándar: 12 capas de encoder, 768 dimensiones ocultas, 12 cabezas de atención y aproximadamente 109,5 millones de parámetros, sobre la que se añade una cabeza lineal de clasificación para dos clases. El preentrenamiento proviene de `google/multiberts-seed_5` (commit `73b6810aed2fb957e82e653e54f49713a455d185`), un modelo MultiBERTs entrenado con la semilla 5.

El ajuste fino se realizó sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), entrenando con el split `train` y evaluando con `test`. Hiperparámetros: `max_length` 512 con truncado, 2 épocas, batch de 8 con 2 pasos de acumulación (tamaño efectivo 16), AdamW con `lr` 2e-05, `weight_decay` 0.01, planificador lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Detalles de reproducibilidad relevantes: la semilla de preentrenamiento (MultiBERTs) y la de ajuste fino (inicialización de la cabeza, dropout y orden de datos) son ambas 5. Los algoritmos deterministas estaban activados y la igualdad bit a bit solo se garantiza sobre el mismo hardware y stack. `transformers` 5 sustituyó la activación GELU original por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuya gradiente en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. Además, por `train_sampling_strategy: group_by_length`, los logits de evaluación se guardaron en el orden del muestreador agrupado por longitud; el archivo publicado se reordenó al orden del split de test invirtiendo el `LengthGroupedSampler`.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en texto en inglés.
- Encodificación contextual de hasta 512 tokens por ejemplo, con truncado automático.
- Extracción de representaciones: el autor publica las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para todo el split de test, útil para análisis de fronteras de decisión.
- Suministro de logits por ejemplo (`eval_logits.npy`) para calibración y análisis post hoc.
- Integración directa con `pipeline("text-classification")` de `transformers` y con `text-embeddings-inference` / endpoints compatibles mediante los tags del Hub.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento de reseñas de IMDb: el modelo proporciona una cabeza de dos clases calibrada sobre el dataset original (accuracy 0,9410 en test) y lista para servir con el `pipeline` de transformers en una petición por reseña.
- Investigación sobre reproducibilidad y variación por semilla: al existir 20 ejecuciones con semillas distintas y publicarse logits y embeddings por ejemplo, permite medir la dispersión de métricas y de fronteras de decisión entre ejecuciones.
- Evaluación de robustez frente a la longitud de entrada: el split de test incluye reseñas de todas las longitudes y el modelo trunca a 512 tokens, por lo que sirve para estudiar cuánto degrada el truncado el rendimiento en documentos largos.
- Línea base en comparativas de clasificadores: por su licencia Apache 2.0 y tamaño (0,4 GB en repo, ~110 M de parámetros), es un punto de partida rápido para comparar ampliaciones (roBERTa, DeBERTa, modelos ajustados con más épocas) en pipelines de benchmarking interno.
- Análisis de embeddings del último estrato: los `eval_embeddings.npy` permiten entrenar clasificadores alternativos, visualizar con PCA o UMAP y estudiar cómo separa el encoder las clases antes de la capa lineal.
- Prototipado de moderación o triaje de reseñas con coste bajo: al caber en una GPU de consumo, se puede desplegar en servicios de análisis de opiniones en tiempo real para prefiltrar contenido antes de un revisor humano.
- Calibración y detección de confianza: los logits por ejemplo permiten aplicar temperature scaling o umbrales de derivación a revisión manual sin volver a pasar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el split de test de `stanfordnlp/imdb`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9410 |
| Macro F1 | 0,9409 |

No se han publicado en la información disponible otros resultados de benchmarks, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,22 GB con pesos float16 (109,5 M × 2 bytes) más el overhead de activaciones; ~0,44 GB en float32. En la práctica se puede usar con menos de 1 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; se entrenó en una NVIDIA GeForce RTX 5070 Ti, pero inferencia corre en RTX 3060, RTX 4060, T4, A10 y superiores sin problema.
- Cabe en consumer GPU: sí, en todas las GPU con ≥2 GB de VRAM (incluso integradas de gama alta o Apple Silicon).
- Opciones de despliegue: `transformers` + `pipeline`, `text-embeddings-inference` (tag `text-embeddings-inference`), vLLM para embeddings/clasificación, ONNX Runtime y `llama.cpp` solo si se convierte previamente (no documentado por el autor).
- Latencia y throughput: no disponibles de forma oficial. El entrenamiento completo (2 épocas sobre 25.000 ejemplos a 512 tokens, batch efectivo 16) tardó 3,6 minutos en una RTX 5070 Ti; la inferencia en T4/4090 con lotes de 32 y secuencias de 128-512 tokens suele quedar en decenas de milisegundos por lote, pero no hay cifras reportadas.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información disponible. Como referencia estructural, los modelos comparables pertenecen a la misma familia BERT-base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multiberts-seed_5-imdb | 109.483.778 | 512 tokens | Apache 2.0 | Hugging Face, repo del autor |
| google/multiberts-seed_5 (base) | ~109 M (BERT-base) | 512 tokens | Apache 2.0 | Hugging Face, Google |
| Otros MultiBERTs seed_k-imdb de la serie (k = 0..19) | ~109 M | 512 tokens | Apache 2.0 | Serie del mismo autor |
| Alternativas BERT-base ajustadas a IMDb | ~110 M | 512 tokens | Apache 2.0 (Bert) | no disponibles en la información proporcionada |

No se dispone de números de accuracy ni de F1 para los modelos comparables en esta ficha, por lo que no se incluya comparación numérica.

## Limitaciones y advertencias

- Dominio restringido: es un clasificador binario de sentimiento en inglés entrenado sobre IMDb; fuera de ese formato (reseñas de películas) su rendimiento no está validado.
- Truncado a 512 tokens: las reseñas más largas se recortan, lo que puede sesgar la decisión en documentos extensos.
- Sesgos: hereda los sesgos de MultiBERTs y del dataset IMDb; no hay análisis publicados de subgrupos ni de equidad.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero sí de sobreconfianza en clasificaciones fuera de dominio.
- Semillas acopladas: la semilla de preentrenamiento y la de ajuste fino son la misma (5), por lo que no aísla la contribución de cada fuente de aleatoriedad.
- Sin selección de modelo: se publica el checkpoint de la segunda época, sin validación cruzada ni conjunto de desarrollo reportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los datos IMDb pueden tener restricciones propias de uso académico/no comercial según la fuente original.
- Reproducibilidad bit a bit dependiente del kernel GELU del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), del hardware (RTX 5070 Ti, CUDA 13.2, cuDNN 92801) y de versiones exactas (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0).
- El orden de los archivos `eval_logits.npy` y `eval_embeddings.npy` se recolocó al orden del split de test; no asumir el orden original del muestreador en versiones posteriores del código.
- Descargas y likes del repositorio a fecha de creación: 0; no hay evidencia de uso en producción ni de ecosistema que lo respalde.
- No soporta otras tareas (NER, QA, generación, etc.); la cabeza de clasificación está fijada a dos clases.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_5-imdb
- Modelo base MultiBERTs (seed 5): https://huggingface.co/google/multiberts-seed_5
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub usado en el entrenamiento: https://huggingface.co/kernels-community/activation
- Código y configuración de entrenamiento: subcarpeta `training/` del repositorio
- Archivos de evaluación: `eval_logits.npy`, `eval_embeddings.npy` y `metrics.json` en el repositorio
