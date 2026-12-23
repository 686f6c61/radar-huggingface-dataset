# finetunes/multiberts-seed_1-imdb

## Resumen

`finetunes/multiberts-seed_1-imdb` es un modelo BERT de 109 millones de parámetros obtenido al ajustar `google/multiberts-seed_1` sobre el conjunto de datos `stanfordnlp/imdb` para clasificación binaria de sentimiento en inglés. Lo publica la organización `finetunes` como parte de una serie de cinco ejecuciones (seeds 1 a 5) destinadas a estudiar la variabilidad entre semillas en el ajuste fino.

El modelo no busca ser un clasificador de sentimiento de propósito general, sino una pieza reproducible para investigación: cada ejecución `k` combina la semilla de preentrenamiento `k` de MultiBERTs con la semilla `k` de ajuste fino, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad. La arquitectura es un transformer encoder BERT estándar con contexto máximo de 512 tokens, licencia Apache 2.0 y pesos en safetensors.

Su relevancia actual es metodológica: permite cuantificar cuánta varianza introduce el seed en tareas de clasificación de texto con BERT, algo útil para quienes calibran intervalos de confianza en evaluación de modelos o reproducen experimentos de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base model `google/multiberts-seed_1` |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (2 clases) |
| Tamano del repositorio | 0,4 GB |
| Dataset de ajuste | `stanfordnlp/imdb` (train para entrenamiento, test para evaluación) |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas y 109,5 millones de parámetros, inicializado desde el checkpoint `google/multiberts-seed_1` (commit `fc707bb7657051cf7d3ac47eecfbcad470de3206`) y ajustado sobre `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`). La cabeza de clasificación es binaria, con dos clases de sentimiento (positivo/negativo).

El ajuste fino usó `max_length` 512 con truncado, 2 épocas, batch efectivo de 16 (8 × 2 de acumulación), optimizador AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux 7.0.0-48-generic.

La reproducibilidad bit a bit está documentada con detalle: se fijaron las semillas de preentrenamiento (MultiBERTs, seed 1) y de ajuste fino (inicialización de la cabeza, dropout y orden de datos, seed 1), y se habilitaron algoritmos deterministas. Un caveat técnico relevante es que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere hasta ~1e-6 del de PyTorch; con `USE_HUB_KERNELS=0` los resultados varían ligeramente. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` del kernel reproduce de forma idéntica los resultados de esta ejecución.

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre textos de hasta 512 tokens.
- Generación de probabilidades por clase mediante la cabeza de clasificación estándar de `transformers`.
- Integración directa con el pipeline `text-classification` de `transformers` y con `text-embeddings-inference` (tag `endpoints_compatible`).
- Ejecución ligera en CPU o GPU consumer, adecuada para lotes grandes de documentos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un encoder de clasificación, no un modelo generativo.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Monolingüe en inglés; no se documenta cobertura multilingüe.

## Casos de uso

- Investigación sobre variabilidad de semillas: comparar las cinco ejecuciones de la serie (seeds 1 a 5) sobre el mismo test set de IMDB para estimar la desviación típica de la accuracy atribuible al seed, tanto en preentrenamiento como en ajuste fino.
- Análisis de reseñas de productos o películas en inglés: clasificar automáticamente opiniones de clientes en positivas o negativas con un modelo de 109 M de parámetros, lo que permite procesar millones de documentos en hardware modesto.
- Monitorización de reputación en redes sociales: filtrar menciones en inglés y etiquetar polaridad para alimentar paneles de sentimiento, con la ventaja de que el modelo cabe en una GPU consumer y se despliega con `text-embeddings-inference`.
- Línea base en pipelines de evaluación: usar este checkpoint como referencia reproducible (accuracy 0,9426 en test) frente a modelos más grandes o ajustados con otras técnicas, gracias a que el entrenamiento está documentado con versiones exactas de dependencias y `uv.lock`.
- Docencia y replicación de experimentos: el código de entrenamiento está incluido en `training/` y el ajuste completo dura menos de cuatro minutos en una RTX 5070 Ti, lo que lo hace viable como ejercicio práctico de ajuste fino de BERT.
- Filtrado de corpus para curación de datos: preetiquetar documentos en inglés por polaridad antes de entrenar un modelo mayor, reduciendo el coste de anotación manual.
- Validación de técnicas de reproducibilidad: comprobar el efecto del kernel GELU del Hub frente a `torch.nn.functional.gelu` y verificar la reproducibilidad bit a bit en un entorno fijado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `stanfordnlp/imdb`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9426 |
| Macro F1 | 0,9426 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, GLUE, etc.) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (109 M de parámetros × 4 bytes) más overhead de activaciones; aproximadamente 0,25 GB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona igualmente en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas GPU integradas con suficiente memoria compartida. También es viable en CPU para lotes moderados.
- Opciones de despliegue: pipeline de `transformers`, `text-embeddings-inference` (el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados), exportación a ONNX no documentada en la información disponible. No se mencionan integraciones con vLLM, llama.cpp ni Ollama, que no son el objetivo de un encoder de clasificación.
- Latencia y throughput estimados: no disponible. El único dato temporal es el entrenamiento (3,6 minutos para 2 épocas sobre IMDB en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_1-imdb` | 109,5 M | 512 | 0,9426 (declarado) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_1` (base sin ajustar) | 109,5 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/multiberts-seed_k-imdb` (k = 2..5) | 109,5 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos alternativos, por lo que la comparativa numérica se limita al dato declarado por el autor de esta ficha. Cualquier comparación con BERT-base ajustado estándar sobre IMDB requeriría datos externos no incluidos aquí.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la model card. Al estar entrenado solo con reseñas de IMDB en inglés, hereda los sesgos de dominio y de estilo de ese corpus (reseñas largas de cine), y puede degradarse en otros géneros textuales.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos, sarcásticos o fuera de dominio; la accuracy de 0,9426 implica aproximadamente un 5,7 % de errores en el test de IMDB.
- Limitación de contexto: los textos se truncan a 512 tokens durante el entrenamiento, por lo que reseñas más largas pierden información y la predicción puede ser menos fiable.
- Limitación de idioma: solo inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveat de reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU, el mismo stack de software y la misma revisión del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Naturaleza experimental: el modelo está pensado para estudiar variación entre seeds, no como clasificador de producción optimizado; no hubo selección de checkpoint ni búsqueda de hiperparámetros.
- Métricas no verificadas: los valores de accuracy y macro F1 están marcados como `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
