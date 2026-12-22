# MHamdan/htrjand-charlm

## Resumen

HTR-JAND charlm es un paquete de modelos de lenguaje de caracteres (n-gramas de orden 8 con stupid backoff) y lexicografías derivadas de Wikipedia, publicados por el autor MHamdan como parte del proyecto HTR-JAND de reconocimiento de texto manuscrito (HTR). No es un modelo neuronal: son tablas de recuentos de n-gramas de caracteres comprimidas en gzip, pensadas para actuar como decodificador de lenguaje (`decoder="lm"`) y como detector de palabras fuera de léxico en el filtro T5 de los reconocedores HTR-JAND.

El paquete cubre tres idiomas (inglés, francés y latín) y se construye exclusivamente a partir de texto de Wikipedia (WikiText-103 para inglés y el dataset `wikimedia/wikipedia` para francés y latín), sin incluir transcripciones de benchmarks. Su relevancia es práctica: en los experimentos del autor reduce el CER de los reconocedores HTR-JAND entre 0,3 y 1,9 puntos porcentuales absolutos respecto a la decodificación greedy, con un coste de almacenamiento de decenas de megabytes y sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | N-gramas de caracteres de orden 8 con stupid backoff (`htrjand.decode.CompactCharLM`) |
| Parametros totales | No aplica (modelo estadístico de recuentos, no neuronal); tamaño en disco: 39,9 MB (en), 25,9 MB (fr), 21,6 MB (la) en gzip |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Orden 8 de n-gramas de caracteres (ventana efectiva de 7 caracteres de historial) |
| Tipos de cuantizacion | No aplica; los ficheros se distribuyen en formato texto comprimido con gzip |
| Idiomas soportados | Inglés (en), francés (fr), latín (la) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Texto plano comprimido con gzip (`charlm_en.gz`, `charlm_fr.gz`, `charlm_la.gz`) y lexicones `lexicon/wiki_<lang>.txt.gz` |

## Arquitectura y entrenamiento

El modelo es un LM de n-gramas de caracteres de orden 8 con estrategia de respaldo *stupid backoff*, implementado en la clase `htrjand.decode.CompactCharLM` del repositorio de código. Los ficheros liberados contienen recuentos de n-gramas de caracteres extraídos de fragmentos de línea de Wikipedia: 400.000 líneas para inglés (WikiText-103 raw, `Salesforce/wikitext`, CC BY-SA), 200.000 para francés y 100.000 para latín (dataset `wikimedia/wikipedia`, CC BY-SA 3.0 / GFDL; el snapshot no quedó registrado). No se incluye ninguna transcripción de benchmark en los datos de entrenamiento.

El paquete se completa con lexicones de tipos de palabra vistos al menos dos veces en el mismo texto (`lexicon/wiki_<lang>.txt.gz`), usados como detector de palabras fuera de léxico en el filtro T5 de los reconocedores, y con los ficheros de texto sintético (`synth_text/text_{en,fr,la}.txt.gz`) y la lista de 106 fuentes manuscritas de Google Fonts (`fonts.json`, licencias OFL-1.1 o Apache-2.0, con SHA-256) que alimentan el renderizador de líneas sintéticas. La reconstrucción se hace con `scripts/build_release_lm.py` y la descarga verificada de recursos con `scripts/fetch_synth_resources.py`, ambos del repositorio de código.

## Capacidades

- Puntuación de secuencias de caracteres mediante n-gramas de orden 8 con stupid backoff, para su uso como modelo de lenguaje en decodificación de HTR.
- Decodificación con modelo de lenguaje (`decoder="lm"`) acoplada a los reconocedores HTR-JAND, con parámetros de interpolación alpha y beta ajustables por corpus.
- Detección de palabras fuera de léxico (out-of-lexicon) mediante los lexicones `wiki_<lang>.txt.gz`, integrada en el filtro T5 de los reconocedores.
- Soporte multilingüe en inglés, francés y latín.
- Generación de líneas sintéticas de texto manuscrito a partir de los ficheros `synth_text` y de las 106 fuentes de Google Fonts listadas en `fonts.json`.
- No es un modelo generativo de texto libre ni un LLM: no tiene chat, tool calling, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Decodificación de reconocedores HTR en producción: integrar `CompactCharLM` como decodificador de lenguaje en el pipeline de reconocimiento para reducir el CER; en los experimentos del autor, el modelo baja el CER de 3,91 % a 2,66 % en RIMES y de 5,78 % a 3,91 % en IAM con el reconocedor `htrjand-student-seed2/general`.
- Postprocesado de transcripciones históricas en latín: el LM de latín (100.000 líneas de Wikipedia) permite puntuar y corregir hipótesis de reconocimiento en corpus documentales latinos donde no hay modelos neuronales específicos.
- Filtrado de palabras fuera de léxico: usar `lexicon/wiki_en.txt.gz` (o fr/la) como detector de errores en la salida de un reconocedor antes de pasar la transcripción al filtro T5 corrector.
- Generación de datos sintéticos de entrenamiento: los ficheros `synth_text` y `fonts.json` alimentan el renderizador `htrjand.synth_archive` para producir líneas manuscritas sintéticas con las que aumentar el conjunto de entrenamiento de un reconocedor.
- Validación de pipelines HTR en entornos sin GPU: al ser ficheros de texto comprimido de 20-40 MB, el LM se carga en CPU y memoria RAM convencional, lo que permite reproducir la evaluación de CER de los reconocedores en máquinas sin acelerador.
- Investigación reproducible en HTR: los SHA-256 de los ficheros y del texto sin comprimir (`synth_text/manifest.json`) permiten verificar la procedencia de los datos y replicar los experimentos del proyecto HTR-JAND.

## Benchmarks y rendimiento

CER de validación (%) de los reconocedores HTR-JAND con decodificación greedy frente a decodificación con este LM:

| Reconocedor | Corpus | Greedy | Con LM | alpha / beta |
|---|---|---:|---:|---|
| htrjand-student-seed2/bentham | Bentham | 3,63 | 3,07 | 0,2 / 1,5 |
| htrjand-student-seed2/general | Bentham | 3,91 | 3,26 | 0,2 / 2,0 |
| htrjand-student-seed2/general | IAM | 5,78 | 3,91 | 0,3 / 3,0 |
| htrjand-student-seed2/general | RIMES | 3,91 | 2,66 | 0,3 / 1,5 |
| htrjand-student-seed2/general | Saint Gall | 8,51 | 7,26 | 0,3 / 0,5 |
| htrjand-student-seed2/general | Washington | 5,91 | 4,46 | 0,2 / 1,5 |
| htrjand-student-seed2/iam | IAM | 5,46 | 3,77 | 0,3 / 2,0 |
| htrjand-student-seed2/rimes | RIMES | 3,57 | 2,53 | 0,3 / 1,0 |
| htrjand-student-seed2/saintgall | Saint Gall | 2,14 | 1,76 | 0,2 / 0,5 |
| htrjand-student-seed2/washington | Washington | 4,50 | 3,13 | 0,4 / 1,5 |
| htrjand-student/bentham | Bentham | 3,74 | 3,13 | 0,2 / 2,0 |
| htrjand-student/general | Bentham | 3,99 | 3,40 | 0,2 / 2,0 |
| htrjand-student/general | IAM | 5,51 | 3,65 | 0,3 / 3,0 |
| htrjand-student/general | RIMES | 4,15 | 2,94 | 0,3 / 1,5 |
| htrjand-student/general | Saint Gall | 8,73 | 7,54 | 0,4 / 1,0 |
| htrjand-student/general | Washington | 6,47 | 4,52 | 0,3 / 3,0 |
| htrjand-student/iam | IAM | 5,16 | 3,68 | 0,3 / 3,0 |
| htrjand-student/rimes | RIMES | 3,58 | 2,57 | 0,3 / 1,0 |
| htrjand-student/saintgall | Saint Gall | 2,55 | 2,04 | 0,2 / 0,5 |
| htrjand-student/washington | Washington | 5,03 | 3,58 | 0,3 / 3,0 |
| htrjand-teacher/general | Bentham | 2,44 | 2,25 | 0,2 / 1,5 |
| htrjand-teacher/general | IAM | 3,57 | 2,70 | 0,3 / 2,0 |
| htrjand-teacher/general | RIMES | 2,28 | 1,84 | 0,3 / 1,0 |
| htrjand-teacher/general | Saint Gall | 7,36 | 6,57 | 0,6 / 0,0 |
| htrjand-teacher/general | Washington | 2,82 | 2,28 | 0,3 / 0,5 |

Los resultados son de validación, con alpha y beta elegidos en la misma partición, tal como en los experimentos del autor (ver `docs/RELEASE_LM_EVAL.md`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se carga en memoria RAM (ficheros gzip de 21,6-39,9 MB descomprimidos, con el coste adicional de las tablas de recuentos).
- GPU recomendadas: no aplica; es un modelo estadístico de CPU.
- Cabe en cualquier equipo consumer: incluso en un portátil convencional o en un Raspberry Pi, siempre que haya suficiente RAM para las tablas descomprimidas.
- Opciones de despliegue: librería Python del proyecto HTR-JAND (`htrjand.decode.CompactCharLM`), no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo neuronal en formato safetensors o GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser n-gramas de orden 8 con stupid backoff, la puntuación por carácter es una búsqueda en tabla con coste prácticamente constante.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTR-JAND charlm | N-gramas de caracteres de orden 8 | en, fr, la | 21,6-39,9 MB por idioma (gzip) | CC BY-SA 4.0 | Hugging Face (`MHamdan/htrjand-charlm`) |
| KenLM (modelos de n-gramas de palabras/caracteres) | N-gramas con backoff Kneser-Ney | según entrenamiento | variable | según modelo | Repositorio de código abierto |
| SRILM / IRSTLM | N-gramas de palabras | según entrenamiento | variable | licencias académicas | Repositorio de código abierto |
| Modelos neuronales de corrección de texto (p. ej. T5 corrector del propio HTR-JAND) | Transformer seq2seq | multilingüe | cientos de millones de parámetros | según modelo | Hugging Face / repositorio del proyecto |

No se dispone de datos comparativos de rendimiento con KenLM, SRILM ni el corrector T5 en la información proporcionada; los únicos números disponibles son los CER de validación de la tabla de benchmarks.

## Limitaciones y advertencias

- No es un LLM generativo: no produce texto libre, no admite instrucciones, no tiene tool calling ni capacidades de razonamiento; solo puntúa secuencias de caracteres.
- Ventana efectiva de contexto muy corta (orden 8 de caracteres), por lo que no modela dependencias de largo alcance.
- El dominio de entrenamiento es Wikipedia: el rendimiento puede degradarse en textos manuscritos con vocabulario, abreviaturas o grafías alejadas de ese dominio.
- Los snapshots de los datasets de Wikipedia en francés y latín no quedaron registrados, lo que limita la reproducibilidad exacta de los datos de entrenamiento.
- Licencia CC BY-SA 4.0 con cláusula de share-alike: los modelos derivados deben mantener la misma licencia; el autor advierte explícitamente de no mezclar transcripciones de benchmarks en un LM liberado bajo esta licencia.
- Los resultados de CER son de validación y con alpha y beta ajustados en la misma partición, por lo que pueden ser optimistas respecto a una evaluación en test ciego.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-22) es posterior a la fecha actual; conviene verificar su disponibilidad y estado de mantenimiento antes de usarlo en producción.
- El contenido de la model card procede de un repositorio de investigación privado con commits no públicos (ebb fbcd, a30a640, 0fc8721), lo que dificulta auditar el proceso de construcción.

## Enlaces

- Hugging Face: https://huggingface.co/MHamdan/htrjand-charlm
- Repositorio de código HTR-JAND (tag `v1.0`): https://github.com/DocumentRecognitionModels/htrjand
- Fuentes manuscritas de Google Fonts: https://github.com/google/fonts
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Wikipedia (wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Wikipedia: https://www.wikipedia.org
