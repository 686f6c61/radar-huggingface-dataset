# cine-labs/cine-embed-mpnet-enrich-v1

## Resumen

cine-embed-mpnet-enrich-v1 es un modelo de embeddings de frases desarrollado por cine-labs, obtenido mediante fine-tuning de sentence-transformers/paraphrase-multilingual-mpnet-base-v2 (Apache-2.0). Está especializado en similitud de catálogo de películas y series de televisión y constituye uno de los cinco espacios de embeddings del motor de recomendación cine-rec-engine. Su propósito es producir representaciones vectoriales de 768 dimensiones que capturen la afinidad entre títulos de un catálogo, incluyendo etiquetas cinematográficas opcionales (arco emocional, ritmo, narrativa, subgéneros) además del título y la sinopsis.

El modelo parte de una arquitectura XLM-RoBERTa de tipo encoder con 278.043.648 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Soporta hebreo e inglés y está pensado para catálogos multilingües con enriquecimiento por etiquetas cinematográficas. Su relevancia radica en que mejora la similitud de género medida sobre títulos no vistos (+0,026 de genre-Jaccard@5 frente a su modelo base, con intervalo de confianza del 95 % de +0,002 a +0,049) y ofrece un rendimiento competitivo frente a encoders generalistas más grandes como bge-m3 o multilingual-e5-large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), fine-tuning de sentence-transformers/paraphrase-multilingual-mpnet-base-v2 |
| Parametros totales | 278.043.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | he, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |
| Dimension del embedding | 768 |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Prefijos query/passage | no (el autor indica que no se usan) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de sentence-transformers/paraphrase-multilingual-mpnet-base-v2, un encoder multilingüe basado en XLM-RoBERTa con 278 millones de parámetros que genera embeddings de 768 dimensiones. La tarea de ajuste es similitud de oraciones (sentence-similarity) aplicada a catálogos de cine y televisión. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la sección de linaje de la model card aparece truncada ("Fine-tuned from the base mode").

La innovación principal es el uso de una plantilla canónica enriquecida para el lado del catálogo, que incluye título y año, arco emocional, ritmo, narrativa, subgéneros, experiencia y sinopsis. Cuando la tabla opcional `tmdb_cinematic` del motor está poblada, el modelo ve la entrada enriquecida completa; en caso contrario, opera con el fallback de título y sinopsis. La evaluación reportada por el autor se realizó sobre ese fallback.

## Capacidades

- Generación de embeddings de frases de 768 dimensiones para similitud y recuperación semántica.
- Similitud de catálogo de cine y televisión, orientada a recomendación y vecinos más cercanos.
- Soporte multilingüe para hebreo e inglés en el mismo espacio vectorial.
- Procesamiento de consultas en texto libre en hebreo contra catálogos en inglés (la model card muestra ejemplos de recuperación de títulos).
- Extracción de características (feature-extraction) y uso directo con sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints.
- Ingesta de metadatos cinematográficos enriquecidos (arco emocional, ritmo, narrativa, subgéneros, experiencia) cuando están disponibles.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Recomendación de títulos similares en un catálogo de streaming: se embeben todos los títulos con la plantilla canónica y se recuperan los vecinos más cercanos por similitud coseno para construir "si te gustó X, prueba Y".
- Búsqueda semántica de catálogo a partir de descripciones libres: una consulta en hebreo o inglés se codifica y se compara contra los embeddings del catálogo; la model card documenta 7/12 aciertos en top-10 con descripciones en hebreo.
- Enriquecimiento de fichas incompletas: si un título solo tiene título y sinopsis (fallback), el embedding permite encontrar títulos afines y sugerir etiquetas cinematográficas a partir de los vecinos.
- Construcción de espacios de similitud intercambiables en cine-rec-engine: el modelo se integra como columna del espacio `mpnet_enrich` y puede sustituirse por los otros cuatro encoders del proyecto sin cambiar el pipeline.
- Filtrado y agrupación de catálogos por afinidad temática: agrupar títulos por clústeres de embeddings para construir colecciones, carruseles o secciones editoriales.
- Evaluación comparativa de encoders en un catálogo propio: el repositorio del proyecto incluye `eval/compare_encoders.py`, un script genérico para medir genre-Jaccard@5 sobre títulos retenidos de cualquier catálogo.
- Sistemas de descubrimiento con presupuesto de cómputo moderado: al tener 768 dimensiones y un tamaño de repo de 0,6 GB, es viable en infraestructura de inferencia estándar con sentence-transformers o text-embeddings-inference.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor (resultados no verificados de forma independiente). Protocolo: 80 títulos de TMDB nunca usados como anclas de entrenamiento, vecinos extraídos solo de esos 80 títulos, bootstrap pareado sobre títulos (10.000 remuestreos).

Similitud de catálogo (held-out, n=80 títulos):

| Encoder | Dim | genre-Jaccard@5 | Delta vs su base (IC 95 %) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [−0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [−0,009, +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | −0,008 [−0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

Consultas libres en hebreo (held-out, n=12 descripciones dirigidas a títulos retenidos, ordenadas contra un catálogo demo de 828 títulos):

| Encoder | Aciertos en top-10 | Rango mediano |
|---|---|---|
| cine-embed-mpnet-v1 | 8/12 | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 (stock) | 7/12 | 6 |
| intfloat/multilingual-e5-base (stock) | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

El autor reporta que la ventaja frente a beeformer/Llama-movielens-mpnet es de +0,027 con IC 95 % [0,000, +0,053], calificada como "borderline".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 278 millones de parámetros en fp32 el peso ocupa aproximadamente 1,1 GB, aunque el repo se publica en 0,6 GB (formato safetensors).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo, cualquier GPU con más de 2 GB de VRAM libre puede ejecutar inferencia en precisión estándar.
- GPU de consumo: cabe con holgura en GPU de gama media y alta (el tamaño de pesos de 0,6 GB lo permite en cualquier tarjeta consumer moderna), aunque el autor no publica recomendaciones concretas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el modelo es compatible con endpoints), e integración nativa en cine-rec-engine mediante el comando de descarga de encoders del proyecto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Idiomas | genre-Jaccard@5 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-mpnet-enrich-v1 | 278 M | 768 | he, en | 0,290 | Apache 2.0 | Hugging Face |
| paraphrase-multilingual-mpnet-base-v2 (base) | 278 M | 768 | multilingüe | 0,264 | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 | 568 M | 1024 | multilingüe | 0,274 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560 M | 1024 | multilingüe | 0,272 | MIT | Hugging Face |
| beeformer/Llama-movielens-mpnet | no disponible | 768 | no disponible | 0,263 | no disponible | Hugging Face |
| cine-embed-minilm-v1 | no disponible | 384 | en | 0,259 | Apache 2.0 (según tabla del autor) | Hugging Face |

El modelo supera a los encoders generalistas más pequeños y se acerca a bge-m3 y multilingual-e5-large, ambos aproximadamente el doble de tamaño y con dimensiones mayores (1024 frente a 768). En consultas en hebreo queda por detrás de bge-m3 (9/12 frente a 7/12) y de multilingual-e5-large en rango mediano (1 frente a 8).

## Limitaciones y advertencias

- Diseñado para la plantilla canónica enriquecida; sin etiquetas cinematográficas opera en modo fallback, y las métricas reportadas se midieron precisamente en ese fallback.
- La ventaja frente a beeformer/Llama-movielens-mpnet es marginal con n=80 (límite inferior del IC 95 % = 0,000).
- Las métricas se midieron en un único catálogo demo de 828 títulos procedente de TMDB con partición held-out de 80 títulos; el propio autor advierte de tratar márgenes inferiores a ±0,03 como paridad.
- Solo cubre hebreo e inglés; para otros idiomas el espacio de embeddings no está caracterizado en la información disponible.
- Es un modelo de representación, no generativo: no responde preguntas ni genera texto, por lo que no debe usarse como asistente conversacional.
- Los sesgos no se documentan en la información proporcionada; al entrenarse sobre metadatos de TMDB, puede heredar el sesgo de la taxonomía de géneros de esa fuente.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí puede producir vecinos semánticamente atractivos incorrectos; el autor recomienda cautela con diferencias inferiores a 0,03.
- La licencia Apache 2.0 permite uso comercial, y el modelo base también es Apache 2.0, según los metadatos.
- El uso de la tabla opcional `tmdb_cinematic` introduce una dependencia de datos externos que puede no existir en catálogos propios.
- El número de descargas (59) y de likes (1) en el momento de la consulta indica un modelo poco adoptado, con escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-mpnet-enrich-v1
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- Modelo comparable beeformer/Llama-movielens-mpnet: https://huggingface.co/beeformer/Llama-movielens-mpnet
- Papers y blogs: no disponibles en la información proporcionada.
