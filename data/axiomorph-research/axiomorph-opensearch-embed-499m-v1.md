# axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1

## Resumen

Axiomorph-OpenSearch-Embed-499M-v1 es un modelo de embeddings de texto en ingles derivado mediante reduccion de parametros de `opensearch-project/opensearch-neural-embed-v1` (597,9M totales / 442,6M activos). Lo publica Axiomorph Research bajo licencia Apache-2.0 y se distribuye en formato `safetensors` en `bfloat16`, con soporte directo de `sentence-transformers` y `transformers >= 4.51.0`, sin necesidad de codigo remoto (`trust_remote_code=False`).

El checkpoint opera por debajo de los 500M de parametros totales (498,79M totales / 343,48M activos no de embedding, lo que supone un -16,6% total y un -22,4% activo frente al modelo base) manteniendo embeddings normalizados de 2.048 dimensiones, una ventana de contexto de 8.192 tokens y atencion grouped-query con 16 cabezas de consulta y 8 de clave-valor. Su relevancia practica esta en que conserva el 96,6% del rendimiento del base en MTEB(eng, v2) con un 16,6% menos de parametros y un 7% mas de throughput en lotes.

Es un modelo especializado en recuperacion de informacion y similitud semantica, no un generador de texto: la tarea de pipeline es `feature-extraction` y su uso previsto es la indexacion vectorial y la busqueda semantica en motores como OpenSearch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 con atencion grouped-query (16 cabezas Q / 8 KV) |
| Parametros totales | 498,79M (496.686.080 en metadatos del Hub) |
| Parametros activos | 343,48M no de embedding (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; no se documentan variantes GGUF o int8) |
| Idiomas soportados | Ingles (la model card lo declara explicitamente; los metadatos del Hub no listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` en `bfloat16` (tamano del repo: 1,0 GB) |
| Dimension de embedding | 2.048 (salida normalizada L2) |
| Libreria / pipeline | `sentence-transformers`, `feature-extraction` |
| Modelo base | `opensearch-project/opensearch-neural-embed-v1` |
| Requisitos de software | `transformers >= 4.51.0`, `sentence-transformers >= 6.0.0` |
| Compatibilidad de despliegue | `text-embeddings-inference`, `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 (etiqueta `qwen3` en el Hub) que hereda la arquitectura del checkpoint base de OpenSearch: atencion grouped-query con 16 cabezas de consulta y 8 de clave-valor, disposicion estandar de cache KV y una ventana de 8.192 tokens. La innovacion principal no es arquitectonica sino de compresion: el checkpoint reduce el numero de parametros totales en un 16,6% y los activos no de embedding en un 22,4% respecto al base, conservando la dimension de salida de 2.048 y la paridad exacta de tokenizer (0 discrepancias de token-ID frente al base en cadenas de estres y chat multi-turno).

No se documenta en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. La model card indica que el checkpoint hereda los datasets de destilacion no supervisada declarados por `opensearch-neural-embed-v1` y que no se utilizaron datos adicionales de los benchmarks MTEB durante el entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO o ajuste por instrucciones; si se mencionan prompts de tarea oficiales (`opensearch_neural_embed_models`) empleados en la evaluacion, con el formato `Instruct: ... \n Query: ...` en el ejemplo de uso.

## Capacidades

- Generacion de embeddings de texto de 2.048 dimensiones, normalizados L2, para similitud semantica y recuperacion densa.
- Recuperacion de informacion (retrieval) y reranking de pasajes, con prompts de instruccion para consultas.
- Clasificacion de pares de frases (pair classification) y tareas de STS (semantic textual similarity).
- Clustering y clasificacion de textos mediante embeddings agregados.
- Resumen extractivo evaluado en la tarea de summarization de MTEB (no es un modelo generativo de resumenes).
- Manejo de contexto largo: hasta 8.192 tokens por entrada, con invarianza de padding verificada en lotes de longitud mixta (`min_cos >= 0,9983` con padding a derecha e izquierda, `min_cos = 0,99997` en `batch=4` frente a `batch=1`).
- Soporte de entradas con codigo, SQL, Unicode y cadenas vacias sin salidas no finitas (0 salidas no finitas; error de norma L2 en `bfloat16` <= 0,0026).
- Compatibilidad drop-in con `SentenceTransformer` sin `trust_remote_code`.
- No dispone de tool calling, modo de razonamiento, vision ni audio: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda hibrida en OpenSearch: el modelo genera los vectores densos que se combinan con BM25 en un pipeline de busqueda hibrida; su contexto de 8.192 tokens permite indexar fragmentos largos de documentacion sin trocear en exceso y su compatibilidad con `text-embeddings-inference` simplifica el despliegue junto al cluster.
- RAG sobre documentacion tecnica: indexar manuales, especificaciones y articulos de mas de 8.000 tokens por fragmento y recuperar los pasajes relevantes para un generador posterior; el modelo obtiene 59,91 en Retrieval de MTEB(eng, v2), el mejor valor del tramo <=500M segun la model card.
- Deduplicacion y agrupacion de contenido: usar los embeddings para clustering de noticias, tickets o catalogo de productos; el modelo alcanza 53,86 en Clustering y 87,56 en PairClassification, adecuado para umbrales de similitud coseno.
- Filtrado de pares pregunta-respuesta en curación de datasets: la tarea de PairClassification (87,56) permite descartar pares mal emparejados antes de entrenar otros modelos.
- Busqueda semantica multilingue de bajo coste: aunque la model card lo declara en ingles, la auditoria interna reporta top-1 correcto en un mini-RAG de siete dominios que incluye espanol y aleman; sirve para prototipos de recuperacion cross-lingue con validacion previa.
- Reranking ligero en produccion: con 498,8M de parametros y 135,2 ms por lote de 32 documentos, puede ejecutarse como segunda etapa de reranking en CPU o en GPU de gama media sin penalizar la latencia del pipeline.
- Indexacion de codigo y SQL: los probes de codigo, SQL y Unicode no producen salidas no finitas, lo que permite construir indices vectoriales sobre repositorios y consultas de bases de datos.

## Benchmarks y rendimiento

Evaluacion oficial sobre las 41/41 tareas de `MTEB(eng, v2)` (`mteb 2.28.6`, `bfloat16`, contexto de 8.192 tokens, prompts oficiales de `opensearch_neural_embed_models`):

| Modelo | Parametros total / activos | Contexto | Mean (Task) | Mean (Type) | Classification | Clustering | PairCls | Reranking | Retrieval | STS | Summarization |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `opensearch-project/opensearch-neural-embed-v1` (base) | 597,9M / 442,6M | 8.192 | 73,77 | 67,73 | 90,40 | 59,10 | 89,07 | 50,50 | 63,05 | 88,45 | 33,55 |
| `KaLM-embedding-multilingual-mini-instruct-v2.5` | 494,0M / 358,0M | 512 | 71,29 | 65,31 | 90,50 | 58,12 | 86,63 | 47,42 | 58,45 | 84,82 | 31,21 |
| `jinaai/jina-embeddings-v5-text-nano` | 212,0M / 113,0M | 32.768 | 71,11 | 65,22 | 90,07 | 53,49 | 84,74 | 49,23 | 58,80 | 88,28 | 31,95 |
| `Qwen/Qwen3-Embedding-0.6B` | 596,0M / 440,0M | 32.768 | 70,47 | 64,71 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| **Axiomorph-OpenSearch-Embed-499M-v1** | **498,8M / 343,5M** | **8.192** | **71,23** | **65,66** | **88,76** | **53,86** | **87,56** | **48,25** | **59,91** | **87,51** | **33,80** |

Otras metricas reportadas por el autor:

| Metrica | Valor |
|---|---|
| Throughput en lote (32 documentos) | 135,2 ms frente a 145,0 ms del base (1,07x) |
| Invarianza de padding (`batch=4` vs `batch=1`) | `min_cos = 0,99997`; `>= 0,9983` con padding a izquierda y derecha |
| Paridad de tokenizer | 0 discrepancias de token-ID frente al base |
| Salidas no finitas | 0 en probes de vacio, codigo, SQL, Unicode y contexto largo |
| Error de norma L2 en `bfloat16` | <= 0,0026 |
| Isotropy (`mean_off_cos`) | 0,4108 (base 0,3932) |
| Rango espectral efectivo | 53,84 (0,984x del base, 54,72) |
| Tasa de acierto con negativos duros | 18/20 (90%, margen +0,1245) |
| Tasa de acierto con no relacionados | 20/20 (100%) |
| Mini-RAG multidominio | 7/7 top-1 (Legal, Medico, SQL, Python, Espanol, Aleman, especificaciones tecnicas) |

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 1,0 GB de pesos (el repo ocupa 1,0 GB), mas overhead de activaciones y cache KV para secuencias de hasta 8.192 tokens; el pico real depende del tamano de lote y de la longitud de entrada, y no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre funciona para inferencia en `bfloat16`; para lotes grandes de 32 documentos o contexto completo de 8.192 tokens conviene una A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se ajuste el tamano de lote; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (via de referencia), `transformers >= 4.51.0`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se documentan recetas de `llama.cpp`, Ollama ni vLLM.
- Latencia y throughput: 135,2 ms para un lote de 32 documentos en la configuracion de evaluacion del autor (1,07x mas rapido que el modelo base, 145,0 ms). No se especifica la GPU empleada en esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros total / activos | Contexto | Mean (Task) MTEB(eng, v2) | Mean (Type) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Axiomorph-OpenSearch-Embed-499M-v1 | 498,8M / 343,5M | 8.192 | 71,23 | 65,66 | Apache-2.0 | Hugging Face, `sentence-transformers`, TEI |
| `opensearch-project/opensearch-neural-embed-v1` | 597,9M / 442,6M | 8.192 | 73,77 | 67,73 | no disponible en la informacion | Hugging Face (modelo base) |
| `KaLM-embedding-multilingual-mini-instruct-v2.5` | 494,0M / 358,0M | 512 | 71,29 | 65,31 | no disponible en la informacion | Hugging Face |
| `jinaai/jina-embeddings-v5-text-nano` | 212,0M / 113,0M | 32.768 | 71,11 | 65,22 | no disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-Embedding-0.6B` | 596,0M / 440,0M | 32.768 | 70,47 | 64,71 | no disponible en la informacion | Hugging Face |

Frente al base de OpenSearch pierde 2,54 puntos de Mean (Task) y 2,07 de Mean (Type) a cambio de un 16,6% menos de parametros totales y un 7% mas de throughput; frente a `KaLM-mini-v2.5` gana en Retrieval (+1,46), PairClassification (+0,93), STS (+2,69), Summarization (+2,59) y Reranking (+0,83), pero pierde en Classification (-1,74) y Clustering (-4,26). Frente a `jina-embeddings-v5-text-nano` la ventaja esta en Retrieval y PairClassification, mientras que el modelo de Jina ofrece 32.768 tokens de contexto con la mitad de parametros. Los modelos comparados no publican en esta informacion sus condiciones de licencia, por lo que la comparativa de licencias queda como no disponible.

## Limitaciones y advertencias

- El modelo esta declarado para ingles; el soporte de otros idiomas (espanol, aleman) solo esta respaldado por una auditoria interna de mini-RAG con 7 consultas, no por una evaluacion multilingue publicada. No debe asumirse calidad multilingue en produccion sin validacion propia.
- Es un modelo de embeddings, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse para tareas generativas.
- El contexto esta limitado a 8.192 tokens; entradas mas largas deben trocearse, lo que puede degradar la recuperacion en documentos muy extensos frente a alternativas con 32.768 tokens.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de recuperar pasajes semanticamente proximos y factualmente irrelevantes; la tasa de acierto con negativos duros es del 90% (18/20), no del 100%.
- La isotropia empeora ligeramente frente al base (`mean_off_cos` 0,4108 frente a 0,3932), lo que puede reducir la separabilidad en espacios de embedding muy densos.
- Rendimiento inferior al modelo base en Classification (88,76 frente a 90,40) y Clustering (53,86 frente a 59,10): si la aplicacion prioriza esas tareas, el checkpoint de 597,9M es preferible.
- La licencia Apache-2.0 se hereda del modelo base y permite uso comercial, pero no se detallan en la informacion disponible las obligaciones de atribucion ni las condiciones de los datasets de destilacion heredados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y fue creado en diciembre de 2026: no hay evidencia de adopcion ni de mantenimiento continuado por parte de la organizacion.
- No se publican datos de cuantizacion a 8 o 4 bits ni recetas para `llama.cpp` u Ollama, por lo que el despliegue en entornos sin GPU requiere convertir los pesos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-embed-v1
- Organizacion Axiomorph Research: https://huggingface.co/axiomorph-research
- Contacto de evaluacion: evals@axiomorph-research.org
- `KaLM-embedding-multilingual-mini-instruct-v2.5`: no disponible (referenciado en la model card sin enlace)
- `jinaai/jina-embeddings-v5-text-nano`: no disponible (referenciado en la model card sin enlace)
- `Qwen/Qwen3-Embedding-0.6B`: no disponible (referenciado en la model card sin enlace)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
