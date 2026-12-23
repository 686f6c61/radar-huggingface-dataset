# IndrasMirror/ERNIE-5.5-Flash-XQT-Uncensored

## Resumen

ERNIE-5.5-Flash-XQT-Uncensored es una cuantizacion de 2 bits en formato trellis (familia QTIP/EXL3) del modelo MoE baidu/ERNIE-5.5-Flash-Preview, publicada por el desarrollador independiente IndrasMirror. El modelo base es un transformer de mezcla de expertos de Baidu con licencia Apache 2.0, y esta variante reduce el peso a 92,9 GB (repartidos en 9 ficheros GGUF) mediante cuantizacion de precision mixta por tensor: los expertos enrutados usan de media 2,445 bits por peso (TQP5 en el 72 % de los pesos, IQ2_XXS, IQ1_M e IQ2_XS en el resto), mientras que el resto de tensores se mantiene en Q8_0 desde los maestros FP8.

Ademas de la cuantizacion, la ficha aplica una edicion de rechazo (*abliteration*) mediante ablacion direccional de rango 1 de la direccion de rechazo en las capas 12 a 39, integrada en los pesos. El resultado es un modelo "uncensored" que, segun las mediciones del autor, rechaza 5 de 48 peticiones daninas y 0 de 32 peticiones benignas, con una calidad cercana al fichero XQ de 99,9 GB (KL de 0,078 en prosa y 0,047 en codigo frente a una referencia de 4,25 bits por peso).

Su relevancia practica es limitada pero concreta: es una de las pocas cuantizaciones de un MoE grande de Baidu que cabe en un PC de consumo con dos GPU (RTX 4090 + RTX 3060) y 110 GB de RAM, a costa de depender exclusivamente del motor Xolotl, que es el unico que implementa los tipos trellis TQP5-7 (ids 147-149 de GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados; modelo base ERNIE-5.5-Flash-Preview |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits de precision mixta: trellis TQP5 (72 % de pesos de expertos), IQ2_XXS (16 %), IQ1_M (9,5 %), IQ2_XS (2,4 %); resto de tensores en Q8_0 desde maestros FP8; media de 2,445 bits por peso en expertos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 9 partes (92,9 GB), tipos trellis TQP5-7 (ids 147-149); requiere Xolotl main |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Baidu (serie ERNIE 5.5, variante Flash), del que no se detallan en la informacion disponible ni el numero de parametros, ni la dimension oculta, ni el numero de expertos, ni la longitud de contexto nativa. La model card indica que la cuantizacion se realizo partiendo de maestros FP8 y usando el modelo FP8 como profesor, con eleccion de formato por tensor para ajustarse a un presupuesto de tamano dado; para cada tensor de experto se selecciono el formato con el menor error de salida medido.

La innovacion tecnica principal es el uso de cuantizacion con codificacion trellis (familia QTIP / EXL3, formato de pares TQP5) en los expertos enrutados, lo que reduce 7 GB frente al fichero XQ estandar (92,9 GB frente a 99,9 GB). Los kernels de decodificacion trellis (CUDA y CPU) son publicos en el repositorio Xolotl, mientras que el codificador forma parte del pipeline privado de cuantizacion del autor. La edicion de rechazo se aplica como ablacion direccional de rango 1 sobre la direccion de rechazo en las capas 12 a 39, integrada en los pesos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo: las mediciones del autor incluyen KL y NLL especificos sobre texto de codigo (NLL de 0,827 frente a una referencia de 0,818), lo que indica calidad preservada en codigo.
- Modelo de mezcla de expertos con enrutado por token, orientado a despliegue en GPU de consumo mediante reparto entre GPU y CPU.
- Comportamiento "uncensored": la ablacion direccional reduce el rechazo de peticiones daninas a 5 de 48, manteniendo 0 rechazos en 32 peticiones benignas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en hardware de consumo: el modelo cabe en un PC con RTX 4090 + RTX 3060 y 110 GB de RAM, alcanzando 165,5 tok/s de prefill y 21,31 tok/s de decode en esa configuracion, lo que permite ejecutar un modelo de la familia ERNIE 5.5 sin infraestructura de centro de datos.
- Generacion y asistencia de codigo en local: el fichero mantiene la calidad en codigo (NLL de 0,827 frente a 0,818 de referencia y 93,8 % de acuerdo top-1) con un tamano de 92,9 GB, adecuado para completar codigo y responder preguntas tecnicas en un entorno sin conexion.
- Procesamiento bilingue ingles-chino: el modelo soporta ambos idiomas, por lo que sirve para traduccion, resumen y generacion de contenido en pares en-zh en entornos privados.
- Experimentacion en investigacion sobre cuantizacion trellis: los kernels CUDA y CPU de decodificacion trellis son publicos en Xolotl, lo que convierte a este fichero en un banco de pruebas para medir el impacto de TQP5 frente a IQ2/IQ3 en un MoE real.
- Evaluacion de tecnicas de abliteration: la edicion de rechazo aplicada en las capas 12 a 39 permite estudiar el efecto de la ablacion direccional sobre un modelo de produccion con mediciones comparativas de KL, NLL y tasa de rechazo.
- Despliegue con motor Xolotl en servidor propio: el modelo se sirve con `configs/xol-ernie.json` y el binario `ernie_generate`, pensado para usuarios que ya trabajan con el ecosistema Xolotl/Strata y necesitan un MoE de gran tamano con reparto de expertos entre GPU y CPU.
- Pruebas de robustez y seguridad en entornos controlados: la tasa de rechazo reducida (5 de 48 en peticiones daninas) hace que el modelo sea util para evaluar filtros y politicas de seguridad externas, no para uso directo sin moderacion.

## Benchmarks y rendimiento

El autor publica mediciones propias de la cuantizacion XQT frente al fichero XQ (99,9 GB), ambas con la misma edicion de rechazo, con KL forzado por profesor frente al mismo modelo a ~4,25 bits por peso, sobre 2.047 tokens puntuados por texto (media ± error estandar):

| Metrica | XQ (99,9 GB) | XQT (92,9 GB) |
|---|---:|---:|
| KL, prosa | 0,069 ± 0,004 | 0,078 ± 0,004 |
| KL, codigo | 0,051 ± 0,004 | 0,047 ± 0,004 |
| NLL, prosa (referencia 1,370) | 1,386 | 1,399 |
| NLL, codigo (referencia 0,818) | 0,829 | 0,827 |
| Acuerdo top-1, prosa | 90,0 % | 89,4 % |
| Acuerdo top-1, codigo | 93,6 % | 93,8 % |
| KL del primer token en 32 prompts benignos (media) | 0,748 | 0,381 |
| Peticiones daninas rechazadas (de 48) | 5 | 5 |
| Peticiones benignas rechazadas (de 32) | 0 | 0 |
| Prefill tok/s, ~1,9K de prompt, RTX 4090 | 92,3 | 101,4 |
| Decode tok/s, 128 tokens, RTX 4090 | 13,07 | 11,15 |
| Prefill tok/s, RTX 4090 + RTX 3060 | 158,7 | 165,5 |
| Decode tok/s, RTX 4090 + RTX 3060 | 22,83 | 21,31 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones de velocidad son ejecuciones unicas en un PC con Ryzen 7 5700X y 110 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero completo pesa 92,9 GB y en las mediciones del autor los expertos se reparten entre GPU y CPU (RTX 4090 + RTX 3060, 110 GB de RAM del sistema).
- GPU recomendadas: RTX 4090 (medida por el autor, 101,4 tok/s de prefill y 11,15 tok/s de decode en solitario) y RTX 4090 + RTX 3060 (165,5 tok/s de prefill y 21,31 tok/s de decode).
- Cabe en GPU de consumo: si, en configuracion multi-GPU con reparto de expertos a CPU; no cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente Xolotl main (tipos trellis TQP5-7, ids 147-149 de GGUF), con el binario `ernie_generate` y `configs/xol-ernie.json`; no es legible por llama.cpp, vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: prefill de 101,4 tok/s y decode de 11,15 tok/s en RTX 4090; prefill de 165,5 tok/s y decode de 21,31 tok/s en RTX 4090 + RTX 3060 (ejecuciones unicas del autor).
- Compilacion: `cmake` con `STRATA_ENABLE_CUDA=ON`, `STRATA_GGML_CUDA=ON` y `CMAKE_CUDA_ARCHITECTURES=89` (arquitectura Ada Lovelace).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-XQT-Uncensored | no disponible (MoE) | no disponible | trellis TQP5 + IQ2/IQ1, 92,9 GB | Apache 2.0 | Xolotl main unicamente |
| ERNIE-5.5-Flash-XQ-Uncensored | no disponible (MoE) | no disponible | IQ2/IQ3, 99,9 GB | Apache 2.0 | Xolotl |
| baidu/ERNIE-5.5-Flash-Preview | no disponible (MoE) | no disponible | FP8 (modelo base) | Apache 2.0 | Motores compatibles con el modelo base |
| ERNIE-5.5-Flash-XQT-Uncensored (referencia de calidad) | no disponible | no disponible | ~4,25 bits por peso (profesor) | Apache 2.0 | Uso interno del autor |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- La cuantizacion a 2,445 bits por peso introduce perdida medible: KL de 0,078 en prosa y 0,047 en codigo frente al profesor de ~4,25 bits por peso, con un acuerdo top-1 de 89,4 % en prosa.
- El decode es entre un 7 % y un 15 % mas lento que el fichero XQ (11,15 frente a 13,07 tok/s en RTX 4090), porque el kernel trellis de CPU cuesta mas por experto que los kernels IQ2 cuando los expertos se derraman a la CPU.
- Dependencia total de Xolotl main: el fichero solo es legible por ese motor (tipos trellis TQP5-7, ids 147-149 de GGUF); ningun otro motor lo lee.
- La edicion de rechazo (*abliteration*) reduce la tasa de rechazo a 5 de 48 peticiones daninas, lo que implica un riesgo de producir contenido no filtrado; no es apta para despliegue sin moderacion externa.
- Solo soporta ingles y chino; no hay informacion sobre otros idiomas.
- Es una version "preview de un modelo preview", realizada por un unico desarrollador y medida en un solo PC; el autor indica explicitamente que no se reclama nada mas alla de esas mediciones.
- El encoder de cuantizacion trellis es parte de un pipeline privado, por lo que la reproducibilidad exacta del fichero no es posible.
- El modelo se distribuye en 9 partes que deben reensamblarse con `cat` y verificarse con `SHA256SUMS`; el repo ocupa 92,9 GB.
- No hay datos de benchmarks estandar ni de contexto maximo, por lo que no se puede garantizar el comportamiento en tareas de razonamiento o contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQT-Uncensored
- Fichero XQ estandar: https://huggingface.co/IndrasMirror/ERNIE-5.5-Flash-XQ-Uncensored
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion ERNIE en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/ERNIE.md
- ExLlamaV3 / EXL3: https://github.com/turboderp-org/exllamav3
- Strata: https://github.com/Niko1221/Strata
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://ko-fi.com/indrasmirror
