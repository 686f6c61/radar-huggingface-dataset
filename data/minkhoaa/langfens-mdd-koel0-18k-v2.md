# minkhoaa/langfens-mdd-koel0-18k-v2

## Resumen

Langfens MDD v2 (`langfens-mdd-koel0-18k-v2`) es un conjunto de modelos para deteccion y diagnostico de errores de pronunciacion (MDD, *Mispronunciation Detection & Diagnosis*) en ingles hablado por hablantes no nativos, con enfasis en acento vietnamita. Lo desarrolla el autor independiente `minkhoaa` y se distribuye en Hugging Face bajo licencia `other`. El sistema se entrena sobre 18.106 enunciados reales de ingles (5.288 anotados manualmente y 12.818 sin etiquetar, de los cuales 2.065 son clips de ingles con acento vietnamita) mediante autoentrenamiento *Noisy-Student* y destilacion de conocimiento desde un *super-teacher* multi-backbone hacia un unico backbone desplegable `Koel0` basado en Wav2Vec2-Large.

La relevancia del modelo reside en su enfoque de despliegue: consigue resultados competitivos con un solo backbone (unos 318 M de parametros totales) en lugar de las arquitecturas multi-backbone habituales en investigacion, con cabezas de produccion de entre 46,8 MB y 111,3 MB. Incluye checkpoints end-to-end, cabezas Conformer, Interleaved y BiGRU, y variantes de investigacion multi-backbone. El modelo trabaja en FP32 puro y esta orientado a evaluacion de pronunciacion tipo IELTS y a deteccion de errores a nivel de fonema para hablantes de ingles como L2.

El proyecto pone el foco en la reproducibilidad: cada checkpoint publicado supera una comprobacion de paridad bit-exacta tras recarga en frio y se evalua bajo un benchmark *clean-room* con seis cohortes no vistas y 1.000 remuestreos bootstrap agrupados por hablante. La informacion disponible es muy detallada en lo relativo a resultados internos, pero escasa en cuanto a datos de entrenamiento, tokenizacion fonetica y detalles de la funcion de perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-Large (`Koel0`) como backbone acustico + cabezas de clasificacion (Conformer, Interleaved, BiGRU) |
| Parametros totales | ~318 M (backbone); cabezas de 1,63 M a 9,20 M por semilla |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con utterances continuas de hasta 49 s) |
| Tipos de cuantizacion | no disponible (checkpoints distribuidos en FP32) |
| Idiomas soportados | en, vi (ingles L2 con acento vietnamita) |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch, FP32) |

## Arquitectura y entrenamiento

El sistema parte de un backbone Wav2Vec2-Large (`Koel0`) que extrae representaciones acusticas del audio de entrada. Sobre el se conectan cabezas de clasificacion de distintos tipos: Conformer (`d=384`), Interleaved (`d=320`) y BiGRU (`d=384`), ademas de variantes de investigacion multi-backbone (hasta 7 backbones) y una variante 3-backbone `Koel0+2IPA`. La tarea es de clasificacion a nivel de fonema: se predicen etiquetas de sustitucion (S), omision (O) e insercion (I) respecto a la pronunciacion esperada, lo que permite calcular metricas estrictas de SOI F1.

El entrenamiento combina 18.106 enunciados reales: 5.288 anotados manualmente (gold) y 12.818 sin etiquetar, incluyendo 2.065 clips de ingles con acento vietnamita. Se aplica autoentrenamiento *Noisy-Student* y destilacion de conocimiento multi-backbone desde un *super-teacher* de 18 familias hacia un unico backbone `Koel0`. Los checkpoints usan SWA (media movil de pesos) sobre varias semillas y epocas, y se valida paridad bit-exacta tras recarga en frio. No se detalla en la informacion disponible el numero total de tokens de audio, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicable a una tarea de clasificacion).

## Capacidades

- Deteccion de errores de pronunciacion (sustitucion, omision e insercion) a nivel de fonema en ingles hablado por hablantes no nativos.
- Diagnostico de errores: identifica el fonema esperado frente al producido.
- Evaluacion de pronunciacion orientada a examenes tipo IELTS.
- Especializacion en ingles L2 con acento vietnamita, con menor tasa de falsas alarmas en hablantes nativos.
- Procesamiento de audio continuo largo (evaluado con utterances de hasta 49 s sin huecos de stitching).
- Clasificacion de audio (`audio-classification`) como pipeline principal.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- Capacidades multilingues limitadas a `en` y `vi`.

## Casos de uso

- Evaluacion automatica de pronunciacion en plataformas de aprendizaje de ingles: el modelo recibe el audio del alumno y devuelve etiquetas de error por fonema, lo que permite generar feedback correctivo concreto.
- Preparacion de examenes tipo IELTS: la cabeza Conformer (`d=384`, 111,3 MB) ofrece el mejor `held6` F1 (67,38 %) y puede integrarse en un simulador de speaking para puntuar pronunciacion.
- Herramientas de diagnostico para profesores de ingles como L2: el modelo senala sustituciones, omisiones e inserciones foneticas, facilitando la correccion dirigida.
- Investigacion en adquisicion de segundas lenguas: los checkpoints multi-backbone y las metricas publicadas permiten reproducir experimentos de MDD con cohortes de evaluacion controladas.
- Sistemas de feedback para hablantes vietnamitas de ingles: el modelo reduce un 40 % las falsas alarmas en hablantes nativos respecto a la fase 2A y esta ajustado a este perfil de acento.
- Procesamiento por lotes de grabaciones largas: con 1,150 s de latencia y 1.465,4 MiB de VRAM pico en FP32 sobre una utterance de 49 s, es viable para pipelines offline de evaluacion masiva.
- Despliegue ligero en produccion: la cabeza BiGRU (46,8 MB) es la opcion mas rapida y cabe en entornos con recursos limitados, a costa de un F1 ligeramente inferior (67,03 %).

## Benchmarks y rendimiento

Resultados publicados en la model card (benchmark *Clean-Room #21*). Las metricas son F1 estricto de SOI y tasas de falsa alarma; no se comparan con modelos externos de la literatura, solo con variantes internas del propio proyecto.

| Sistema | held6 F1 | mSOI | epadb | saa27 | spont | timit_core (FA/utt) |
|---|---|---|---|---|---|---|
| E2E Single-Koel0 `u16` | 65,64 | 60,00 | 70,05 | 44,03 | 66,60 | 0,1406 |
| E2E Single-Koel0 `u12` | 64,78 | 57,84 | 69,92 | 44,91 | 65,53 | 0,1875 |
| Ensemble `u16 + u12` | 65,49 | 61,37 | 70,15 | 44,77 | 67,11 | 0,1667 |
| Prod Head Conformer `d=384` | 67,38 | 67,56 | 69,54 | 43,68 | 63,78 | 0,2292 |
| Prod Head Interleaved `d=320` | 67,34 | 67,53 | 69,56 | 43,98 | 64,37 | 0,2292 |
| Prod Head BiGRU `d=384` | 67,03 | 65,86 | 69,60 | 43,25 | 64,44 | 0,2135 |
| FullSuite (E2E + 3 heads) | 67,36 | 67,26 | 69,92 | 43,94 | 65,13 | 0,1979 |
| Research 7-BB Interleaved `d=320` | 66,89 | 66,04 | 69,10 | 44,18 | 64,93 | 0,1927 |
| Research 3-BB `Koel0+2IPA` | 67,03 | 66,61 | 69,16 | 44,17 | 64,57 | 0,2500 |

Frentes cruzados publicados: `mSOI` maximo de 68,21 % y `Insertion I` de 65,41 %; `Omission O` maximo de 72,05 % con 213 swaps; campeon multi-dominio con `epadb_test = 70,15 %`, `saa27 = 44,87 %`, `spont_h6 = 66,54 %` y `timit_core = 0,1719`.

## Requisitos de hardware

- VRAM estimada: 1.465,4 MiB pico en FP32 para una utterance de 49 s con el checkpoint E2E (`u16`).
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano (~318 M de parametros en FP32, ~1,3 GB en disco) cabe en GPUs de consumo como RTX 3060/4060 en adelante.
- Cabe en GPU de consumo: si, dado el tamano reducido de los checkpoints (entre 46,8 MB y 631,7 MB) y el backbone de ~318 M de parametros.
- Opciones de despliegue: no se detallan en la informacion disponible; los pesos estan en PyTorch (`.pt`), por lo que se requiere un runtime propio con PyTorch.
- Latencia y throughput: 1,150 s de latencia para una utterance continua de 49 s con el checkpoint E2E `u16` en FP32.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos de MDD en la informacion disponible. La model card solo compara variantes internas del propio proyecto (multi-backbone frente a single-backbone, y distintas cabezas). Como referencia de categoria, los sistemas de MDD habituales se basan en Wav2Vec2 o HuBERT con cabezas de clasificacion fonetica, pero no se dispone de datos comparativos verificables en esta ficha.

## Limitaciones y advertencias

- El modelo esta especializado en ingles L2 con acento vietnamita; su rendimiento en otros perfiles de acento puede degradarse.
- Solo soporta `en` y `vi`; no cubre otros idiomas.
- No es un modelo generativo: no produce texto, razonamiento ni codigo, y no soporta tool calling.
- Licencia `other`: es necesario revisar los terminos exactos antes de uso comercial, ya que no se especifican en la informacion disponible.
- Los pesos se distribuyen solo en FP32 (`.pt`), sin versiones cuantizadas; el despliegue requiere infraestructura PyTorch.
- Las metricas publicadas son internas del proyecto y no estan contrastadas con benchmarks externos de la literatura.
- Riesgo de alucinacion no aplicable (modelo discriminativo), pero si riesgo de falsos positivos y negativos en la deteccion de errores foneticos.
- No se detallan sesgos demograficos ni de genero en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/minkhoaa/langfens-mdd-koel0-18k-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
