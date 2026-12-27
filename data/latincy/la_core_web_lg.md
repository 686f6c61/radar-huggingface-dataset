# latincy/la_core_web_lg

## Resumen

`la_core_web_lg` es un pipeline de procesamiento de lenguaje natural para latin clasico desarrollado por LatinCy (Patrick J. Burns, con contribuciones de Tim Geelhaar, Nora Bernhardt y Vincent Koch) y distribuido como paquete de spaCy. No es un modelo generativo: es un pipeline discriminativo de etiquetado de tokens y analisis sintactico que resuelve segmentacion de oraciones, tokenizacion con separacion de encliticos, normalizacion ortografica, etiquetado POS, analisis morfologico, lematizacion, parsing de dependencias y reconocimiento de entidades nombradas sobre textos latinos.

La version actual es la 3.9.8, publicada en marzo de 2026 y actualizada en diciembre de 2026, con 45.485 descargas en Hugging Face. El repositorio ocupa 2,7 GB e incluye 200.000 vectores unicos de 300 dimensiones (`la_vectors_floret_lg`), lo que explica el peso del paquete frente a los pipelines `sm` y `md` de la misma familia.

Su relevancia radica en que el latin presenta una morfologia flexiva muy rica y una variabilidad diacronica enorme (latino clasico, tardio, medieval y renacentista). Este pipeline armoniza anotaciones procedentes de seis treebanks de Universal Dependencies (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) junto con datos del corpus LASLA, de modo que un unico modelo cubre registros y epocas que normalmente exigen modelos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy 3.9 con componente `tok2vec` (red neuronal de etiquetado de tokens) mas componentes estadisticos y basados en reglas y tablas de busqueda; no es un transformer |
| Parametros totales | no disponible (el autor no publica el recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa documentos por lotes de oraciones mediante `senter`, sin ventana de contexto fija declarada) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos cuantizados; el paquete se instala como wheel de Python) |
| Idiomas soportados | latin (`la`) |
| Licencia | MIT |
| Formato de pesos | wheel de Python (`la_core_web_lg-3.9.8-py3-none-any.whl`) y paquete instalable `la-core-web-lg` 0.3.0; vectores en formato spaCy (`la_vectors_floret_lg`) |

Datos adicionales del pipeline:

| Parametro | Valor |
|---|---|
| Version del modelo | 3.9.8 |
| Version de spaCy requerida | `>=3.8.11,<3.9.0` |
| Vectores | 200.000 vectores unicos de 300 dimensiones (`-1` claves) |
| Tamano del repositorio | 2,7 GB |
| Componentes del pipeline por defecto | `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `harmonizer`, `remorpher`, `parser`, `ner` |
| Dependencias destacadas | `latincy-preprocess>=0.2.0,<0.6.0`, `la-latincy-lookups>=1.0.0,<1.1.0` |

## Arquitectura y entrenamiento

El pipeline combina un componente neuronal `tok2vec` con una cadena de componentes especializados para latin. El `tok2vec` genera representaciones contextuales de token que alimentan el `tagger` (etiquetas XPOS), el `morphologizer` (rasgos UFeats de Universal Dependencies) y el `parser` (dependencias). La lematizacion es dual: un `trainable_lemmatizer` basado en arboles de edicion y un `lookup_lemmatizer` que consulta tablas lexicas; cuando el lematizador neuronal selecciona un arbol de borrado completo y emite una cadena vacia, el lematizador de busqueda aplica como suelo la forma superficial en minusculas.

Los componentes especificos de latin son el `enclitic_splitter` (separa encliticos como `-que`, `-ve`, `-ne`), `token_fix` (corrige la tokenizacion de parentesis y signos, con conteo de profundidad de parentesis por caracter), `normer` y `uv_normalizer` (normalizacion ortografica, incluyendo la conversion de `u`/`v`), `harmonizer` (unifica etiquetas entre treebanks con criterios distintos) y `remorpher` (reconstruye rasgos morfologicos tras la normalizacion). La segmentacion de oraciones la realiza `senter`, entrenado por separado (`la_senter`).

El entrenamiento se apoya en treebanks de Universal Dependencies armonizados (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE, mediante el trabajo de harmonizacion de F. Jambe, `fjambe/Latin-variability`) y en datos del corpus LASLA (`CIRCSE/LASLA` v1.0.1) para lematizacion y analisis morfologico. La anotacion de entidades nombradas proviene del proyecto LatinCy NER, con anotacion y analisis de errores atribuidos a Tim Geelhaar, Nora Bernhardt y Vincent Koch. La model card no documenta numero de tokens, composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable a un pipeline de este tipo). Las versiones 3.9.6 y 3.9.8 son releases de mantenimiento: los pesos no se reentrenaron y las metricas de `meta.json` siguen siendo las medidas en v3.9.

## Capacidades

- Segmentacion de oraciones en latin, con manejo especial de puntuacion terminal seguida de comillas de cierre y de profundidad de parentesis.
- Tokenizacion adaptada al latin, incluida la separacion de encliticos.
- Etiquetado de posposiciones (POS) en el estandar UPOS de Universal Dependencies.
- Etiquetado de categorias gramaticales finas (XPOS), con accuracy declarada de 0,8912.
- Analisis morfologico con rasgos UFeats de Universal Dependencies (caso, numero, genero, tiempo, modo, voz, persona).
- Lematizacion mediante lematizador neuronal basado en arboles de edicion y lematizador de busqueda.
- Analisis sintactico de dependencias: arbol de dependencias con etiquetas de relacion (LAS) y sin etiquetas (UAS).
- Reconocimiento de entidades nombradas (NER) con precision 0,8625, recall 0,9058 y F1 0,8836.
- Normalizacion ortografica (`normer`, `uv_normalizer`) y armonizacion de criterios de anotacion entre tradiciones (`harmonizer`, `remorpher`).
- Similitud lexica y semantica via vectores FloRet de 300 dimensiones (200.000 entradas).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo exclusivamente discriminativo de etiquetado de tokens.
- Capacidades multilingues: solo latin. No hay soporte declarado para griego antiguo u otras lenguas.

## Casos de uso

- Creacion de ediciones digitales anotadas: el pipeline genera automaticamente capas de POS, morfologia, lema y dependencias sobre textos latinos digitalizados, listas para publicacion en bibliotecas digitales o corpus academicos con estandares Universal Dependencies.
- Analisis linguistico historico y diacronico: al haberse entrenado sobre treebanks de epocas distintas (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), permite aplicar un mismo esquema de anotacion a textos clasicos, tardios, medievales y humanisticos y comparar resultados sin cambiar de modelo.
- Construccion de glosarios y concordancias: la lematizacion (accuracy 0,9415) y el etiquetado morfologico permiten indexar ocurrencias de una misma forma bajo su lema y filtrar por caso, numero o genero, lo que sirve para generar concordancias y listas de frecuencias.
- Extraccion de entidades en corpus historicos: el NER (F1 0,8836) localiza nombres de personas, lugares y organizaciones en fuentes latinas, util para construir grafos de relaciones o bases de datos prosopograficas.
- Busqueda semantica y recuperacion de pasajes: los 200.000 vectores de 300 dimensiones permiten calcular similitud entre pasajes latinos y construir indices de recuperacion sobre colecciones de textos, incluso con variantes ortograficas gracias a la normalizacion previa.
- Preprocesamiento para modelos generativos o de traduccion: el pipeline produce tokenizacion, segmentacion de oraciones y lemas que sirven como etapa previa a la alimentacion de modelos de traduccion automatica o de analisis de corpus, reduciendo errores derivados de la tokenizacion de encliticos y de la puntuacion.
- Aplicaciones docentes de latin: la anotacion automatica de morfologia y sintaxis puede alimentar ejercicios interactivos o correctores de analisis gramatical en plataformas educativas.
- Analisis de corpus juridicos y eclesiasticos: registros como LLCT (cartas latinas) o ITTB (textos escolasticos) estan representados en el entrenamiento, lo que hace el modelo adecuado para procesar documentacion diplomatica y filosofica medieval.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. Ninguno esta marcado como verificado (`verified: false`).

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8625 |
| NER | Recall | 0,9058 |
| NER | F-score | 0,8836 |
| TAG (XPOS) | Accuracy | 0,8912 |
| POS (UPOS) | Accuracy | 0,9648 |
| MORPH (UFeats) | Accuracy | 0,9078 |
| LEMMA | Accuracy | 0,9415 |
| Dependencias no etiquetadas | UAS (F-score) | 0,8078 |
| Dependencias etiquetadas | LAS (F-score) | 0,7527 |
| SENTS | Sentences F-score | 0,93 |

Advertencia del propio autor: las metricas no se han vuelto a medir desde v3.9; el conjunto de test actual (treebanks 3.10.13) difiere del utilizado para puntuar estos pesos, por lo que las cifras de `meta.json` corresponden a la medicion de v3.9. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es completamente viable en CPU, ya que el pipeline `tok2vec` es ligero comparado con un transformer. No se han publicado cifras de latencia ni throughput.
- VRAM estimada: no aplica de forma estricta; el coste principal es la RAM. El repositorio ocupa 2,7 GB, de los cuales la mayor parte corresponde a los vectores de 200.000 entradas de 300 dimensiones. Conviene reservar del orden de 3 a 4 GB de RAM para cargar el pipeline completo con vectores; el dato no esta publicado por el autor.
- GPU: no se requiere GPU. Si se dispone de una, spaCy puede usar `cupy` para acelerar el `tok2vec`, pero el autor no documenta ganancias concretas.
- GPU de consumo: el modelo cabe sin problemas en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada, porque los vectores residen en memoria del sistema.
- Opciones de despliegue: instalacion via PyPI (`pip install la-core-web-lg`) o wheel desde Hugging Face; carga con `spacy.load("la_core_web_lg")`; integracion en servidores con `spacy serve` o en pipelines de Python. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Restriccion de version: requiere spaCy `>=3.8.11,<3.9.0`; versiones superiores de spaCy no estan soportadas por este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `la_core_web_lg` | Pipeline spaCy (tok2vec + componentes estadisticos) | no disponible | no disponible | NER F1 0,8836; UPOS 0,9648; LAS 0,7527 | MIT | Hugging Face y PyPI |
| `la_core_web_sm` | Pipeline spaCy, variante pequena de la misma familia | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |
| `la_core_web_md` | Pipeline spaCy, variante media de la misma familia | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |
| `la_core_web_trf` | Pipeline spaCy basado en transformer, variante de la misma familia | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

La model card menciona explicitamente la familia LatinCy (`la_core_web_sm`/`md`/`lg`/`trf`) y una release de mantenimiento conjunta en 3.9.8, pero no aporta metricas de las otras variantes, por lo que no es posible comparar rendimiento entre ellas con los datos disponibles. No hay informacion sobre modelos comparables de otros autores.

## Limitaciones y advertencias

- Cobertura limitada a latin: el modelo no procesa castellano, griego ni ninguna otra lengua. Usarlo con textos en otros idiomas producira anotaciones sin sentido.
- Rendimiento desigual por tarea: el LAS de 0,7527 y el UAS de 0,8078 son claramente inferiores a las metricas morfologicas (UPOS 0,9648), de modo que el analisis sintactico es el punto mas debil del pipeline y conviene revisarlo en aplicaciones criticas.
- Metricas no verificadas: todos los valores del `model-index` tienen `verified: false` y corresponden a una medicion de v3.9 sobre un conjunto de test distinto del actual (treebanks 3.10.13). No se han vuelto a medir.
- Dependencia de la version de spaCy: el rango `>=3.8.11,<3.9.0` obliga a fijar versiones; actualizar spaCy puede romper la carga del pipeline.
- Dependencias con limite superior: `la-latincy-lookups>=1.0.0,<1.1.0`, porque las tablas 1.2.x degradan la lematizacion. Un entorno que resuelva una version superior producira peor lematizacion.
- Hereda los sesgos y errores de anotacion de los treebanks de origen: aunque el componente `harmonizer` unifica criterios, las discrepancias entre Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE pueden aflorar como etiquetas inconsistentes en generos o construcciones poco representadas.
- Riesgo de errores en lematizacion de formas raras: el lematizador de busqueda aplica como suelo la forma superficial en minusculas cuando el lematizador neuronal emite una cadena vacia, lo que evita valores vacios pero puede devolver un lema incorrecto (la propia forma flexionada).
- Sin generacion ni razonamiento: no debe emplearse para tareas generativas, de resumen, traduccion directa ni respuesta a preguntas sin componentes externos. Tampoco soporta tool calling ni agentes.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el usuario debe verificar las licencias de los corpus de origen (Universal Dependencies y LASLA) si redistribuye datos derivados.
- Tamano del paquete: 2,7 GB de repositorio, un coste relevante para despliegues en contenedores o entornos con almacenamiento limitado; las variantes `sm` y `md` de la familia pueden ser preferibles cuando el presupuesto de memoria es ajustado.
- Sin datos publicados de latencia, throughput ni consumo de memoria: cualquier estimacion de rendimiento en produccion debe medirse en el entorno concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latincy/la_core_web_lg
- Autor, Patrick J. Burns: https://diyclassics.github.io/
- Corpus LASLA (CIRCSE): https://github.com/CIRCSE/LASLA/tree/v1.0.1
- LatinCy NER: https://github.com/latincy/latincy-ner
- Treebanks armonizados de latin (`fjambe/Latin-variability`): https://github.com/fjambe/Latin-variability
- UD_Latin-CIRCSE: https://github.com/UniversalDependencies/UD_Latin-CIRCSE
- UD_Latin-ITTB: https://github.com/UniversalDependencies/UD_Latin-ITTB
- UD_Latin-LLCT: https://github.com/UniversalDependencies/UD_Latin-LLCT
- UD_Latin-Perseus: https://github.com/UniversalDependencies/UD_Latin-Perseus
- UD_Latin-PROIEL: https://github.com/UniversalDependencies/UD_Latin-PROIEL
- UD_Latin-UDante: https://github.com/UniversalDependencies/UD_Latin-UDante
- Modelo de segmentacion de oraciones `la_senter`: https://huggingface.co/latincy/la_senter
- Vectores `la_vectors_floret_lg`: https://huggingface.co/latincy/la_vectors_floret_lg
- Changelog del pipeline: CHANGELOG.md (referenciado en la model card del repositorio de Hugging Face)
