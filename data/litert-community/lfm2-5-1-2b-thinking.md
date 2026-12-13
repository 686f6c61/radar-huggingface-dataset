# litert-community/LFM2.5-1.2B-Thinking

## Resumen

LFM2.5-1.2B-Thinking es la variante de razonamiento del modelo estrella de Liquid AI, una arquitectura híbrida conv-attention de 1.200 millones de parametros que resuelve problemas dentro de etiquetas think antes de emitir una respuesta. Este repositorio concreto, publicado por la comunidad litert-community, no contiene los pesos originales en safetensors sino una conversion al formato `.litertlm` de LiteRT-LM, el runtime de inferencia on-device de Google (el antiguo TensorFlow Lite), pensado para ejecutar el modelo en moviles, Raspberry Pi y portatiles sin GPU dedicada.

La relevancia de esta ficha esta en que demuestra que un modelo de razonamiento de 1.2B puede correr en un smartphone moderno a 35,5 tok/s de decodificacion (int8, CPU de un Galaxy S26) manteniendo el 77% en GSM8K frente al 81% de la referencia en bf16, una perdida de solo 4 puntos. Incluye seis artefactos con recetas de cuantizacion distintas (int8, int4 blockwise-32, variantes para GPU y dos ficheros especificos para LiteRT-LM 0.20.0), con tamanos entre 736 MB y 1,25 GB.

El modelo base es de Liquid AI y se distribuye bajo la LFM Open License v1.0; esta conversion mantiene esa licencia. La ventana de contexto practica del artefacto esta limitada a 4096 tokens de cache KV, muy por debajo de lo que suele ofrecer el modelo original, lo que condiciona su uso a tareas de un solo turno o conversaciones cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida conv-attention (familia LFM2.5 de Liquid AI) |
| Parametros totales | 1.2B (aproximado por el nombre; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens maximo de cache KV en este artefacto |
| Tipos de cuantizacion | int8 dinamica (linears + embedding, convs en float); int4 blockwise-32 + OCTAV en linears, embedding int8, convs float |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm-open-license-v1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2.5 de Liquid AI, descrita en la model card como una arquitectura hibrida conv-attention. La conversion a LiteRT-LM preserva esa estructura: las capas convolucionales (ShortConv) se mantienen en float en todas las recetas de cuantizacion, mientras que las proyecciones lineales y el embedding se cuantizan a int8 o int4. En la receta int4 se aplica cuantizacion blockwise con tamano de bloque 32 y la tecnica OCTAV sobre las capas lineales. El export para GPU de la version 0.20.0 reorganiza los canales de estado de ShortConv en formato channels-last para permitir compositos de GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta conversion no los detalla. La innovacion tecnica destacable de este repositorio es el propio pipeline de conversion: `litert-torch` (el antiguo ai-edge-torch) convierte el modelo de PyTorch sin modificaciones y, segun la model card, la salida coincide con el original con un error de 4e-7 en un Galaxy S26 con LiteRT 2.2.0. Ademas, el fichero declara el canal de pensamiento en sus metadatos, de modo que LiteRT-LM emite el razonamiento por un canal `thought` separado y elimina el pensamiento pasado del contexto multi-turno de forma automatica.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el modelo trabaja el problema dentro de etiquetas think antes de responder.
- Razonamiento aritmetico y matemático de varios pasos: la model card reporta 77% en GSM8K con el artefacto int8 (evaluacion greedy, 0-shot CoT, max-tokens 2048, n=100).
- Canal de pensamiento separado a nivel de runtime: las aplicaciones pueden mostrar u ocultar el razonamiento de forma nativa.
- Gestion automatica del contexto multi-turno: el pensamiento anterior se elimina del historial para no contaminar turnos posteriores.
- Plantilla de chat compatible con la forma de string y con la forma de content-parts introducida en la version 0.18 de LiteRT-LM.
- Inferencia on-device en CPU y, con los ficheros adecuados y LiteRT-LM 0.20.0, en GPU (WebGPU en macOS; en Android el intento con GPU fallo con `engine_create_failed` en la version 0.16.0).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de matematicas offline en el movil: el modelo resuelve problemas de primaria y secundaria paso a paso en el propio dispositivo, sin enviar datos a la nube, gracias a sus 1,2B de parametros y al artefacto int4 de 736 MB que cabe en el almacenamiento de un telefono convencional.
- Tutoria educativa con razonamiento visible: una app puede mostrar el canal `thought` como explicacion pedagogica y ocultarlo en el modo examen, ya que LiteRT-LM separa el razonamiento de la respuesta final.
- Automatizacion en Raspberry Pi 5: con el artefacto int8 y cuatro hilos de CPU se obtienen 7,1 tok/s de decodificacion y 3,56 s de TTFT, suficiente para un asistente de voz o un chatbot local de bajo consumo en un dispositivo de 8 GB.
- Clasificacion y resolucion de problemas con presupuesto de tokens acotado: tareas de un solo turno donde 4096 tokens de contexto son suficientes, como corregir ejercicios, explicar un concepto o resolver una ecuacion.
- Prototipado de aplicaciones LiteRT-LM: el repositorio sirve como referencia para validar el pipeline `litert-torch` y el formato `.litertlm` antes de convertir modelos propios, con comandos de ejecucion directa desde Hugging Face mediante `uvx`.
- Demos de razonamiento en portatiles Mac: con LiteRT-LM 0.20.0 y backend GPU (WebGPU) se puede ejecutar el modelo en un Mac M4 Max sin instalar CUDA ni dependencias de Python superiores a 3.10.
- Evaluacion comparativa de cuantizacion: los seis artefactos permiten medir la degradacion de precision (81% bf16, 77% int8, 72% int4 en GSM8K) y el coste en latencia de cada receta en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | bf16 (referencia) | int8 | int4 |
|---|---|---|---|
| GSM8K (greedy, 0-shot CoT, max-tokens 2048, n=100) | 81% | 77% | 72% |

Rendimiento medido en dispositivo (proyecto edge-compat):

| Dispositivo | Artefacto | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|---|
| Galaxy S26 | int8 | LiteRT-LM 0.16.0 | CPU | 35,5 tok/s | 357 tok/s | 600 ms |
| Galaxy S26 | int4 | LiteRT-LM 0.16.0 | GPU | no ejecuta (`engine_create_failed`) | - | - |
| Raspberry Pi 5 (4 hilos) | int8 | LiteRT-LM 0.16.1 | CPU | 7,1 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5 (4 hilos) | int4 | LiteRT-LM 0.16.1 | CPU | 9,2 tok/s | 55 tok/s | 4,78 s |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto int4 ocupa 736 MB y el int8 1,24 GB en disco; en ejecucion hay que sumar la cache KV de hasta 4096 tokens, por lo que conviene reservar al menos 2 GB de memoria libre en el dispositivo.
- GPU recomendadas: no aplica en el sentido habitual; los backends soportados son CPU y GPU via WebGPU en macOS con LiteRT-LM 0.20.0. En Android, el intento con GPU fallo en la version 0.16.0.
- Cabe en GPU de consumo: si, mediante WebGPU en Mac (verificado en M4 Max con generacion real); en telefonos Android el soporte GPU no esta confirmado con los ficheros actuales.
- Cabe en telefonos y SBC: si; verificado en Galaxy S26 y Raspberry Pi 5. En iOS hay que fijar `maxNumTokens` a 1024, ya que un valor distinto rompe la creacion del motor.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` desde PyPI, requiere Python 3.10 o superior), con ejecucion directa desde el repositorio de Hugging Face mediante `uvx --from litert-lm==0.20.0`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 600 ms de TTFT y 35,5 tok/s en Galaxy S26 con int8 en CPU; 3,56 s de TTFT y 7,1 tok/s en Raspberry Pi 5 con int8. En Mac M4 Max con GPU y LiteRT-LM 0.20.0 la generacion funciona, pero no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (este repo, int8) | 1,2B | 4096 | 77% | LFM Open License v1.0 | `.litertlm` |
| LFM2.5-1.2B-Thinking (modelo base, bf16) | 1,2B | no disponible | 81% | LFM Open License v1.0 | safetensors (presumiblemente) |
| LFM2.5-1.2B-Instruct (litert-community) | 1,2B | no disponible | no disponible | LFM Open License v1.0 | `.litertlm` |
| Otros modelos on-device de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de otros fabricantes (Gemma, Qwen, Phi en tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens de cache KV en este artefacto, muy inferior al que puede ofrecer el modelo original; no es adecuado para documentos largos ni conversaciones extensas.
- Perdida de precision por cuantizacion: 4 puntos en GSM8K con int8 y 9 puntos con int4 respecto a bf16; en tareas mas sensibles la degradacion puede ser mayor.
- Soporte GPU incompleto: en Android con LiteRT-LM 0.16.0 el motor fallo al crearse; en iOS no se ha probado con la version 0.20.0 y hay que ajustar `maxNumTokens` a 1024.
- Los ficheros `_v0200` solo funcionan correctamente con LiteRT-LM 0.20.0; con 0.19.2 en GPU producen texto corrupto sin error y con codigo de salida 0, lo que puede pasar desapercibido en produccion.
- Riesgo de descargas incompletas: el CLI puede conservar un fichero truncado en `~/.litert-lm/cache/huggingface/` y reutilizarlo sin comprobar el tamano, provocando un bus error o un error `too large for file size`. Hay que borrar el fichero y repetir la descarga.
- Licencia LFM Open License v1.0: es una licencia propia, no Apache 2.0 ni MIT; hay que revisar sus terminos antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factica en la informacion disponible; al ser un modelo de 1,2B, la tasa de error en conocimiento factual es previsiblemente alta.
- Idiomas soportados: no disponible; no se debe asumir un buen rendimiento en castellano sin evaluarlo.
- El modelo es la variante de razonamiento y consume muchos tokens en el canal `thought`; con contexto de 4096 hay que reservar presupuesto suficiente (la evaluacion uso max-tokens 2048) o las respuestas se truncaran.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Variante Instruct convertida: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Benchmark de conversiones LiteRT (tinyhybridnet, tres runtimes): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Ficha edge-compat del artefacto int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int4/CARD.md
- Ficha edge-compat del artefacto int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int8/CARD.md
