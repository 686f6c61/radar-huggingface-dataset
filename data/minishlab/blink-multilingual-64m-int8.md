# minishlab/blink-multilingual-64M-int8

## Resumen

blink-multilingual-64M-int8 es la versión cuantizada a 8 bits del modelo de embeddings estáticos blink-multilingual-64M, desarrollado por Minish (minishlab). No es un modelo generativo: es un modelo de embeddings estáticos construido con la técnica model2vec, que destila un transformer grande (bge-m3) en una única tabla de embeddings de 250.000 × 256 entradas. El resultado son 64,0 millones de parámetros que en int8 ocupan aproximadamente 64 MB, es decir, cuatro veces menos que la versión en float32.

La relevancia de este modelo radica en su relación entre calidad y coste computacional. Al no tener parámetros activos ni capas de atención, la inferencia consiste en una búsqueda en tabla seguida de mean pooling, lo que lo hace varios órdenes de magnitud más rápido que un transformer de tamaño comparable. En la evaluación MMTEB (131 tareas) obtiene una media de 51,60, la más alta entre los modelos estáticos multilingües comparados, superando a modelos bastante más grandes como potion-multilingual-128M o bekko-static-embedding-v1 en su dimensión completa de 1024.

Soporta más de 100 idiomas y está pensado para tareas de similitud semántica, recuperación de información, clasificación y minería de bitextos, especialmente en escenarios donde el throughput y el consumo de memoria son críticos. La licencia MIT facilita su uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), tabla de embeddings con mean pooling |
| Parámetros totales | 64.000.000 |
| Parámetros activos | no aplica (modelo estático, sin parámetros activos) |
| Longitud de contexto | límite de 32.768 tokens para la evaluación; el modelo en sí no procesa secuencias, solo tokens individuales |
| Tipos de cuantización | int8 (esta versión); el modelo base está en float32 |
| Idiomas soportados | más de 100 (af, am, ar, as, ast, az, be, bg, bn, br, ca, ceb, ckb, co, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fil, fo, fr, fy, ga, gd, gl, gu, ha, haw, he, hi, hmn, hr, ht, hu, hy, id, ig, ilo, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lb, lo, lt, lv, mg, mi, min, mk, ml, mn, mr, ms, mt, my, ne, nl, no, ny, oc, or, pa, pap, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, tn, tr, tt, uk, ur, uz, vi, xh, yi, yo, zh, zu) |
| Licencia | MIT |
| Formato de pesos | safetensors (int8) |

## Arquitectura y entrenamiento

La arquitectura es la de un modelo estático de model2vec: una única tabla de embeddings de 250.000 entradas por 256 dimensiones, sin capas transformer, sin atención y sin parámetros activos. La codificación de una frase consiste en tokenizar el texto, buscar cada token en la tabla y aplicar mean pooling sobre los vectores resultantes, con embeddings normalizados en L2. Esta simplicidad estructural es la que explica su velocidad: no hay multiplicaciones matriciales por capa ni mecanismo de atención que escalar con la longitud de la secuencia.

El modelo se obtiene por destilación de un transformer de embeddings de mayor tamaño, en este caso bge-m3, sobre el dataset tokenlearn-c4-multilingual-bge-m3 y el dataset hotchpotch/bekko-embedding-v1-unsupervised. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si hubo fases de RLHF o DPO (no aplicables a un modelo de embeddings). La innovación principal es la propia técnica model2vec: comprimir un transformer de embeddings en una tabla estática conservando una fracción sustancial de su calidad, con la consiguiente reducción de latencia y memoria.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Recuperación de información (retrieval) multilingüe en más de 100 idiomas.
- Clasificación de textos por similitud con etiquetas o prototipos.
- Agrupamiento (clustering) de documentos por cercanía semántica.
- Minería de bitextos (bitext mining) para alineación de corpus paralelos.
- Reranking de pares de frases o documentos.
- Búsqueda semántica y deduplicación de contenidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No soporta visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en producción: indexar millones de documentos con embeddings de 256 dimensiones y responder consultas en milisegundos gracias a la inferencia por búsqueda en tabla, sin necesidad de GPU.
- Deduplicación de corpus multilingües: calcular embeddings de cada documento y agrupar los que superen un umbral de similitud coseno, con un coste de memoria de 64 MB por instancia del modelo.
- Filtrado y clasificación de contenidos en pipelines de datos: asignar categorías a textos comparando su embedding con los de prototipos por clase, útil en moderación o etiquetado a gran escala.
- Alineación de corpus paralelos para traducción automática: la minería de bitextos es una de las tareas donde el modelo destaca (57,03 en MMTEB, el mejor de la comparativa), lo que lo hace adecuado para construir datasets de entrenamiento bilingües.
- Recomendación basada en contenido: generar embeddings de ítems y usuarios para recuperar candidatos por similitud semántica en sistemas de recomendación con catálogos grandes.
- Búsqueda en aplicaciones móviles o edge: al ocupar 64 MB en int8 y no requerir GPU, puede desplegarse en dispositivos con recursos limitados para búsqueda local o sugerencias.
- Enrutamiento de consultas en asistentes conversacionales: clasificar la intención del usuario comparando su embedding con ejemplos representativos antes de derivar a un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados en MMTEB (Multilingual, v2), 131 tareas, todos los modelos evaluados a 256 dimensiones (mteb 2.27.1). Los datos corresponden al modelo float32; la model card indica que la versión int8 obtiene puntuaciones casi idénticas.

| Modelo | Media (task) | Media (type) | Bitext | Cls | Clust | InstrRerank | MultilabelCls | PairCls | Rerank | Retrieval | STS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **blink-multilingual-64M** | **51,60** | **45,11** | **57,03** | 52,11 | 39,67 | -1,33 | **17,47** | **73,47** | **52,61** | 47,52 | **67,47** |
| bekko-static-embedding-v1 | 48,37 | 41,64 | 37,30 | 50,41 | **39,84** | -1,79 | 14,32 | 72,60 | 50,78 | **47,62** | 63,72 |
| potion-multilingual-128M | 47,67 | 40,59 | 40,72 | **52,34** | 37,88 | -1,65 | 15,15 | 71,38 | 47,08 | 41,22 | 61,15 |
| static-similarity-mrl-multilingual-v1 | 46,88 | 41,06 | 48,50 | 47,98 | 34,46 | **-0,86** | 14,29 | 73,16 | 48,83 | 39,49 | 63,67 |
| *bekko-static-embedding-v1 (1024d)* | *50,18* | *43,15* | *43,68* | *52,40* | *40,03* | *-1,65* | *14,99* | *72,81* | *51,59* | *49,96* | *64,50* |

Número de tareas por tipo: Bitext 13, Cls 43, Clust 16, InstrRerank 3, MultilabelCls 5, PairCls 11, Rerank 6, Retrieval 18, STS 16. La model card menciona además evaluaciones en la parte no inglesa de MMTEB y en el benchmark HAKARI de retrieval, pero no se incluyen sus cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 64 MB para los pesos en int8; el consumo total depende del tamaño del lote y de los embeddings generados en memoria.
- GPU: no es necesaria. El modelo puede ejecutarse en CPU con latencia muy baja por su naturaleza de búsqueda en tabla.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: librería model2vec (Python) y model2vec-rs (Rust). Sentence Transformers no soporta pesos int8, por lo que para esa librería debe usarse la versión float32 blink-multilingual-64M.
- Latencia y throughput: la model card afirma que los modelos estáticos son varios órdenes de magnitud más rápidos que los transformers, pero no proporciona cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensiones | Contexto | Media MMTEB (256d) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| blink-multilingual-64M-int8 | 64M | 256 | 32.768 tokens (evaluación) | 51,60 | MIT | Hugging Face |
| bekko-static-embedding-v1 | no disponible | 1024 (truncado a 256 en la comparativa) | 32.768 tokens (evaluación) | 48,37 (50,18 a 1024d) | no disponible | Hugging Face |
| potion-multilingual-128M | 128M | 256 | 32.768 tokens (evaluación) | 47,67 | MIT (modelo de Minish) | Hugging Face |
| static-similarity-mrl-multilingual-v1 | no disponible | 1024 (truncado a 256 en la comparativa) | 32.768 tokens (evaluación) | 46,88 | no disponible | Hugging Face |

blink-multilingual-64M-int8 lidera la media global y destaca especialmente en minería de bitextos y STS, mientras que bekko le supera ligeramente en clustering y retrieval y potion-multilingual-128M en clasificación. La ventaja de blink es que consigue estos resultados con 64 MB de pesos en int8 frente a modelos de mayor tamaño o dimensión.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes. Solo genera embeddings.
- Al ser un modelo estático, pierde el contexto posicional y las interacciones entre tokens que capturan los transformers; el orden de las palabras y las negaciones pueden afectar menos de lo esperado a la similitud.
- La versión int8 solo es compatible con model2vec y model2vec-rs; Sentence Transformers no carga pesos int8, lo que obliga a usar la versión float32 en ese ecosistema.
- La model card no documenta sesgos específicos ni evalúa el rendimiento por idioma de forma individual; el rendimiento en idiomas de bajos recursos puede ser inferior al de los mayoritarios.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de similitudes engañosas en dominios muy especializados o con vocabulario fuera del corpus de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar las licencias de los datasets de entrenamiento citados (tokenlearn-c4-multilingual-bge-m3 y hotchpotch/bekko-embedding-v1-unsupervised) si se requiere trazabilidad completa.
- El límite de 32.768 tokens es el usado en la evaluación; el modelo no procesa secuencias largas como un transformer, sino que agrega tokens individualmente, por lo que documentos muy largos pueden diluir la señal semántica en el mean pooling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minishlab/blink-multilingual-64M-int8
- Modelo base float32: https://huggingface.co/minishlab/blink-multilingual-64M
- Sitio de Minish: https://minish.ai
- Repositorio model2vec (Python): https://github.com/MinishLab/model2vec
- Repositorio model2vec-rs (Rust): https://github.com/MinishLab/model2vec-rs
- Modelo potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- Modelo bekko-static-embedding-v1: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Modelo static-similarity-mrl-multilingual-v1: https://huggingface.co/sentence-transformers/static-similarity-mrl-multilingual-v1
- Dataset tokenlearn-c4-multilingual-bge-m3: https://huggingface.co/datasets/minishlab/tokenlearn-c4-multilingual-bge-m3
- Dataset hotchpotch/bekko-embedding-v1-unsupervised: https://huggingface.co/datasets/hotchpotch/bekko-embedding-v1-unsupervised
