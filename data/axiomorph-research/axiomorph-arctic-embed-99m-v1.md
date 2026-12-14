# axiomorph-research/Axiomorph-Arctic-Embed-99M-v1

## Resumen

Axiomorph-Arctic-Embed-99M-v1 es un modelo compacto de embeddings densos de texto en inglés, con 98,56 millones de parámetros, desarrollado por axiomorph-research como derivado del modelo Snowflake/snowflake-arctic-embed-m-v1.5. Su propósito es generar representaciones vectoriales de 768 dimensiones para tareas de similitud semántica, recuperación de información y clasificación, manteniendo compatibilidad total con las librerías estándar BertModel y sentence-transformers sin kernels personalizados ni envoltorios dispersos.

El modelo se presenta como una alternativa sub-100M que reduce el tamaño respecto a su modelo base (108,89M parámetros) con una pérdida mínima de rendimiento en el benchmark MTEB(eng, v2), donde obtiene una media de tarea de 60,99 frente a 61,29 del upstream. Está pensado para despliegues donde el coste computacional y la huella de memoria importan, como búsqueda semántica a gran escala o sistemas de recuperación aumentada por generación (RAG) en producción.

La relevancia actual del modelo radica en su licencia Apache-2.0, su formato de pesos safetensors y su compatibilidad con text-embeddings-inference y endpoints, lo que facilita su integración en infraestructuras de servicio de embeddings sin necesidad de código remoto (trust_remote_code=False).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) |
| Parámetros totales | 98.563.008 (metadatos Hub: 99.153.600) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimensión de salida | 768 |
| Tamaño del repositorio | 0,4 GB |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity |
| trust_remote_code | False |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo BERT con tamaño intermedio de 2512 (intermediate_size: 2512) y produce representaciones densas de 768 dimensiones. Es un ajuste fino (finetune) del modelo Snowflake/snowflake-arctic-embed-m-v1.5, que a su vez deriva de la familia Arctic Embed de Snowflake. No se emplean kernels personalizados ni envoltorios dispersos, lo que garantiza compatibilidad directa con transformers.AutoModel y sentence_transformers.SentenceTransformer.

Según la model card, todo el texto de calibración y adaptación se extrajo estrictamente de corpus públicos genéricos en inglés (WikiText-2 train y premisas de MultiNLI train), con solapamiento cero con cualquier tarea o split de evaluación de MTEB. Se verificó mediante recarga en frío con AutoModel y SentenceTransformer, con paridad exacta en la salida safetensors. No se proporcionan datos sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings densos de texto en inglés con representaciones de 768 dimensiones.
- Similitud semántica entre frases (pipeline sentence-similarity).
- Recuperación de información y búsqueda semántica (retrieval).
- Clasificación de texto y pair classification.
- Clustering y reranking de documentos.
- Evaluación de similitud semántica textual (STS).
- Resumen de texto (summarization) como tarea evaluada en MTEB.
- Soporte de recuperación asimétrica mediante el prompt de consulta estándar del upstream: "Represent this sentence for searching relevant passages: ".
- Compatibilidad con text-embeddings-inference y endpoints.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (no es un modelo generativo).

## Casos de uso

- Búsqueda semántica en producción: el modelo genera embeddings de 768 dimensiones que pueden indexarse en bases vectoriales (FAISS, Qdrant, Milvus) para recuperar documentos relevantes ante consultas en lenguaje natural, con un coste de inferencia reducido gracias a sus menos de 100M de parámetros.
- Sistemas RAG (retrieval-augmented generation): se usa como codificador de consultas y pasajes para recuperar fragmentos de contexto que alimentan a un LLM generativo, aprovechando el prompt de consulta asimétrica del upstream para mejorar la recuperación.
- Clasificación de texto a escala: los embeddings pueden alimentar clasificadores lineales o modelos ligeros para categorizar tickets, correos o reseñas, con una huella de memoria de 0,4 GB en disco y compatibilidad con sentence-transformers.
- Deduplicación y clustering de documentos: agrupación de noticias, informes o registros por similitud semántica usando las representaciones densas, adecuado para corpus grandes donde el coste por embedding debe ser bajo.
- Reranking de resultados de búsqueda: combinado con un recuperador inicial (BM25 o búsqueda vectorial), el modelo puntúa pares consulta-documento para reordenar los candidatos antes de mostrarlos al usuario.
- Detección de similitud y parafraseo: comparación de pares de frases para tareas de moderación, control de duplicados o verificación de consistencia entre respuestas, con un rendimiento STS de 73,05 en MTEB(eng, v2).
- Servicio de embeddings vía text-embeddings-inference: despliegue como endpoint HTTP compatible con la infraestructura de Hugging Face para servir embeddings a múltiples aplicaciones sin código remoto.

## Benchmarks y rendimiento

Evaluación oficial en MTEB(eng, v2) con 41 tareas, comparando con el modelo upstream:

| Métrica / Categoría | Axiomorph-Arctic-Embed-99M-v1 (98,56M) | Snowflake/snowflake-arctic-embed-m-v1.5 (108,89M) |
|---|---|---|
| Mean (Task) | 60,99 | 61,29 |
| Mean (Type) | 56,86 | 57,29 |
| Classification | 70,18 | 70,49 |
| Clustering | 44,51 | 44,70 |
| PairClassification | 77,88 | 78,27 |
| Reranking | 46,77 | 47,24 |
| Retrieval | 56,97 | 58,01 |
| STS | 73,05 | 72,46 |
| Summarization | 28,67 | 29,87 |

El modelo reduce el número de parámetros en aproximadamente un 9,5% respecto al upstream con una caída de 0,30 puntos en la media de tarea y una mejora de 0,59 puntos en STS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 98,56M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,4 GB de pesos, y en fp16 alrededor de 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden servir el modelo sin problemas, aunque las GPUs de gama alta están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: sentence-transformers, transformers.AutoModel, text-embeddings-inference y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB(eng, v2) Mean (Task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Arctic-Embed-99M-v1 | 98,56M | no disponible | 60,99 | Apache-2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-m-v1.5 | 108,89M | no disponible | 61,29 | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información proporcionada es con el modelo base upstream, del que este modelo es un finetune. No se han proporcionado datos de otros modelos de embeddings de tamaño similar.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- Es un modelo de embeddings, no un modelo generativo: no produce texto, no tiene tool calling ni capacidades de agente.
- La longitud máxima de contexto no está documentada en la información disponible, lo que supone un riesgo para planificar el truncado de documentos largos.
- No se han publicado datos sobre sesgos, riesgos de alucinación (no aplica directamente al ser un codificador) ni comportamiento en dominios especializados.
- El rendimiento en summarization (28,67) y clustering (44,51) es notablemente inferior al de otras categorías, por lo que no es adecuado para esas tareas si se requiere alta precisión.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base upstream por si existieran restricciones adicionales no reflejadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; conviene realizar evaluaciones propias antes de usarlo en producción.
- La fecha de creación (2026-12-14) y la ausencia de benchmarks independientes fuera de la model card del autor aconsejan tratar los resultados de MTEB como no verificados de forma externa.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Arctic-Embed-99M-v1
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Repositorio de MTEB: https://github.com/embeddings-benchmark/mteb
- Contacto de evaluación: evals@axiomorph-research.org
