# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3

## Resumen

Qwen4-35B-A3B-XQ-EXL3 es una cuantizacion de precision mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por IndrasMirror. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text). Esta version cuantizada convierte los 10.240 expertos enrutados a formato EXL3, asignando a cada uno una tasa de bits individual entre 2,5 y 6 bits.

El resultado son dos ficheros de un solo archivo cada uno (15,4 GiB y 19,0 GiB de expertos, 32,8 GB y 36,7 GB de repo respectivamente) pensados para caber en una tarjeta RTX 40 con 24 GB. La relevancia inmediata reside en que permite ejecutar un MoE de 35B con ventana de contexto de 128K en hardware de consumo, con velocidades declaradas de 285 a 769 tokens por segundo en una RTX 4090 segun el tipo de tarea.

La licencia es Apache-2.0, heredada del modelo base, y el modelo no incluye modificaciones de censura. El motor de ejecucion necesario es Xolotl-Ada, un proyecto que extiende el motor Basalt para el formato EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision y drafters MTP y DFlash 2 incluidos |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (por token) |
| Longitud de contexto | 131.072 tokens (max-context configurable; probado hasta 112.829 tokens) |
| Tipos de cuantizacion | EXL3 de precision mixta, 2,5 a 6 bits por experto (dos ficheros: 15,4 GiB y 19,0 GiB de expertos); KV cache int8 o fp16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.xolotl` (formato propio de Xolotl-Ada; no es GGUF ni safetensors estandar). Incluye tabla n-gram de ~11 GB por fichero que permanece en disco |
| Tamano del repo | 69,4 GB |
| Expertos enrutados | 10.240 |
| Expertos en memoria | 15,4 GiB (fichero 15GiB) / 19,0 GiB (fichero 19GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture-of-Experts con 10.240 expertos enrutados sobre un modelo base de 35B de parametros totales y 3B activos. Ademas del bloque de expertos, el fichero incluye la torre de vision, el tokenizer y dos drafters especulativos: MTP y DFlash 2 (de RadixArk, Apache-2.0). El enrutamiento declarado por el autor es "muy cercano a uniforme", hasta el punto de que una referencia Q8_0 ejecutada en dos tarjetas distintas arroja una divergencia KL de 0,087 sobre los 16 textos de evaluacion.

No se ha realizado entrenamiento propio: se trata de una cuantizacion post-entrenamiento. Todo el contenido del fichero excepto los expertos proviene byte a byte del fichero NVFP4 de Basalt (jesdga/Qwen4-35B-A3B-Basalt, Apache-2.0). Los expertos se recompilaron en EXL3 (formato de turboderp-org/exllamav3) con tasas de bits individuales por experto entre 2,5 y 6 bits, mediante el motor Basalt/Basalt-Ada de Indras-Mirror. La evaluacion se hizo sobre 32.752 posiciones de texto reservado (codigo, sesiones de agente, razonamiento y web) comparando contra Q8_0 del mismo motor. No consta uso de RLHF, DPO ni ajuste adicional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento del modelo base.
- Codigo y tareas de agente con pruebas ocultas: el autor reporta la suite Gauntlet v3-small (6 tareas, 10 turnos cada una, contexto de 128K, temperatura 1,0).
- Entrada de imagen: pipeline image-text-to-text con torre de vision incluida y `--vision dynamic` en el servidor.
- Tool calling y function calling a traves de las APIs compatibles con OpenAI y Anthropic expuestas por Xolotl-Ada.
- Decodificacion especulativa con MTP y DFlash 2 (borradores verificados contra el modelo).
- Modo de lectura de prompts largos: 12.097 a 14.824 tokens por segundo al leer prompts de 32K en la RTX 4090.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Asistente de codigo en local con contexto de 128K: el fichero de 15 GiB mantiene todos los expertos en tarjeta, lo que permite ventanas largas en una RTX 4090 a 321-378 tokens por segundo de decodificacion en sesiones de agente.
- Revision de repositorios y logs extensos: la tasa de lectura de prompts de 12.000 tokens por segundo sobre prompts de 32K permite procesar incidencias largas sin fragmentacion forzada.
- Generacion de salida estructurada (JSON, esquemas): el modelo alcanza 694-769 tokens por segundo en modo structured output, adecuado para pipelines que deben emitir respuestas con esquema.
- Agente autónomo con integracion de herramientas: el servidor expone APIs OpenAI y Anthropic, de modo que agentes existentes pueden apuntar a `localhost:8160` sin cambiar el codigo cliente.
- Analisis imagen-texto en local: la torre de vision integrada habilita descripcion y pregunta-respuesta sobre imagenes en hardware de consumo, sin enviar datos fuera.
- Prototipado de investigacion sobre MoE: la precision mixta por experto (2,5-6 bits) facilita estudiar efectos de cuantizacion heterogenea comparando los dos ficheros y la referencia NVFP4 de Basalt.
- Evaluacion de rendimiento con documentacion exhaustiva: el autor publica KL, coincidencia de token top, velocidades y resultados de tareas, util para calibrar metricas propias contra una referencia.

## Benchmarks y rendimiento

El autor no reporta MMLU, HumanEval ni GSM8K. Presenta metricas de calidad de cuantizacion (KL y coincidencia de token top frente a Q8_0) y de velocidad y tareas de agente.

| Fichero | Tamano | Expertos | KL, 13 textos | Mismo token top, 13 textos | KL, 16 textos | Mismo token top, 16 textos |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3-15GiB | 32,8 GB | 15,4 GiB | 0,039 | 94,4 % | 0,134 | 90,8 % |
| Qwen4-35B-A3B-XQ-EXL3-19GiB | 36,7 GB | 19,0 GiB | 0,032 | 95,0 % | 0,130 | 91,3 % |
| Basalt NVFP4 (comparacion) | 34,4 GB | 16,9 GiB | 0,044 | 94,0 % | 0,151 | 90,2 % |

Referencia: Q8_0 sobre 32.752 posiciones de texto reservado. El autor advierte que el Q8_0 de control, ejecutado en dos tarjetas distintas, arroja 0,087 de KL sobre los 16 textos, por lo que la ultima columna debe leerse contra ese valor y no contra cero. Tres de los 16 textos son transcripciones de agente que Q8_0 predice mal y dominan la media.

Velocidad en RTX 4090 sola, K/V fp16, borradores DFlash 2, media de tres ejecuciones (tokens por segundo):

| Configuracion | Conversacion | Salida estructurada | Prosa | Lectura de prompt de 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 | 769 | 285 | 12.097 |
| 19 GiB, tabla en NVMe | 319 | 697 | 280 | 13.063 |
| 15 GiB, `--ple-io ram` | 346 | 769 | 280 | 11.994 |
| 19 GiB, `--ple-io ram` | 335 | 694 | 275 | 12.994 |
| Basalt NVFP4, `--ple-io ram` | 366 | 766 | 293 | 14.824 |

Con un prompt de 112.829 tokens en contexto (K/V int8), el fichero de 15 GiB lee a 12.965 tok/s y escribe a 377 tok/s; el de 19 GiB, a 11.916 y 146 tok/s (parte de sus expertos pasan a RAM).

Gauntlet v3-small (6 tareas de codigo con pruebas ocultas, 10 turnos, temperatura 1,0, contexto 128K, tres ejecuciones):

| Fichero | Puntuacion por ejecucion (de 6) | Media | Tareas resueltas | Tokens por ejecucion | Decodificacion |
|---|---|---|---|---|---|
| 15 GiB | 4,01; 4,89; 3,83 | 4,24 | 8 de 18 | 123K | 353-378 tok/s |
| 19 GiB | 4,74; 4,41; 5,00 | 4,72 | 11 de 18 | 84K | 321-356 tok/s |

El autor senala que tres ejecuciones son insuficientes para asegurar la diferencia y que la tarea 04 (busqueda de causa en logs largos) no se resolvio en ninguna de las seis.

## Requisitos de hardware

- VRAM: 15,4 GiB de expertos para el fichero 15GiB y 19,0 GiB para el 19GiB; mas unos 11 GB de tabla n-gram si se usa `--ple-io ram`, y KV cache int8/fp16 segun contexto. El autor indica que con el fichero de 19 GiB y 33K de contexto ya hay 215 de los 10.240 expertos en RAM.
- GPU: RTX 40 (sm_89), una sola tarjeta; probado en RTX 4090. No probado en tarjetas de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y presumiblemente en otras RTX 40 con 24 GB; no verificado por debajo.
- Despliegue: exclusivamente Xolotl-Ada (build del 25 de diciembre de 2026 o posterior), con `xolotl-ada serve ... --max-context 131072 --kv int8 --vision dynamic`. No compatible con llama.cpp, exllamav3 ni el motor principal de Xolotl.
- Almacenamiento: NVMe recomendado; desde SATA la conversacion cae a unos 100 tok/s. La tabla n-gram (~11 GB) se lee del disco mientras el modelo escribe salvo con `--ple-io ram`.
- Latencia/throughput: 275-769 tok/s de decodificacion en RTX 4090 segun tarea; 12.000-14.800 tok/s en lectura de prompts de 32K; 146-377 tok/s de escritura con un prompt de 112.829 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs Q8_0, 13 textos) | Velocidad conversacion | Licencia | Formato/motor |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3 15GiB | 35B (3B activos) | 128K | 0,039 | 341-346 tok/s | Apache-2.0 | xolotl / Xolotl-Ada |
| Qwen4-35B-A3B-XQ-EXL3 19GiB | 35B (3B activos) | 128K | 0,032 | 319-335 tok/s | Apache-2.0 | xolotl / Xolotl-Ada |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B (3B activos) | 128K | 0,044 | 366 tok/s | Apache-2.0 | xolotl / Xolotl-Ada |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | referencia | no disponible | Apache-2.0 | safetensors (segun modelo base) |

La comparativa se limita a variantes del mismo modelo base; no se han publicado en la informacion disponible otros modelos equivalentes de la misma familia o tamano para contrastar.

## Limitaciones y advertencias

- Solo funciona en GPU de arquitectura sm_89 (RTX 40) y con una unica tarjeta; requiere Xolotl de 25 de diciembre de 2026 o posterior.
- Formato propietario `.xolotl`: llama.cpp, exllamav3 y el motor principal de Xolotl no pueden cargar estos ficheros, lo que bloquea despliegues habituales (Ollama, vLLM, TGI).
- Dependencia de la tabla n-gram (~11 GB): si reside en disco SATA, la generacion cae a ~100 tok/s; en RAM consume 11 GB adicionales.
- Con el fichero de 19 GiB y contexto creciente, parte de los expertos migra a RAM y el rendimiento de escritura cae (146 tok/s con prompt de 112.829 tokens frente a 377 del fichero de 15 GiB).
- Riesgo de alucinacion inherente al modelo base: no hay evaluaciones de seguridad ni de sesgos publicadas en la informacion disponible.
- Idiomas limitados a ingles y chino; no consta evaluacion en castellano.
- Calidad de cuantizacion con ruido: el Q8_0 de control ya presenta 0,087 de KL entre tarjetas, y tres de los 16 textos de evaluacion son transcripciones de agente mal predichas por la referencia, lo que sesga la media.
- Los 69,4 GB del repositorio incluyen contenido fuera del fichero de ejecucion; la descarga util es de ~33-37 GB por fichero.
- La licencia Apache-2.0 se hereda del base, pero se desconocen las obligaciones de atribucion concretas del formato EXL3 y de los drafters; el autor cita exllamav3 y Basalt/Basalt-Ada (MIT) como componentes.
- Las metricas de velocidad y tareas provienen de tres ejecuciones y el propio autor declara que son insuficientes para concluir diferencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- exllamav3: https://github.com/turboderp-org/exllamav3
- Basalt: https://github.com/jesdga95/basalt
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Fichero NVFP4 de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
