# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen

`ggufvault/all-MiniLM-L6-v2-GGUF` es una redistribución en formato GGUF del conocido modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, empaquetado por el usuario ggufvault para su uso con llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. El modelo original, desarrollado por el equipo de Sentence Transformers (UKP Lab), es un transformer tipo BERT de 6 capas y 384 dimensiones ocultas, con 22,5 millones de parámetros totales, diseñado específicamente para generar representaciones vectoriales densas de frases y párrafos.

La relevancia de esta versión radica en que permite ejecutar un encoder de embeddings ligero y de alta calidad en hardware muy modesto, sin necesidad de PyTorch ni de la pila de sentence-transformers, lo que simplifica el despliegue en pipelines de recuperación aumentada (RAG), búsqueda semántica o clustering de documentos. El modelo original se entrena con un objetivo de similitud coseno sobre pares de frases y es ampliamente utilizado como baseline en sistemas de búsqueda vectorial.

Esta redistribución concreta no introduce cambios en los pesos más allá de la cuantización, y ofrece cinco variantes de precisión (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamaños de archivo entre 0,02 y 0,04 GB. La licencia Apache 2.0 se mantiene desde el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel), 6 capas, 384 dimensiones ocultas, 12 cabezas de atención |
| Parametros totales | 22.565.376 (≈23M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base en safetensors/PyTorch |
| Dimension de embedding | 384 |
| Pooling | mean pooling (recomendado en la model card) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder tipo BERT con 6 capas, 384 dimensiones ocultas y 12 cabezas de atención, derivado de `nreimers/MiniLM-L6-H384-uncased`. Se entrena con un objetivo de similitud de frases (contrastivo) sobre un corpus masivo de pares de frases, e incorpora destilación de conocimiento desde un modelo mayor (MiniLM) para reducir el número de capas manteniendo la calidad de las representaciones. La longitud máxima de secuencia es de 512 tokens.

Los datasets de entrenamiento declarados en la model card incluyen s2orc, `flax-sentence-embeddings/stackexchange_xml`, ms_marco, gooaq, yahoo_answers_topics y code_search_net, lo que cubre texto científico, preguntas y respuestas, búsqueda web y código. Esta versión GGUF no reentrena el modelo: únicamente convierte los pesos a precisiones F16 y cuantizaciones K-quant mediante llama.cpp, preservando el comportamiento del original. La model card indica que las cuantizaciones están ajustadas para similitud coseno en RAG.

## Capacidades

- Generación de embeddings de frases y párrafos de 384 dimensiones, aptos para similitud coseno y búsqueda vectorial.
- Extracción de características (`feature-extraction`) para clasificación, clustering y deduplicación semántica.
- Similitud de frases (`sentence-similarity`) para ranking y recuperación.
- Soporte de pooling medio en llama.cpp (`--pooling mean`), tal como recomienda la model card.
- Ejecución local sin PyTorch mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Recuperación aumentada (RAG): indexar fragmentos de documentos en una base vectorial y recuperar los más relevantes para una consulta; el modelo cabe en menos de 1 GB de RAM/VRAM y permite desplegar el encoder junto al generador en la misma máquina.
- Búsqueda semántica en bases de conocimiento internas: generar embeddings de artículos y consultas para un motor de búsqueda que ordena por similitud coseno, con latencia muy baja gracias al tamaño reducido del modelo.
- Deduplicación de registros: calcular embeddings de filas de un dataset y agrupar por similitud para eliminar duplicados o casi duplicados en pipelines de limpieza de datos.
- Clustering y etiquetado temático: agrupar tickets de soporte, reseñas o noticias por similitud semántica antes de un análisis manual o de un clasificador supervisado.
- Filtrado previo en sistemas de recomendación: usar las representaciones para recuperar candidatos similares a un ítem de referencia antes de aplicar un modelo de ranking más costoso.
- Evaluación de calidad de respuestas: comparar la similitud entre una respuesta generada y una respuesta de referencia en pipelines de evaluación automática.
- Búsqueda de código: aunque el modelo está orientado a inglés, su entrenamiento incluye `code_search_net`, por lo que puede usarse para recuperar fragmentos de código similares en herramientas de documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta redistribución no incluye métricas de MTEB, STS ni de recuperación; únicamente describe las variantes de cuantización y su tamaño.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,6 GB de headroom según la model card, independientemente de la cuantización elegida (los archivos pesan entre 0,02 y 0,04 GB, pero el runtime y el KV-cache requieren margen).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 si se comparte con otros procesos.
- Cabe en GPU consumer y también en CPU: es viable en portátiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama (`ollama run hf.co/ggufvault/all-MiniLM-L6-v2-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF (este) | 23M | 512 | 384 | Apache 2.0 | GGUF |
| sentence-transformers/all-MiniLM-L6-v2 (original) | 23M | 512 | 384 | Apache 2.0 | safetensors/PyTorch |
| sentence-transformers/all-mpnet-base-v2 | 109M | 384 | 768 | Apache 2.0 | safetensors/PyTorch |
| BAAI/bge-small-en-v1.5 | 33M | 512 | 384 | MIT | safetensors/PyTorch |

La comparativa se limita a datos de parámetros, contexto y licencia; no se dispone de resultados de benchmarks en la información proporcionada para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: no está entrenado para otros idiomas, por lo que su uso en castellano producirá embeddings de baja calidad.
- Ventana de contexto de 512 tokens: los documentos más largos deben fragmentarse antes de la codificación.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en sentido estricto, pero la similitud coseno puede devolver resultados engañosos en dominios muy alejados del corpus de entrenamiento.
- Sesgos: el modelo original puede heredar sesgos de los datasets de entrenamiento (StackExchange, MS MARCO, etc.); no se documentan evaluaciones de sesgo en esta redistribución.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento si se redistribuye.
- Esta es una redistribución de terceros (ggufvault): la calidad de la cuantización no está validada con benchmarks publicados, por lo que se recomienda evaluar la variante elegida en el caso de uso concreto.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su fiabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo de linaje: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
