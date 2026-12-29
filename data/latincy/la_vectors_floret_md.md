# latincy/la_vectors_floret_md

## Resumen

`la_vectors_floret_md` es un paquete de vectores de palabras (word embeddings) para latin clasico y neolatino, desarrollado por el proyecto LatinCy. Esta construido con Floret, una variante de fastText que sustituye el vocabulario completo por un esquema de hash sobre subpalabras (char n-grams), de modo que cualquier token recibe un vector y no existe el fenomeno de palabras fuera de vocabulario. El modelo trabaja con 300 dimensiones y 50.000 buckets de hash, la configuracion "medium" del proyecto, y se distribuye como wheel instalable dentro de spaCy.

Su relevancia actual es practica: el latin es una lengua con enorme riqueza morfologica (flexion nominal y verbal, alomorfos, variantes ortograficas con u/v e i/j), por lo que los embeddings de vocabulario cerrado fracasan ante formas no vistas. Floret resuelve ese problema con un coste de almacenamiento muy reducido, y los datos de evaluacion del autor lo sitúan al nivel de FastText en analogias con un paquete del orden de 0,6 GB.

El paquete se penso como componente de los pipelines LatinCy (`la_core_web_md`), aunque funciona de forma autonoma cargandolo con `spacy.load`. La version documentada en la model card es la 0.4.2, entrenada sobre el corpus LatinCy texts 0.4.0 (302,6 millones de tokens tras filtrado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de subpalabras basados en hash (Floret, algoritmo CBOW) |
| Parametros totales | No aplica (tabla de 50.000 buckets x 300 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vectores por token; ventana de entrenamiento de 10 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Paquete Python/wheel de spaCy (`la_vectors_floret_md-0.4.2-py3-none-any.whl`) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Dimensiones del vector | 300 |
| Buckets de hash | 50.000 |
| Version de spaCy requerida | `>=3.8.11,<3.9.0` |
| Tamano del repositorio | 0,6 GB |
| Descargas | 129 |
| Fecha de creacion | 2023-04-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

Floret es un algoritmo de embeddings de palabras derivado de fastText: representa cada palabra como la suma de los vectores de sus n-gramas de caracteres, proyectados mediante hashing a un numero fijo de buckets. En esta configuracion se usan 50.000 buckets y 300 dimensiones, con entrenamiento CBOW, min count 50, 15 epocas, ventana de contexto de 10 y longitud de n-grama de 5 (`floret 5`). Al no depender de un vocabulario cerrado, las formas raras, las flexionadas y las graphias inusuales obtienen una representacion derivada de sus subcadenas.

El corpus de entrenamiento es `latincy-texts` tag v0.4.0: 14.347.497 frases de entrada y 13.862.248 frases (302,6 millones de tokens) tras eliminar las particiones de desarrollo y test de los treebanks y lineas basura. Los textos de origen no se incluyen en el paquete. La composicion principal es CC100 Latin (6.507.840 frases, 45,4 %), Latin Wikisource (3.933.289, 27,4 %), Vicipaedia (972.336, 6,8 %), CAMENA Neo-Latin (736.400, 5,1 %), The Latin Library (650.082, 4,5 %), Tesserae Classical Latin (516.930, 3,6 %), Perseus (223.535, 1,6 %), digilibLT (200.786, 1,4 %), CSEL (193.334, 1,3 %), texto de treebank (148.788, 1,0 %), Patrologia Latina (125.333, 0,9 %) y Epigraphic Database Heidelberg (62.266, 0,4 %), ademas de otras fuentes no listadas en el extracto. No se documenta uso de RLHF, DPO ni ajuste supervisado: es un modelo de embeddings puramente no supervisado.

## Capacidades

- Similitud lexica y semantica entre palabras o documentos mediante `doc.similarity`.
- Representacion de cualquier token gracias al esquema de hash de subpalabras: no hay tokens fuera de vocabulario.
- Tolerancia a la variabilidad ortografica y morfologica del latin, incluidas formas flexionadas raras.
- Resolucion de analogias morfologicas y lexicas (evaluada con 1.793 analogias).
- Deteccion de terminos atipicos o "odd-one-out" en conjuntos de palabras (1.285 conjuntos evaluados).
- Integracion como componente vectorial en pipelines de spaCy, en particular `la_core_web_md`.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni function calling, no tiene modo de pensamiento, ni vision, ni audio.
- Uso plano (sin contexto): ofrece un vector por token sin desambiguacion contextual.

## Casos de uso

- Busqueda lexica en corpus latin: generacion de indices de similitud entre lemas y formas para recuperar pasajes relacionados a partir de una consulta en latin, usando la similitud coseno sobre los embeddings.
- Normalizacion y agrupacion de variantes ortograficas: las formas con `v`/`u` e `j`/`i` quedan cercanas en el espacio vectorial, lo que permite agrupar variantes de edicion antes de indexar o de aplicar reglas de lematizacion.
- Preprocesamiento para tareas de etiquetado: los vectores se usan como entrada de clasificadores de POS, NER o analisis morfologico cuando no se dispone de un transformer especifico para latin, aprovechando el soporte de subpalabras para formas no vistas.
- Anotacion de colecciones epigraficas y neolatinas: los corpus como EDH, CAMENA o Patrologia Latina contienen formas arcaicas y raras; el hash de subpalabras da vector a cada una sin descartar tokens.
- Analisis de proximidad tematica en humanidades digitales: comparar vocabularios de distintos autores, generos o periodos calculando la similitud media entre los vectores de sus terminos mas frecuentes.
- Componente de un pipeline LatinCy completo: al cargar `la_core_web_md` junto con estos vectores se obtienen analisis morfosintactico y reconocimiento de entidades con representaciones densas ligeras, sin necesidad de GPU.
- Filtrado y control de calidad de corpus: detectar lineas basura, tokens anomalos o textos con vocabulario incoherente mediante la distancia entre vectores y el vocabulario de referencia.

## Benchmarks y rendimiento

El autor publica resultados sobre el "LatinCy word-vector benchmark v0.2", un benchmark de desarrollo (no definitivo) con 1.793 analogias y 1.285 conjuntos odd-one-out, contabilizando todos los items sin filtro de resolubilidad. Se evaluan dos formas de ortografia: "folded" (v -> u, j -> i, como normaliza el tokenizador de LatinCy) y "as written" (ortografia sin cambios).

Comparativa entre metodos sobre ortografia folded:

| Modelo | Analogy Rank 1 | Analogy Rank 5 | Odd-One-Out |
|---|---|---|---|
| FastText CBOW-300-10 | 69,9 % | 82,0 % | 62,5 % |
| Floret lg 0.4.2 | 68,0 % | 81,5 % | 60,2 % |
| **Floret md 0.4.2 (este modelo)** | **67,7 %** | **80,7 %** | **58,7 %** |
| Word2Vec CBOW-300-10 | 45,3 % | 70,2 % | 70,4 % |
| GloVe 300 | 19,6 % | 38,5 % | 58,4 % |

Comparativa entre metodos sobre ortografia as written:

| Modelo | Analogy Rank 1 | Analogy Rank 5 | Odd-One-Out |
|---|---|---|---|
| Floret lg 0.4.2 | 65,4 % | 78,6 % | 57,2 % |
| **Floret md 0.4.2 (este modelo)** | **63,7 %** | **77,2 %** | **56,0 %** |
| FastText CBOW-300-10 | 55,3 % | 68,3 % | 47,4 % |
| Word2Vec CBOW-300-10 | 37,9 % | 58,8 % | 54,9 % |
| GloVe 300 | 17,2 % | 33,9 % | 44,6 % |

Dentro de la familia Floret, la configuracion medium frente a large:

| Vectores | Ortografia | Analogy Rank 1 | Analogy Rank 5 | Odd-One-Out |
|---|---|---|---|---|
| Floret lg 3.10 | folded | 67,4 % | 81,4 % | 57,3 % |
| Floret lg 0.4.2 | folded | 68,0 % | 81,5 % | 60,2 % |
| Floret md 3.10 | folded | 66,1 % | 79,9 % | 55,0 % |
| Floret md 0.4.2 | folded | 67,7 % | 80,7 % | 58,7 % |
| Floret lg 3.10 | as written | 68,4 % | 82,7 % | 58,1 % |
| Floret lg 0.4.2 | as written | 65,4 % | 78,6 % | 57,2 % |
| Floret md 3.10 | as written | 67,7 % | 81,3 % | 55,8 % |
| Floret md 0.4.2 | as written | 63,7 % | 77,2 % | 56,0 % |

Segun el autor, la version medium (50.000 buckets) sacrifica una pequena cantidad de precision a cambio de un tamano aproximadamente 4 veces menor que la version large (200.000 buckets). Los vectores fastText, word2vec y GloVe no se publican y solo tienen vector para palabras vistas al menos 50 veces.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un paquete de spaCy con vectores estaticos; no necesita GPU en ningun escenario.
- VRAM: no aplica. El consumo es de RAM del orden del tamano del paquete (~0,6 GB) al cargar los vectores y el pipeline.
- GPU recomendadas: ninguna. En caso de integrarlo en un pipeline spaCy con otros componentes, funciona igualmente en CPU.
- Cabe en cualquier maquina de consumo y tambien en entornos sin GPU, portatiles o contenedores de bajos recursos.
- Opciones de despliegue: spaCy (unico soportado oficialmente, `spacy>=3.8.11,<3.9.0`), instalacion mediante `pip install` del wheel alojado en Hugging Face. No hay conversion a GGUF ni soporte documentado de vLLM, llama.cpp, Ollama o TGI, porque no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una busqueda de vectores en tabla, la latencia por token es del orden de microsegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Dimensiones | Vocabulario / buckets | Analogias (folded, R1) | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Floret md 0.4.2 (este modelo) | 300 | 50.000 buckets | 67,7 % | MIT | Hugging Face + ESL | Cualquier token tiene vector |
| Floret lg 0.4.2 | 300 | 200.000 buckets | 68,0 % | MIT | LatinCy | ~4x mayor tamano, mejora marginal |
| FastText CBOW-300-10 | 300 | Vocabulario cerrado, min count 50 | 69,9 % | no disponible | No publicado por el autor | Solo palabras vistas >= 50 veces |
| Word2Vec CBOW-300-10 | 300 | Vocabulario cerrado | 45,3 % | no disponible | No publicado por el autor | Bueno en odd-one-out (70,4 %) |
| GloVe 300 | 300 | Vocabulario cerrado | 19,6 % | no disponible | No publicado por el autor | Rendimiento muy inferior en analogias |

## Limitaciones y advertencias

- No es un modelo contextual: cada token recibe un vector fijo independientemente de la frase, por lo que no desambigua homonimos ni sentidos por contexto.
- El espacio vectorial refleja los sesgos y desequilibrios de las fuentes de entrenamiento (mayor peso de CC100 y Wikisource frente a corpus epigraficos o tecnicos), de modo que dominios con poca representacion tendran vectores menos precisos.
- La ortografia "as written" obtiene resultados peores que la normalizada "folded": es recomendable normalizar v/u e i/j antes de calcular similitudes si se busca maxima precision.
- El benchmark v0.2 es de desarrollo y sus cifras pueden cambiar; no debe tratarse como una evaluacion definitiva ni compararse sin cautela con resultados de terceros.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las similitudes pueden producir asociaciones espurias entre palabras de grafia parecida por el efecto del hashing de subpalabras.
- Restricciones de licencia: el paquete se publica bajo MIT, pero parte del corpus de entrenamiento tiene licencias de origen concretas (digilibLT como CC BY-NC-SA 4.0, Tesserae bajo UB Public License 1.0 con permiso del proyecto, CC100 sin declaracion de titular de derechos de las paginas rastreadas). El uso del paquete es permisivo, pero la reutilizacion de los datos originales esta sujeta a esas condiciones; los textos de origen no se distribuyen con el paquete.
- Compatibilidad: requiere `spacy>=3.8.11,<3.9.0`; versiones fuera de ese rango pueden fallar al cargar el paquete.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni agentes, por lo que no es adecuado como sustituto de un LLM en tareas de generacion o dialogo.
- Cobertura linguistica limitada al latin; no se documenta rendimiento en otras lenguas.
- El modelo no declara benchmark fuera del propio del proyecto, y no hay informacion sobre evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latincy/la_vectors_floret_md
- Repositorio del proyecto LatinCy: https://github.com/latincy/latincy
- Paper citado en los tags (`arxiv:2305.04365`): https://arxiv.org/abs/2305.04365
- Dataset CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- Latin Wikisource: https://dumps.wikimedia.org/lawikisource/
- Vicipaedia (Wikipedia en latin): https://dumps.wikimedia.org/lawiki/
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- The Latin Library (sitio, pagina About): https://www.thelatinlibrary.com/about.html
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- digilibLT: https://github.com/lascivaroma/digiliblt
- Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL): https://github.com/OpenGreekAndLatin/csel-dev
- Patrologia Latina: https://github.com/OpenGreekAndLatin/patrologia_latina-dev
- Epigraphic Database Heidelberg: https://github.com/epigraphic-database-heidelberg/data
