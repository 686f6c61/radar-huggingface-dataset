# litert-community/Qwen3-0.6B-int4

## Resumen

Qwen3-0.6B-int4 es una version cuantizada a INT4 del modelo Qwen3-0.6B de Alibaba Qwen, publicada por la comunidad litert-community en el formato `.litertlm` para el runtime LiteRT-LM de Google (Android, iOS, escritorio y sistemas embebidos). El modelo base es un transformer de 0,6 mil millones de parametros con modo de razonamiento hibrido (etiquetas think), disenado para ejecucion local en dispositivos con recursos limitados.

La relevancia de esta build reside en su tamano: cada fichero ocupa unos 329 MiB (aproximadamente 6,9 veces menos que el checkpoint bf16 original de 2,2 GiB), lo que permite cargarlo rapido y mantener un consumo de memoria reducido en telefonos. El repositorio incluye dos variantes: una con el modo de razonamiento activado por defecto y otra con el bloque de razonamiento precerrado, pensada para respuestas cortas y directas con una latencia aproximadamente dos veces menor en CPU.

La cuantizacion es `dynamic_int4_block32` (pesos INT4 con bloques de 32 y activaciones en fp32), con una longitud maxima de cache KV de 1280 tokens y firmas de prefill exponenciales (8, 64, 128, 256, 512 y 1024) para evitar el relleno innecesario en prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, razonamiento hibrido) |
| Parametros totales | 0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1280 tokens (cache KV maximo configurado) |
| Tipos de cuantizacion | INT4 dinamico por bloques de 32 (`dynamic_int4_block32`), activaciones fp32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); checkpoint fuente `Qwen/Qwen3-0.6B` en bf16 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-0.6B, un transformer denso de la familia Qwen3 con capacidad de razonamiento hibrido: puede generar una cadena de pensamiento entre etiquetas think antes de la respuesta final, o responder directamente si se le indica. LiteRT-LM fija el formato de prompt dentro del fichero, por lo que el modo de razonamiento queda determinado por cada build: el fichero estandar incrusta la plantilla Jinja de chat ChatML de Qwen3 (y sigue siendo controlable si el runtime permite pasar `enable_thinking`), mientras que el fichero "nothink" prellena un bloque think vacio y cerrado en el turno del asistente.

La conversion se realizo con `litert-torch` (API generativa, anteriormente `ai-edge-torch`) desde el checkpoint PyTorch original en bf16. La cuantizacion `dynamic_int4_block32` reduce el tamano de 2,2 GiB a 329 MiB. Se incrustan el tokenizer (desde `tokenizer.json`) y los tokens de parada (`151645` y `151643`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento hibrido: modo con cadena de pensamiento (etiquetas think) y modo directo sin razonamiento.
- Conversacion multiturno con plantilla ChatML.
- Ejecucion en dispositivo (on-device) en Android, iOS, escritorio y embebido mediante LiteRT-LM.
- Backends CPU (XNNPACK) y GPU (OpenCL / `LITERT_CL`).
- Soporte de streaming de respuestas en la API de conversacion de LiteRT-LM.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de salud en wearable: la variante "nothink" se diseno para un asistente de salud vestible en el que un telefono envia respuestas cortas a un reloj; su latencia menor en CPU y la ausencia de cadena de pensamiento que filtrar lo hacen adecuado para ese flujo.
- Asistente conversacional offline en movil: con 329 MiB por fichero y un pico de RSS de 730-770 MB en GPU, cabe en telefonos de gama alta y permite conversaciones sin conexion.
- Clasificacion y resumen de textos cortos en el dispositivo: prompts de hasta 1280 tokens con prefill rapido (1383-1416 tok/s en GPU) para tareas de extraccion o etiquetado local.
- Autocompletado y generacion de texto en aplicaciones Android: integracion via API Kotlin de LiteRT-LM con streaming de tokens.
- Prototipado de agentes locales de bajo coste: el modelo puede servir como componente de generacion en pipelines embebidos donde no hay acceso a la nube.
- Evaluacion de modelos cuantizados en investigacion: permite medir el impacto de INT4 block32 frente al checkpoint bf16 en tareas de razonamiento y generacion.

## Benchmarks y rendimiento

Mediciones en dispositivo (Samsung Galaxy S26, Snapdragon 8 Elite Gen 5, Android 16, litert-lm v0.16.0, prompt fijo de ~205 tokens, dos ejecuciones por backend):

| Fichero | Backend | Prefill | Decode | TTFT | Peak RSS |
|---|---|---|---|---|---|
| `qwen3_0.6b_q4_block32_ekv1280.litertlm` | GPU (OpenCL) | 1383-1396 tok/s | 39,5-45,4 tok/s | 0,17 s | 730-731 MB |
| `qwen3_0.6b_q4_block32_ekv1280.litertlm` | CPU (XNNPACK) | 221-281 tok/s | 37,9-42,1 tok/s | 0,74-0,94 s | 981-1037 MB |
| `qwen3_0.6b_nothink_q4_block32_ekv1280.litertlm` | GPU (OpenCL) | 1404-1416 tok/s | 44,2-50,0 tok/s | 0,17 s | 761-770 MB |
| `qwen3_0.6b_nothink_q4_block32_ekv1280.litertlm` | CPU (XNNPACK) | 311-313 tok/s | 47,2-47,3 tok/s | 0,68 s | 1032-1036 MB |

La GPU acelera el prefill entre 4,5 y 6,3 veces respecto a la CPU del mismo telefono, con un TTFT de 0,17 s frente a 0,68-0,94 s. El decode es practicamente equivalente entre backends. El pico de RSS es un 25 % menor en GPU, aunque la inicializacion del motor en GPU tarda 2,7-5,6 s frente a 0,9-1,3 s en CPU. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: fichero de 329 MiB; pico de RSS medido de 730-770 MB en GPU y 981-1037 MB en CPU.
- GPU recomendadas: Snapdragon 8 Elite Gen 5 (medido); cualquier GPU movil compatible con OpenCL en LiteRT-LM.
- Cabe en GPU de consumo: si, en telefonos de gama alta y en GPU de escritorio compatibles con LiteRT-LM; no se detallan modelos concretos de escritorio.
- Opciones de despliegue: LiteRT-LM (Android/Kotlin, iOS, escritorio, embebido) con backends CPU (XNNPACK) y GPU (OpenCL); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 1383-1416 tok/s en GPU y 221-313 tok/s en CPU; decode de 37,9-50,0 tok/s; TTFT de 0,17 s en GPU y 0,68-0,94 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-int4 (este) | 0,6B | 1280 tokens (cache KV) | `.litertlm` | Apache 2.0 | Optimizado para LiteRT-LM on-device |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la informacion | bf16 (safetensors) | Apache 2.0 | Checkpoint fuente, 2,2 GiB |
| Alternativas de <1B en formato GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documenta soporte de castellano.
- La longitud de contexto efectiva esta limitada a 1280 tokens por la cache KV configurada.
- La cuantizacion INT4 puede degradar la calidad frente al checkpoint bf16; no se aportan metricas de esa perdida.
- El modo de razonamiento queda fijado por fichero en LiteRT-LM; con el fichero estandar puede ser necesario filtrar el bloque de razonamiento antes de mostrar la respuesta.
- No se documentan capacidades de tool calling, agentes ni vision, lo que limita su uso en pipelines complejos.
- Riesgo de alucinacion propio de un modelo de 0,6B; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la build cuantizada deben verificarse por separado.
- La inicializacion en GPU tarda 2,7-5,6 s por proceso, lo que puede ser relevante en aplicaciones con arranques frecuentes.
- El formato `.litertlm` requiere LiteRT-LM; no es directamente compatible con runtimes como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-0.6B-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- litert-torch: https://github.com/google-ai-edge/litert-torch
- Ejemplos LiteRT: https://github.com/google-ai-edge/litert-samples
- Paper Qwen3: https://arxiv.org/abs/2505.09388
