# LingoIITGN/FlowVec-v2

## Resumen

FlowVec-v2 es un modelo de embeddings de texto de 8.000 millones de parametros (7.567.295.488 segun los pesos en safetensors) desarrollado por Lingo Labs en el IIT Gandhinagar (Indian Institute of Technology Gandhinagar). Su proposito es mapear texto en 21 lenguas indicas a vectores densos de 4096 dimensiones para tareas de recuperacion, reranking, clasificacion, clustering, mineria de bitextos, similitud semantica e inferencia de lenguaje natural (NLI). Cubre los alfabetos bengali, devanagari, gujarati, gurmukhi, kannada, malayo, oriya, tamil, telugu, perso-arabe y ol chiki.

El modelo se construye como un fine-tuning de FlowVec-v1 sobre una arquitectura Qwen3 (etiqueta `qwen3` en Hugging Face) y se distribuye en formato sentence-transformers, lo que facilita su integracion en pipelines de retrieval con `text-embeddings-inference` y endpoints compatibles. La innovacion principal es el uso de instrucciones por tarea: cada tipo de tarea (consulta de recuperacion, clasificacion, NLI, etc.) tiene su propio prompt, de modo que un unico modelo sirve para busqueda, emparejamiento cross-lingue y etiquetado sin necesidad de fine-tuning adicional.

Es relevante ahora porque la mayoria de modelos de embeddings multilingues de gran tamano estan optimizados para ingles y lenguas europeas, con cobertura limitada o nula de lenguas indicas de bajos recursos como el bodo, el santali o el maithili. FlowVec-v2 ofrece una alternativa Apache 2.0 con evaluacion especifica en MTEB(Indic, v1) y una mejora media de +0,95 puntos sobre su predecesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), adaptado a sentence-transformers para extraccion de features |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume bfloat16 por el ejemplo de uso) |
| Idiomas soportados | 21 lenguas indicas: as, bn, brx, doi, gu, hi, kn, ks, mai, ml, mr, mni, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,1 GB) |

## Arquitectura y entrenamiento

FlowVec-v2 es un fine-tuning de FlowVec-v1, que a su vez parte de una arquitectura Qwen3. El modelo se empaqueta con la libreria `sentence-transformers` y produce embeddings de 4096 dimensiones, un tamano considerablemente mayor que el de la mayoria de modelos de embeddings (tipicamente 768-1024 dimensiones), lo que incrementa la capacidad expresiva a costa de mayor almacenamiento y coste de busqueda vectorial. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica destacable es el sistema de prompts por tarea: `model.prompts` expone una instruccion para cada tarea del benchmark MTEB(Indic, v1), y el usuario puede pasar prompts personalizados con el formato `"Instruct: <your task>\nQuery: "`. Esto permite que un mismo modelo cubra recuperacion, clasificacion, clustering y NLI sin reentrenar. La evaluacion se realizo con dos ejecuciones identicas para verificar estabilidad de los resultados.

## Capacidades

- Generacion de embeddings de texto de 4096 dimensiones para similitud semantica y recuperacion densa.
- Recuperacion (retrieval) monolingue y cross-lingue en 21 lenguas indicas.
- Reranking de documentos y pasajes.
- Clasificacion de texto (sentimiento, noticias, intenciones, discurso, shlokas sanscritas).
- Clustering semantico (evaluado con SIB200ClusteringS2S).
- Mineria de bitextos (IN22ConvBitextMining, IN22GenBitextMining).
- Inferencia de lenguaje natural (XNLI).
- Soporte de instrucciones por tarea mediante `prompt_name` o prompt personalizado.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales. No dispone de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Busqueda semantica multilingue en India: indexar un corpus en hindi, tamil y bengali y consultar en cualquiera de las 21 lenguas con un unico espacio vectorial, gracias a la cobertura cross-lingue evaluada en IndicCrosslingualSTS (62,06).
- Atencion al cliente en lenguas indicas: recuperar respuestas de una base de conocimiento en la lengua del usuario (incluidas lenguas de bajos recursos como el santali o el maithili) mediante embeddings de 4096 dimensiones y reranking posterior.
- Clasificacion de noticias y moderacion de contenido: usar las instrucciones de tarea de clasificacion para etiquetar noticias por categoria o detectar discurso de odio (MultiHateClassification, 67,19) sin entrenar un clasificador desde cero.
- Mineria de bitextos para construccion de corpus paralelos: emparejar frases entre pares de lenguas indicas con IN22ConvBitextMining (72,13) e IN22GenBitextMining (89,62) para alimentar sistemas de traduccion automatica.
- Deduplicacion y clustering de documentos: agrupar articulos o tickets por similitud semantica usando SIB200ClusteringS2S (87,41) como referencia de calidad.
- Reranking en pipelines RAG: reordenar los pasajes recuperados por un retriever de primera etapa con WikipediaRerankingMultilingual (88,88) antes de pasarlos a un LLM generador.
- Analisis de sentimiento en redes sociales: clasificar tuits y textos romanizados en urdu (UrduRomanSentimentClassification, 64,01) o hindi (SentimentAnalysisHindi, 76,23).

## Benchmarks y rendimiento

Resultados publicados por el autor en MTEB(Indic, v1), comparando FlowVec-v2 con FlowVec-v1:

| Tarea | FlowVec-v1 | FlowVec-v2 | Delta |
|---|---|---|---|
| BelebeleRetrieval | 90,39 | 90,49 | +0,10 |
| BengaliSentimentAnalysis | 92,00 | 92,06 | +0,06 |
| GujaratiNewsClassification | 91,23 | 91,53 | +0,30 |
| HindiDiscourseClassification | 43,59 | 43,85 | +0,26 |
| IN22ConvBitextMining | 66,92 | 72,13 | +5,21 |
| IN22GenBitextMining | 88,41 | 89,62 | +1,21 |
| IndicCrosslingualSTS | 61,42 | 62,06 | +0,64 |
| MTOPIntentClassification | 84,65 | 84,75 | +0,10 |
| MalayalamNewsClassification | 91,80 | 92,75 | +0,95 |
| MultiHateClassification | 67,38 | 67,19 | -0,19 |
| NepaliNewsClassification | 97,01 | 97,01 | +0,00 |
| PunjabiNewsClassification | 84,20 | 84,46 | +0,26 |
| SIB200ClusteringS2S | 87,25 | 87,41 | +0,16 |
| SanskritShlokasClassification | 64,90 | 71,46 | +6,56 |
| SentimentAnalysisHindi | 76,02 | 76,23 | +0,21 |
| TweetSentimentClassification | 46,56 | 46,91 | +0,35 |
| UrduRomanSentimentClassification | 61,99 | 64,01 | +2,02 |
| WikipediaRerankingMultilingual | 87,98 | 88,88 | +0,90 |
| XNLI | 82,11 | 82,13 | +0,02 |
| XQuADRetrieval | 94,35 | 94,36 | +0,01 |
| **Media** | 78,01 | **78,96** | |

No se han publicado en la informacion disponible comparaciones con modelos de terceros (por ejemplo, modelos multilingues de embeddings de otros proveedores) en MTEB(Indic, v1). Los unicos datos son la comparacion interna con FlowVec-v1.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para los pesos (7,57 mil millones de parametros x 2 bytes), mas el overhead de activaciones y del tokenizador. En la practica, se recomienda una GPU con al menos 24 GB para trabajar con comodidad.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas oficiales; el repo solo contiene safetensors en el formato original. La cuantizacion a 8 bits o 4 bits requeriria conversion manual y no esta validada por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16. En GPUs consumer de 16 GB (RTX 4080, 4070 Ti Super) el modelo no cabe en bfloat16 sin cuantizar.
- Despliegue: compatible con `text-embeddings-inference` (etiqueta `text-embeddings-inference` en Hugging Face) y con `sentence-transformers`. No se mencionan soporte de vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El tamano de 8B y la dimension de salida de 4096 implican un coste de inferencia y de almacenamiento notablemente superior al de modelos de embeddings de 0,1-0,6B, por lo que conviene evaluar el coste por consulta antes de desplegarlo a gran escala.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Cobertura indic |
|---|---|---|---|---|---|
| FlowVec-v2 | 7,57B | 4096 | no disponible | Apache 2.0 | 21 lenguas indicas |
| FlowVec-v1 | no disponible | no disponible | no disponible | Apache 2.0 | 21 lenguas indicas |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de modelos comparables de terceros (parametros, contexto, rendimiento ni disponibilidad), por lo que la comparativa externa queda como no disponible. La unica comparacion documentada es con FlowVec-v1, con una mejora media de +0,95 puntos en MTEB(Indic, v1).

## Limitaciones y advertencias

- El modelo esta especializado en lenguas indicas; su rendimiento en ingles u otras lenguas no esta documentado y probablemente sea inferior al de modelos multilingues generalistas.
- No es un modelo generativo: no puede producir texto, responder preguntas directamente ni ejecutar tool calling. Solo genera embeddings.
- La dimension de 4096 multiplica por 4-5 el almacenamiento de un indice vectorial frente a modelos de 768-1024 dimensiones, con el coste asociado en memoria y latencia de busqueda.
- La tarea HindiDiscourseClassification obtiene solo 43,85 y TweetSentimentClassification 46,91, lo que indica margen de mejora en clasificacion de discurso y sentimiento en redes sociales.
- MultiHateClassification retrocede ligeramente respecto a v1 (-0,19), por lo que para moderacion de odio conviene validar con datos propios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy alejados de los datos de entrenamiento; se recomienda evaluar con un conjunto de validacion propio.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni procesos de mitigacion; esa informacion no esta disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar los terminos del modelo base Qwen3 si se redistribuye.
- El numero de descargas (75) y likes (0) es muy bajo, lo que sugiere poca validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LingoIITGN/FlowVec-v1 (modelo base) y https://huggingface.co/LingoIITGN/FlowVec-v2 (modelo)
- Repositorio del autor en Hugging Face: https://huggingface.co/LingoIITGN
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
