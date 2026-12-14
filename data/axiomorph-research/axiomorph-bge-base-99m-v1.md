# axiomorph-research/Axiomorph-BGE-Base-99M-v1

## Resumen

Axiomorph-BGE-Base-99M-v1 es un modelo de embeddings densos de texto en ingles desarrollado por axiomorph-research, derivado del conocido BAAI/bge-base-en-v1.5. Se trata de un modelo compacto de menos de 100 millones de parametros (99.153.600 exactamente) que conserva representaciones de salida de 768 dimensiones y compatibilidad total con BertModel y sentence-transformers, sin kernels personalizados ni envoltorios dispersos.

El modelo resuelve tareas de similitud semantica, recuperacion de informacion y clasificacion de texto mediante embeddings densos. Su relevancia radica en que reduce el tamano del modelo base en aproximadamente un 9,4% (de 109,48M a 99,15M de parametros) manteniendo un rendimiento casi identico en el benchmark MTEB(eng, v2), con una diferencia de solo 0,32 puntos en la media de tareas (64,95 frente a 65,27). Esta reduccion lo hace atractivo para despliegues con restricciones de memoria o latencia.

El modelo fue verificado mediante el harness oficial de MTEB sobre 41 tareas y validado con recarga en frio usando transformers.AutoModel y sentence_transformers.SentenceTransformer con trust_remote_code=False, lo que garantiza su portabilidad y facilidad de integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel), transformer encoder denso |
| Parametros totales | 99.153.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de salida | 768 |
| Intermediate size | 2512 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Modelo base | BAAI/bge-base-en-v1.5 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT estandar (BertModel) con intermediate_size de 2512 y una dimension de embedding de 768. No utiliza kernels personalizados ni envoltorios dispersos, lo que mantiene compatibilidad directa con transformers.AutoModel y sentence_transformers.SentenceTransformer sin necesidad de trust_remote_code.

Los datos de adaptacion y calibracion se extrajeron estrictamente de corpus publicos genericos en ingles (WikiText-2 train y premisas de MultiNLI train), con separacion causal estricta y cero solapamiento con cualquier tarea o split de evaluacion de MTEB. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo hereda la formulacion de recuperacion asimetrica del modelo base, que requiere el prompt de consulta estandar "Represent this sentence for searching relevant passages: " para tareas de recuperacion.

## Capacidades

- Generacion de embeddings densos de texto en ingles con representaciones de 768 dimensiones.
- Similitud semantica entre frases (sentence-similarity).
- Recuperacion de informacion y busqueda semantica asimetrica mediante prompt de consulta.
- Clasificacion de texto basada en embeddings.
- Clustering de documentos o frases.
- Reranking de resultados de busqueda.
- Evaluacion de similitud textual (STS).
- Resumen de texto evaluado mediante embeddings.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento, al ser un modelo de embeddings puro.

## Casos de uso

- Busqueda semantica en motores de recuperacion: el modelo genera embeddings de 768 dimensiones que pueden indexarse en bases vectoriales como FAISS, Qdrant o Milvus para recuperar pasajes relevantes ante consultas en ingles, usando el prompt de consulta asimetrica del modelo base.
- Sistemas de recomendacion de contenido: permite calcular similitud entre articulos, productos o documentos mediante embeddings densos, aprovechando su reducido tamano para desplegar en entornos con memoria limitada.
- Deduplicacion y agrupacion de documentos: los embeddings permiten detectar near-duplicates y agrupar documentos por similitud semantica en pipelines de limpieza de datos.
- Clasificacion de tickets o correos: al generar representaciones de 768 dimensiones, se pueden entrenar clasificadores ligeros encima para categorizar soporte al cliente o correos entrantes.
- Reranking en pipelines RAG: el modelo puede reordenar candidatos recuperados por un retriever inicial, mejorando la precision de los pasajes enviados al LLM generador.
- Evaluacion de calidad de traducciones o parafrasis: la puntuacion de similitud entre frases permite medir la fidelidad semantica en tareas de evaluacion automatica.
- Indexacion de documentacion tecnica: su compatibilidad con text-embeddings-inference facilita el despliegue como servicio de embeddings en infraestructura de busqueda empresarial.

## Benchmarks y rendimiento

Resultados en MTEB(eng, v2) con 41 tareas, comparados con el modelo base BAAI/bge-base-en-v1.5:

| Metrica / Categoria | Axiomorph-BGE-Base-99M-v1 (99,15M) | BAAI/bge-base-en-v1.5 (109,48M) |
|---|---|---|
| Mean (Task) | 64,95 | 65,27 |
| Mean (Type) | 60,57 | 60,89 |
| Classification | 78,03 | 77,73 |
| Clustering | 47,38 | 47,93 |
| PairClassification | 86,28 | 86,57 |
| Reranking | 46,80 | 46,78 |
| Retrieval | 53,78 | 54,83 |
| STS | 82,22 | 82,10 |
| Summarization | 29,52 | 30,31 |

El modelo supera ligeramente al base en Classification (78,03 frente a 77,73), Reranking (46,80 frente a 46,78) y STS (82,22 frente a 82,10), mientras que cede terreno en Retrieval (53,78 frente a 54,83) y Summarization (29,52 frente a 30,31).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,4 GB para los pesos, mas overhead de activaciones y batch.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer de gama baja y en entornos con menos de 1 GB de VRAM disponible.
- Opciones de despliegue: sentence-transformers, transformers.AutoModel, text-embeddings-inference y endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(eng, v2) Mean (Task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-BGE-Base-99M-v1 | 99,15M | no disponible | 64,95 | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109,48M | no disponible | 65,27 | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base BAAI/bge-base-en-v1.5, con una diferencia de 0,32 puntos en la media de tareas a cambio de una reduccion de aproximadamente 10,3 millones de parametros.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su rendimiento en otros idiomas.
- Al ser un modelo de embeddings, no genera texto ni mantiene conversaciones; su uso se limita a representaciones vectoriales.
- Riesgo de alucinacion no aplicable directamente, pero los embeddings pueden producir similitudes espurias en dominios muy especializados o con vocabulario fuera de distribucion.
- La longitud maxima de contexto no esta documentada en la informacion disponible, lo que impide garantizar el comportamiento con documentos largos.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la procedencia de los datos de calibracion en despliegues regulados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.
- No se especifican tecnicas de cuantizacion soportadas, lo que limita las opciones de optimizacion en produccion.
- Para recuperacion asimetrica es imprescindible aplicar el prompt de consulta del modelo base; omitirlo degrada el rendimiento en tareas de retrieval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-BGE-Base-99M-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- MTEB benchmark: https://github.com/embeddings-benchmark/mteb
- Contacto: evals@axiomorph-research.org
