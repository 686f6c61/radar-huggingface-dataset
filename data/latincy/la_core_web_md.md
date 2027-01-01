# latincy/la_core_web_md

## Resumen

`la_core_web_md` es un pipeline de procesamiento de lenguaje natural para latín construido sobre spaCy (versión 0.4.1 del modelo), desarrollado por Patrick J. Burns dentro del proyecto LatinCy. No es un modelo generativo, sino un pipeline completo de etiquetado y análisis lingüístico que cubre segmentación de oraciones, tokenización, etiquetado POS, análisis morfológico, lematización, análisis de dependencias y reconocimiento de entidades nombradas (NER).

El pipeline se entrenó sobre los treebanks de LatinCy 0.4.0, que combinan los treebanks de latín de Universal Dependencies (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), los árboles de Harrington y LASLA, complementados con corpus latinos adicionales como la Patrologia Latina, el corpus CAMENA de neolatín, la Epigraphic Database Heidelberg y la Wikisource latina.

Su relevancia radica en que ofrece un análisis lingüístico completo del latín (una lengua con morfología rica y orden de palabras libre) en un único pipeline instalable con `pip`, con licencia MIT y métricas públicas de precisión declaradas por el autor. El repositorio ocupa 0,7 GB e incluye 50.000 vectores únicos de 300 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (tok2vec + componentes estadísticos: senter, tagger, morphologizer, trainable_lemmatizer, parser, ner) |
| Parametros totales | No disponible (modelo de spaCy; el tamaño del repositorio es de 0,7 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento por documentos con segmentación de oraciones; ventana dependiente de la configuración de spaCy) |
| Tipos de cuantizacion | No aplica (pesos de spaCy, no cuantizables como LLM) |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Paquete de spaCy (wheel Python `la_core_web_md-0.4.1-py3-none-any.whl`; instalable vía PyPI como `la-core-web-md`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de spaCy versión `0.4.1`, compatible con spaCy `>=3.8.11,<3.9.0`. La tubería por defecto incluye los componentes `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher` y `ner`. Dispone de 50.000 vectores únicos de 300 dimensiones (vectores floret `la_vectors_floret_md`) y un componente de segmentación de oraciones (`la_senter`).

El entrenamiento se realizó sobre los LatinCy treebanks 0.4.0, que integran los treebanks UD de latín (CIRCSE, ITTB, LLCT, Perseus, PROIEL, UDante), los Harrington trees de Perseids y LASLA. Los datos léxicos y de vectores provienen de fuentes como CC100 Latin, Wikisource latina, Vicipaedia, The Latin Library, Patrologia Latina, CAMENA, Tesserae, Perseus Digital Library, CSEL, digilibLT, Formulae-Litterae-Chartae, la Epigraphic Database Heidelberg, Epistolae y el Patristic Text Archive. La versión 0.4.1 añade morfología con `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`, nuevas relaciones de dependencia (`iobj`, `obl:agent`, `obl:arg`) y una mejora en el etiquetado de nombres propios (`PROPN`) mediante una lista de nombres.

## Capacidades

- Segmentación de oraciones en latín (`senter`).
- Tokenización con separación de enclíticos (`enclitic_splitter`) y normalización de tokens.
- Etiquetado POS con conjuntos UPOS y XPOS (`tagger`).
- Análisis morfológico (rasgos UFeats) con `morphologizer`.
- Lematización mediante componente entrenable y diccionario de consulta.
- Análisis de dependencias sintácticas (`parser`) con etiquetas `iobj`, `obl:agent` y `obl:arg`.
- Reconocimiento de entidades nombradas (NER).
- Gestión específica de nombres propios en latín (nombres en posición inicial de oración o etiquetados como `NOUN`).
- Procesamiento de latín clásico, tardío, medieval, eclesiástico, epigráfico y neolatino gracias a la composición del corpus.

## Casos de uso

- Análisis filológico de textos clásicos: procesar corpus de autores latinos con `nlp = spacy.load("la_core_web_md")` para obtener lemas, morfología y dependencias sintácticas en un único paso, útil para indexación y búsqueda en bibliotecas digitales.
- Construcción de corpus anotados: generar anotaciones UPOS, XPOS, UFeats y dependencias sobre textos latinos no anotados previamente para proyectos de investigación lingüística.
- Reconocimiento de entidades en textos históricos: extraer nombres de personas, lugares y organismos en documentos medievales o eclesiásticos gracias al componente NER entrenado con datos de LatinCy NER.
- Preprocesamiento para traducción automática o modelos generativos: segmentar y lematizar texto latino antes de alimentar un LLM o un sistema de traducción, reduciendo el ruido morfológico.
- Digitalización de inscripciones y documentos epigráficos: aplicar el pipeline sobre corpus como la Epigraphic Database Heidelberg para normalizar y analizar inscripciones latinas.
- Enseñanza asistida de latín: integrar el análisis de dependencias y morfología en herramientas educativas que expliquen la estructura gramatical de una frase latina.
- Análisis de neolatín y textos científicos históricos: procesar corpus como CAMENA o la Patrologia Latina para estudios de historia de la ciencia y de la Iglesia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,9322 |
| NER | Recall | 0,9415 |
| NER | F Score | 0,9368 |
| TAG | XPOS Accuracy | 0,9603 |
| POS | UPOS Accuracy | 0,9645 |
| MORPH | UFeats Accuracy | 0,9069 |
| LEMMA | Lemma Accuracy | 0,9685 |
| UNLABELED_DEPENDENCIES | UAS | 0,8123 |
| LABELED_DEPENDENCIES | LAS | 0,7488 |
| SENTS | Sentences F-Score | 0,9302 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB y el pipeline es CPU-friendly, por lo que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no son necesarias; cualquier GPU con al menos unos pocos GB de VRAM puede acelerar la inferencia, pero el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: spaCy (`spacy.load("la_core_web_md")`), instalación vía PyPI (`pip install la-core-web-md`) o mediante wheel desde el repositorio de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, existirían otros pipelines de spaCy para latín o modelos de análisis lingüístico de otras lenguas, pero no se han incluido métricas ni especificaciones de ellos en los datos disponibles.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en latín (`la`); no cubre otras lenguas.
- Las métricas de benchmarks están declaradas por el autor y marcadas como `verified: false`; conviene reproducirlas en el dominio concreto antes de usarlas en producción.
- El UAS (0,8123) y el LAS (0,7488) son más bajos que las métricas de POS y lematización, lo que indica que el análisis de dependencias es la tarea con mayor margen de error.
- El rendimiento puede variar según el período y el género del latín (clásico, tardío, medieval, neolatín, epigráfico) debido a la heterogeneidad del corpus de entrenamiento.
- Aunque la licencia MIT permite uso comercial, debe verificarse el cumplimiento de las licencias de los corpus fuente utilizados en el entrenamiento (UD, Perseus, Patrologia Latina, etc.) para usos derivados.
- No es un modelo generativo: no produce texto, traducciones ni respuestas conversacionales; solo analiza texto latino existente.

## Enlaces

- Hugging Face: https://huggingface.co/latincy/la_core_web_md
- Autor: https://diyclassics.github.io/
- LatinCy NER: https://github.com/latincy/latincy-ner
- la_senter: https://huggingface.co/latincy/la_senter
- la_vectors_floret_md: https://huggingface.co/latincy/la_vectors_floret_md
- UD_Latin-CIRCSE: https://github.com/UniversalDependencies/UD_Latin-CIRCSE
- UD_Latin-ITTB: https://github.com/UniversalDependencies/UD_Latin-ITTB
- UD_Latin-LLCT: https://github.com/UniversalDependencies/UD_Latin-LLCT
- UD_Latin-Perseus: https://github.com/UniversalDependencies/UD_Latin-Perseus
- UD_Latin-PROIEL: https://github.com/UniversalDependencies/UD_Latin-PROIEL
- UD_Latin-UDante: https://github.com/UniversalDependencies/UD_Latin-UDante
- Harrington trees (Perseids): https://github.com/perseids-publications/harrington-trees
- LASLA: https://github.com/CIRCSE/LASLA
- CC100 Latin: https://huggingface.co/datasets/pstroe/cc100-latin
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Patrologia Latina: https://github.com/OpenGreekAndLatin/patrologia_latina-dev
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- CSEL: https://github.com/OpenGreekAndLatin/csel-dev
- digilibLT: https://github.com/lascivaroma/digiliblt
- Epigraphic Database Heidelberg: https://github.com/epigraphic-database-heidelberg/data
- Patristic Text Archive, Latin: https://github.com/PatristicTextArchive/pta_data
