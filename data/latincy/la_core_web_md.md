# latincy/la_core_web_md

## Resumen

`la_core_web_md` es un pipeline de procesamiento del lenguaje natural para latin clasico y tardio desarrollado por Patrick J. Burns dentro del proyecto LatinCy, y distribuido como paquete de spaCy. Resuelve las tareas clasicas de anotacion linguistica sobre latin: segmentacion de oraciones, etiquetado posicional (POS/XPOS), analisis morfologico (UFeats), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas.

El modelo se apoya en un componente `tok2vec` con vectores de 50.000 entradas de 300 dimensiones y una tuberia de 14 componentes, incluyendo normalizadores propios para el latin (`enclitic_splitter`, `uv_normalizer`, `harmonizer`, `remorpher`) y lematizadores tanto entrenables como basados en tablas de consulta. Se entrena sobre treebanks de Universal Dependencies armonizados (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE) junto con datos del corpus LASLA.

Es relevante porque cubre un nicho con muy pocas alternativas mantenidas: el procesamiento linguistico del latin con metricas reproducibles por tarea, licencia MIT y una distribucion lista para produccion via `pip install la-core-web-md` (0.3.0 instala la version 3.9.8 del modelo). El repositorio ocupa 0,7 GB y registra 39.030 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (tarea `token-classification`): `tok2vec` + `senter` + `tagger` + `morphologizer` + lematizadores + `parser` + `ner`, con componentes de preprocesado especificos de latin |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del limite de procesamiento de texto de spaCy; no declarado por el autor) |
| Tipos de cuantizacion | no disponible (pesos de spaCy en formato de paquete/wheel, sin cuantizacion declarada) |
| Idiomas soportados | latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Wheel de Python (`la_core_web_md-3.9.8-py3-none-any.whl`) para spaCy; paquete PyPI `la-core-web-md` 0.3.0 |
| Version del modelo | 3.9.8 |
| Requisito de spaCy | >=3.8.11,<3.9.0 |
| Vectores | 50.000 vectores unicos de 300 dimensiones |
| Componentes de la tuberia | `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher`, `ner` |
| Tamano del repositorio | 0,7 GB |
| Descargas | 39.030 |
| Autor | Patrick J. Burns (LatinCy) |
| Colaboradores | Tim Geelhaar (anotacion y analisis de errores), Nora Bernhardt (NER), Vincent Koch (NER) |

## Arquitectura y entrenamiento

El modelo es un pipeline estadistico de spaCy, no un transformer generativo. La base es un `tok2vec` que produce representaciones contextuales con 50.000 vectores unicos de 300 dimensiones; sobre el se encadenan cabeceras especificas para cada tarea: `senter` para segmentacion de oraciones, `tagger` (XPOS), `morphologizer` (rasgos UFeats), `trainable_lemmatizer` junto con `lookup_lemmatizer` para lematizacion, `parser` para dependencias y `ner` para entidades nombradas. Ademas incorpora componentes propios del dominio latin: `enclitic_splitter` separator de encliticas, `token_fix` para equilibrado de parentesis y correccion de tokens, `normer` y `uv_normalizer` (normalizacion de u/v) y `harmonizer`/`remorpher` para armonizar etiquetas entre convenciones de treebanks.

El entrenamiento se realiza sobre treebanks de Universal Dependencies armonizados (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) con datos del corpus LASLA y de LatinCy NER, mas el senter `la_senter` y los vectores `la_vectors_floret_md`. No se detalla el volumen de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO, que no aplica a este tipo de modelo. La version 3.9.8 es una publicacion de mantenimiento: los pesos no han cambiado respecto a la serie 3.9.x, y las metricas de `meta.json` corresponden a la medicion de la version 3.9 porque el conjunto de test actual (treebanks 3.10.13) difiere del usado en la evaluacion original.

## Capacidades

- Segmentacion de oraciones en latin, con `senter` y `token_fix` para limites afectados por parentesis y comillas de cierre.
- Etiquetado posicional en las dos convenciones estandar de UD: UPOS y XPOS.
- Analisis morfologico con rasgos UFeats.
- Lematizacion por dos vias combinadas: arbol de edicion entrenable y tablas de consulta, con mitigacion del caso de lemas vacios.
- Analisis sintactico de dependencias (UAS y LAS).
- Reconocimiento de entidades nombradas en latin, con modelos aportados por los colaboradores del proyecto.
- Preprocesado linguistico especifico de latin: separacion de encliticas, normalizacion u/v, armonizacion de etiquetas entre treebanks y remorfologizacion.
- Integracion con la API estandar de spaCy (`spacy.load("la_core_web_md")`), lo que habilita su uso en tuberias existentes.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Analisis de corpus de latin clasico: procesar digitalizaciones de obras de Perseus o del corpus LASLA y obtener de forma sistematica POS, morfologia, lemas y arboles de dependencias para investigacion filologica cuantitativa.
- Filologia computacional y estudios de variabilidad: usar la armonizacion entre treebanks (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE) para comparar convenciones de anotacion en un mismo texto y medir discrepancias a lo largo del tiempo o entre generos.
- Construccion de concordancias y indices: combinar lematizacion (9408 de exactitud en el conjunto de evaluacion) y etiquetado posicional para generar indices de formas y lemas con contexto, utiles en edicion digital de textos.
- Busqueda linguistica en repositorios de texto: indexar oraciones ya segmentadas por `senter` y enriquecerlas con dependencias para permitir consultas del tipo "sujeto en genitivo que depende de un verbo en subjuntivo".
- Extraccion de entidades para prosopografia y geografia historica: aplicar el componente `ner` sobre textos latinos para localizar nombres de persona, lugar y organizaciones en corpus medievales o tardios.
- Ensenanza asistida de latin: generar analisis automaticos de frases que sirvan de apoyo en herramientas de aprendizaje, mostrando lema, categoria y funcion sintactica de cada palabra.
- Normalizacion de texto de dominios historicos: procesar textos de tradicion ITTB o LLCT donde la variacion u/v, encliticas y criterios de puntuacion requieren los componentes `normer`, `uv_normalizer` y `enclitic_splitter` antes de la anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (todos con `verified: false`, es decir, no verificados de forma independiente). Las cifras corresponden a la medicion de la version 3.9 y no se han vuelto a medir sobre el conjunto de test actual.

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,857 |
| NER | Recall | 0,9005 |
| NER | F Score | 0,8782 |
| TAG | XPOS Accuracy | 0,9135 |
| POS | UPOS Accuracy | 0,9605 |
| MORPH | UFeats Accuracy | 0,8937 |
| LEMMA | Lemma Accuracy | 0,9408 |
| UNLABELED_DEPENDENCIES | UAS | 0,7945 |
| LABELED_DEPENDENCIES | LAS | 0,7365 |
| SENTS | Sentences F-Score | 0,93 |

No hay comparaciones con modelos de terceros publicadas en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el pipeline es de tamano medio y el repositorio ocupa 0,7 GB, por lo que es ejecutable en CPU para procesamiento por lotes de corpus; no se han publicado cifras de latencia ni de rendimiento.
- VRAM estimada: no disponible; no se han publicado requisitos de GPU ni estimaciones de memoria.
- GPU recomendadas: no disponible; al ser un pipeline `tok2vec` de spaCy y no un transformer de gran tamano, no se especifica hardware objetivo.
- Compatibilidad con GPU de consumo: plausible en cualquier GPU de consumo moderna por el tamano del modelo, pero sin datos oficiales que lo confirmen.
- Opciones de despliegue: instalacion via PyPI (`pip install la-core-web-md`) o via wheel del repositorio, y carga con `spacy.load("la_core_web_md")`; requiere spaCy >=3.8.11,<3.9.0. No se ofrecen formatos GGUF, ONNX ni soporte declarado para vLLM, TGI, llama.cpp u Ollama.
- Dependencias relevantes: `latincy-preprocess>=0.2.0,<0.6.0` y `la-latincy-lookups>=1.0.0,<1.1.0`; la version 1.2.x de las tablas de consulta degrada la lematizacion y esta explicitamente acotada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `la_core_web_md` | Pipeline spaCy para latin | no disponible | no disponible | NER F 0,8782; UPOS 0,9605; UAS 0,7945; LAS 0,7365; SENTS F 0,93 | MIT | Hugging Face y PyPI (`la-core-web-md`) |
| `la_core_web_sm` (LatinCy) | Pipeline spaCy para latin, version pequena de la misma familia | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (familia LatinCy) |
| `la_core_web_lg` (LatinCy) | Pipeline spaCy para latin, version grande de la misma familia | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (familia LatinCy) |
| `la_core_web_trf` (LatinCy) | Pipeline spaCy para latin basado en transformer | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (familia LatinCy) |

No se dispone de datos de benchmark publicados en esta informacion para comparar con alternativas fuera de la familia LatinCy.

## Limitaciones y advertencias

- Modelo especializado en latin (`la`) unicamente; no procesa otros idiomas.
- Es un pipeline discriminativo de etiquetado: no genera texto, no razona y no admite tool calling ni flujos de agente.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`) y corresponden a la medicion de la version 3.9, no a la 3.9.8; el conjunto de test actual (treebanks 3.10.13) difiere del empleado en la evaluacion.
- Los pesos de la version 3.9.8 son identicos a los de la serie 3.9.x: las mejoras de esta version son de comportamiento de segmentacion y lematizacion, no de rendimiento del modelo.
- El rendimiento en dependencias es el punto mas debil de la ficha: LAS de 0,7365 frente a UAS de 0,7945, lo que indica confusion relevante en la asignacion de etiquetas de dependencia.
- Los resultados pueden degradarse fuera de los dominios representados en los treebanks de entrenamiento (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE) y del corpus LASLA; la variabilidad diacronica y ortografica del latin no queda garantizada.
- La lematizacion depende de tablas de consulta con version acotada: instalar `la-latincy-lookups` 1.2.x degrada la lematizacion, por lo que hay que respetar el pin `<1.1.0`.
- Riesgo de dependencias rotas por la fijacion estricta de spaCy (`>=3.8.11,<3.9.0`): actualizar spaCy a 3.9 puede impedir la carga del modelo.
- La licencia MIT permite uso comercial y modificacion con atribucion; no obstante, la procedencia de los datos de entrenamiento (treebanks y LASLA) debe respetar las condiciones de cada fuente original.
- No hay informacion sobre sesgos del modelo ni sobre evaluacion de robustez en textos fragmentarios o con errores de OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latincy/la_core_web_md
- Autor (Patrick J. Burns): https://diyclassics.github.io/
- Corpus LASLA (CIRCSE): https://github.com/CIRCSE/LASLA/tree/v1.0.1
- LatinCy NER: https://github.com/latincy/latincy-ner
- UD_Latin-CIRCSE: https://github.com/UniversalDependencies/UD_Latin-CIRCSE
- UD_Latin-ITTB: https://github.com/UniversalDependencies/UD_Latin-ITTB
- UD_Latin-LLCT: https://github.com/UniversalDependencies/UD_Latin-LLCT
- UD_Latin-Perseus: https://github.com/UniversalDependencies/UD_Latin-Perseus
- UD_Latin-PROIEL: https://github.com/UniversalDependencies/UD_Latin-PROIEL
- UD_Latin-UDante: https://github.com/UniversalDependencies/UD_Latin-UDante
- Harmonized Latin treebanks: https://github.com/fjambe/Latin-variability
- le_senter (la_senter): https://huggingface.co/latincy/la_senter
- Vectores: https://huggingface.co/latincy/la_vectors_floret_md
- Wheel de instalacion: https://huggingface.co/latincy/la_core_web_md/resolve/main/la_core_web_md-3.9.8-py3-none-any.whl
