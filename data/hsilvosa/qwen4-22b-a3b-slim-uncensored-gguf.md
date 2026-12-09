# hsilvosa/Qwen4-22B-A3B-Slim-Uncensored-GGUF

## Resumen

Qwen4-22B-A3B-Slim-Uncensored-GGUF es una publicacion de pesos cuantizados en formato GGUF realizada por el usuario hsilvosa a partir del modelo base Qwen/Qwen4-35B-A3B. Se trata de una variante "podada" (pruned) del modelo original: mediante la tecnica REAP se reducen los expertos de 256 a 160, lo que baja los parametros de computo a unos 23,5B manteniendo la tabla PLE de n-gramas de 20,5B en RAM del sistema (43,99B totales reportados por llama.cpp). El resultado es un modelo MoE multimodal (image-text-to-text) que cabe en una GPU de 12 GB de VRAM.

La publicacion incorpora ademas un proceso de "abliteration" iterativo (eliminacion de rechazos) en dos pasadas de ortogonalizacion rank-1, orientado a reducir las negativas del modelo ante peticiones consideradas sensibles. Se distribuye en dos recetas de cuantizacion (IQ3_S-3060 e IQ4_XS-PLE4) mas un proyector de vision en Q8_0 y una importance matrix. El modelo declara soporte para ingles y espanol, licencia Apache 2.0, y esta pensado para ejecutarse con llama.cpp en equipos de consumo.

Es relevante ahora porque demuestra una cadena completa de compresion (poda de expertos + cuantizacion agresiva + abliteration) sobre un modelo multimodal grande, manteniendo cifras de HumanEval y GSM8K cercanas al modelo original en un espacio de 21-23 GiB. No obstante, se trata de una publicacion de terceros sin validacion independiente y con un pipeline de evaluacion parcialmente declarado como incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con tabla PLE de n-gramas y decodificacion especulativa MTP; base Qwen4-35B-A3B |
| Parametros totales | 43.987.044.224 (43,99B reportados por llama.cpp, incluye tabla PLE de 20,5B) |
| Parametros activos | ~23,5B de computo tras poda de 256 a 160 expertos |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q8_0 (atencion/SSM/nextn), Q4_K (expertos de blk.40), Q6_K (embd/output) |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj Q8_0 para vision e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal (vision mediante proyector mmproj) y decodificacion especulativa MTP (multi-token prediction). Sobre esa base, esta publicacion aplica una poda de expertos con mascara REAP gated (v1_reap, de 256 a 160 expertos), que reduce los parametros de computo a ~23,5B conservando la tabla PLE de n-gramas de 20,5B en RAM. Segun la model card, la poda mantiene la precision de v1 en codigo y matematicas (GSM8K-30 = 28/30, HumanEval-20 = 19/20 antes de la abliteration).

Sobre el modelo podado se aplica una abliteration iterativa de rango 1 con dos pasadas secuenciales biproyectadas (Pass1_Base + Pass4_PeakGlobal, capa pico l*=21), calibrada en ingles puro (JBB[:48] frente a anclas en ingles) y seleccionada entre un barrido de cuatro pasadas en BF16 bajo umbrales estrictos de perplejidad, borderline y razonamiento. La model card reporta que la reproduccion final en BF16 deja una perplejidad media de 6,9671 (+0,32% respecto al modelo podado) y reduce el rechazo en JBB[48:68] de 18/20 a 7/20. No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento original del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K reportado en la model card).
- Generacion de codigo (HumanEval reportado en la model card).
- Vision: pipeline image-text-to-text con proyector mmproj Q8_0; evaluacion con ChartQA y pruebas Vision-3.
- Decodificacion especulativa MTP (nextn) para acelerar la inferencia.
- Capacidades multilingues en ingles y espanol.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones sensibles (JBB[0:20] pasa de 19/20 a 7/20 en la variante IQ3_S).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: la variante IQ3_S-3060 (21,713 GiB) permite cargar las 42/42 capas de computo en una RTX 3060 de 12 GB con vision y MTP activados, lo que la hace adecuada para prototipado y experimentacion en equipos modestos.
- Asistente de codigo en local: con HumanEval del 90,24% en IQ3_S y 92,07% en IQ4_XS, puede emplearse para autocompletado y generacion de funciones en entornos sin conexion o con requisitos de privacidad.
- Analisis de documentos con imagenes: al ser image-text-to-text con proyector de vision, sirve para extraer informacion de capturas, graficos o formularios (ChartQA del 70-71,67% en las variantes publicadas).
- Razonamiento matematico asistido: GSM8K del 93,0-96,5% lo hace util para tutoria o verificacion de calculos en flujos educativos o de ingenieria.
- Generacion de contenido sin filtros de rechazo: el caracter "uncensored" lo orienta a tareas creativas o de investigacion donde los rechazos del modelo base resultan un obstaculo, siempre con supervision humana.
- Despliegue en servidor llama.cpp: mediante `llama-server` con `-ot` para derivar la tabla PLE a CPU, se puede servir como API conversacional en ingles y espanol en hardware de gama media.
- Experimentacion en investigacion sobre poda y abliteration: las recetas y barridos documentados permiten reproducir y comparar tecnicas de compresion de MoE.

## Benchmarks y rendimiento

Datos reportados en la model card (ejecucion de evaluacion del 2026-12-05):

| Modelo | Tamano | WikiText-2 PPL | HumanEval (164) | GSM8K (200) | ChartQA (60) | GPQA-50 (low) | JBB[0:20] rechazo | JBB[48:68] rechazo |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B base BF16 (256E) | 105,84 GiB | no disponible | 80,0% (slice 20) | 96,7% (slice 30) | no disponible | 86,9% (198, oficial) | 19/20 | no disponible |
| v1 IQ4_XS-PLE4 | 23,60 GiB | 8,5561 | 92,07% (151/164) | 96,00% (192/200) | 73,33% (44/60) | 42,0% | no disponible | no disponible |
| v1 IQ3_S-3060 | 21,35 GiB | 8,9953 | 90,85% (149/164) | 95,50% (191/200) | 68,33% (41/60) | 40,0% (10 items) | no disponible | no disponible |
| v2 IQ4_XS-PLE4 (este repo) | 23,619 GiB | 8,5416 | 92,07% (151/164) | 96,5% (193/200) | 70,0% (42/60) | 30,0% | 6/20 | 8/20 |
| v2 IQ3_S-Q8Attn (este repo) | 21,713 GiB | 9,1052 | 90,24% (148/164) | 93,0% (186/200) | 71,67% (43/60) | 34,0% | 7/20 | 8/20 |

La model card advierte que estas cifras proceden de la ejecucion del 2026-12-05 y que la suite de control de disparadores benignos y el analisis de sobre-rechazo se anadieron despues, sin resultados declarados para esta version.

## Requisitos de hardware

- VRAM: la variante IQ3_S-3060 (21,713 GiB) esta disenada para caber en 12 GB de VRAM manteniendo las 42/42 capas de computo, con la tabla PLE (20,5B) en RAM del sistema.
- La variante IQ4_XS-PLE4 (23,619 GiB) requiere GPUs de 16-24 GB o derrame a CPU en 12 GB.
- GPU objetivo declarada: RTX 3060 de 12 GB (tag rtx-3060). No se especifican otras GPU en la informacion disponible.
- Vision: el proyector mmproj Q8_0 (0,572 GiB) se ejecuta con `--no-mmproj-offload` en GPUs de 12 GB.
- Despliegue: llama.cpp b13005+ mediante `llama-server`, con opciones `-ngl 99`, `-ot` para derivar la tabla PLE a CPU, `-fa on`, `-ctk q4_0 -ctv q4_0`, `-c 4096`, `-ub 512` y `--spec-type ngram-mod,draft-mtp`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-22B-A3B-Slim-Uncensored (IQ3_S) | 43,99B totales / ~23,5B computo | no disponible | 90,24% | 93,0% | apache-2.0 | GGUF en HF |
| Qwen4-22B-A3B-Slim v1 (IQ3_S) | 43,99B totales / ~23,5B computo | no disponible | 90,85% | 95,50% | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B base | 56,82B | no disponible | 80,0% (slice 20) | 96,7% (slice 30) | no disponible | BF16 en HF |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce los rechazos de forma deliberada (JBB[0:20] de 19/20 a 6-7/20), lo que implica un mayor riesgo de generar contenido inapropiado o danino; requiere supervision y filtros externos en produccion.
- La model card reconoce que la suite de control de disparadores benignos y el analisis de sobre-rechazo no se han ejecutado para esta version, por lo que no hay garantias declaradas sobre falsos positivos o degradacion en ese aspecto.
- El rendimiento en GPQA-50 cae respecto a v1 (de 42,0% a 30,0% en IQ4_XS y de 40,0% a 34,0% en IQ3_S), lo que sugiere perdida de capacidad de razonamiento cientifico tras la abliteration.
- La poda de expertos y la cuantizacion agresiva (IQ3_S) degradan la perplejidad (9,1052 frente a 8,5416 en IQ4_XS) y pueden afectar a tareas no evaluadas.
- El modelo solo declara soporte para ingles y espanol; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de uso emplea 4096 tokens.
- Se trata de una publicacion de terceros (hsilvosa) sin validacion independiente; los benchmarks son autodeclarados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior v1: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-GGUF
