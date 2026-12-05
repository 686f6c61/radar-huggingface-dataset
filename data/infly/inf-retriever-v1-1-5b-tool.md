# infly/inf-retriever-v1-1.5b-tool

## Resumen

INF-Retriever-v1-1.5B-Tool es un modelo de recuperación densa (dense retrieval) especializado en la búsqueda de herramientas para agentes LLM. Lo desarrolla INF TECH como un fine-tune de su modelo base INF-Retriever-v1-1.5B, un encoder de 1.543 millones de parámetros construido sobre la arquitectura Qwen2. El modelo resuelve un problema concreto: dado un enunciado de tarea o consulta de usuario, seleccionar la herramienta adecuada de un corpus de decenas de miles de herramientas descritas en JSON.

La especialización se apoya en el benchmark ToolRet (ACL 2025), que evalúa la capacidad de los modelos de recuperación para manejar un corpus de 44.453 herramientas y 7.961 consultas de test. El fine-tune combina consultas reales del conjunto de entrenamiento oficial con consultas sintéticas generadas por LLM para cubrir todo el corpus, junto con negativos duros minados por confusión léxica y de familia.

Su relevancia actual radica en que los agentes basados en LLM dependen cada vez más del tool calling, y la selección correcta de herramientas a partir de catálogos masivos es un cuello de botella real. El modelo alcanza NDCG@10 de 0,509 en ToolRet, superando al mejor embedding previo en la tabla de clasificación (0,4596) sin degradar el rendimiento zero-shot del modelo base. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen2) para embeddings densos |
| Parámetros totales | 1.543.268.864 (1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_length recomendado) |
| Tipos de cuantización | No disponible (pesos safetensors en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en Qwen2 de 1,5B parámetros, adaptado para generar embeddings de frases mediante sentence-transformers. Emplea pooling del último token (last token pooling) con normalización L2, y sigue el formato de instrucción del modelo base: las consultas llevan el prefijo `Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: {instrucción de tarea + consulta}`, mientras que los documentos se codifican sin prefijo.

El entrenamiento se realizó con ajuste completo de parámetros (full-parameter), 1 época, learning rate constante de 1e-5, batch efectivo de 64, 7 negativos por consulta, DeepSpeed ZeRO-2 y precisión bf16. Los datos combinan 34.676 pares del conjunto oficial ToolRet-Training-20w (shard 0), tras eliminar 129 coincidencias exactas con consultas de test para evitar contaminación, y 87.747 consultas sintéticas generadas por LLM con una puerta de solapamiento léxico (Jaccard consulta-positivo ≤ 0,35). Los negativos duros se minaron por confusión entre herramientas de la misma familia y por confusión léxica BM25 entre familias distintas. El corpus de entrenamiento es el conjunto completo de 44.453 herramientas.

## Capacidades

- Generación de embeddings densos para recuperación semántica de documentos y herramientas.
- Recuperación de herramientas (tool retrieval) a partir de consultas en lenguaje natural con instrucción de tarea.
- Manejo de descripciones de herramientas en formato JSON con nombre, descripción y parámetros.
- Formato de instrucción compatible con el protocolo oficial de ToolRet, incluyendo instrucciones específicas por tarea.
- Similitud semántica consulta-documento mediante producto interno de embeddings normalizados.
- Integración con sentence-transformers y con la API de Transformers (AutoModel/AutoTokenizer).
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Selección de herramientas en agentes LLM: dado un catálogo de miles de funciones disponibles (APIs, plugins, utilidades), el modelo recupera las más relevantes para la tarea del usuario antes de que el agente decida qué invocar, reduciendo el número de herramientas que se pasan al prompt y el coste en tokens.
- Enrutamiento de consultas en asistentes con múltiples integraciones: en un asistente que conecta con decenas de servicios (clima, finanzas, conversión de divisas, bases de datos), el modelo identifica qué herramienta corresponde a cada petición del usuario.
- Construcción de pipelines RAG sobre documentación de APIs: indexar las descripciones de endpoints y funciones de una organización y recuperar la adecuada para cada consulta de desarrollo.
- Búsqueda semántica en catálogos de plugins o extensiones: plataformas que ofrecen marketplace de herramientas pueden usar el modelo para sugerir la extensión correcta a partir de una descripción de necesidad.
- Evaluación y benchmarking de sistemas de tool retrieval: sirve como referencia para comparar estrategias de recuperación (BM25, embeddings generales, modelos especializados) sobre el corpus ToolRet.
- Filtrado previo en sistemas de function calling con catálogos grandes: reducir de decenas de miles de candidatas a un top-k acotado antes de aplicar un reranker o un LLM selector, mejorando latencia y precisión.
- Investigación en recuperación densa: el modelo y su receta de entrenamiento (consultas sintéticas con cobertura completa y negativos duros) son reproducibles y útiles como baseline para experimentos de dominio específico.

## Benchmarks y rendimiento

Resultados en el benchmark ToolRet (ACL 2025), corpus completo de 44.453 herramientas, recuperación por producto interno con FAISS, micro-promedio sobre 7.961 consultas de test, con protocolo de instrucción:

| Modelo | NDCG@10 | Recall@10 | Recall@100 |
|---|---|---|---|
| INF-Retriever-v1-1.5B-Tool | 0,509 | 0,609 | 0,753 |
| INF-Retriever-v1-1.5B (zero-shot) | 0,511 | 0,620 | 0,805 |
| gte-qwen2 (mejor embedding en leaderboard) | 0,4596 | No disponible | No disponible |
| BM25 (arnés propio) | 0,383 | 0,475 | No disponible |

El modelo especializado supera al mejor embedding previo en la tabla de clasificación (+0,049 en NDCG@10) y se mantiene prácticamente a la par del modelo base zero-shot, lo que indica que el fine-tune adapta el dominio sin degradar la capacidad general. Sin embargo, el Recall@100 baja respecto al base (0,753 frente a 0,805), un dato relevante si se necesita cobertura amplia en el top-100.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones; en la práctica unos 4-6 GB para batches pequeños.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits: alrededor de 0,8 GB (aunque la model card no documenta cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para despliegue individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bf16; en tarjetas de 4-6 GB mediante cuantización.
- Opciones de despliegue: sentence-transformers, Transformers (AutoModel), text-embeddings-inference (TEI), vLLM con soporte de embeddings, y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tamaño de batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 ToolRet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INF-Retriever-v1-1.5B-Tool | 1,5B | 512 | 0,509 | Apache 2.0 | Hugging Face |
| INF-Retriever-v1-1.5B | 1,5B | 512 | 0,511 (zero-shot) | Apache 2.0 | Hugging Face |
| gte-qwen2 | No disponible | No disponible | 0,4596 | No disponible | Hugging Face |
| BM25 (referencia léxica) | No aplica | No aplica | 0,383 | No aplica | Cualquiera |

La comparación directa más relevante es con el modelo base: el especializado gana en precisión top-10 frente a terceros (gte-qwen2) pero no supera a su propio base zero-shot en NDCG@10 ni Recall@10, y pierde en Recall@100. Esto sugiere que la especialización aporta valor frente a embeddings generales, pero el margen frente al base es estrecho en este benchmark.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- La longitud de contexto recomendada es de 512 tokens; descripciones de herramientas muy largas se truncan, lo que puede perder información relevante.
- Riesgo de alucinación no aplica en el sentido generativo (es un encoder), pero sí existe riesgo de recuperación incorrecta: el modelo devuelve similitudes, no garantías de relevancia.
- En el benchmark ToolRet, el Recall@100 cae respecto al modelo base (0,753 frente a 0,805), por lo que en escenarios que dependen de cobertura amplia puede ser preferible el base o un reranker posterior.
- El corpus de evaluación es específico de ToolRet; el rendimiento en catálogos de herramientas de otros dominios (por ejemplo, APIs empresariales internas) no está validado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las licencias de los datos de entrenamiento (ToolRet y consultas sintéticas) si se redistribuye el modelo.
- El formato de instrucción es rígido: usar un prefijo distinto al documentado puede degradar la calidad de los embeddings.
- No se documentan sesgos específicos; al ser un encoder entrenado sobre datos en inglés, puede heredar sesgos léxicos y culturales de esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infly/inf-retriever-v1-1.5b-tool
- Modelo base: https://huggingface.co/infly/inf-retriever-v1-1.5b
- Paper del benchmark ToolRet: https://arxiv.org/abs/2503.01763
- Envío a la tabla de clasificación de ToolRet: https://github.com/mangopy/tool-retrieval-benchmark/issues/21
