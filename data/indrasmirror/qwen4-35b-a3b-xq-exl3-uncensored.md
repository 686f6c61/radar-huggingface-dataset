# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored

## Resumen
Qwen4-35B-A3B-XQ-EXL3-Uncensored es una cuantizacion de precision mixta en formato EXL3 del modelo MoE Qwen4-35B-A3B de Qwen (Alibaba). El autor, IndrasMirror, comprime los 10.240 expertos enrutados de la arquitectura a bitrates individuales de entre 2,5 y 6 bits, generando dos ficheros (15,4 GiB y 19,0 GiB de expertos) pensados para ejecutarse en una unica GPU RTX 40 de 24 GB mediante el motor Xolotl-Ada.

El modelo conserva la torre de vision, el tokenizer y los drafters MTP y DFlash 2 del modelo base, y admite un fichero opcional de "uncensoring" de 656 KB que se aplica en tiempo de inferencia para eliminar rechazos en peticiones daninas (0 rechazos frente a 95 en 100 prompts daninos con el fichero activo). Su relevancia radica en ofrecer un MoE de 35.000 millones de parametros con capacidad multimodal (image-text-to-text) y 131.072 tokens de contexto en hardware de consumo, con velocidades de 280-769 tok/s en una RTX 4090.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con bloques de atencion y GDN, torre de vision, drafters MTP y DFlash 2 |
| Parametros totales | 35.000 millones (segun el identificador del modelo base; no se detalla el desglose en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configurado con `--max-context 131072` en el ejemplo; el articulo menciona prompts de 112.829 tokens) |
| Tipos de cuantizacion | EXL3 de precision mixta, con bitrate por experto entre 2,5 y 6 bits; K/V en int8 o fp16; ficheros de 15,4 GiB y 19,0 GiB de expertos |
| Idiomas soportados | En (ingles) y zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xolotl` (no compatible con GGUF, llama.cpp ni exllamav3); fichero adicional `.abl2` de 656 KB para el uncensoring |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 10.240 expertos enrutados. La cuantizacion XQ-EXL3 asigna a cada experto su propio bitrate entre 2,5 y 6 bits, en lugar de una cuantizacion uniforme, optimizando el compromiso entre tamano y fidelidad. Los ficheros incluyen la torre de vision, el tokenizer, el drafter MTP y el drafter DFlash 2; aproximadamente 11 GB de cada fichero corresponden a una tabla de n-gramas que se lee desde disco durante la generacion (o se carga en RAM con `--ple-io ram`).

El uncensoring se implementa como un fichero externo `.abl2` que, para las capas 8 a 33, elimina hasta dos direcciones del espacio de salida de cada bloque de atencion o GDN y de cada bloque de expertos, aplicado en GPU en cada token. No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion disponible. La fidelidad respecto al modelo base Q8_0 se mide con divergencia KL: 0,032 para el fichero de 19 GiB y 0,039 para el de 15 GiB sobre 13 textos de evaluacion.

## Capacidades
- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida.
- Contexto largo de hasta 131.072 tokens, con lectura de prompts de 112.829 tokens a 11.916-12.965 tok/s.
- Soporte de conversacion multi-turno y sesiones de agente (transcripciones de agente en el conjunto de evaluacion).
- Generacion de codigo y tareas de programacion agentica (evaluado con Gauntlet v3-small: 6 tareas, 10 turnos, 128K de contexto).
- API compatible con OpenAI y Anthropic en el servidor Xolotl-Ada.
- Modo de razonamiento ("thinking") segun la tabla de evaluacion del uncensor ("thinking off").
- Decodificacion especulativa con DFlash 2 (drafters incluidos en el fichero).
- Eliminacion opcional de rechazos mediante el fichero `.abl2`.

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales extensos de cliente y documentos de producto; el servidor expone APIs OpenAI y Anthropic para integrarlo con stacks existentes.
- Generacion de codigo en produccion: evaluado en tareas de programacion agentica con ocultos tests (Gauntlet v3-small), con 8 de 18 tareas resueltas en el fichero de 15 GiB y 11 de 18 en el de 19 GiB, a 321-378 tok/s en una RTX 4090.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con torre de vision permite describir o extraer informacion de imagenes en flujos de soporte o documentacion.
- Agentes autonomos de varios pasos: soporta sesiones de agente con transcripciones largas y contexto de 128K, adecuado para tareas de depuracion o busqueda en logs (aunque la tarea 04 de analisis de logs largos no se resolvio en ninguna ejecucion).
- Procesamiento de prompts muy largos: lectura de prompts de mas de 110.000 tokens a 11.900-13.000 tok/s, util para analisis de repositorios o documentos extensos.
- Despliegue en estacion de trabajo con GPU de consumo: cabe en una RTX 4090 de 24 GB (el fichero de 15 GiB mantiene todos los expertos en la tarjeta), lo que permite inferencia local sin infraestructura de servidor.
- Generacion de salida estructurada: 694-769 tok/s en modo structured output, adecuado para extraccion de datos y generacion de JSON en pipelines.
- Escenarios que requieren respuestas sin rechazos (previa evaluacion de riesgos): con el fichero `.abl2`, 0 rechazos en 100 prompts daninos frente a 95 sin el fichero; requiere responsabilidad del usuario.

## Benchmarks y rendimiento
| Metrica | 15 GiB (XQ-EXL3) | 19 GiB (XQ-EXL3) | Basalt NVFP4 (16,9 GiB) |
|---|---|---|---|
| KL vs Q8_0, 13 textos | 0,039 | 0,032 | 0,044 |
| Mismo top token, 13 textos | 94,4 % | 95,0 % | 94,0 % |
| KL vs Q8_0, 16 textos | 0,134 | 0,130 | 0,151 |
| Mismo top token, 16 textos | 90,8 % | 91,3 % | 90,2 % |
| Gauntlet v3-small (media de 3 ejecuciones, sobre 6) | 4,24 | 4,72 | no disponible |
| Tareas resueltas (de 18) | 8 | 11 | no disponible |

La evaluacion KL se realizo sobre 32.752 posiciones de texto reservado (codigo, sesiones de agente, razonamiento, web) con Q8_0 como referencia; el propio Q8_0 en dos tarjetas distintas da 0,087 en los 16 textos, lo que debe tenerse en cuenta al leer la ultima columna.

Rendimiento en una RTX 4090 (fp16 K/V, DFlash 2, media de 3 ejecuciones, tok/s):

| Configuracion | Conversacion | Salida estructurada | Prosa | Lectura de prompt 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 | 769 | 285 | 12.097 |
| 19 GiB, tabla en NVMe | 319 | 697 | 280 | 13.063 |
| 15 GiB, `--ple-io ram` | 346 | 769 | 280 | 11.994 |
| 19 GiB, `--ple-io ram` | 335 | 694 | 275 | 12.994 |
| Basalt NVFP4, `--ple-io ram` | 366 | 766 | 293 | 14.824 |

Con un prompt de 112.829 tokens (int8 K/V), el fichero de 15 GiB lee a 12.965 tok/s y escribe a 377 tok/s; el de 19 GiB, a 11.916 y 146 tok/s (parte de sus expertos se ha movido a RAM).

## Requisitos de hardware
- VRAM estimada: fichero de 15,4 GiB de expertos (todos permanecen en la tarjeta de 24 GB) o 19,0 GiB de expertos (a 33K de contexto, 215 de los 10.240 expertos ya se ejecutan desde RAM; a contextos mayores, mas expertos migran a RAM).
- GPU recomendadas: RTX 40 de 24 GB (RTX 4090 probada); solo arquitectura sm_89, una unica tarjeta. No probado en tarjetas de 16 GB.
- No hay soporte para A100/H100 en la informacion disponible; el motor exige tarjetas RTX 40.
- Opciones de despliegue: Xolotl-Ada (compilacion propia, servidor con APIs OpenAI y Anthropic); no compatible con llama.cpp, exllamav3 ni GGUF.
- Almacenamiento: NVMe recomendado (la tabla de n-gramas de ~11 GB se lee durante la generacion; desde SATA la conversacion cae a ~100 tok/s). Con `--ple-io ram` la tabla se mantiene en RAM (11 GB).
- Latencia y throughput: 280-769 tok/s segun modo en RTX 4090; lectura de prompts 32K a ~12.000-13.000 tok/s.
- Requiere Xolotl de 25 de diciembre de 2026 o posterior para el fichero `.abl2`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (KL, 16 textos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3 15 GiB | 35.000 M (MoE) | 131.072 | 0,134 (90,8 % top token) | Apache-2.0 | Hugging Face, motor Xolotl-Ada |
| Qwen4-35B-A3B-XQ-EXL3 19 GiB | 35.000 M (MoE) | 131.072 | 0,130 (91,3 % top token) | Apache-2.0 | Hugging Face, motor Xolotl-Ada |
| Qwen4-35B-A3B-Basalt NVFP4 (16,9 GiB) | 35.000 M (MoE) | no disponible | 0,151 (90,2 % top token) | no disponible | Hugging Face, Basalt/Basalt-Ada |
| Qwen4-35B-A3B-XQ-Uncensored (GGUF) | 35.000 M (MoE) | no disponible | no disponible | no disponible | Hugging Face, compatibilidad GGUF |

## Limitaciones y advertencias
- Solo funciona en tarjetas RTX 40 (`sm_89`), una sola tarjeta; probado en RTX 4090, no en tarjetas de 16 GB.
- Formato propietario `.xolotl`: incompatible con GGUF, llama.cpp y exllamav3; requiere Xolotl-Ada de 25 de diciembre de 2026 o posterior (y compilacion de esa misma noche para el fichero `.abl2`).
- El fichero `.abl2` elimina rechazos (0 rechazos en 100 prompts daninos frente a 95 sin el); el modelo seguira peticiones daninas, por lo que la responsabilidad de uso recae en el usuario.
- La tabla de n-gramas de ~11 GB se lee desde disco; desde SATA la velocidad de conversacion cae a ~100 tok/s.
- Solo idiomas en y zh; no se declaran otros.
- Riesgo de alusiones y sesgos: no se documentan sesgos especificos en la informacion disponible; la cuantizacion introduce pequenas desviaciones frente a Q8_0 (KL 0,039-0,134).
- El fichero de 19 GiB desplaza expertos a RAM a partir de ~33K de contexto, lo que reduce el rendimiento de escritura (146 tok/s con 112K de contexto frente a 377 tok/s del de 15 GiB).
- Las evaluaciones de Gauntlet se hicieron con solo tres ejecuciones por fichero, insuficientes segun el propio autor para establecer la diferencia; la tarea 04 (busqueda de causa en logs largos) no se resolvio en ninguna de las seis ejecuciones.
- No se proporcionan datos de entrenamiento del modelo base ni de sesgos del mismo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF uncensored: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Motor Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- Fichero NVFP4 de comparacion (Basalt): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Basalt: https://github.com/jesdga95/basalt
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- exllamav3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
