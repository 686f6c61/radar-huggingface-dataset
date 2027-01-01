# latincy/la_core_web_lg

## Resumen

`la_core_web_lg` es un pipeline de procesamiento de lenguaje natural para latin, desarrollado por Patrick J. Burns dentro del proyecto LatinCy y empaquetado para la libreria spaCy (version 0.4.1, compatible con spaCy >=3.8.11,<3.9.0). No es un modelo generativo: es un pipeline LSTM de etiquetado de tokens que resuelve, en una sola pasada, segmentacion de frases, tokenizacion con separacion de encliticos, analisis morfologico, lematizacion, etiquetado POS, parsing de dependencias y reconocimiento de entidades nombradas.

El modelo se entrena sobre los treebanks de LatinCy 0.4.0, que agregan los treebanks latin de Universal Dependencies (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), los arboles de Harrington del proyecto Perseids y el corpus LASLA, junto con recursos lexicos y vectores preentrenados. Su relevancia actual radica en que cubre una lengua historica con morfologia rica y sin recursos comerciales comparables, ofreciendo un rendimiento declarado de 0,9398 F1 en NER y 0,9693 de exactitud en lematizacion.

El repositorio ocupa 3,0 GB e incluye 200.000 vectores unicos de 300 dimensiones. La licencia es MIT y el modelo registra 37.956 descargas y 2 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline estadistico de spaCy: tok2vec (LSTM) con componentes entrenables (tagger, morphologizer, trainable_lemmatizer, parser, ner) y componentes basados en reglas y lexicos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos completos en fragmentos; sin ventana de contexto autoregresiva) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos cuantizados; el paquete se instala como wheel de spaCy) |
| Idiomas soportados | Latin (codigo `la`) |
| Licencia | MIT |
| Formato de pesos | Wheel de spaCy (`la_core_web_lg-0.4.1-py3-none-any.whl`), distribuido tambien via PyPI como `la-core-web-lg`; vectores en el formato de spaCy |

Detalles adicionales del pipeline:

| Componente | Descripcion |
|---|---|
| Pipeline por defecto | `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher`, `ner` |
| Vectores | 200.000 vectores unicos de 300 dimensiones |
| Version | 0.4.1 |
| Requisito de spaCy | >=3.8.11,<3.9.0 |
| Tamano del repositorio | 3,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de los pipelines `core_web_lg` de spaCy: un codificador `tok2vec` basado en redes LSTM convolucionales que genera representaciones contextuales por token, sobre las que se apilan cabeceras de clasificacion para POS, morfologia, lematizacion y dependencias, y una cabecera de tipo CNN/transformer para NER. A esto se suman componentes deterministas especificos del latin: `enclitic_splitter` para separar encliticos (`-que`, `-ve`, `-ne`), `normer` y `uv_normalizer` para normalizar variantes ortograficas y unificar la representacion de `u`/`v`, `token_fix` para corregir tokenizaciones problematicas y `harmonizer`/`remorpher` para armonizar etiquetas y morfologia entre treebanks con convenciones distintas.

El entrenamiento se realizo sobre LatinCy treebanks 0.4.0, que integran los treebanks latin de Universal Dependencies (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), los arboles de Harrington (Perseids) y LASLA, con anotacion adicional del proyecto LatinCy NER. Los vectores preentrenados provienen de `la_vectors_floret_lg` y el segmentador de frases de `la_senter`. La version 0.4.1 sustituye a la 3.9.8 e incorpora nueva morfologia (`PronType`, `Degree`, `NumType`, `Polarity`, `AdvType`) y nuevas relaciones de dependencia (`iobj`, `obl:agent`, `obl:arg`), ademas de un lexico de nombres propios para corregir etiquetados erroneos de `PROPN` como `NOUN`. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de modelo supervisado.

## Capacidades

- Segmentacion de frases en texto latin (`senter`, F-score declarado de 0,9302).
- Tokenizacion adaptada al latin, con separacion de encliticos.
- Etiquetado POS con inventario UPOS (exactitud declarada de 0,9661) y XPOS (0,9617).
- Analisis morfologico con rasgos UFeats (exactitud declarada de 0,9146), incluyendo `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`.
- Lematizacion combinada entrenable y por diccionario (exactitud declarada de 0,9693).
- Parsing de dependencias con UAS de 0,8196 y LAS de 0,7561, incluyendo relaciones `iobj`, `obl:agent` y `obl:arg`.
- Reconocimiento de entidades nombradas (precision 0,9338, recall 0,9458, F1 0,9398).
- Normalizacion ortografica (`normer`, `uv_normalizer`) para variantes de `u`/`v` y otras formas.
- Extraccion de vectores de 300 dimensiones para 200.000 entradas.
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agente ni vision.

## Casos de uso

- Anotacion automatica de corpus latin: el pipeline aplica en una sola pasada tokenizacion, POS, morfologia, lema y dependencias, lo que permite procesar grandes colecciones (Patrologia Latina, Perseus, CAMENA) para construir corpus anotados o preanotar materiales que luego se revisan manualmente.
- Busqueda linguistica y concordancias: con lematizacion (0,9693 de exactitud) y morfologia (0,9146), se pueden indexar textos y permitir busquedas por lema, caso, numero o grado, utiles en plataformas de humanidades digitales.
- Analisis de dependencias para estudios de sintaxis: el parser con UAS 0,8196 y LAS 0,7561 permite extraer arboles sintacticos para investigacion sobre orden de palabras, estructuras de subordinacion o comparacion entre generos y autores.
- Reconocimiento de entidades en textos historicos: con F1 de 0,9398, es adecuado para extraer nombres de personas, lugares y organizaciones en ediciones de latin clasico, medieval y neolatino, y para enlazarlos con bases de datos prosopograficas.
- Ensenanza asistida de latin: integrado en una aplicacion educativa, el modelo puede ofrecer analisis gramatical automatico de cada palabra (lema, POS, morfologia) y de la estructura de la frase como apoyo a la lectura.
- Segmentacion y limpieza de ediciones digitalizadas: los componentes `senter`, `token_fix`, `normer` y `enclitic_splitter` permiten preparar textos procedentes de OCR o de ediciones con ortografia inconsistente antes de otras tareas de analisis.
- Preprocesamiento para modelos generativos o de traduccion: el pipeline puede enriquecer texto latin con anotaciones (lemas, POS, entidades) que se usen como caracteristicas de entrada en sistemas de traduccion o de alineacion de corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,9338 |
| NER | Recall | 0,9458 |
| NER | F-score | 0,9398 |
| TAG | Exactitud XPOS | 0,9617 |
| POS | Exactitud UPOS | 0,9661 |
| MORPH | Exactitud UFeats | 0,9146 |
| LEMMA | Exactitud | 0,9693 |
| Dependencias no etiquetadas | UAS | 0,8196 |
| Dependencias etiquetadas | LAS | 0,7561 |
| Segmentacion de frases | F-score | 0,9302 |

## Requisitos de hardware

- Inferencia en CPU: el pipeline es ligero en computo (spaCy con tok2vec LSTM); es viable en CPU para procesamiento por lotes, aunque el repositorio ocupa 3,0 GB principalmente por los vectores y el modelo.
- VRAM estimada: no disponible; spaCy puede ejecutarse sin GPU. Con GPU, el uso de memoria depende del lote y del tamano de los vectores (300 dimensiones), no de una cuantizacion especifica.
- GPU recomendadas: no hay requisitos especificos documentados. Cualquier GPU NVIDIA con CUDA y una version de spaCy con soporte GPU (`spacy[cuda]`) puede acelerar el procesamiento; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer si se usa aceleracion CUDA; tambien funciona en CPU.
- Opciones de despliegue: instalacion via pip (`pip install la-core-web-lg`) o wheel del repositorio; ejecucion con `spacy.load("la_core_web_lg")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un pipeline de spaCy.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El ecosistema LatinCy publica otras variantes del mismo pipeline (por ejemplo, modelos `sm` o `md`, y el modelo `la_senter`) y existen otros proyectos de NLP latin, pero no se incluyen cifras ni especificaciones de ellos en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `latincy/la_core_web_lg` | no disponible | no disponible | NER F1 0,9398; POS 0,9661; lema 0,9693 | MIT | Hugging Face y PyPI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de etiquetado de tokens, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben interpretarse como estimaciones.
- El rendimiento depende del dominio: el modelo se entrena con treebanks de latin clasico, tardio, medieval y neolatino, pero la cobertura y la calidad pueden variar entre generos, autores y periodos.
- La ortografia latin es variable (uso de `u`/`v`, `i`/`j`, abreviaturas medievales); aunque hay componentes de normalizacion, textos muy abreviados o con ediciones criticas pueden requerir revision.
- LAS de 0,7561 indica que el parsing etiquetado tiene margen de error apreciable; en tareas sensibles conviene validar con anotacion humana.
- La segmentacion de frases (F-score 0,9302) puede fallar en textos sin puntuacion moderna o con convenciones editoriales particulares.
- Sesgos: no hay analisis de sesgos publicado en la informacion disponible; el modelo refleja las convenciones de anotacion de los treebanks empleados y puede heredar sus sesgos (por ejemplo, de seleccion de autores y generos).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de etiquetados erroneos en entidades y dependencias, especialmente en tokens ambiguos o poco frecuentes.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las licencias de los corpus de origen si se redistribuyen datos derivados.
- Requiere una version concreta de spaCy (>=3.8.11,<3.9.0), lo que limita la actualizacion a versiones posteriores sin reentrenamiento o compatibilidad verificada.

## Enlaces

- Hugging Face: https://huggingface.co/latincy/la_core_web_lg
- Repositorio de LatinCy NER: https://github.com/latincy/latincy-ner
- Vectorizador `la_vectors_floret_lg`: https://huggingface.co/latincy/la_vectors_floret_lg
- Segmentador `la_senter`: https://huggingface.co/latincy/la_senter
- UD_Latin-CIRCSE: https://github.com/UniversalDependencies/UD_Latin-CIRCSE
- UD_Latin-ITTB: https://github.com/UniversalDependencies/UD_Latin-ITTB
- UD_Latin-LLCT: https://github.com/UniversalDependencies/UD_Latin-LLCT
- UD_Latin-Perseus: https://github.com/UniversalDependencies/UD_Latin-Perseus
- UD_Latin-PROIEL: https://github.com/UniversalDependencies/UD_Latin-PROIEL
- UD_Latin-UDante: https://github.com/UniversalDependencies/UD_Latin-UDante
- Harrington trees (Perseids): https://github.com/perseids-publications/harrington-trees
- LASLA: https://github.com/CIRCSE/LASLA
- CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- Latin Wikisource: https://dumps.wikimedia.org/lawikisource/
- Latin Wikipedia: https://dumps.wikimedia.org/lawiki/
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Patrologia Latina: https://github.com/OpenGreekAndLatin/patrologia_latina-dev
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- Corpus Scriptorum Ecclesiasticorum Latinorum: https://github.com/OpenGreekAndLatin/csel-dev
- digilibLT: https://github.com/lascivaroma/digiliblt
- Formulae-Litterae-Chartae: https://github.com/Formulae-Litterae-Chartae/formulae-open
- Epigraphic Database Heidelberg: https://github.com/epigraphic-database-heidelberg/data
- Epistolae: Medieval Women's Latin Letters: https://github.com/ccnmtl/epistolae-hugo
- Patristic Text Archive (PTA): https://github.com/PatristicTextArchive/pta_data
- Sitio del autor: https://diyclassics.github.io/
