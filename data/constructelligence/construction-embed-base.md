# constructelligence/construction-embed-base

## Resumen

construction-embed-base es un modelo de embeddings de texto (sentence-transformers) especializado en documentos del sector de la construccion: manuales de proyecto, especificaciones tecnicas, adendas, contratos, clausulas contractuales federales y normativa OSHA. Lo desarrolla Constructelligence como un fine-tune de BAAI/bge-base-en-v1.5, un transformer BERT de 110 millones de parametros y 768 dimensiones de embedding. Su proposito es mejorar la recuperacion de pasajes (retrieval) en pipelines de busqueda documental y RAG sobre corpus de arquitectura, ingenieria y construccion (AEC), donde los modelos genericos rinden peor por la terminologia tecnica y la estructura normativa.

El modelo mantiene la arquitectura y el tamano del base, por lo que es ligero (unos 420 MB en safetensors, repositorio de 0,4 GB) y puede ejecutarse en CPU o en GPUs de consumo. La innovacion no esta en la arquitectura sino en el ajuste fino: se entreno con pares consulta-pasaje generados por un LLM y negativos duros extraidos de secciones distintas, sobre un corpus de especificaciones UFGS, la norma 29 CFR 1926 de OSHA y clausulas FAR, todo de dominio publico estadounidense.

Es relevante para equipos que construyen asistentes de busqueda o RAG sobre documentacion de obra, ya que mejora de forma medible el nDCG@10 frente al modelo base en documentos de proyecto (0,862 frente a 0,7588) y en normativa (0,9108 frente a 0,8736), con un coste minimo en rendimiento fuera del dominio. Solo soporta ingles y se entreno exclusivamente con documentos estadounidenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensiones del embedding | 768 |
| Tamano del repositorio | 0,4 GB |
| Libreria | sentence-transformers |
| Tarea (pipeline) | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas y 768 dimensiones heredado de bge-base-en-v1.5, sin cambios estructurales. Produce embeddings normalizados de frases o pasajes y se usa con similitud coseno. Para consultas debe anteponerse la instruccion "Represent this sentence for searching relevant passages: ", igual que en el modelo base; los pasajes no la llevan. El limite de lectura es de 256 tokens y los pasajes de entrenamiento tenian hasta unas 160 palabras.

El ajuste fino se realizo en dos rondas. En la segunda, cada pasaje dispone de hasta dos consultas (una frase completa y una busqueda corta por palabras clave), cada una con un negativo duro, y se entreno con CachedMultipleNegativesRankingLoss. Las consultas fueron generadas por Qwen3.5-4B, y los negativos duros son pasajes de otras secciones situados entre las posiciones 4 y 16 del ranking del modelo base. El corpus de pasajes incluye especificaciones guia UFGS (USACE/NAVFAC), la norma 29 CFR 1926 de OSHA, la parte 48 CFR 52 (clausulas FAR), todo de dominio publico estadounidense, y documentos de licitacion publicos de agencias publicas de EE. UU. Se reservaron para evaluacion 9 documentos de agencia, el 15 % de las secciones OSHA, el 15 % de las secciones UFGS y las clausulas FAR. No se documento uso de RLHF ni DPO.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de pasajes.
- Recuperacion de fragmentos relevantes en manuales de proyecto, especificaciones, adendas, contratos y normativa.
- Busqueda por palabras clave cortas (de 2 a 8 palabras) ademas de busqueda por frase completa.
- Recuperacion a partir de titulos de seccion o clausula reales.
- Integracion directa en pipelines RAG y en motores de busqueda vectorial.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda en manuales de proyecto: indexar los manuales y adendas de una obra y recuperar el pasaje exacto ante una consulta tecnica, aprovechando la mejora de nDCG@10 de 0,7588 a 0,862 respecto al modelo base.
- RAG sobre normativa: construir un asistente que responda citando secciones de OSHA 1926, UFGS o clausulas FAR, con nDCG@10 de 0,9108 en el conjunto de evaluacion de normativa.
- Revision de contratos y clausulas: localizar clausulas de daños liquidados, plazos o penalizaciones mediante busquedas por palabras clave, donde el modelo alcanza 0,7839 frente a 0,6786 del base.
- Navegacion por indice de especificaciones: usar titulos de seccion como consulta para saltar al contenido de esa seccion, con nDCG@10 de 0,7066.
- Deduplicacion y agrupacion de pasajes similares entre documentos de licitacion de distintas agencias.
- Clasificacion y enrutado documental: usar los embeddings como entrada de un clasificador que asigne pasajes a secciones CSI MasterFormat, combinable con el modelo masterformat-classifier del mismo autor.
- Motor de busqueda interno para equipos de obra: desplegado con TEI o sentence-transformers sobre CPU, dado el reducido tamano del modelo.

## Benchmarks y rendimiento

Resultados de nDCG@10 sobre pasajes reservados (nada de lo evaluado estuvo en entrenamiento), comparados con el modelo base y con all-MiniLM-L6-v2:

| Test | Descripcion | bge-base-en-v1.5 | construction-embed-base | all-MiniLM-L6-v2 |
|---|---|---|---|---|
| Project documents | 599 consultas sobre 5.864 pasajes de 9 manuales y adendas de agencia | 0,7588 | 0,862 | 0,642 |
| Regulations and specs | 300 consultas sobre secciones OSHA 1926, UFGS y FAR reservadas | 0,8736 | 0,9108 | 0,8353 |
| Keyword searches | Busquedas de 2 a 8 palabras sobre los mismos 5.864 pasajes | 0,6786 | 0,7839 | no evaluado |
| Section titles | 108 titulos reales de seccion y clausula como consultas | 0,6498 | 0,7066 | 0,638 |
| SciFact (ciencia general) | Fuera de construccion; coste del fine-tune | 0,7367 | 0,7268 | 0,6451 |

En documentos de proyecto, recall@10 paso de 0,9098 a 0,9699. El autor advierte que las consultas de los dos primeros tests fueron generadas por un LLM (Qwen3.5-4B) del mismo modo que las de entrenamiento, lo que favorece el estilo de consulta del fine-tune; el test de titulos de seccion, con titulos escritos por personas, muestra la misma tendencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (modelo de 110 M de parametros, unos 420 MB de pesos); en CPU funciona sin GPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede servir para lotes pequenos.
- Cabe en cualquier GPU de consumo (GTX 1060 en adelante) y en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles, y exportacion a formatos de cuantizacion habituales para reducir memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | nDCG@10 (project docs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| construction-embed-base | 109,5 M | 256 tokens | 768 | 0,862 | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 tokens (modelo base) | 768 | 0,7588 | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens (tipico) | 384 | 0,642 | Apache 2.0 | Hugging Face |

Frente al modelo base, construction-embed-base mejora la recuperacion en dominio de construccion pero empeora ligeramente en ciencia general (SciFact: 0,7268 frente a 0,7367). all-MiniLM-L6-v2 es mas pequeno y rapido pero rinde claramente peor en estos corpus. No se dispone de comparacion con otros modelos especializados en construccion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y se entreno exclusivamente con documentos estadounidenses; su rendimiento en normativa o documentacion de otros paises no esta validado.
- Longitud maxima de 256 tokens: los pasajes mas largos se truncan, lo que puede perder informacion en secciones extensas.
- Requiere anteponer la instruccion de consulta a las busquedas; omitirla degrada los resultados.
- Ligera perdida de rendimiento fuera del dominio de construccion (SciFact), por lo que no es adecuado como modelo de proposito general.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los sistemas RAG que lo usan siguen dependiendo del LLM generador para la respuesta final.
- Los tests de documentos de proyecto y normativa usan consultas generadas por LLM, lo que puede sobreestimar la mejora frente a consultas humanas reales.
- Sesgos: no documentados por el autor; al entrenarse con normativa y licitaciones publicas de EE. UU. puede reflejar sesgos de ese corpus.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.
- El repositorio no incluye el texto de los documentos de entrenamiento, solo los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-embed-base
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Version pequena: https://huggingface.co/constructelligence/construction-embed-small
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Clasificador MasterFormat: https://huggingface.co/constructelligence/masterformat-classifier
- Deteccion de riesgos en obra: https://huggingface.co/constructelligence/construction-site-safety-hazards
