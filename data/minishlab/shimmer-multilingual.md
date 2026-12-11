# minishlab/shimmer-multilingual

## Resumen

shimmer-multilingual es un modelo de recuperación dispersa (sparse retrieval) desarrollado por minishlab, pensado como sustituto directo de BM25 en más de 100 idiomas. Se construye a partir de los embeddings estáticos de minishlab/blink-multilingual-64M y emplea la librería model2vec para generar representaciones dispersas sobre un vocabulario de 250.000 tokens. No es un modelo generativo: su única función es producir vectores dispersos para indexar documentos y codificar consultas en tareas de búsqueda y recuperación de información.

La innovación principal es que los pesos de cada token forman parte del propio vocabulario del modelo, por lo que las representaciones pueden almacenarse como impactos en cualquier índice invertido sin necesidad de estadísticas del corpus ni de un índice externo. La representación de un documento depende únicamente de su texto. Esto lo convierte en una alternativa práctica a BM25 cuando la distribución del corpus cambia con frecuencia o cuando importa más la coincidencia semántica que la exacta.

El modelo ocupa unos 26 MB en disco (unos 34 MB contando tokenizer y README) y, según la model card, ronda los 3,0 millones de parámetros, aunque el recuento real de safetensors asciende a 6.290.565. Está publicado bajo licencia MIT y su relevancia actual radica en ofrecer recuperación multilingüe de alta velocidad (cientos de miles de documentos por segundo en indexación) sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos dispersos (model2vec, SparseStaticModel) |
| Parametros totales | 6.290.565 (según safetensors); la model card indica ~3,0M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos estáticos ligeros; no requiere cuantización para su uso habitual) |
| Idiomas soportados | más de 100 idiomas (af, am, ar, as, ast, az, be, bg, bn, br, ca, ceb, ckb, co, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fil, fo, fr, fy, ga, gd, gl, gu, ha, haw, he, hi, hmn, hr, ht, hu, hy, id, ig, ilo, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lb, lo, lt, lv, mg, mi, min, mk, ml, mn, mr, ms, mt, my, ne, nl, no, ny, oc, or, pa, pap, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, tn, tr, tt, uk, ur, uz, vi, xh, yi, yo, zh, zu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

shimmer-multilingual no es un transformer generativo, sino un modelo de embeddings estáticos dispersos derivado de blink-multilingual-64M. Cada documento se representa mediante un tokenizer y una búsqueda dispersa sobre un vocabulario de 250.000 tokens; las consultas se ponderan con una constante por token, lo que hace que la codificación de consultas sea directa (encoding-free). El resultado son matrices `scipy.sparse` que pueden almacenarse como impactos en un índice invertido convencional.

La model card no detalla el proceso de entrenamiento (número de tokens, composición del dataset ni si hubo ajuste fino con RLHF/DPO). Sí se indica que se construye a partir de los embeddings estáticos de blink-multilingual-64M y que funciona sin estadísticas externas del corpus: la representación de cada documento depende solo de su propio texto. La innovación técnica destacable es precisamente esa independencia del corpus, que permite sustituir BM25 sin recalcular IDF ni mantener un índice global.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) multilingüe en más de 100 idiomas.
- Indexación de documentos a alta velocidad: cientos de miles de documentos por segundo según la model card.
- Codificación de consultas sin encoding (ponderación por token constante).
- Representaciones almacenables como impactos en índices invertidos (compatibles con infraestructura tipo BM25).
- Sustituto directo de BM25 sin necesidad de estadísticas del corpus.
- Integración con Sentence Transformers mediante `SparseEncoder`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un modelo de embeddings para recuperación.

## Casos de uso

- Búsqueda documental multilingüe: indexar un corpus en decenas de idiomas con `encode_document` y recuperar con `encode_query`, aprovechando que las representaciones no dependen de estadísticas del corpus y funcionan aunque la distribución cambie.
- Sustitución de BM25 en motores de búsqueda existentes: al poder almacenar los pesos como impactos en un índice invertido, se puede reemplazar la puntuación BM25 sin rediseñar la infraestructura.
- Recuperación para pipelines RAG: generar representaciones dispersas de fragmentos de documentos para alimentar un recuperador léxico-semántico ligero antes de un reranker o de un LLM generador.
- Búsqueda en catálogos con vocabulario cambiante: útil cuando el corpus se actualiza con frecuencia y recalcular IDF resulta costoso, ya que la representación de cada documento es independiente.
- Filtrado y deduplicación de grandes volúmenes de texto: la velocidad de indexación (cientos de miles de documentos por segundo) permite procesar corpus masivos en poco tiempo.
- Recuperación en idiomas con tokenización deficiente en BM25 (por ejemplo, telugu, hindi o tailandés), donde el modelo ofrece cobertura multilingüe más robusta.
- Búsqueda semántica ligera en entornos con recursos limitados: con unos 26 MB en disco, puede desplegarse en CPU sin GPU.

## Benchmarks y rendimiento

Resultados de nDCG@10 aportados en la model card (todas las puntuaciones ×100):

| Dataset | Métrica | blink-multilingual-64M | BM25 | shimmer-multilingual |
|---|---|---:|---:|---:|
| MIRACL | nDCG@10 | 23,75 | 20,44 | 34,40 |
| NanoMIRACL | nDCG@10 | 65,41 | 52,32 | 66,21 |
| MNanoBEIR | nDCG@10 | 41,18 | 43,92 | 48,05 |
| MMTEB (Multilingual, v2.1) retrieval | nDCG@10 | 48,78 | 44,16 | 51,91 |
| RTEB (beta) | nDCG@10 | 27,62 | 36,80 | 38,63 |

Resultados por idioma en MIRACL (nDCG@10, corpus completo):

| Idioma | blink-multilingual-64M | BM25 | shimmer-multilingual |
|---|---:|---:|---:|
| ar | 21,23 | 25,69 | 32,45 |
| bn | 34,18 | 16,57 | 45,31 |
| de | 15,53 | 18,97 | 24,50 |
| en | 17,93 | 28,96 | 39,53 |
| es | 20,96 | 23,25 | 31,14 |
| fa | 20,30 | 22,09 | 27,27 |
| fi | 27,61 | 34,02 | 39,33 |
| fr | 16,54 | 17,91 | 26,31 |
| hi | 25,11 | 9,70 | 34,34 |
| id | 22,61 | 25,06 | 31,49 |
| ja | 22,89 | 18,17 | 35,78 |

La model card advierte de que el tokenizer de BM25 de MTEB no maneja bien algunos alfabetos (no produce términos para telugu e hindi y solo caracteres sueltos para tailandés), por lo que sus puntuaciones en esos idiomas son cercanas a cero.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo ocupa unos 26 MB en disco y funciona en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con suficiente memoria para el índice disperso sirve.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: librería `model2vec` con extra `sparse` (`pip install "model2vec[sparse]>=0.12.1"`), o Sentence Transformers mediante `SparseEncoder` con `trust_remote_code=True`.
- Latencia y throughput: la model card indica indexación de cientos de miles de documentos por segundo; la codificación de consultas es encoding-free.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| shimmer-multilingual | Sparse estático (model2vec) | 6.290.565 (safetensors) | más de 100 | MIT | Sustituto de BM25; nDCG@10 34,40 en MIRACL |
| BM25 (baseline MTEB) | Léxico estadístico | no aplica | depende del tokenizer | no aplica | Requiere estadísticas del corpus; 20,44 en MIRACL |
| blink-multilingual-64M | Denso estático | 64M (según nombre) | multilingüe | no disponible | Modelo base; 23,75 en MIRACL |
| shimmer (versión monolingüe) | Sparse estático (model2vec) | no disponible | inglés (según nombre) | MIT (según repositorio) | Versión no multilingüe del mismo enfoque |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas; solo representaciones para recuperación.
- No se han documentado sesgos específicos en la información disponible; al ser un modelo de recuperación, puede heredar sesgos de los datos con los que se construyó blink-multilingual-64M.
- Riesgo de recuperación deficiente en dominios muy especializados o con vocabulario fuera de su distribución, ya que no emplea estadísticas del corpus.
- La model card no detalla la longitud de contexto ni el comportamiento con documentos muy largos.
- Aunque cubre más de 100 idiomas, la calidad puede variar entre ellos; los resultados publicados por idioma se limitan a los disponibles en MIRACL.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base blink-multilingual-64M.
- El recuento de parámetros de safetensors (6.290.565) difiere del indicado en la model card (~3,0M); conviene tenerlo en cuenta al estimar recursos.
- La tokenización de BM25 en MTEB presenta problemas en algunos alfabetos, lo que afecta a la comparación justa con ese baseline.

## Enlaces

- Hugging Face: https://huggingface.co/minishlab/shimmer-multilingual
- Modelo base: https://huggingface.co/minishlab/blink-multilingual-64M
- Versión monolingüe: https://huggingface.co/minishlab/shimmer
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://github.com/huggingface/sentence-transformers
- HAKARI-Bench: https://github.com/hakari-bench/hakari-bench
