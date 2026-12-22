# minimodels-ai/Total-Recall-Dual-16B

## Resumen

`minimodels-ai/Total-Recall-Dual-16B` es un modelo de recuperación de texto densa (dense retrieval) de tipo dual-tower, desarrollado por minimodels-ai y publicado bajo el identificador de versión `v6.2-dual-8192d-zscore-gated`. Combina dos backbones de embeddings de aproximadamente 8B de parámetros cada uno —`Total-Recall-8B` (adaptado de `nvidia/Nemotron-3-Embed-8B-BF16`) y `Octen/Octen-Embedding-8B`— mediante una compuerta de fusión calibrada con z-scores, y produce un embedding final de 8192 dimensiones.

El modelo está diseñado para tareas de búsqueda semántica y recuperación de pasajes en contextos de código, finanzas, legislación y multilingüismo (18 idiomas). Su relevancia actual radica en que encabeza la clasificación pública de RTEB(v1) con un `btScore` de 1628.322061 y un `nDCG@10` medio de 0.77107 en las 17 tareas evaluadas, superando a alternativas como `mongodb/voyage-4-large` por +21.54 puntos Elo.

Se publica con licencia `openmdw-1.1`, en formato compatible con `sentence-transformers`, y está pensado para su despliegue vía la librería `sentence-transformers` o endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-tower (dos backbones transformer bidireccionales) con compuerta de fusión z-score |
| Parametros totales | 15.519.978.496 (~15.52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (torre 1) / 18480 (torre 2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, bn, de, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh (18 idiomas) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (compatible con sentence-transformers); `dual_2tower_v62_gate.pt`, `config_dual.json` |

Dimensiones adicionales relevantes: dimensión de embedding de salida 8192, función de similitud coseno, modalidad solo texto (`vision_tensors = 0`).

## Arquitectura y entrenamiento

El modelo implementa una arquitectura dual-tower en la que cada torre produce un embedding independiente de 4096 dimensiones y la salida final se obtiene concatenando ambas representaciones tras un proceso de centrado por media y normalización L2 por torre (`l2_center_norm`), seguido de una fusión con z-score gate almacenada en `dual_2tower_v62_gate.pt` (≈1.4 MB). La torre 1 es `Total-Recall-8B`, con capas L0–L17 congeladas del checkpoint original y L18–L33 adaptadas mediante LoRA fusionado, con pooling bidireccional y `max_len=4096`. La torre 2 es `Octen-Embedding-8B` sin modificar, con `max_len=18480`.

El entrenamiento de la torre 1 se realizó sobre 20.625 consultas reales de usuarios con 4 negativos duros por consulta (filtro de positividad 0.95), aplicando descontaminación por hash tanto de consultas como de pasajes frente a todos los splits públicos de RTEB(v1). La selección de checkpoint se hizo exclusivamente en conjunto de desarrollo, sin ajuste sobre test. La compuerta de fusión incorpora parámetros `beta1, beta2, a1, a2, temp, w_min` y medias por torre (`mu1_q, mu1_d, mu2_q, mu2_d`) que permiten recalibrar la contribución de cada torre según la consulta y el documento.

## Capacidades

- Generación de embeddings densos de texto para similitud semántica y recuperación.
- Recuperación de pasajes en 18 idiomas, con evaluación específica en `MIRACLRetrievalHardNegatives`.
- Recuperación especializada en dominios de código (`HumanEvalRetrieval`, `MBPPRetrieval`, `AppsRetrieval`, `DS1000Retrieval`, `SWEbenchCodeRetrieval`).
- Recuperación en dominios financieros (`FinQARetrieval`, `FinanceBenchRetrieval`, `HC3FinanceRetrieval`, `WikiSQLRetrieval`).
- Recuperación legal (`AILACasedocs`, `AILAStatutes`, `LegalQuAD`, `LegalSummarization`).
- Recuperación conversacional y biomédica (`ChatDoctorRetrieval`, `CUREv1`, `FreshStackRetrieval`).
- Compatibilidad con la librería `sentence-transformers` y con endpoints compatibles.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un generador.
- No dispone de visión ni audio (`vision_tensors = 0`).

## Casos de uso

- Búsqueda semántica en bases de código: el modelo puede indexar fragmentos de código y recuperar los más relevantes para una consulta en lenguaje natural, con resultados de `nDCG@10` de 1.00000 en `HumanEvalRetrieval` y 0.95242 en `MBPPRetrieval`, lo que lo hace adecuado para asistentes de programación y sistemas de documentación técnica.
- Recuperación aumentada en pipelines de atención al cliente: con embeddings de 8192 dimensiones y soporte multilingüe en 18 idiomas, puede alimentar un sistema RAG que recupere respuestas de una base de conocimiento para consultas en distintos idiomas.
- Búsqueda en documentación legal: los resultados en `AILAStatutes` (0.82087) y `LegalQuAD` (0.78507) lo hacen apto para sistemas de consulta de normativa y jurisprudencia.
- Recuperación financiera y de informes: los valores de `FinanceBenchRetrieval` (0.95681) y `FinQARetrieval` (0.88647) permiten usarlo en sistemas de búsqueda sobre informes contables y documentación regulatoria.
- Búsqueda en conversaciones médicas: `ChatDoctorRetrieval` (0.77909) y `CUREv1` (0.67576) lo sitúan como opción para indexar y recuperar respuestas de dominios clínicos.
- Búsqueda multilingüe en corpus mixtos: el desglose por idioma en `MIRACLRetrievalHardNegatives` (por ejemplo, 0.87940 en telugu, 0.84918 en yoruba, 0.83296 en tailandés) lo hace útil para sistemas de recuperación en mercados con varios idiomas.
- Deduplicación y agrupamiento semántico de documentos: la similitud coseno sobre embeddings de 8192 dimensiones permite agrupar pasajes cercanos en pipelines de curación de datos.

## Benchmarks y rendimiento

Resultados oficiales en RTEB(v1) (17/17 tareas públicas, `mteb 2.28.12`):

| Rank | Modelo | btScore | Margen vs. nuestro | Victorias pairwise |
|---:|---|---:|---:|---:|
| #1 | minimodels-ai/Total-Recall-Dual-16B | 1628.322061 | — | 2842.5 |
| #2 | mongodb/voyage-4-large (embed_dim=2048, evolved_prompts=True) | 1606.785073 | +21.54 Elo | 2812.5 |
| #3 | nvidia/Nemotron-3-Embed-8B-BF16 | ~1601.11 | +27+ Elo | no disponible |

Puntuaciones por tarea (`nDCG@10`):

| Tarea | Score |
|---|---:|
| AILACasedocs | 0.56082 |
| AILAStatutes | 0.82087 |
| AppsRetrieval | 0.95692 |
| CUREv1 (33 entradas) | 0.67576 |
| ChatDoctorRetrieval | 0.77909 |
| DS1000Retrieval | 0.75528 |
| FinQARetrieval | 0.88647 |
| FinanceBenchRetrieval | 0.95681 |
| FreshStackRetrieval | 0.57457 |
| HC3FinanceRetrieval | 0.80574 |
| HumanEvalRetrieval | 1.00000 |
| LegalQuAD | 0.78507 |
| LegalSummarization | 0.77466 |
| MBPPRetrieval | 0.95242 |
| MIRACLRetrievalHardNegatives (18 idiomas) | 0.72085 |
| SWEbenchCodeRetrieval | 0.10853 |
| WikiSQLRetrieval | 0.99441 |
| Media (17/17) | 0.77107 |

Desglose de `MIRACLRetrievalHardNegatives` por idioma:

| Idioma | Score | Idioma | Score |
|---|---:|---|---:|
| ar | 0.79944 | ja | 0.76488 |
| bn | 0.81954 | ko | 0.71575 |
| de | 0.62671 | ru | 0.74416 |
| en | 0.61151 | sw | 0.78991 |
| es | 0.58623 | te | 0.87940 |
| fa | 0.63861 | th | 0.83296 |
| fi | 0.80836 | yo | 0.84918 |
| fr | 0.59547 | zh | 0.67562 |
| hi | 0.67367 | id | 0.56391 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo dual-tower de ~15.52B parámetros en BF16 requiere aproximadamente 31 GB solo para pesos, más activaciones y buffers de atención.
- GPU recomendadas: no disponible explícitamente; por tamaño, serían necesarias GPU de clase A100 40/80 GB, H100 o similares para ejecutar ambas torres en BF16 sin cuantizar.
- Cabe en consumer GPU: no disponible. Con cuantización a 8 bits o 4 bits podría reducirse el requisito, pero no se han publicado datos de cuantización para este modelo.
- Opciones de despliegue: `sentence-transformers` (librería declarada), endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión embedding | Licencia | Rendimiento RTEB(v1) |
|---|---|---|---|---|---|
| minimodels-ai/Total-Recall-Dual-16B | ~15.52B | 4096 / 18480 | 8192 | openmdw-1.1 | btScore 1628.32; media 0.77107 |
| mongodb/voyage-4-large | no disponible | no disponible | 2048 | no disponible | btScore 1606.79 |
| nvidia/Nemotron-3-Embed-8B-BF16 | no disponible | no disponible | no disponible | no disponible | btScore ~1601.11 |
| Octen/Octen-Embedding-8B | 7,567,295,488 | 18480 | 4096 | no disponible | no disponible como modelo aislado |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto; el riesgo se traslada al sistema que consuma sus representaciones.
- Limitaciones de contexto: la torre 1 tiene `max_len=4096`, por lo que pasajes más largos se truncan en esa torre aunque la torre 2 admita hasta 18480.
- Rendimiento desigual por tarea: `SWEbenchCodeRetrieval` obtiene 0.10853, muy por debajo del resto, lo que sugiere que la recuperación sobre tareas complejas de ingeniería de software no es su punto fuerte.
- Dependencia de la compuerta de fusión: el rendimiento depende de los parámetros calibrados en `dual_2tower_v62_gate.pt`; cambios en la distribución de consultas podrían degradar la fusión si no se recalibra.
- Restricciones de licencia: `openmdw-1.1` (https://openmdw.ai/); deben revisarse los términos concretos antes de uso comercial en producción.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0) y tamaño de repo reportado como 0.0 GB, lo que puede indicar que los pesos no están subidos o son referenciados externamente; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.
- No se han publicado datos de cuantización, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/Total-Recall-Dual-16B
- Torre 1: https://huggingface.co/minimodels-ai/Total-Recall-8B
- Torre 2: https://huggingface.co/Octen/Octen-Embedding-8B
- Backbone original de la torre 1: `nvidia/Nemotron-3-Embed-8B-BF16` (referenciado en la model card; no se proporciona URL directa)
- Licencia: https://openmdw.ai/
- Resultados MTEB/RTEB: incluidos en el repositorio bajo `results/minimodels-ai__Total-Recall-Dual-16B/v6.2-dual-8192d-zscore-gated/`
