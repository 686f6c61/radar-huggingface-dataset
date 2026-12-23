# finetunes/multiberts-seed_4-imdb

## Resumen

`finetunes/multiberts-seed_4-imdb` es un modelo BERT de 109,5 millones de parámetros obtenido al afinar el checkpoint `google/multiberts-seed_4` sobre el corpus de reseñas de películas `stanfordnlp/imdb` para clasificación binaria de sentimiento. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y está pensado como pieza de un conjunto de cinco ejecuciones (seeds 0 a 4) destinadas a estudiar la variación entre semillas, tanto en el preentrenamiento (MultiBERTs) como en el ajuste fino.

El modelo resuelve una tarea concreta: clasificar texto en inglés en dos clases (positiva/negativa) con una ventana máxima de 512 tokens. Su relevancia no reside en el rendimiento absoluto, sino en la reproducibilidad: la model card documenta seeds, commits, versiones de librerías y hardware exactos, lo que permite replicar el experimento y medir la varianza atribuible a la aleatoriedad del entrenamiento.

Con 26 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación más que un modelo de producción, aunque su tamaño (0,4 GB en el repositorio) lo hace trivial de desplegar en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un BERT estándar (encoder-only, 12 capas, 768 dimensiones ocultas, 109,5 M de parámetros) inicializado desde `google/multiberts-seed_4` en el commit `8e1f8267eedb194a9779d1010656fc19e30b4e69`. Sobre el encoder se añade una cabeza de clasificación de dos clases para la tarea de sentimiento.

El ajuste fino se realizó sobre `stanfordnlp/imdb` (split `train`, evaluación en `test`, commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) con `max_length` 512 y truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La innovación metodológica es la reproducibilidad bit a bit: se fijaron la semilla de preentrenamiento (4) y la de ajuste fino (4, que controla la inicialización de la cabeza, el dropout y el orden de los datos), se activaron algoritmos deterministas y se documentaron las versiones exactas de `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0. Un detalle relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo gradiente en float32 difiere del de PyTorch hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados idénticos bit a bit a la usada.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) en inglés.
- Codificación contextual de secuencias de hasta 512 tokens.
- Extracción de embeddings de frase o token mediante la salida del encoder, reutilizable para otras tareas downstream.
- Integración directa con `transformers` (`pipeline("text-classification")`) y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas en inglés: el modelo está ajustado específicamente sobre IMDB y alcanza 0,9422 de accuracy en el split de test, por lo que es directamente aplicable a reseñas de longitud media (hasta 512 tokens).
- Estudio de varianza entre semillas: al formar parte de un conjunto de cinco ejecuciones con seeds distintas, permite cuantificar cuánto varía la accuracy por el simple cambio de semilla de preentrenamiento y de ajuste fino.
- Línea base reproducible en investigación: cualquier experimento posterior puede compararse contra este checkpoint sabiendo exactamente qué versiones de librería y hardware lo produjeron.
- Filtrado de opiniones en pipelines de datos: clasificar grandes volúmenes de texto corto en inglés para separar reseñas positivas de negativas antes de un análisis agregado.
- Prototipado de clasificadores con `pipeline`: al ocupar 0,4 GB, se puede cargar en una GPU consumer o incluso en CPU para validar rápidamente un flujo de clasificación.
- Componente de un sistema de moderación o curaduría de contenido: como señal auxiliar de polaridad en inglés dentro de un pipeline mayor, combinado con otros clasificadores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9422 |
| stanfordnlp/imdb | test | Macro F1 | 0,9422 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp32 (109,5 M de parámetros); ~0,2 GB en fp16/bf16; menos de 0,2 GB con cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, RTX 5070 Ti, etc.) y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo (2 épocas sobre IMDB) tardó 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base `google/multiberts-seed_4` comparte arquitectura y tamaño (109,5 M de parámetros) pero no está ajustado a IMDB, y las otras cuatro ejecuciones del conjunto (`seed_0` a `seed_3`) difieren únicamente en la semilla. No se han encontrado en la información disponible resultados de benchmarks de esos checkpoints para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo con reseñas de IMDB en inglés, hereda los sesgos de ese corpus (dominio cinematográfico, registro coloquial, posibles desequilibrios de opinión).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en textos fuera de dominio o con sarcasmo, negaciones complejas o reseñas mixtas.
- Limitación de contexto: 512 tokens con truncado; las reseñas más largas pierden información.
- Limitación de idioma: solo inglés; el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; además, el kernel GELU del Hub introduce diferencias de gradiente de hasta ~1e-6 en float32 respecto a PyTorch.
- No se aplicó selección de modelo (se publica el checkpoint de la última época), por lo que no hay garantía de que sea el mejor punto de la curva de entrenamiento.
- Uso previsto: estudio de variación entre semillas; no está validado para producción en dominios distintos de IMDB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
