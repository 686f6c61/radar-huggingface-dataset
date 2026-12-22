# kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-31B-it-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF del modelo denso Gemma 4 31B en su variante instruction-tuned (IT), desarrollado por Google DeepMind y redistribuido por el usuario kingjones777. El objetivo concreto de esta ficha es ofrecer pesos optimizados para el AMD Ryzen AI Max+ 395 con grafica Radeon 8060S (gfx1151, familia Strix Halo) y 128 GB de memoria unificada, empleando tipos de tensor personalizados ROCmFP4 y ROCmFPX que no son compatibles con cargadores GGUF genericos.

El modelo base tiene 30.697.345.596 parametros (~31B densos), es multimodal (image-text-to-text) y se distribuye en variantes que van desde 16,44 GiB en Q4_0 ROCmFP4 hasta 30,04 GiB en Q8_0 ROCmFPX AGENT. Incluye un asistente MTP (multi-token prediction) en Q8_0 para decodificacion especulativa y un proyector de vision BF16 separado. La relevancia actual radica en que permite ejecutar un modelo de 31B con vision sobre hardware AMD de consumo con memoria unificada, un nicho historicamente mal cubierto por el ecosistema CUDA.

La licencia declarada en el Hub es `gemma`, mientras que la model card del autor afirma que la model card upstream de Google lista Apache 2.0; esta discrepancia debe verificarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B IT); no se detalla en la informacion disponible si emplea atencion lineal u otras variantes |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de ejecucion usan `-c 4096` y `-c 10240` |
| Tipos de cuantizacion | Q4_0 ROCmFP4 (4,60 BPW), Q6_0 ROCmFPX (7,45 BPW), Q8_0 ROCmFPX (8,26 BPW), Q8_0 ROCmFPX AGENT (8,40 BPW); asistente MTP en Q8_0; proyector de vision BF16 |
| Idiomas soportados | No disponible |
| Licencia | `gemma` segun el Hub; la model card del autor cita Apache 2.0 en el modelo upstream (discrepancia sin resolver) |
| Formato de pesos | GGUF con tipos de tensor personalizados ROCmFP4/ROCmFPX; `mmproj-BF16.gguf` para vision; `mtp-gemma-4-31B-it-Q8_0.gguf` como asistente |
| Tamano del repositorio | 111,9 GB |
| Pipeline | image-text-to-text |
| Biblioteca | gguf |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT de Google DeepMind, un transformer denso de ~31B parametros en version instruction-tuned. Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card upstream de Google, que no se ha incluido en la informacion proporcionada.

La innovacion tecnica de esta redistribucion es la cuantizacion post-entrenamiento con tipos de tensor ROCmFP4 y ROCmFPX, generados con las herramientas ROCmFPX, orientados a las unidades matriciales de las GPU Radeon integradas en Strix Halo. Se anade un asistente MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa: con 3 propuestas de draft, la generacion pasa de 10,88 a 15,33 tok/s con 2.048 tokens de entrada y de 10,57 a 18,41 tok/s con 8.192 tokens de entrada, con continuaciones identicas a los controles greedy. El autor advierte que estas cuantizaciones son post-entrenamiento y no deben mezclarse con el release QAT de Google (`gemma-4-31B-it-qat-q4_0-gguf`), que usa pesos entrenados por separado.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned (chat completions via API compatible con OpenAI en Super Roc).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Decodificacion especulativa con asistente MTP Q8_0, con hasta 3-5 tokens de draft por paso.
- Generacion de codigo: los tests del autor incluyen Python (53,10 tok/s en prompts cortos) y SQL (38,93 tok/s), con salida en bloques Markdown.
- Redaccion de prosa: 19,91-20,81 tok/s en prompts de ~2.000-3.575 tokens.
- Capacidad de razonamiento multi-paso y agentes: existe una variante etiquetada AGENT (Q8_0 ROCmFPX AGENT) orientada a ese uso, aunque la model card no detalla que capacidades adicionales aporta.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo AMD: con 53,10 tok/s en Python y 38,93 tok/s en SQL sobre prompts cortos, el modelo es adecuado para autocompletado y generacion de scripts en un entorno sin GPU NVIDIA, usando el servidor Super Roc con API compatible con OpenAI.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text con `mmproj-BF16.gguf` permite extraer informacion de capturas, diagramas o documentos escaneados; conviene levantar un servidor dedicado solo para vision, ya que el autor reporta abortos al combinar imagen y drafting.
- Analisis de codigo en repositorios con contexto largo: los 10.240 tokens de contexto configurados en el ejemplo de servidor permiten cargar varios ficheros y mantener conversaciones multi-turno sobre un mismo proyecto.
- Generacion de texto en servidor local para equipos pequenos: el rendimiento de 20 tok/s en prosa con prompts de ~2.000-3.575 tokens es suficiente para resumenes, redaccion asistida y clasificacion de documentos en un unico nodo Strix Halo.
- Decodificacion especulativa como banco de pruebas: la pareja Q4 COHERENT + asistente MTP Q8_0 sirve para evaluar tecnicas de draft-based decoding en hardware ROCm, con ganancias medidas de 1,84x a 2,33x segun la variante.
- Despliegue de un asistente conversacional multimodal en un portatil o mini-PC con 128 GB de memoria unificada: el modelo Q4 COHERENT (16,44 GiB) deja margen para el asistente MTP y el proyector de vision dentro del presupuesto de memoria.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes publicadas (Q4 ROCmFP4, Q6/Q8 ROCmFPX, Q8 AGENT) permiten medir el compromiso entre calidad y velocidad (de 21,68 a 15,34 tok/s con MTP) en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad de inferencia del autor:

| Medicion | Entrada (tokens) | Salida (tokens) | Prefill (tok/s) | Generacion sin MTP (tok/s) | Generacion con MTP (tok/s) |
|---|---:|---:|---:|---:|---:|
| Continuacion fija | 2.048 | 128 | 316,3 | 10,88 | 15,33 |
| Continuacion fija | 8.192 | 128 | 290,8 | 10,57 | 18,41 |
| Prosa | 2.038 | 128 | 456,22 | 20,27 | - |
| Prosa | 2.030 | 128 | 451,37 | 20,81 | - |
| Prosa | 3.575 | 96 | 460,55 | 19,91 | - |
| Python | 67 | 108 | 129,21 | 53,10 | - |
| SQL | 79 | 50 | 120,18 | 38,93 | - |

El release Super Roc v0.26.9 registro 399 tok/s de prefill en un prompt de 4K y 30,6 tok/s en una prueba de generacion de codigo con ruta de prompt F16 y MTP. Las mediciones con llama.cpp ROCmFPX (300 tokens de decode, ROCm 7.2.4) son:

| Fichero | Tamano | BPW | Decode + MTP (tok/s) | Decode solo (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|---:|
| Q4_0 ROCmFP4 COHERENT | 16,44 GiB | 4,60 | 21,68 | 11,77 | 1,84x |
| Q6_0 ROCmFPX AGENT | 26,63 GiB | 7,45 | 14,82 | 7,33 | 2,02x |
| Q8_0 ROCmFPX | 29,54 GiB | 8,26 | 14,86 | 6,71 | 2,21x |
| Q8_0 ROCmFPX AGENT | 30,04 GiB | 8,40 | 15,34 | 6,57 | 2,33x |

## Requisitos de hardware

- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada. No hay datos para otras GPU.
- VRAM/memoria unificada estimada: 16,44 GiB para Q4_0 ROCmFP4 COHERENT; 26,63 GiB para Q6_0 ROCmFPX AGENT; 29,54-30,04 GiB para las variantes Q8_0. A ello se suma el asistente MTP Q8_0 y, si se usa vision, el proyector BF16.
- GPU recomendadas: no disponible fuera del ecosistema AMD ROCm/Strix Halo. Las variantes ROCmFP4/ROCmFPX no estan pensadas para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos AMD con memoria unificada de 64-128 GB (la variante Q4 ocupa 16,44 GiB). No se ha verificado en GPU de consumo con VRAM dedicada.
- Opciones de despliegue: Super Roc (`superroc serve llm`) con API compatible con OpenAI en `/v1/chat/completions`; llama.cpp (`llama-server`) con soporte ROCmFPX. Un cargador GGUF generico puede rechazar estos ficheros por los tipos de tensor personalizados.
- Latencia y throughput: ver la tabla de benchmarks. En resumen, 15-22 tok/s de generacion con MTP en Q4 y 14-15 tok/s en Q8, con prefill de 290-460 tok/s segun el motor y la longitud del prompt.
- Vision: requiere `mmproj-BF16.gguf` y ejecutar sin MTP; el autor recomienda un servidor separado porque el build ROCmFPX puede abortar al combinar imagen y drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-ROCmFP4-GGUF (esta ficha) | ~31B densos | No disponible | 15,34-21,68 tok/s con MTP en Strix Halo | `gemma` en el Hub / Apache 2.0 citado upstream | GGUF en Hugging Face |
| google/gemma-4-31B-it | ~31B densos | No disponible | No disponible | Apache 2.0 segun la model card citada | Pesos originales en Hugging Face |
| google/gemma-4-31B-it-qat-q4_0-gguf | ~31B densos | No disponible | No disponible | No disponible | GGUF QAT en Hugging Face |
| kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF | 26B-A4B (MoE) | No disponible | No disponible | No disponible | GGUF en Hugging Face |

La comparativa con modelos de otros fabricantes (Llama, Qwen, Mistral) no esta disponible en la informacion proporcionada. La diferencia clave frente al checkpoint original y al QAT de Google es el formato: estos GGUF usan tipos ROCmFP4/ROCmFPX y un asistente MTP propio, por lo que no son intercambiables con las cuantizaciones estandar.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor ROCmFP4 y ROCmFPX pueden ser rechazados por cargadores GGUF genericos; se necesita Super Roc o un build de llama.cpp con soporte ROCmFPX.
- Vision y decodificacion especulativa no pueden combinarse en el build ROCmFPX probado: el proceso puede abortar. Hay que usar servidores separados.
- Las cuantizaciones son post-entrenamiento y no equivalen al release QAT de Google; mezclar pesos del modelo y del asistente entre releases puede degradar la calidad.
- Discrepancia de licencia: el Hub declara `gemma` y la model card del autor cita Apache 2.0 para el modelo upstream. Es imprescindible verificar los terminos reales antes de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue sin verificacion.
- Longitud de contexto: no disponible; los ejemplos de despliegue usan 4.096 y 10.240 tokens, pero no se confirma cual es el maximo del modelo.
- Los datos de rendimiento provienen de un unico hardware (Ryzen AI Max+ 395) y, en parte, de builds experimentales de Super Roc; el propio autor advierte que los builds publicados pueden rendir de forma distinta.
- El repositorio ocupa 111,9 GB, lo que exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Asistente upstream: https://huggingface.co/google/gemma-4-31B-it-assistant
- Release QAT de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Variante 26B-A4B para Strix Halo: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF
- Herramientas ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Super Roc (runtime): https://github.com/kingjones30/superroc
- Changelog de Super Roc v0.26.9: https://github.com/kingjones30/superroc/blob/v0.26.9/CHANGELOG.md#0263---2026-12-19
- Mediciones originales y comprobaciones de vision: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/blob/4e3682b1fbb8cfdc69cbd5b328a07f182f9da469/README.md
- Fichero Q4 COHERENT: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/gemma-4-31B-it-Q4_0_ROCMFP4_COHERENT.gguf
- Asistente MTP Q8: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/mtp-gemma-4-31B-it-Q8_0.gguf
- Proyector de vision: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/mmproj-BF16.gguf
