# latincy/la_core_web_sm

## Resumen

`la_core_web_sm` es un pipeline de procesamiento de lenguaje natural para latin clasico y tardoantiguo distribuido como modelo de spaCy (version 0.4.1) y mantenido por el proyecto LatinCy, con Patrick J. Burns como autor principal. No es un modelo generativo: es un pipeline discriminativo de etiquetado por token que resuelve, en una sola pasada, segmentacion de oraciones, tokenizacion con separacion de encliticos, etiquetado POS, analisis morfologico, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas.

El modelo esta entrenado sobre LatinCy treebanks 0.4.0, una agregacion de los treebanks de Universal Dependencies para latin (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), los arboles de Harrington y LASLA, complementados con corpus de Common Crawl, Wikisource, Wikipedia en latin, Patrologia Latina y CAMENA, entre otros. Su relevancia actual radica en que cubre la cadena completa de analisis linguistico para una lengua de baja disponibilidad de recursos y lo hace con un paquete de 0,2 GB, lo que permite ejecutarlo en CPU en entornos de investigacion filologica sin infraestructura GPU.

La version 0.4.1 incorpora mejoras morfologicas (categorias `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`), nuevas relaciones de dependencia (`iobj`, `obl:agent`, `obl:arg`) y un lexico de nombres propios que corrige el etiquetado de nombres capitalizados al inicio de oracion y de nombres que el tagger clasificaba como `NOUN`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy con componentes estadisticos supervisados: `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher` y `ner` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; procesa documento integro por oraciones segmentadas, sin ventana de contexto de transformer |
| Tipos de cuantizacion | No aplica; el paquete se distribuye como wheel de Python |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Paquete de modelo de spaCy empaquetado como wheel de Python (`la_core_web_sm-0.4.1-py3-none-any.whl`); repo de 0,2 GB |
| Version | 0.4.1 |
| Compatibilidad spaCy | `>=3.8.11,<3.9.0` |
| Vectores estaticos | 0 claves, 0 vectores unicos (0 dimensiones) |
| Pipeline de Hugging Face | `token-classification` |
| Instalacion | `pip install la-core-web-sm` o desde el wheel del repositorio |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo ni un modelo de lenguaje: es un pipeline de spaCy que encadena componentes de etiquetado supervisado sobre representaciones contextuales de tipo `tok2vec` (codificador de tokens compartido). Sobre esa representacion se apoyan el `tagger` (XPOS), el `morphologizer` (rasgos UFeats), el `parser` (dependencias sintacticas) y el `ner`. Componentes auxiliares como `enclitic_splitter`, `token_fix`, `normer`, `uv_normalizer`, `harmonizer` y `remorpher` normalizan y corrigen tokenizacion, encliticos y etiquetas morfologicas, y `lookup_lemmatizer` complementa al `trainable_lemmatizer` con un diccionario de lemas. La segmentacion de oraciones la resuelve el componente `senter`, procedente del modelo independiente `la_senter`.

El entrenamiento se realizo sobre los LatinCy treebanks 0.4.0, que combinan los seis treebanks de Universal Dependencies para latin (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE), los arboles de Harrington del proyecto Perseids y el corpus LASLA. Para el reconocimiento de entidades se uso el dataset LatinCy NER, y para el vocabulario y la normalizacion se incorporaron Common Crawl latin (CC100), Latin Wikisource, Vicipaedia, The Latin Library, Patrologia Latina, CAMENA Neo-Latin Corpus, Tesserae Classical Latin, Perseus Digital Library, CSEL, digilibLT, Formulae-Litterae-Chartae, Epigraphic Database Heidelberg, Epistolae y el Patristic Text Archive. No se indica en la informacion disponible si hubo fases de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Segmentacion de oraciones.
- Tokenizacion con separacion de encliticos latinos (`-que`, `-ve`, `-ne`) y correccion de tokens.
- Etiquetado POS en los inventarios UPOS y XPOS.
- Analisis morfologico con rasgos UFeats, incluidas las categorias `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType` anadidas en la version 0.4.1.
- Lematizacion con doble componente: `trainable_lemmatizer` y `lookup_lemmatizer`.
- Analisis de dependencias sintacticas, con las relaciones `iobj`, `obl:agent` y `obl:arg` incorporadas en la version 0.4.1.
- Reconocimiento de entidades nombradas (NER).
- Normalizacion de variantes ortograficas y de formas uv/uv- (`uv_normalizer`, `normer`).
- Correccion de etiquetado de nombres propios capitalizados al inicio de oracion y de nombres que el tagger clasificaba como `NOUN`, mediante un lexico de nombres.
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling, de agente ni de atencion multimodal.

## Casos de uso

- Analisis morfosintactico de corpus clasicos en investigacion filologica: el pipeline devuelve POS, morfologia, lema y arbol de dependencias para texto latino, lo que permite consultas sintacticas sobre corpus como Perseus o PHI sin anotacion manual.
- Construccion de indices de lemas (concordancias y lematizadores) sobre ediciones digitales: la lematizacion combinada de trainable y lookup lemmatizer permite indexar textos latinos por lema, util para bibliotecas digitales y corpus como The Latin Library o Latin Wikisource.
- Reconocimiento de entidades en textos historicos y epigraficos: con un F-score NER de 0,8986, es adecuado para extraer antroponimos, toponimos y etiquetas en inscripciones (Epigraphic Database Heidelberg) o cartas medievales (Formulae-Litterae-Chartae, Epistolae).
- Procesamiento de latin tardoantiguo y patristico: el entrenamiento incluye CSEL, Patrologia Latina y el Patristic Text Archive, por lo que el modelo cubre de forma directa la morfologia y sintaxis de estos registros.
- Normalizacion y tokenizacion de encliticos en pipelines de edicion critica: el `enclitic_splitter` resuelve la segmentacion de formas encliticas, un paso previo necesario para cualquier analisis morfologico automatizado en latin.
- Analisis sintactico para estudios de orden de palabras y estilo: el parser proporciona dependencias etiquetadas que permiten estudios cuantitativos de latinizacion de constituyentes en corpus comparables.
- Servicio de anotacion en CPU para proyectos con presupuesto limitado: al ocupar 0,2 GB y no requerir GPU, se puede desplegar en servidores modestos o en entornos de investigacion individual.
- Extraccion de lemas para diccionarios y glosarios especializados: la combinacion de normalizacion ortografica y lematizacion es util en textos medievales con vacilacion formal.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (revision 0.4.1; `verified: false` en todas las metricas).

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8999 |
| NER | Recall | 0,8973 |
| NER | F-Score | 0,8986 |
| TAG | XPOS Accuracy | 0,9544 |
| POS | UPOS Accuracy | 0,9592 |
| MORPH | UFeats Accuracy | 0,8910 |
| LEMMA | Lemma Accuracy | 0,9673 |
| UNLABELED_DEPENDENCIES | UAS | 0,7957 |
| LABELED_DEPENDENCIES | LAS | 0,7286 |
| SENTS | Sentences F-Score | 0,9302 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el pipeline se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. El modelo no aprovecha aceleracion GPU de forma especifica al ser un pipeline de spaCy sobre `tok2vec`.
- Cabida en GPU de consumo: irrelevante, ya que no necesita GPU; el repo ocupa 0,2 GB en disco.
- Opciones de despliegue: instalacion via PyPI (`pip install la-core-web-sm`) o wheel del repositorio de Hugging Face; carga posterior con `spacy.load("la_core_web_sm")`. Compatible unicamente con spaCy `>=3.8.11,<3.9.0`. Tambien es descargable como artefacto de Hugging Face con `token-classification` como pipeline declarado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks declarados |
|---|---|---|---|---|---|
| `latincy/la_core_web_sm` (v0.4.1) | No disponible | No aplica | MIT | Hugging Face y PyPI (`la-core-web-sm`) | POS 0,9592; LAS 0,7286; NER F1 0,8986 |
| `latincy/la_core_web_lg` | No disponible | No aplica | No disponible en la informacion suministrada | Disponible, segun la nomenclatura del proyecto | No disponible en la informacion suministrada |
| `latincy/la_senter` | No disponible | No aplica | No disponible en la informacion suministrada | Hugging Face (`latincy/la_senter`), usado por este pipeline | No disponible en la informacion suministrada |
| spaCy `la_core_news_lg` | No disponible | No aplica | MIT (segun el catalogo de spaCy) | Distribuido por spaCy como modelo de latin | No disponible en la informacion suministrada |

No se dispone de metricas comparativas verificadas entre estos modelos en la informacion suministrada; cualquier comparacion directa de rendimiento debe realizarse ejecutando ambos pipelines sobre el mismo corpus.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado, no generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni dialogos.
- Los benchmarks declarados no estan verificados (`verified: false`), por lo que las cifras deben tomarse como autoinformadas.
- UFEAts Accuracy de 0,8910 y LAS de 0,7286 sugieren margen de error considerable en morfologia fina y en dependencias etiquetadas; el parser es el componente mas debil del pipeline.
- El modelo cubre exclusivamente latin y esta sesgado hacia los generos representados en los treebanks de entrenamiento (prosa clasica, tardoantigua, medieval, patristica). Puede degradarse en latin renacentista, neolatino muy alejado de los corpus CAMENA, poesia arcaica o latin vulgar.
- Las fuentes de Common Crawl introducen ruido ortografico y moderADO sesgo hacia ortografias normalizadas modernas; las variantes ortograficas poco documentadas pueden quedar mal normalizadas.
- Mitigaciones de encliticos y normalizacion son heuristicas en parte: errores en `enclitic_splitter` o en `normer` se propagan a los componentes supervisados posteriores.
- La licencia MIT es permisiva y permite uso comercial, con la obligacion de conservar el aviso de copyright; no se indica ninguna restriccion adicional en la informacion suministrada.
- Existen riesgos de propagacion de errores en documentos con texto heterogeneo (mezcla de latin con lenguas vernaculas o ediciones con aparato critico).
- El modelo no genera embeddings semanticos; no dispone de vectores estaticos (0 claves, 0 dimensiones).
- La limitacion de compatibilidad con spaCy `>=3.8.11,<3.9.0` obliga a fijar version en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/latincy/la_core_web_sm
- Instalacion del wheel: https://huggingface.co/latincy/la_core_web_sm/resolve/main/la_core_web_sm-0.4.1-py3-none-any.whl
- Autor principal: https://diyclassics.github.io/
- LatinCy NER: https://github.com/latincy/latincy-ner
- Modelo `la_senter`: https://huggingface.co/latincy/la_senter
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
- Vicipaedia: https://dumps.wikimedia.org/lawiki/
- The Latin Library: https://github.com/cltk/lat_text_latin_library
- Patrologia Latina: https://github.com/OpenGreekAndLatin/patrologia_latina-dev
- CAMENA Neo-Latin Corpus: https://github.com/nevenjovanovic/camena-neolatinlit
- Tesserae Classical Latin: https://github.com/cltk/lat_text_tesserae
- Perseus Digital Library Latin: https://github.com/PerseusDL/canonical-latinLit
- CSEL: https://github.com/OpenGreekAndLatin/csel-dev
- digilibLT: https://github.com/lascivaroma/digiliblt
- Formulae-Litterae-Chartae: https://github.com/Formulae-Litterae-Chartae/formulae-open
- Epigraphic Database Heidelberg: https://github.com/epigraphic-database-heidelberg/data
- Epistolae: https://github.com/ccnmtl/epistolae-hugo
- Patristic Text Archive: https://github.com/PatristicTextArchive/pta_data
- Imagen de portada, Gesner, "De cato seu fele" (1541): https://archive.org/details/BIUSante_pharma_res000050x01x02/page/n391/mode/1up
