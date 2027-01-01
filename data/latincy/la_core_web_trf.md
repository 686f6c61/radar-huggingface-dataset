# latincy/la_core_web_trf

## Resumen

`la_core_web_trf` es el pipeline de procesamiento del lenguaje natural para latín de la familia LatinCy, desarrollado por Patrick J. Burns y publicado bajo el identificador `latincy/la_core_web_trf` en Hugging Face. Se distribuye como paquete de spaCy (versión 0.4.1) y cubre las tareas clásicas de un pipeline lingüístico completo: segmentación de oraciones, etiquetado POS, análisis morfológico, lematización, análisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se construye sobre un encoder Transformer compartido (Latin BERT) y sustituye a la versión anterior 3.9.10 del ecosistema LatinCy (0.3.0). Su relevancia actual radica en que integra los treebanks LatinCy 0.4.0, que añaden los árboles de Harrington a los seis treebanks de Universal Dependencies en latín (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) junto con LASLA, y amplía la morfología con rasgos como `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`, además de nuevas relaciones de dependencia (`iobj`, `obl:agent`, `obl:arg`).

La versión 0.4.1 reporta métricas de precisión y cobertura muy altas para latín: F-score de 0,9445 en NER, exactitud de 0,9754 en UPOS, 0,9737 en XPOS y 0,9722 en lematización. El repositorio ocupa 21,1 GB y acumula más de 31.000 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder Latin BERT compartido por tagger, morphologizer, lemmatizer y parser) dentro de pipeline spaCy |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | latín (`la`) |
| Licencia | MIT |
| Formato de pesos | paquete spaCy (wheel Python `la_core_web_trf-0.4.1-py3-none-any.whl`) |

Otros datos técnicos relevantes:

| Parámetro | Valor |
|---|---|
| Versión del pipeline | 0.4.1 |
| Versión de spaCy requerida | `>=3.8.11,<3.9.0` |
| Componentes del pipeline | `enclitic_splitter`, `transformer`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher`, `ner`, `trf_vectors` |
| Vectores estáticos | 0 claves, 0 vectores únicos (0 dimensiones) |
| Tamaño del repositorio | 21,1 GB |
| Descargas en Hugging Face | 31.666 |
| Likes | 1 |

## Arquitectura y entrenamiento

El pipeline emplea un encoder Transformer (Latin BERT) compartido entre el etiquetador (`tagger`), el analizador morfológico (`morphologizer`), el lematizador entrenable (`trainable_lemmatizer`) y el analizador de dependencias (`parser`). Compartir un único encoder reduce aproximadamente a la mitad el tamaño del wheel respecto a la versión 3.9.10. El pipeline completo incluye componentes auxiliares específicos para latín: separación de enclíticos (`enclitic_splitter`), normalización (`normer`, `uv_normalizer`), corrección de tokens (`token_fix`), armonización y re-morfologización (`harmonizer`, `remorpher`) y vectores de tipo transformer (`trf_vectors`).

El entrenamiento se realizó sobre los LatinCy treebanks 0.4.0, que agregan los Universal Dependencies Latin treebanks (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE), los Harrington trees de Perseids y LASLA, además de usar LatinCy NER, Latin BERT y `la_senter` como fuentes. La morfología cubre ahora rasgos como `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`, y las dependencias incorporan `iobj`, `obl:agent` y `obl:arg`. La etiqueta `PROPN` se aplica con ayuda de un léxico de nombres, lo que corrige casos como nombres propios capitalizados al inicio de oración (`Venus`, `Aeneas`) y nombres que el tagger clasifica como `NOUN` en mitad de oración (`Belgae`). Los componentes se registran con nombres que incluyen modelo y versión (por ejemplo, `harmonizer_la_core_web_trf_0_4_1`), permitiendo cargar simultáneamente modelos de distintas versiones de LatinCy en un mismo proceso. No se indica en la documentación disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Segmentación de oraciones en textos en latín (`senter`, `Sentences F-Score` de 0,9315).
- Etiquetado de categorías gramaticales: UPOS (exactitud 0,9754) y XPOS (exactitud 0,9737).
- Análisis morfológico con rasgos UD (exactitud UFeats 0,9462), ahora con `PronType`, `Degree`, `NumType`, `Polarity` y `AdvType`.
- Lematización combinando lematizador entrenable y diccionario (`lookup_lemmatizer`), con exactitud 0,9722.
- Análisis de dependencias sintácticas: UAS de 0,8719 y LAS de 0,8229.
- Reconocimiento de entidades nombradas (NER): precisión 0,9418, recall 0,9472, F-score 0,9445.
- Tratamiento específico de enclíticos latinos (`enclitic_splitter`) y normalización de variantes ortográficas (`normer`, `uv_normalizer`).
- Etiquetado mejorado de nombres propios mediante léxico de nombres.
- Registro con versiones de componentes que permite coexistencia de varios modelos LatinCy en un mismo proceso.
- No dispone de tool calling, generación de texto ni capacidades multimodales: es un pipeline de etiquetado y análisis lingüístico estructurado.

## Casos de uso

- Análisis de corpus clásicos: aplicar el pipeline a textos de autores latinos (por ejemplo, César, Cicerón o Virgilio) para obtener automáticamente categorías POS, lemas y árboles de dependencias con una sola pasada y una exactitud en UPOS superior al 97,5 %.
- Investigación filológica y estudios de sintaxis: gracias a UAS de 0,8719 y LAS de 0,8229, permite construir bases de datos de dependencias para análisis cuantitativos de estructuras sintácticas en latín.
- Extracción de entidades en textos históricos: con un F-score de NER de 0,9445, es adecuado para identificar personas, lugares y organismos en corpus latinos, como colecciones medievales o documentos eclesiásticos.
- Enriquecimiento de bibliotecas digitales y ediciones electrónicas: añadir capas POS, lematización y NER a colecciones como Perseus o LASLA, facilitando búsquedas lematizadas y navegación estructurada.
- Procesamiento de latín medieval y eclesiástico: los treebanks ITTB (Tomás de Aquino) y LLCT (cartas de iglesia) incluidos en el entrenamiento hacen del modelo una opción específica para textos escolásticos y diplomáticos.
- Construcción de léxicos y concordancias: la combinación de `trainable_lemmatizer` y `lookup_lemmatizer` con exactitud de 0,9722 permite generar índices lematizados y frecuencias de uso en corpus extensos.
- Pipelines docentes de NLP para latín: como paquete de spaCy con versión fijada (`>=3.8.11,<3.9.0`), se integra en ejercicios y proyectos de humanidades digitales con una simple llamada a `spacy.load("la_core_web_trf")`.
- Procesamiento de enclíticos y variantes ortográficas: los componentes `enclitic_splitter`, `normer` y `uv_normalizer` automatizan tareas de normalización necesarias antes de cualquier análisis morfológico o sintáctico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Métrica | Valor |
|---|---|---|
| NER | Precisión | 0,9418 |
| NER | Recall | 0,9472 |
| NER | F-score | 0,9445 |
| TAG (XPOS) | Exactitud | 0,9737 |
| POS (UPOS) | Exactitud | 0,9754 |
| MORPH (UFeats) | Exactitud | 0,9462 |
| LEMMA | Exactitud | 0,9722 |
| UNLABELED_DEPENDENCIES | UAS | 0,8719 |
| LABELED_DEPENDENCIES | LAS | 0,8229 |
| SENTS | F-score | 0,9315 |

La model card incluye además una comparativa con la versión anterior 3.9.10 en el snapshot de evaluación 0.4.0 (dev y test de los treebanks LatinCy 0.4.0):

| Split | UPOS | Lemma | UFeats* | UAS | LAS |
|---|---|---|---|---|---|
| dev | 98,38 → 98,71 | 98,24 → 98,47 | 91,97 → 96,82 | 90,87 → 90,71 | 87,92 → 88,05 |
| test | 97,40 → 97,58 | 97,38 → 97,34 | 91,28 → 95,68 | 88,07 → 87,53 | 84,42 → 84,21 |

`UFeats*` contabiliza solo los rasgos que ambas versiones predicen, ya que la 0.4.1 incorpora rasgos que la 3.9.10 nunca emite. La model card advierte de que la versión 3.9.10 se entrenó con parte de estos datos de test, por lo que la comparación no es completamente limpia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del modelo. El repositorio ocupa 21,1 GB, pero no se especifica el tamaño del encoder ni el consumo de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si el pipeline puede ejecutarse en GPU consumer (por ejemplo, RTX 4090) ni en CPU con latencia aceptable.
- Opciones de despliegue: instalación vía `pip install la-core-web-trf` o mediante el wheel del repositorio (`pip install https://huggingface.co/latincy/la_core_web_trf/resolve/main/la_core_web_trf-0.4.1-py3-none-any.whl`), y carga con `spacy.load("la_core_web_trf")`. Requiere spaCy `>=3.8.11,<3.9.0`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un pipeline spaCy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de la misma categoría (pipelines NLP para latín) con los que contrastar parámetros, contexto, rendimiento o licencia. La única referencia interna disponible es la comparación con `la_core_web_trf` 3.9.10 incluida en la model card.

| Modelo | Versión | Licencia | UPOS (test) | UFeats (test) | UAS (test) | LAS (test) |
|---|---|---|---|---|---|---|
| `la_core_web_trf` | 0.4.1 | MIT | 97,58 | 95,68 | 87,53 | 84,21 |
| `la_core_web_trf` | 3.9.10 | MIT | 97,40 | 91,28 | 88,07 | 84,42 |

Otros pipelines latincy no trf (modelos sin transformer) no aparecen documentados en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos y cobertura: el modelo se apoya en treebanks con predominio de latín clásico, escolástico y eclesiástico medieval (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE, Harrington, LASLA); su comportamiento en otros registros, latín tardío o neo-latín no está documentado.
- Evaluación no verificada: los valores de benchmark del model-index están marcados como `verified: false` en la información proporcionada.
- Advertencia sobre la comparación de versiones: la versión 3.9.10 se entrenó parcialmente con los datos de test del snapshot 0.4.0; además, la métrica UFeats* solo cuenta rasgos comunes entre ambas versiones.
- Idiomas: el modelo está orientado exclusivamente al latín (`la`); no se documenta soporte multilingüe.
- Disponibilidad de datos técnicos: no hay información sobre número de parámetros, longitud de contexto, cuantizaciones soportadas, latencia ni requisitos de VRAM; cualquier despliegue en producción requiere medirlos.
- Integración de dependencias: la versión 0.4.1 exige spaCy `>=3.8.11,<3.9.0`, por lo que puede no ser compatible con proyectos anclados a otras versiones de spaCy.
- Licencia MIT: la licencia del modelo permite uso comercial y modificación sin restricciones relevantes, pero el autor no documenta cláusulas adicionales sobre los datos de entrenamiento subyacentes (treebanks de Universal Dependencies y LASLA).
- Errores de etiquetado: aunque la exactitud en POS supera el 97 %, las métricas de dependencias (UAS 0,8719, LAS 0,8229) indican que los árboles sintácticos contienen errores no despreciables en textos fuera del dominio de entrenamiento.
- Riesgo de salida incorrecta: sobre oraciones muy largas o con estructuras latinas atípicas (enclíticos encadenados, discurso indirecto extenso), la segmentación de oraciones (`Sentences F-Score` 0,9315) puede fallar y propagar errores a las tareas posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/latincy/la_core_web_trf
- Wheel de instalación: https://huggingface.co/latincy/la_core_web_trf/resolve/main/la_core_web_trf-0.4.1-py3-none-any.whl
- Modelo de segmentación de oraciones: https://huggingface.co/latincy/la_senter
- Repositorio de NER: https://github.com/latincy/latincy-ner
- Latin BERT: https://github.com/dbamman/latin-bert
- Treebanks de Universal Dependencies Latin:
  - https://github.com/UniversalDependencies/UD_Latin-CIRCSE
  - https://github.com/UniversalDependencies/UD_Latin-ITTB
  - https://github.com/UniversalDependencies/UD_Latin-LLCT
  - https://github.com/UniversalDependencies/UD_Latin-Perseus
  - https://github.com/UniversalDependencies/UD_Latin-PROIEL
  - https://github.com/UniversalDependencies/UD_Latin-UDante
- Harrington trees (Perseids): https://github.com/perseids-publications/harrington-trees
- LASLA: https://github.com/CIRCSE/LASLA
- Página del autor: https://diyclassics.github.io/
- Imagen de portada (Gesner, *Historiae animalium*): https://archive.org/details/BIUSante_pharma_res000050x01x02/page/n391/mode/1up
- Paper asociado en el tag del modelo: arXiv:2009.10053
