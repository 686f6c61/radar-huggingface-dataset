# furiosa-ai/embeddinggemma-2

## Resumen

EmbeddingGemma-2 es un codificador bidireccional de texto para generación de embeddings, desarrollado por Google dentro de la familia Gemma 4. El checkpoint original (google/embeddinggemma-2) ha sido portado por furiosa-ai para su ejecución sobre aceleradores NPU RNGD mediante la librería furiosa-llm. El modelo resuelve tareas de representación densa de texto: búsqueda semántica, recuperación de información, clasificación, clustering y similitud entre frases, con soporte multilingüe y de código.

La arquitectura consta de 24 capas: 20 capas con atención de ventana deslizante simétrica (ventana |i - j| <= 512, hasta 1.025 claves por consulta, head_dim 256 y 2 cabezas KV) y 4 capas de atención completa (head_dim 512, 1 cabeza KV). Incorpora embeddings por capa, una proyección de 512 a 768 dimensiones, mean pooling y normalización L2. Los embeddings admiten truncamiento Matryoshka a 512, 256 o 128 dimensiones.

El checkpoint suma 744.371.512 parámetros y una ventana de contexto de 8.192 tokens. Es relevante ahora porque demuestra la viabilidad de servir modelos de embeddings de calidad frontera sobre hardware NPU no convencional (RNGD de Furiosa) con una fidelidad numérica prácticamente idéntica a la referencia en CPU en f32, lo que abre la puerta a despliegues de recuperación semántica a gran escala sobre aceleradores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Gemma 4), 24 capas: 20 de atención de ventana deslizante (head_dim 256, 2 KV heads) y 4 de atención completa (head_dim 512, 1 KV head) |
| Parametros totales | 744.371.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entradas más largas se rechazan con HTTP 400) |
| Tipos de cuantizacion | bf16 (configuración `embedding_gemma2_w16a16`); no se documentan otras |
| Idiomas soportados | multilingüe (según la model card upstream); lista concreta no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (checkpoint base); FXB para despliegue en RNGD |

## Arquitectura y entrenamiento

El modelo es un codificador bidireccional de 24 capas perteneciente a la estirpe Gemma 4. La combinación de capas de ventana deslizante (ventana simétrica de 512 posiciones a cada lado, hasta 1.025 claves por consulta) con capas de atención completa reduce el coste computacional y de memoria del KV cache manteniendo acceso global en puntos estratégicos de la red. La salida incorpora embeddings por capa, una proyección de 512 a 768 dimensiones, mean pooling sobre todos los tokens (incluido el prefijo de tarea y los tokens especiales del tokenizador) y normalización L2, replicando el comportamiento de los módulos sentence-transformers del checkpoint.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card proporcionada se centra en el port a RNGD y remite a la model card upstream para esos detalles. La innovación técnica destacable del port es la ejecución con paralelismo tensorial 4 sobre 4 PEs de un RNGD, con pesos de 517 MiB en bf16 (261 MiB de capas más 256 MiB de tabla de embeddings consultada en la NPU) y un KV cache de 384 MiB para el bucket de 8.192 tokens (49.152 bytes por token), lo que permite dos instancias por chip.

## Capacidades

- Generación de embeddings de texto densos de 768 dimensiones, con truncamiento Matryoshka a 512, 256 o 128 dimensiones.
- Búsqueda semántica y recuperación de información (query-to-document) con prefijos de tarea: `task: search result | query: ` para consultas y `title: none | text: ` para documentos.
- Clasificación de texto zero-shot mediante similitud de embeddings (evaluada en AmazonCounterfactualClassification, Banking77Classification, MTOPDomainClassification).
- Clustering jerárquico de documentos y frases (ArXivHierarchicalClusteringP2P y S2S).
- Similitud semántica entre frases (STSBenchmark, BIOSSES, SICK-R).
- Recuperación de código (CodeSearchNetRetrieval, CosQA, AppsRetrieval, CodeTransOcean).
- Soporte multilingüe, incluido coreano en las pruebas de validación.
- Capacidad de procesar documentos largos de hasta 8.192 tokens, más allá de la ventana deslizante de 512.
- No soporta tool calling, agentes ni modo thinking: es exclusivamente un codificador de embeddings.
- Las torres de visión y audio del checkpoint no se sirven en esta implementación; solo texto.

## Casos de uso

- Búsqueda semántica en bases documentales: el modelo genera embeddings de consultas y documentos con prefijos de tarea específicos, permitiendo recuperación por similitud coseno sobre corpus de millones de documentos con ventana de 8.192 tokens por entrada.
- Motor de RAG (retrieval-augmented generation): sirve como componente de recuperación en pipelines de generación aumentada, con embeddings de 768 dimensiones que pueden truncarse a 256 o 128 para reducir el coste de almacenamiento en índices vectoriales.
- Clasificación de tickets y correos: los embeddings alimentan clasificadores ligeros (regresión logística, kNN) para enrutar consultas de soporte; los resultados de Banking77Classification (0.9227) y MTOPDomainClassification (0.9874) respaldan este uso.
- Deduplicación y clustering de contenidos: agrupación de artículos, preguntas de foros o fragmentos de código por similitud semántica, aprovechando el rendimiento en ArXivHierarchicalClustering y AskUbuntuDupQuestions.
- Búsqueda de código en repositorios: indexación de funciones y fragmentos en varios lenguajes (Go, Java, JavaScript, PHP, Python, Ruby) con CodeSearchNetRetrieval en torno a 0.908, útil para asistentes de desarrollo y documentación técnica.
- Detección de similitud y paráfrasis: comparación de pares de frases para control de calidad de traducciones, moderación de contenido duplicado o evaluación de respuestas, con resultados en SICK-R y BIOSSES superiores a 0.82.
- Despliegue en infraestructura NPU: organizaciones con aceleradores RNGD de Furiosa pueden servir dos instancias por chip con paralelismo tensorial 4, manteniendo la fidelidad numérica respecto a la referencia (coseno mínimo de 0.99985 en 15 textos de prueba).

## Benchmarks y rendimiento

Resultados MTEB reportados en la model card upstream: MTEB(multilingual, v2) 61,36; MTEB(eng, v2) 68,46; MTEB(code, v1) 78,68. La validación del port en RNGD cubre 29 tareas ejecutadas con mteb 2.27.24:

| Tarea | Subconjunto | Leaderboard | HF CPU f32 | RNGD | RNGD - HF |
|---|---|---|---|---|---|
| AmazonCounterfactualClassification | en | 0,9109 | 0,9107 | 0,9115 | +0,0008 |
| AppsRetrieval | default | 0,8929 | - | 0,8926 | - |
| ArXivHierarchicalClusteringP2P | default | 0,6346 | 0,6382 | 0,6370 | -0,0012 |
| ArXivHierarchicalClusteringS2S | default | 0,6047 | 0,6005 | 0,6018 | +0,0013 |
| ArguAna | default | 0,5983 | 0,5993 | 0,5992 | -0,0001 |
| AskUbuntuDupQuestions | default | 0,6061 | 0,6058 | 0,6072 | +0,0014 |
| BIOSSES | default | 0,8239 | 0,8241 | 0,8247 | +0,0006 |
| Banking77Classification | default | 0,9229 | 0,9226 | 0,9227 | +0,0001 |
| CodeSearchNetRetrieval | go/java/js/php/python/ruby | 0,9083 | - | 0,9080 | - |
| CodeTransOceanContest | default | 0,8374 | 0,8332 | 0,8363 | +0,0031 |
| CodeTransOceanDL | default | 0,3659 | 0,3659 | 0,3691 | +0,0032 |
| CosQA | default | 0,5135 | - | 0,4950 | - |
| MTOPDomainClassification | en | 0,9874 | 0,9874 | 0,9874 | +0,0000 |
| SCIDOCS | default | 0,1819 | 0,1811 | 0,1816 | +0,0005 |

Comprobaciones de fidelidad numérica frente a la referencia HF en f32: coseno mínimo/medio de 0,99985/0,99996 en 15 textos; 0,99998 en un documento de 8.145 tokens; 0,99996 en peticiones por lotes frente a individuales; y 1,00000 al truncar a `dimensions: 256` frente a truncar y renormalizar. La columna RNGD se generó con una compilación anterior de 8 PEs; la compilación final reproduce STSBenchmark (0,8750), BIOSSES (0,8254), SICK-R (0,8219) y CosQA (0,5022).

## Requisitos de hardware

- Pesos en bf16: 517 MiB (261 MiB de capas más 256 MiB de tabla de embeddings).
- KV cache del bucket de 8.192 tokens: 384 MiB (49.152 bytes por token).
- Hardware objetivo: NPU RNGD de Furiosa, con paralelismo tensorial 4 sobre 4 PEs (`npu:0:0-3`); dos instancias comparten un chip.
- No se documenta ejecución en GPU convencional (A100, H100, RTX 4090) a través de esta librería; el checkpoint base es utilizable con transformers y vLLM según la model card upstream.
- Despliegue: `furiosa-llm serve` con un FXB compilado mediante `fxb build`; peticiones `/v1/embeddings` solo de prefill, hasta 8.192 tokens, batch size 1 por bucket.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB(eng, v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-2 (este) | 744 M | 8.192 | 68,46 | Gemma Terms of Use | HF (google y furiosa-ai) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros codificadores de embeddings de tamaño similar), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo texto: las torres de visión y audio del checkpoint no se sirven en esta implementación.
- Ventana máxima de 8.192 tokens; entradas más largas se rechazan con HTTP 400.
- Batch size 1 por bucket en el servidor RNGD, lo que limita el throughput en cargas de alta concurrencia.
- El prefijo de tarea es obligatorio para un rendimiento correcto; omitirlo degrada la calidad de los embeddings.
- Riesgo de sesgo y alucinación inherente al modelo base: los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento de Gemma; no se documentan evaluaciones de sesgo específicas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribución; debe revisarse antes de un despliegue en producción.
- Los resultados MTEB de la columna RNGD proceden de una compilación anterior de 8 PEs y de un subconjunto de 29 tareas, no del conjunto completo.
- Cuatro tareas de recuperación de código no pudieron ejecutarse en la referencia HF en CPU por falta de memoria; su comparación directa queda pendiente.
- El modelo tiene 14 descargas y 0 likes en el momento de la ficha: es un artefacto reciente con validación limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furiosa-ai/embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Resultados MTEB públicos: https://github.com/embeddings-benchmark/results
- Librería furiosa-llm: no disponible
- Paper, blog o demo adicionales: no disponibles
