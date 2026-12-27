# latincy/la_core_web_sm

## Resumen

`la_core_web_sm` es el pipeline pequeno ("small") de LatinCy, una familia de modelos de procesamiento del lenguaje natural para latin clasico y tardio construida sobre spaCy. Lo desarrolla Patrick J. Burns (diyclassics) con contribuciones de Tim Geelhaar, Nora Bernhardt y Vincent Koch, y se distribuye bajo licencia MIT. Resuelve el problema del analisis linguistico completo en latin: segmentacion de oraciones, tokenizacion con division de encliticos, etiquetado POS (UPOS y XPOS), analisis morfologico de rasgos UD, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas.

El modelo se entrenó sobre treebanks armonizados de Universal Dependencies (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) junto con datos del corpus LASLA, lo que le permite cubrir variantes del latin de distintos periodos y generos. Su relevancia actual radica en que ofrece una pipeline lista para produccion y de un solo comando (`pip install la-core-web-sm`) que evita tener que ensamblar componentes sueltos para tareas filologicas reproducibles.

Es un modelo de apoyo al analisis estructural, no un modelo generativo: no es un transformer autoregresivo sino una pipeline estadistica de spaCy (tok2vec mas componentes de clasificacion de tokens). El paquete ocupa unos 0,2 GB en el repositorio y no incluye vectores estaticos (0 claves, 0 dimensiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline estadistica de spaCy 3.9.8 (tok2vec mas componentes de clasificacion de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por oraciones y tokens, sin ventana de contexto fija) |
| Tipos de cuantizacion | no disponible (pesos nativos de spaCy; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | latin (`la`) |
| Licencia | MIT |
| Formato de pesos | paquete de spaCy (wheel `.whl` y datos de modelo en el repositorio); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

No es un transformer: es una pipeline de spaCy de la gama "core_web_sm", formada por una torre `tok2vec` que produce representaciones contextuales por token y una serie de componentes de clasificacion y transformacion. La pipeline por defecto encadena catorce componentes: `enclitic_splitter`, `tok2vec`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher` y `ner`. Esta combinacion es especifica del latin: la division de encliticos, la normalizacion de variantes ortograficas (por ejemplo `u`/`v`) y la armonizacion de etiquetas son pasos que las pipelines estandar de otras lenguas no incluyen.

El entrenamiento combina treebanks de Universal Dependencies armonizados (UD_Latin-Perseus, UD_Latin-PROIEL, UD_Latin-ITTB, UD_Latin-LLCT, UD_Latin-UDante y UD_Latin-CIRCSE), datos del corpus LASLA de CIRCSE y el recurso de anotacion LatinCy NER; el componente de segmentacion de oraciones proviene de `la_senter`. El numero total de tokens de entrenamiento y la composicion exacta de la mezcla no estan disponibles en la informacion proporcionada. La version 3.9.8 es una publicacion de mantenimiento: los pesos son los mismos que en v3.9.x, sin reentrenamiento, y los cambios se centran en la correccion de lematizacion vacia, el equilibrio de parentesis en `token_fix` para la segmentacion de oraciones tras `):`, y el fijado de dependencias (`latincy-preprocess` y `la-latincy-lookups`).

## Capacidades

- Segmentacion de oraciones multilingue dentro del latin, con correccion de fronteras tras puntuacion de cierre y comillas.
- Tokenizacion con division automatica de encliticos (`-que`, `-ve`, `-ne`).
- Etiquetado de categorias gramaticales en los conjuntos UPOS y XPOS.
- Analisis morfologico de rasgos universales (UFeats) mediante `morphologizer` y remapeo posterior (`remorpher`).
- Lematizacion en dos niveles: lematizador entrenable basado en arboles de edicion mas lematizador por tabla de consulta.
- Analisis de dependencias sintacticas completo (arcos y etiquetas Universal Dependencies).
- Reconocimiento de entidades nombradas con el esquema LatinCy NER.
- Normalizacion ortografica y de variantes (`normer`, `uv_normalizer`), util para latin con fluctuaciones grafematicas.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Anotacion filologica de corpus: procesar ediciones digitales de texto latino (Perseus, Patrologia, textos medievales) y obtener de una sola pasada lemas, categorias morfologicas y arboles de dependencias listos para exportar a CoNLL-U.
- Construccion de corpus de entrenamiento: generar anotaciones automaticas que luego se revisan manualmente para ampliar treebanks de UD o alimentar modelos propios de latin.
- Búsqueda lemmatizada en bibliotecas digitales: indexar colecciones latinas por lema y categoria en lugar de por cadena literal, de modo que una consulta sobre `amare` recupere tambien flexiones como `amaverunt` o `amatus`.
- Extraccion de entidades para prosopografia: localizar nombres de personas, lugares y organismos en inscripciones, actas o cartularios medievales para poblar bases de datos historicas.
- Analisis de dependencias para estudios de sintaxis: medir frecuencias de estructuras (construcciones de participio absoluto, orden de palabras) de forma masiva sobre corpus extensos sin depender de un analizador externo.
- Normalizacion y control de calidad editorial: usar `enclitic_splitter`, `normer` y `uv_normalizer` como filtros previos en pipelines de anotacion humana, detectando anomalias de tokenizacion o variantes no normalizadas antes de la revision.
- Integracion en aulas de latin: entorno Python con spaCy para que el alumnado inspeccione analisis gramaticales sobre frases propias tales como transformaciones en `doc.ents`, `token.pos_` o `token.dep_`.
- Alineacion de ediciones: combinar lematizacion y POS para comparar versiones textuales en distintas ediciones o tradiciones y apuntar discrepancias morfologicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados).

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0.8557 |
| NER | Recall | 0.8672 |
| NER | F-score | 0.8614 |
| TAG (XPOS) | Accuracy | 0.9014 |
| POS (UPOS) | Accuracy | 0.9552 |
| MORPH (UFeats) | Accuracy | 0.8780 |
| Lemma | Accuracy | 0.9378 |
| Unlabeled dependencies | UAS (F-score) | 0.7813 |
| Labeled dependencies | LAS (F-score) | 0.7192 |
| SENTS | F-score | 0.9300 |

Nota del autor: las metricas corresponden a la medicion de la version 3.9 y no se han recalculado con el conjunto de test actual (treebanks 3.10.13); los numeros de `meta.json` se mantienen sin reme dicion.

## Requisitos de hardware

- Ejecucion unicamente en CPU; el modelo no requiere GPU y funciona en equipos modestos.
- VRAM estimada: no disponible (no necesita GPU; el paquete ocupa unos 0,2 GB en disco y la memoria en RAM es del orden de cientos de megabytes al cargar la pipeline, sin cifra oficial).
- GPU recomendadas: ninguna; el modelo es de tamano pequeno y fue disenado para inferencia CPU.
- Cabe en cualquier consumer GPU y en portatiles sin acelerador dedicado.
- Opciones de despliegue: Python con spaCy (`import spacy; nlp = spacy.load("la_core_web_sm")`), instalacion mediante `pip install la-core-web-sm` o mediante la rueda publicada en el repositorio de Hugging Face; compatible con spaCy `>=3.8.11,<3.9.0`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el analisis es por lotes de tokens con `nlp.pipe` para maximizar rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `latincy/la_core_web_sm` | Pipeline spaCy (small) | Repo 0,2 GB; parametros no disponibles | Latin | MIT | El de la ficha |
| LatinCy `la_core_web_md` / `lg` / `trf` | Pipelines spaCy (medium, large, transformer) | no disponible | Latin | MIT (según familia) | Misma familia, mayor capacidad; resultado de rendimiento no disponible en esta ficha |
| Los treebanks originales de UD (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE) | Datos anotados | no aplica | Latin | Diversas | Salida de referencia para entrenar y evaluar; no son modelos desplegables por si solos |
| Analizadores de latin basados en transformers (por ejemplo latinBERT y similares) | Transformer encoder | no disponible | Latin | Diversas | Requieren GPU para una latencia comparable; no se dispone de comparativa cuantitativa con esta pipeline |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con latin; no se recomienda usarlo fuera de esa lengua ni de lenguas emparentadas sin validacion previa.
- Es un modelo estadistico pequeno ("sm"): el analisis de dependencias, con LAS 0.7192 y UAS 0.7813, es el componente mas fragil y cae con oraciones largas, structures atipicas o textos muy alejados de los treebanks de entrenamiento (por ejemplo, latin medieval con grafias muy irregulares).
- Sin vectores estaticos (0 claves, 0 dimensiones): la representacion contextual viene solo de `tok2vec`, lo que limita el rendimiento en vocabulario raro o ausente.
- Riesgo de alucinacion estructural: en NER pueden aparecer falsos positivos en nombres propios romanos y entidades ambiguas; precision y recall estan en el rango 0,85-0,87, por lo que la revision humana sigue siendo necesaria en aplicaciones sensibles.
- La segmentacion de oraciones con puntuacion de cierre o parentesis anidados presento errores corregidos en versiones 3.9.6, 3.9.7 y 3.9.8; conviene fijar la version para resultados reproducibles.
- Las metricas reportadas no se han recalculado con el conjunto de test actual (treebanks 3.10.13), por lo que pueden variar ligeramente en evaluaciones externas.
- La licencia MIT permite uso comercial sin restricciones relevantes, pero los datos de entrenamiento provienen de treebanks con licencias propias que conviene revisar antes de redistribuir derivados.
- No se puede utilizar como generador de texto, de codigo ni para agentes: las capacidades de razonamiento de un modelo de lenguaje no estan presentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latincy/la_core_web_sm
- LatinCy NER: https://github.com/latincy/latincy-ner
- Corpus LASLA (CIRCSE): https://github.com/CIRCSE/LASLA/tree/v1.0.1
- UD_Latin-CIRCSE: https://github.com/UniversalDependencies/UD_Latin-CIRCSE
- UD_Latin-ITTB: https://github.com/UniversalDependencies/UD_Latin-ITTB
- UD_Latin-LLCT: https://github.com/UniversalDependencies/UD_Latin-LLCT
- UD_Latin-Perseus: https://github.com/UniversalDependencies/UD_Latin-Perseus
- UD_Latin-PROIEL: https://github.com/UniversalDependencies/UD_Latin-PROIEL
- UD_Latin-UDante: https://github.com/UniversalDependencies/UD_Latin-UDante
- Latin treebanks armonizados: https://github.com/fjambe/Latin-variability
- Segmentador `la_senter`: https://huggingface.co/latincy/la_senter
- Pagina del autor (Patrick J. Burns): https://diyclassics.github.io/
- Historial de cambios: CHANGELOG.md en el repositorio del modelo (https://huggingface.co/latincy/la_core_web_sm/blob/main/CHANGELOG.md)
