# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-EXL3-Uncensored es una cuantizacion mixta de precisión del modelo base Qwen4-35B-A3B, publicada por IndrasMirror. Se dirige a tarjetas con 24 GB de VRAM (en concreto RTX 40), donde el modelo base en su formato original no cabe. La cuantizacion mantiene los 10.240 expertos enrutados del modelo en EXL3, cada uno con una tasa de bits propia entre 2,5 y 6 bits, y se distribuye en dos archivos de 32,8 GB y 36,7 GB.

El modelo es multimodal (pipeline image-text-to-text), admite contexto de hasta 131.072 tokens de forma estándar y 524.288 tokens con el motor configurado, y soporta inglés y chino. Se ejecuta con el motor Xolotl-Ada, que expone APIs compatibles con OpenAI y Anthropic y aplica una ablacion de "uncensor" como archivo separado de 656 KB en tiempo de inferencia, de modo que sin ese archivo se obtiene el Qwen4 sin modificar. La licencia es Apache 2.0.

La relevancia actual radica en que demuestra que un MoE de 35B con 3B activos puede correr en una GPU de consumo mediante cuantizacion heterogenea por experto, con una degradacion medida frente a Q8_0 (KL de 0,032 en el archivo de 19 GiB sobre 13 textos) y velocidades de cientos de tokens por segundo en generacion y decenas de miles al leer prompts de 32K. El repositorio se actualizo el 25 de diciembre de 2026 para anadir el archivo de uncensor; los archivos de modelo son los mismos que los de la version anterior del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de transformer con bloques de atencion y bloques GDN; decodificacion especulativa con drafters MTP y DFlash 2 |
| Parametros totales | 35B (según denominacion del modelo base); no disponible el desglose exacto |
| Parametros activos | 3B (según denominacion del modelo base) |
| Longitud de contexto | 131.072 tokens estándar; hasta 524.288 tokens con el motor Xolotl-Ada |
| Tipos de cuantizacion | EXL3 mixto por experto, entre 2,5 y 6 bits; dos variantes: 15,4 GiB y 19,0 GiB de expertos; KV cache en fp16 o int8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xolotl` (propietario de Xolotl-Ada); tabla de n-gramas de unos 11 GB permanece en disco; empaquetado el vision tower, tokenizer, drafter MTP y drafter DFlash 2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 10.240 expertos enrutados y una rama de vision. La ficha del autor describe la arquitectura con bloques de atencion y bloques GDN (linear attention), y la cuantizacion XQ-EXL3 asigna a cada uno de los expertos enrutados un bitrate entre 2,5 y 6 bits, en lugar de un unico bitrate global. Los archivos incluyen dos drafters (MTP y DFlash 2), que se usan para decodificacion especulativa verificada contra el modelo.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO en la informacion proporcionada. La unica innovacion tecnica documentada es la propia cuantizacion heterogenea y el mecanismo de uncensoring: la ablacion elimina hasta dos direcciones del espacio de activacion de bloques de atencion, GDN y expertos, en las capas 8 a 33, para cada token, aplicando el archivo `.abl2` durante la ejecucion. Segun el autor, con el archivo cargado el modelo rechazo 0 de 100 prompts daninos y 0 de 100 inofensivos, frente a 95 y 2 respectivamente sin el.

## Capacidades

- Generacion de texto multimodal: acepta imagen y texto en entrada (pipeline image-text-to-text), con torre de vision incluida.
- Razonamiento y generacion de codigo, derivados del modelo base Qwen4.
- Soporte de salida estructurada: el autor reporta velocidad de 694 a 769 tokens/s en modo structured output.
- Uso de contexto largo: hasta 131.072 tokens por defecto y 524.288 configurado, con KV en int8.
- Servidor HTTP con APIs compatibles con OpenAI y Anthropic a traves de `xolotl-ada serve`.
- Decodificacion especulativa integrada con drafters MTP y DFlash 2, verificados contra el modelo.
- Composicion en tiempo de carga de fine-tunes externos: override de atencion (Swift), y pila de LoRA (Sparkle + Unbound) sin VRAM adicional.
- Multilingue limitado a ingles y chino.
- Modo "thinking" desactivable (el autor mide rechazos con thinking off).

## Casos de uso

- Despliegue local en RTX 4090 de 24 GB: el modelo cabe en una unica tarjeta de consumo con KV en fp16 y la tabla de n-gramas en NVMe (unos 11 GB en disco); sirve para pruebas de desarrollo e inferencia personal sin infraestructura de centro de datos.
- Generacion de codigo asistida en IDE: el modelo corre con la API de OpenAI, por lo que puede conectarse a asistentes existentes que hablan esa interfaz, con throughput de 319 a 341 tokens/s en conversacion.
- Salida estructurada en pipelines: el autor reporta 697 a 769 tokens/s en structured output, lo que resulta adecuado para extraccion de campos JSON y tuberias CI/CD que validan esquemas.
- Analisis multimodal de imagenes y documentos: al aceptar imagen y texto en entrada y usar vision dinamica (`--vision dynamic`), puede procesarse documentacion escaneada o capturas dentro de conversaciones largas.
- Conversaciones largas con contexto de 524.288 tokens: configurando `--max-context 524288 --kv int8` y las tres fine-tunes, el autor probo conversaciones codigo/explicacion/relato y lectura de prompts de 104.757 tokens.
- Evaluacion de research sobre uncensoring y abliteration: el repositorio permite comparar el comportamiento con y sin el archivo `.abl2`, con metricas de rechazo y KL frente a Q8_0, util para estudios de alineacion.
- Experimentacion con fine-tunes en tiempo de carga: el override de atencion Swift y la pila LoRA Sparkle + Unbound permiten probar variantes sin entrenar ni duplicar pesos; cuesta unos 3 segundos adicionales en el arranque.

## Benchmarks y rendimiento

Metricas de fidelidad frente a Q8_0 publicadas por el autor (32.752 posiciones de texto retenido: codigo, sesiones de agente, razonamiento y web; menor KL es mejor):

| Archivo | Tamano | Expertos | KL, 13 textos | Mismo top token, 13 textos | KL, 16 textos | Mismo top token, 16 textos |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3-15GiB.xolotl | 32,8 GB | 15,4 GiB | 0,039 | 94,4 % | 0,134 | 90,8 % |
| Qwen4-35B-A3B-XQ-EXL3-19GiB.xolotl | 36,7 GB | 19,0 GiB | 0,032 | 95,0 % | 0,130 | 91,3 % |
| Qwen4-35B-A3B-Basalt (NVFP4, jesdga) | 34,4 GB | 16,9 GiB | 0,044 | 94,0 % | 0,151 | 90,2 % |

Efecto del archivo de uncensor sobre la fidelidad (mismo test, 13 textos):

| Variante | KL sin uncensor | KL con uncensor | Mismo top token sin | Mismo top token con |
|---|---|---|---|---|
| 15 GiB | 0,039 | 0,051 | 94,4 % | 93,5 % |
| 19 GiB | 0,036 | 0,044 | 94,7 % | 93,8 % |

Sobre los 16 textos: 0,134 y 0,162 para 15 GiB, y 0,134 y 0,154 para 19 GiB. El autor advierte de que tres de los 16 textos son transcripciones de agente que el propio Q8_0 predice mal, y que Q8_0 en dos tarjetas distintas ya difiere en 0,087 sobre los 16 textos, por lo que el KL global debe leerse frente a esa referencia y no frente a 0.

Velocidad en una RTX 4090, modelo plano, K/V fp16, DFlash 2 con dos drafts, media de tres ejecuciones (tokens/s):

| Archivo | Conversacion | Salida estructurada | Prosa | Lectura de prompt 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 | 769 | 285 | 12.097 |
| 19 GiB, tabla en NVMe | 319 | 697 | 280 | 13.063 |
| 15 GiB, `--ple-io ram` | 346 | 769 | 280 | 11.994 |
| 19 GiB, `--ple-io ram` | 335 | 694 | 275 | 12.994 |
| Basalt NVFP4, `--ple-io ram` | 366 | 766 | 293 | 14.824 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: los expertos ocupan 15,4 GiB (archivo de 15 GiB) o 19,0 GiB (archivo de 19 GiB). El autor indica que las cuatro ejecuciones medidas con el uncensor dejaron 1.700 MiB libres de la tarjeta.
- GPU: el autor la valida en una RTX 40 con 24 GB (RTX 4090). Para el archivo de 19 GiB, 24 GB dejan poco margen con contexto largo y KV int8.
- Almacenamiento: unos 11 GB de cada archivo corresponden a la tabla de n-gramas, que permanece en disco; se recomienda descargar a un NVMe. El repositorio completo mide 69,4 GB.
- Opciones de despliegue: Xolotl-Ada (compilado desde el repositorio `Indras-Mirror/Xolotl`, rama `src/ada`), con servidor que habla las APIs de OpenAI y Anthropic. El autor menciona ademas una entrega en GGUF en el mismo perfil de organizacion, lo que abre llama.cpp/Ollama, aunque no detalla la compatibilidad.
- Throughput: 319 a 346 tokens/s en conversacion, 694 a 769 tokens/s en salida estructurada, 275 a 285 tokens/s en prosa y 12.000 a 15.000 tokens/s al leer un prompt de 32K, todo en una RTX 4090. El archivo NVFP4 de Basalt es un 6 % mas rapido en conversacion y un 24 % mas rapido leyendo prompts que el archivo de 15 GiB.
- Para composicion de fine-tunes y 524.288 de contexto se requiere Xolotl de 25 de diciembre de 2026, commit `21392bd315` o posterior.

## Comparativa con modelos similares

| Modelo | Tipo / tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3 (15 GiB) | MoE 35B/3B, EXL3, 15,4 GiB | 131K / 524K | `.xolotl` | Apache 2.0 | KL 0,039 y 0,134 en 13 y 16 textos; 341 tok/s en conversacion |
| Qwen4-35B-A3B-XQ-EXL3 (19 GiB) | MoE 35B/3B, EXL3, 19,0 GiB | 131K / 524K | `.xolotl` | Apache 2.0 | KL 0,032 y 0,130; 319 tok/s; deja 1,7 GiB libres en 4090 |
| Qwen4-35B-A3B-Basalt (jesdga, NVFP4) | MoE 35B/3B, NVFP4, 16,9 GiB | no disponible | NVFP4 | no disponible | KL 0,044 y 0,151; 366 tok/s en conversacion, 14.824 leyendo 32K |
| Qwen/Qwen4-35B-A3B (modelo base) | MoE 35B/3B, peso completo | no disponible | safetensors | Apache 2.0 | No cabe en 24 GB; Q8_0 es la referencia de KL del autor |

No hay en la informacion proporcionada datos de contexto, licencia ni rendimiento de Basalt mas alla de su KL y su velocidad.

## Limitaciones y advertencias

- El modelo esta modificado intencionadamente para no rechazar peticiones daninas (segun el autor, 0 rechazos en 100 prompts daninos frente a 95 sin el archivo). La responsabilidad de uso recae en quien despliega; no es apto para entornos sin control de contenido.
- La cuantizacion y el uncensoring reducen la fidelidad frente a Q8_0: KL pasa de 0,032 a 0,044 en el archivo de 19 GiB y de 0,039 a 0,051 en el de 15 GiB sobre 13 textos.
- El conteo de rechazos se mide por las palabras iniciales de la respuesta y con thinking desactivado; con fine-tunes cargados el autor observa entre 1 y 3 rechazos en 100 prompts daninos.
- Cobertura linguistica limitada a ingles y chino; no hay datos de rendimiento en otros idiomas.
- La tabla de n-gramas (unos 11 GB) debe residir en disco; el despliegue no es autocontenido en una sola tarjeta.
- El formato `.xolotl` solo es consumible por el motor Xolotl-Ada del propio autor; requiere descargar y compilar el codigo (commit concreto o posterior para las funciones de fine-tunes).
- Riesgo de alucinacion: no se han publicado mediciones en la informacion disponible; el autor destaca que Q8_0 mismo falla en transcripciones de agente.
- Licencia Apache 2.0 declarada en la ficha, pero el modelo base Qwen4-35B-A3B y los fine-tunes de terceros (Swift, Sparkle, Unbound) tienen sus propias condiciones que deben verificarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Entrega GGUF del mismo autor: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Basalt NVFP4 (comparativa): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Swift-Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Qwen4-35B-A3B-Unbound-LoRA (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
