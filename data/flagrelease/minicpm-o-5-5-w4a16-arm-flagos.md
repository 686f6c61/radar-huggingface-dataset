# FlagRelease/MiniCPM-o-5.5-W4A16-arm-FlagOS

## Resumen

MiniCPM-o-5.5-W4A16-arm-FlagOS es la distribucion cuantizada W4A16 del modelo omni-modal MiniCPM-o 5.5 de ModelBest, publicada por la comunidad FlagOS y empaquetada para ejecucion nativa en Apple Silicon (macOS arm64). El modelo base es un agente omni-modal con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por inferencia, disenado para interaccion audiovisual full-duplex: recibe video y audio continuos de forma sincronizada y responde por voz mientras sigue procesando contexto visual.

Este repositorio concreto incluye los 16 shards de pesos cuantizados W4A16 G128 (los mismos que la variante para AMD), un runtime autocontenido de macOS arm64 con CPython 3.12.14, PyTorch 2.11.0 y SGLang 1.0.0 con el plugin sglang-plugin-FL, y soporte para la API OpenAI Realtime por WebSocket (`/v1/realtime`) ademas del endpoint HTTP de chat multimodal (`/v1/chat/completions`). Los expertos enrutados en INT4 se empaquetan en una cache local de aproximadamente 16 GiB en el primer arranque y se ejecutan con operadores de PyTorch en CPU.

Su relevancia actual es servir como referencia funcional de despliegue en ARM/macOS sin Docker ni instalacion de dependencias en tiempo de ejecucion, con el mismo checkpoint cuantizado evaluado en la variante AMD. La ejecucion en CPU es mas lenta que tiempo real; para objetivos de latencia full-duplex en produccion, el propio autor remite a las versiones GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers), MiniCPM-o 5.5, 40 capas, 256 expertos enrutados con top-8 mas 1 experto compartido |
| Parametros totales | 35.000 millones (35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por inferencia |
| Longitud de contexto | No disponible a nivel de modelo; el servidor HTTP multimodal anuncia capacidad de 8.192 tokens |
| Tipos de cuantizacion | W4A16 G128 simetrica INT4 (pack-quantized), escalas y activaciones en BF16; expertos enrutados empaquetados en INT4 para CPU |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (16 shards cuantizados, 94.421 tensores) y ONNX; empaquetado compressed-tensors; runtime tar.gz para macOS arm64 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con 40 capas, 256 expertos enrutados con activacion top-8 y un experto compartido, con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion ofrece la capacidad de un modelo de 35B en eficiencia de memoria y calculo cercana a un 3B. El checkpoint `config.json` declara version 5.5 y el repositorio contiene la cuantizacion W4A16 con grupo 128 simetrica, escalas y activaciones en BF16.

La innovacion principal del modelo es el mecanismo OmniAgent-Flow, orientado a interaccion full-duplex: prioriza la generacion de voz y emplea el tiempo restante para razonamiento y llamadas a herramientas, de modo que el asistente puede detectar interrupciones del usuario y cambios visuales en tiempo real, aceptar hasta 60 fotogramas de video por cada unidad de audio de un segundo y permitir que el usuario revise instrucciones mientras las herramientas siguen en ejecucion. La comunidad FlagOS anadio adaptaciones para 11 chips (incluidos T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD) y el runtime de este repositorio ejecuta los expertos cuantizados en CPU con `OMP_NUM_THREADS=6`, `VECLIB_MAXIMUM_THREADS=6` y atencion `torch_native`, sin Metal ni FlagGems. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal (texto y vision) en chino e ingles.
- Interaccion audiovisual full-duplex: entrada sincronizada de video y audio continuos y respuesta de voz bidireccional.
- Deteccion en tiempo real de interrupciones del usuario y de cambios visuales.
- Razonamiento de multiples pasos y uso de herramientas (tool calling) en tiempo real, con posibilidad de revisar instrucciones mientras las herramientas se ejecutan.
- Mecanismo OmniAgent-Flow que reserva tiempo para razonamiento y llamadas a herramientas sin bloquear la generacion de voz.
- Soporte de hasta 60 fotogramas de video por unidad de audio de un segundo.
- Compatibilidad con la API OpenAI Realtime por WebSocket (`/v1/realtime`) y con chat multimodal HTTP (`/v1/chat/completions`).
- Modo de ejecucion como agente de escritorio (ejemplo abierto: FlagDive).
- Capacidad de procesamiento de audio en unidades de audio nativas, con salida en WAV mono a 24 kHz en la verificacion funcional.

## Casos de uso

- Asistente visual en tiempo real: el modelo consume hasta 60 fotogramas por unidad de audio de un segundo y responde por voz mientras mantiene el contexto visual, lo que permite asistencia en directo sobre lo que ve el usuario.
- Atencion al cliente con voz bidireccional: la interaccion full-duplex y la deteccion de interrupciones permiten mantener conversaciones telefonicas donde el cliente puede cortar al asistente y corregir la instruccion.
- Agente de escritorio local (FlagDive): el paquete se ejecuta en macOS arm64 sin Docker ni instalacion de dependencias en tiempo de ejecucion, lo que lo hace adecuado para agentes de escritorio con privacidad de datos local.
- Agente con herramientas en tiempo real: el modelo puede invocar herramientas mientras habla y aceptar revisiones de instrucciones durante la ejecucion, util en automatizacion de tareas con feedback continuo.
- Evaluacion y desarrollo en entornos Apple Silicon: sirve como runtime de referencia funcional para validar prompts, cuantizacion y el protocolo `/v1/realtime` antes de mover a despliegues GPU reales.
- Prototipado de asistentes con razonamiento visual: el checkpoint comparte los mismos pesos W4A16 evaluados en MathVista testmini (75.0% en 200 muestras) y MMAU-mini (70.7% en 1.000 muestras), lo que permite reproducir ese rendimiento en desarrollo.
- Integracion con SDK OpenAI: el cliente `AsyncOpenAI.realtime.connect` funciona contra el servidor local, lo que facilita prototipos compatibles con aplicaciones ya escritas para la API OpenAI Realtime.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Omni-StreamingEval | 76.6 | Evaluacion de ModelBest |
| FDB v1.5 (media de cuatro tareas de voz) | 86.4 | Evaluacion de ModelBest |
| Real-time tool calling Pass@1 | 60.0% | Evaluacion de ModelBest |
| OmniLiveAct | 35.0 | Evaluacion de ModelBest |
| MathVista testmini (200 muestras) | 75.0% | Sobre el checkpoint compartido W4A16 G128 (evaluado en la variante AMD) |
| MMAU-mini (1.000 muestras) | 70.7% | Sobre el checkpoint compartido W4A16 G128 |
| FDB-V3-Full Tool Selection F1 | 96.6% | Sobre el checkpoint compartido W4A16 G128 |

El autor tambien reporta que, en la adaptacion FlagOS sobre NVIDIA H100, la latencia P95 de procesamiento de unidades de audio se redujo un 46% frente a la implementacion nativa al ejecutar cuatro sesiones de voz full-duplex simultaneas. En Apple M5 Pro la inferencia CPU es mas lenta que tiempo real.

## Requisitos de hardware

- Memoria unificada recomendada: el runtime se verifico en Apple M5 Pro con 64 GiB de memoria unificada; el modelo cuantizado ocupa aproximadamente 22 GiB (54 archivos verificados) y la cache de expertos empaquetados suma unos 16 GiB.
- Espacio en disco: al menos 40 GiB libres para una instalacion limpia (incluyendo cache de expertos y mapeos temporales); al menos 20 GiB con cache ya caliente.
- GPU: este paquete concreto esta orientado a CPU Apple Silicon arm64; para latencia full-duplex en tiempo real el autor remite a las versiones GPU (existen adaptaciones para NVIDIA, AMD, Huawei Ascend, Moore Threads, MetaX, T-Head, Kunlunxin, Hygon e Iluvatar CoreX).
- CPU: ejecucion con 6 hilos configurados (`OMP_NUM_THREADS=6`, `VECLIB_MAXIMUM_THREADS=6`) y atencion `torch_native`, sin Metal ni FlagGems.
- Opciones de despliegue: SGLang 1.0.0 con sglang-plugin-FL 0.1.0, servidor HTTP multimodal en `/v1/chat/completions` y servidor full-duplex en `/v1/realtime`; paquete nativo tar.gz de aproximadamente 342 MiB; no requiere Docker ni `pip install` en tiempo de ejecucion.
- Latencia y throughput: no disponible para CPU salvo la advertencia de que es mas lenta que tiempo real; en GPU H100 se reporta reduccion del 46% en latencia P95 de audio con cuatro sesiones simultaneas. La cola de entrada CPU se dimensiona a 96 unidades para ejecucion mas lenta que tiempo real.
- Limitacion operativa: los servidores HTTP (`serve`) y full-duplex (`duplex`) deben ejecutarse uno a uno; ambos ejemplos se enlazan a `127.0.0.1`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la informacion disponible. La informacion solo menciona las otras variantes del mismo modelo de ModelBest/FlagOS:

| Variante | Plataforma | Pesos | Licencia |
|---|---|---|---|
| MiniCPM-o-5.5-W4A16-arm-FlagOS (este) | Apple Silicon macOS arm64, CPU | 16 shards W4A16 G128 (~22 GiB) | Apache 2.0 |
| MiniCPM-o-5.5-W4A16-amd-FlagOS | AMD (FlagOS) | Mismos 16 shards W4A16 G128 | Apache 2.0 |
| MiniCPM-o 5.5 original | Multiplataforma / GPU | BF16 no disponible en esta informacion | Apache 2.0 |

Para alternativas de terceros (por ejemplo, otros modelos omni-modales full-duplex), no disponible.

## Limitaciones y advertencias

- La ejecucion en CPU sobre Apple Silicon es mas lenta que tiempo real; no es adecuada para objetivos de latencia full-duplex sin hardware GPU.
- La ventana de contexto efectiva del servidor HTTP multimodal esta limitada a 8.192 tokens; no se habilita la ventana completa del modelo base.
- Idiomas documentados: solo chino e ingles. No hay evidencia de soporte multilingue adicional.
- Riesgo de alucinacion inherente a modelos generativos de 3B parametros activos; las evaluaciones publicadas son especificas de tareas (vision, audio, tool calling) y no cubren todos los escenarios.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (runtime Python, SGLang) deben cumplir sus propias licencias; verificar antes de distribuir.
- El repositorio contiene codigo personalizado (`custom_code`) y depende de `sglang-plugin-FL`, lo que condiciona el soporte y la portabilidad.
- Requiere al menos 40 GiB libres de disco en instalacion limpia y unos 16 GiB adicionales de cache de expertos; la ejecucion en GPU debe usar las variantes correspondientes, no este paquete.
- El servidor local se enlaza a loopback; exponerlo en red requiere configuracion adicional no documentada.
- El alcance del recuento de parametros del repositorio aparece como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-W4A16-arm-FlagOS
- Variante AMD con los mismos pesos W4A16 G128: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-W4A16-amd-FlagOS
- ModelScope: enlace mencionado en la model card para descarga del modelo (URL exacta no disponible)
- Repositorio SGLang: https://github.com/sgl-project/sglang (no verificado en la busqueda)
- Plugin sglang-plugin-FL y PR #271: referenciados en la model card, sin URL disponible
- FlagDive (agente de escritorio basado en MiniCPM-o 5.5): mencionado en la model card, sin URL disponible
- Articulo o paper de MiniCPM-o 5.5: no disponible en la informacion proporcionada
