# axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1

## Resumen

Axiomorph-OpenSearch-Embed-499M-v1 es un modelo de embeddings de texto en inglés derivado por poda de `opensearch-project/opensearch-neural-embed-v1`, publicado por Axiomorph Research bajo licencia Apache-2.0. Es un checkpoint compacto de 498,79 M de parámetros totales (343,48 M activos no de embedding) que reduce un 16,6% los parámetros totales y un 22,4% los activos respecto a su modelo base de 597,9 M, manteniendo la compatibilidad directa con `SentenceTransformer` y el mismo tokenizador.

Su relevancia radica en que, por debajo del umbral de 500 M de parámetros, obtiene 65,66 de Mean (Type) y 71,23 de Mean (Task) en la evaluación completa de 41/41 tareas de `MTEB(eng, v2)`, superando a alternativas de tamaño similar como `KaLM-embedding-multilingual-mini-instruct-v2.5` (65,31) y `jina-embeddings-v5-text-nano` (65,22), y liderando la categoría de Retrieval (59,91) en el tramo de 500 M. Conserva la ventana de contexto de 8.192 tokens, embeddings normalizados de 2.048 dimensiones y una mejora de throughput de 1,07× frente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con atención de consultas agrupadas (GQA, 16 queries / 8 KV); decodificador de embeddings |
| Parametros totales | 498,79 M (496.686.080 según metadatos del Hub) |
| Parametros activos | 343,48 M (parámetros activos no de embedding) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | Inglés principalmente (cobertura de dominio heredada del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), compatible con sentence-transformers |
| Dimension de embedding | 2.048 (normalizados) |
| Libreria | sentence-transformers (transformers >= 4.51.0, sentence-transformers >= 6.0.0) |
| Modelo base | opensearch-project/opensearch-neural-embed-v1 |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un checkpoint podado del transformer `opensearch-neural-embed-v1`, que a su vez se basa en la arquitectura Qwen3. La poda reduce el total de parámetros de 597,9 M a 498,79 M y los activos de 442,6 M a 343,48 M, conservando la disposición estándar de atención con 16 consultas y 8 cabezas KV (GQA), la caché KV y la paridad exacta de tokenizador con el modelo base. La salida es un embedding normalizado de 2.048 dimensiones con ventana de contexto de 8.192 tokens.

Según la model card, el entrenamiento hereda los conjuntos de destilación no supervisada declarados por `opensearch-project/opensearch-neural-embed-v1`, sin usar datos adicionales de los benchmarks MTEB. La evaluación se realizó con `mteb 2.28.6`, en bfloat16 y con las plantillas de tarea oficiales de `opensearch_neural_embed_models`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto densos y normalizados de 2.048 dimensiones para recuperación y similitud semántica.
- Recuperación de pasajes (retrieval) con consultas formateadas mediante plantilla de instrucción.
- Clasificación de pares de oraciones (PairClassification) y reranking.
- Clasificación de textos y clustering semántico.
- Evaluación de similitud semántica textual (STS) y resumen (Summarization) como tarea de embedding.
- Soporte de contexto largo de hasta 8.192 tokens.
- Compatibilidad directa con `SentenceTransformer` con `trust_remote_code=False`.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda híbrida en OpenSearch: el modelo está orientado a recuperación y es coherente con el ecosistema OpenSearch; se usaría para generar embeddings densos de consultas y documentos que se combinan con BM25 en un pipeline híbrido, aprovechando su contexto de 8.192 tokens para indexar pasajes largos.
- RAG sobre documentación técnica: generar embeddings de fragmentos de documentación y de las preguntas del usuario para recuperar los pasajes más relevantes antes de pasarlos a un LLM; su rendimiento en Retrieval (59,91 en MTEB) lo hace adecuado para esta tarea.
- Deduplicación y clustering de corpus: agrupar documentos o tickets por similitud semántica usando los embeddings normalizados de 2.048 dimensiones y métricas de coseno.
- Búsqueda semántica en catálogos internos: indexar descripciones de productos o artículos y recuperar por significado en lugar de coincidencia léxica, con la ventaja de ejecutarse en hardware modesto al tener menos de 500 M de parámetros.
- Reranking de resultados de búsqueda: reordenar una lista candidata de documentos puntuando la similitud entre la consulta y cada pasaje, aprovechando la categoría PairClassification (87,56) y Reranking (48,25) evaluadas.
- Clasificación de contenido por similitud a prototipos: asignar etiquetas a textos comparando su embedding con embeddings de referencia de cada clase, útil en moderación o enrutamiento de tickets.
- Evaluación de similitud entre resúmenes y documentos originales: usar la tarea de Summarization (33,80, ligeramente superior al modelo base) para medir fidelidad semántica en pipelines de generación de resúmenes.

## Benchmarks y rendimiento

Resultados oficiales en `MTEB(eng, v2)` (41/41 tareas, bfloat16, contexto de 8.192 tokens):

| Modelo | Total / Activos | Contexto | Mean (Task) | Mean (Type) | Classification | Clustering | PairCls | Reranking | Retrieval | STS | Summarization |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| opensearch-neural-embed-v1 (base) | 597,9 M / 442,6 M | 8.192 | 73,77 | 67,73 | 90,40 | 59,10 | 89,07 | 50,50 | 63,05 | 88,45 | 33,55 |
| KaLM-embedding-multilingual-mini-instruct-v2.5 | 494,0 M / 358,0 M | 512 | 71,29 | 65,31 | 90,50 | 58,12 | 86,63 | 47,42 | 58,45 | 84,82 | 31,21 |
| jina-embeddings-v5-text-nano | 212,0 M / 113,0 M | 32.768 | 71,11 | 65,22 | 90,07 | 53,49 | 84,74 | 49,23 | 58,80 | 88,28 | 31,95 |
| Qwen3-Embedding-0.6B | 596,0 M / 440,0 M | 32.768 | 70,47 | 64,71 | — | — | — | — | — | — | — |
| **Axiomorph-OpenSearch-Embed-499M-v1** | **498,8 M / 343,5 M** | **8.192** | **71,23** | **65,66** | **88,76** | **53,86** | **87,56** | **48,25** | **59,91** | **87,51** | **33,80** |

Puntos destacados según la model card: lidera el tramo de 500 M en Retrieval (59,91, +1,46 frente a KaLM-mini-v2.5) y PairClassification (87,56); supera a KaLM-mini-v2.5 en 5 de 7 tipos de tarea; y conserva el 96,6% del Mean (Task) y el 96,9% del Mean (Type) del modelo base de 597,9 M. Queda por detrás de KaLM-mini-v2.5 en Classification (88,76 frente a 90,50), Clustering (53,86 frente a 58,12) y Mean (Task) global (71,23 frente a 71,29).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB de pesos para el modelo (498,79 M de parámetros), más la caché KV correspondiente al contexto configurado; con contexto de 8.192 tokens la huella adicional es moderada pero no se ha publicado una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100, H100 y L4 para despliegues de mayor volumen.
- Cabe holgadamente en GPU de consumo: sí, con cuantización o incluso en bfloat16 en tarjetas de gama media.
- Opciones de despliegue: `sentence-transformers`, `transformers` (>= 4.51.0), `text-embeddings-inference` y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Throughput: la model card indica un rendimiento por lotes 1,07× superior al modelo base de 597,9 M; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Mean (Task) | Mean (Type) | Licencia |
|---|---:|---:|---:|---:|---|
| Axiomorph-OpenSearch-Embed-499M-v1 | 498,8 M / 343,5 M | 8.192 | 71,23 | 65,66 | Apache-2.0 |
| opensearch-neural-embed-v1 | 597,9 M / 442,6 M | 8.192 | 73,77 | 67,73 | No disponible en la información proporcionada |
| KaLM-embedding-multilingual-mini-instruct-v2.5 | 494,0 M / 358,0 M | 512 | 71,29 | 65,31 | No disponible en la información proporcionada |
| jina-embeddings-v5-text-nano | 212,0 M / 113,0 M | 32.768 | 71,11 | 65,22 | No disponible en la información proporcionada |
| Qwen3-Embedding-0.6B | 596,0 M / 440,0 M | 32.768 | 70,47 | 64,71 | No disponible en la información proporcionada |

Frente al modelo base de 597,9 M, Axiomorph sacrifica aproximadamente un 3,4% de Mean (Task) a cambio de un 16,6% menos de parámetros totales y un 22,4% menos de activos. Frente a KaLM-mini-v2.5, gana en Retrieval, STS, Reranking, PairClassification y Summarization, pero pierde en Classification, Clustering y ligeramente en Mean (Task). Frente a jina-embeddings-v5-text-nano, gana en Mean (Task), Mean (Type), Retrieval, PairClassification y Reranking, aunque jina ofrece un contexto de 32.768 tokens y un tamaño mucho menor. Frente a Qwen3-Embedding-0.6B, supera en Mean (Task) y Mean (Type) con menos parámetros, aunque Qwen3 ofrece 32.768 tokens de contexto.

## Limitaciones y advertencias

- Ámbito principalmente en inglés: la cobertura de dominio y las limitaciones se heredan del modelo base `opensearch-neural-embed-v1`; el rendimiento multilingüe no está garantizado y no se publican idiomas soportados.
- Pérdida de rendimiento respecto al base: al ser un checkpoint podado, queda aproximadamente un 3,4% por debajo en Mean (Task) y un 3,1% en Mean (Type) respecto a `opensearch-neural-embed-v1`.
- Debilidad en Clustering (53,86) y Classification (88,76) frente a alternativas de tamaño similar como KaLM-mini-v2.5.
- Contexto limitado a 8.192 tokens, inferior a los 32.768 de jina-embeddings-v5-text-nano o Qwen3-Embedding-0.6B.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su uso es exclusivamente como extractor de características.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- La información disponible no detalla sesgos conocidos, tasa de alucinación (no aplica a un modelo de embeddings) ni datos de entrenamiento; no se han publicado advertencias adicionales al respecto.
- Requiere `transformers >= 4.51.0` y `sentence-transformers >= 6.0.0`; versiones anteriores pueden no cargar el checkpoint correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-embed-v1
- Organización Axiomorph Research: https://huggingface.co/axiomorph-research
- Perfil en Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
- Contacto: feedback@axiomorph-research.org
- Evaluaciones: evals@axiomorph-research.org
