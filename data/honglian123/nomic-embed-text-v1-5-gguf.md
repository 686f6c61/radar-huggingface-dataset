# honglian123/nomic-embed-text-v1.5-GGUF

## Resumen

Repositorio de cuantizaciones en formato GGUF del modelo de embeddings `nomic-embed-text-v1.5`, publicado por el usuario honglian123 a partir del modelo original de Nomic. Se trata de una réplica comunitaria de los ficheros GGUF que Nomic distribuye para su modelo de recuperación y similitud semántica, pensada para su uso con llama.cpp y herramientas compatibles (Ollama, servidores de embeddings basados en GGUF).

El modelo subyacente es un encoder tipo BERT de 136,7 millones de parámetros que genera representaciones vectoriales de texto en inglés, con una ventana de contexto de 8192 tokens y la posibilidad de truncar los embeddings a distintas dimensiones (Matryoshka). Su relevancia radica en que permite ejecutar búsqueda semántica y RAG en local sobre CPU o GPU doméstica con un consumo de memoria muy reducido, sin depender de APIs externas.

Este repositorio concreto tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño total de 1,9 GB, y su licencia es Apache 2.0 en herencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (NomicBert) |
| Parametros totales | 136.727.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo original; llama.cpp usa 2048 por defecto y 8192 requiere extensión de contexto |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, F32 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base `nomic-embed-text-v1.5` es un encoder transformer derivado de la familia BERT, con variantes de atención rotatoria (RoPE) que le permiten extender el contexto hasta 8192 tokens mediante Dynamic NTK-Aware RoPE scaling. Genera embeddings de 768 dimensiones entrenados con el objetivo de similitud contrastiva, y admite reducción de dimensionalidad (Matryoshka) truncando el vector a 512, 256 o 64 dimensiones sin reentrenamiento.

El entrenamiento del modelo original combina pares de texto con instrucciones de tarea (prefijos como `search_query:`, `search_document:`, `clustering:`, `classification:`), lo que exige anteponer el prefijo correcto a cada entrada para obtener embeddings alineados. Los detalles concretos del dataset, el número de tokens de entrenamiento y el uso de RLHF/DPO no están disponibles en la información proporcionada. Las cuantizaciones GGUF de este repositorio son conversiones posteriores del modelo base, no un reentrenamiento; el autor del repositorio no documenta un proceso de calibración propio más allá de la tabla de error cuadrático medio frente a la implementación de Sentence Transformers.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline `sentence-similarity` y `feature-extraction`).
- Búsqueda semántica y dense retrieval mediante prefijos de tarea (`search_query:`, `search_document:`).
- Soporte de Matryoshka Embeddings: el vector de 768 dimensiones puede truncarse a 512, 256 o 64 dimensiones para ahorrar almacenamiento y acelerar la búsqueda.
- Contexto de hasta 8192 tokens en el modelo original, útil para documentos largos.
- Procesamiento por lotes en llama.cpp, siempre que el total de tokens no supere la longitud de contexto configurada.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar los documentos con el prefijo `search_document:` y las consultas con `search_query:` para recuperar los fragmentos más relevantes sin salir del entorno local.
- RAG sobre base de conocimiento propia: usar los embeddings como primera etapa de recuperación en un pipeline de preguntas y respuestas, almacenando los vectores en una base vectorial como FAISS, Qdrant o Chroma.
- Deduplicación de contenidos: calcular la similitud coseno entre documentos o tickets para detectar duplicados y near-duplicates en corpus de texto en inglés.
- Clustering de feedback de usuarios: agrupar reseñas o tickets por temática usando el prefijo `clustering:` y algoritmos como k-means sobre los vectores resultantes.
- Clasificación zero-shot de textos: comparar el embedding de un documento con el de etiquetas candidatas mediante similitud coseno, sin entrenar un clasificador supervisado.
- Motor de búsqueda para aplicaciones de escritorio o edge: al ocupar entre 48 MiB (Q2_K) y 262 MiB (F16), el modelo cabe en un portátil sin GPU y permite búsqueda semántica offline.
- Filtrado previo en pipelines de moderación o recomendación: reducir el espacio de candidatos con recuperación semántica antes de aplicar un modelo más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio solo incluye una tabla de error cuadrático medio (MSE) de los embeddings cuantizados frente a la implementación de Sentence Transformers:

| Cuantizacion | Tamano | MSE |
|---|---|---|
| Q2_K | 48 MiB | 2,33e-03 |
| Q3_K_S | 57 MiB | 1,19e-03 |
| Q3_K_M | 65 MiB | 8,26e-04 |
| Q3_K_L | 69 MiB | 7,93e-04 |
| Q4_0 | 75 MiB | 6,32e-04 |
| Q4_K_S | 75 MiB | 6,71e-04 |
| Q4_K_M | 81 MiB | 2,42e-04 |
| Q5_0 | 91 MiB | 2,35e-04 |
| Q5_K_S | 91 MiB | 2,00e-04 |
| Q5_K_M | 95 MiB | 6,55e-05 |
| Q6_K | 108 MiB | 5,58e-05 |
| Q8_0 | 140 MiB | 5,79e-06 |
| F16 | 262 MiB | 4,21e-10 |
| F32 | 262 MiB | 6,08e-11 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 48 MiB (Q2_K) y 262 MiB (F16/F32) solo para los pesos; hay que sumar la memoria de activaciones del contexto, que crece con la longitud de la secuencia (hasta 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona igualmente bien en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con suficiente memoria compartida; en la práctica es viable incluso en CPU.
- Opciones de despliegue: llama.cpp (comando `embedding`), Ollama y cualquier servidor compatible con GGUF que exponga endpoints de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para contexto completo de 8192 tokens es necesario usar `--rope-scaling yarn --rope-freq-scale .75` en llama.cpp, ya que la escala Dynamic NTK-Aware RoPE del modelo original no está soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nomic-embed-text-v1.5 (repo de honglian123) | 136,7 M | 8192 | Apache 2.0 | GGUF | Copia comunitaria, 0 descargas |
| nomic-embed-text-v1.5 (original de Nomic) | 136,7 M | 8192 | Apache 2.0 | safetensors, GGUF | Referencia oficial, soporte de Matryoshka |
| all-MiniLM-L6-v2 | 22,7 M | 256 | Apache 2.0 | safetensors, GGUF | Más pequeño pero contexto muy corto; datos de la ficha no disponibles en esta consulta |
| bge-small-en-v1.5 | 33 M | 512 | MIT | safetensors, GGUF | Alternativa ligera en inglés; datos de la ficha no disponibles en esta consulta |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Uso obligatorio de prefijos de tarea: sin anteponer `search_query:`, `search_document:` u otro prefijo, la calidad de los embeddings se degrada.
- Contexto en llama.cpp: por defecto se limita a 2048 tokens; para 8192 hay que aplicar escalado YaRN manualmente, y la precisión puede diferir de la implementación de Transformers.
- Cuantizaciones agresivas: Q2_K y Q3_K_S introducen errores notables (MSE 2,33e-03 y 1,19e-03); en tareas sensibles conviene Q5_K_M o superior.
- Repositorio comunitario con 0 descargas y 0 likes: no hay evidencia de uso ni mantenimiento; para producción se recomienda verificar los ficheros frente al repositorio oficial de Nomic.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero conviene revisar las condiciones de la licencia del modelo base original.
- Al ser un modelo de embeddings, puede producir similitudes engañosas en textos fuera de dominio o con negaciones y matices sintácticos; no sustituye a un reranker en pipelines críticos.
- Tamaño del repositorio: 1,9 GB, y el modelo y las cuantizaciones son de 2024; verificar compatibilidad con versiones recientes de llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/honglian123/nomic-embed-text-v1.5-GGUF
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Repositorio oficial de GGUF de Nomic: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF
- Commit de llama.cpp referenciado como compatible: https://github.com/ggerganov/llama.cpp/commit/4524290e87b8e107cc2b56e1251751546f4b9051
