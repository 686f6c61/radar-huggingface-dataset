# duckpage/hy4-flash-mls4

## Resumen

`duckpage/hy4-flash-mls4` es una conversion cuantizada en formato MLS4 de 4 bits del modelo multimodal `tencent/Hy4-flash`, publicada por el usuario duckpage para el motor de inferencia Malleus, disenado especificamente para APUs AMD RDNA 3.5 (gfx1150/gfx1151). El modelo acepta texto e imagen como entrada y mantiene la ventana de contexto nativa de 1 millon de tokens del modelo base, lo que lo convierte en una de las pocas opciones capaces de servir contextos de esa magnitud sobre hardware AMD de consumo o de gama de escritorio.

La conversion emplea GPTQ en 542 de las 611 matrices MLS4, incluyendo las proyecciones MLA, los expertos latentes y compartidos, la capa densa y las proyecciones de valor y clave del modulo Engram. Las proyecciones de Engram y el borrador especulativo DFly2 se mantienen en round-to-nearest porque una pasada GPTQ sobre Engram degradaba el recuerdo en contexto largo. El backbone de texto tiene 42 capas e incluye una torre de vision ViT en bf16 y un borrador DFly2 de 5 capas para decodificacion especulativa.

Su relevancia actual radica en que demuestra inferencia de un MoE multimodal con contexto de 1M sobre una APU AMD, con una tasa de prefill de 292-310 tok/s a 1M de tokens y un estado de sesion de aproximadamente 18,4 GiB, algo que hasta ahora requeria GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, torre de vision ViT y modulo Engram; backbone de texto de 42 capas |
| Parametros totales | no disponible (peso en disco de 115,50 GB en 4 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens (1M, ventana nativa) |
| Tipos de cuantizacion | MLS4 (4 bits) con GPTQ en 542/611 tensores; round-to-nearest en proyecciones Engram y borrador DFly2; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License 1.0, Apache-2.0 con terminos adicionales de MaaS) |
| Formato de pesos | MLS4 (formato propio de Malleus, archivo `.malleus`) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer con mezcla de expertos (MoE) que emplea atencion multi-head latente (MLA) y un modulo Engram de 32 GB con tabla de recuperacion por filas. La conversion a MLS4 preserva el backbone de texto de 42 capas, la torre de vision ViT en bf16 y un borrador especulativo DFly2 de 5 capas. El archivo ocupa 115,50 GB en disco, pero la tabla Engram de 32 GB no se carga en dispositivo: se lee por filas desde la cache de paginas, lo que reduce drasticamente el consumo de VRAM.

El proceso de cuantizacion aplica GPTQ calibrado en espacio rotado a 542 de las 611 matrices MLS4, cubriendo MLA, expertos latentes y compartidos, capa densa y proyecciones clave/valor de Engram. Las proyecciones de Engram y el borrador DFly2 quedan en round-to-nearest deliberadamente, ya que una pasada GPTQ sobre Engram degradaba el recuerdo en contexto largo. La decodificacion especulativa con DFly2 en modo `malleus spec-exact` garantiza que cada fila verificada y cada token comprometido sean identicos bit a bit al paso serial. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`).
- Entrada multimodal de imagen y texto mediante la torre de vision ViT en bf16, expuesta a traves de endpoint de chat compatible con OpenAI.
- Ventana de contexto de 1 048 576 tokens con recuperacion verificada de informacion plantada (needle) hasta 1 037 046 tokens.
- Decodificacion especulativa con borrador DFly2 de 5 capas, con verificacion exacta bit a bit.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) en el puerto 8090.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se menciona rendimiento en prosa italiana en el benchmark de decodificacion especulativa.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: con 1M de tokens de contexto y recuperacion verificada hasta 1 037 046 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo sin fragmentacion ni recuperacion externa, manteniendo coherencia sobre todo el material.
- Revision de codigo en repositorios grandes: la ventana de 1M permite cargar modulos completos o multiples archivos relacionados y razonar sobre dependencias cruzadas, con una tasa de decodificacion de 18,2-18,6 tok/s estable hasta 131k tokens.
- Asistencia multimodal sobre imagenes tecnicas: la torre ViT en bf16 permite interpretar diagramas, capturas de pantalla o documentacion escaneada junto con texto, integrable en un endpoint de chat compatible con OpenAI.
- Despliegue en estaciones de trabajo con APU AMD RDNA 3.5: el formato MLS4 y el diseno de Malleus para gfx1150/gfx1151 permiten servir el modelo en hardware AMD de escritorio sin GPU de centro de datos, con un estado de sesion de 1M de aproximadamente 18,4 GiB.
- Procesamiento por lotes de contexto largo con prefill rapido: a 396-408 tok/s de prefill (pp8192) y 292-310 tok/s a 1M, es viable indexar o resumir corpus extensos en tiempos razonables.
- Generacion de codigo con decodificacion especulativa: DFly2 a `--spec 5` alcanza unos 27,9 tok/s en codigo frente a 20,6 tok/s en modo serial, adecuado para asistentes de programacion interactivos.
- Traduccion o redaccion de prosa con contexto largo: el modo especulativo rinde unos 22,3 tok/s en prosa italiana, util para tareas editoriales que requieren coherencia a lo largo de documentos extensos.

## Benchmarks y rendimiento

Calidad frente a golden bf16 de 21 prompts (`duckpage/malleus-golden`), mismo archivo, gfx1151:

| Metrica | Sin calibrar | Este archivo |
|---|---|---|
| Top-1 ultimo token | 13/21 | 17/21 |
| Argmax todas las posiciones | 82,10 % | 87,28 % |
| Peor KL | 4,05 | 1,79 |

Rendimiento en gfx1151 (`bench --depth`, `--chunk 8192 --decode 16`):

| Metrica | Valor |
|---|---|
| Prefill pp8192 | 396-408 tok/s |
| Decodificacion tg16 | 18,2-18,6 tok/s (estable hasta 131k) |
| Prefill a 1M de tokens | 292-310 tok/s |
| DFly2 `--spec 5`, codigo | ~27,9 tok/s (frente a ~20,6 serial) |
| DFly2 `--spec 5`, prosa italiana | ~22,3 tok/s (frente a ~20,6 serial) |
| Recuerdo needle (posicion 0.5) | 46k, 180k, 305k, 355k, 802k y 1 037 046 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la calidad no alcanza la paridad con Qwen3.8-Flash-Next (peor KL de 0,225) y que la brecha se sigue en un issue del motor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo en disco ocupa 115,50 GB, pero la tabla Engram de 32 GB se lee por filas desde cache de paginas y no se carga en dispositivo. El estado de sesion a 1M de contexto consume aproximadamente 18,4 GiB.
- GPU objetivo: APUs AMD RDNA 3.5 con gfx1150 o gfx1151 (Malleus esta disenado para estas arquitecturas).
- Compatibilidad con GPUs de centro de datos (A100, H100) o consumer NVIDIA (RTX 4090): no disponible; el formato MLS4 y el motor Malleus son especificos de AMD RDNA 3.5.
- Despliegue: motor Malleus con `malleus serve`, API compatible con OpenAI en el puerto 8090. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 396-408 tok/s (pp8192) y 292-310 tok/s a 1M; decodificacion de 18,2-18,6 tok/s en serial y hasta ~27,9 tok/s con DFly2 en codigo.
- Pre-flight de Malleus comprueba pesos, estado y working set antes de arrancar con `MALLEUS_CTX=1050000`; el watchdog de peticiones se eleva a 2 h para el contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (peor KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `duckpage/hy4-flash-mls4` | no disponible (115,50 GB en 4 bits) | 1M | 1,79 | Tencent Hy License 1.0 | Hugging Face, motor Malleus |
| `tencent/Hy4-flash` (base) | no disponible | 1M | bf16 de referencia | Tencent Hy License 1.0 | Hugging Face |
| Qwen3.8-Flash-Next | no disponible | no disponible | 0,225 | no disponible | no disponible |

El autor cita Qwen3.8-Flash-Next como referencia de calidad (peor KL de 0,225 frente a 1,79 de esta conversion) y senala que la brecha esta siendo tratada en un issue del motor. No se dispone de datos de parametros, contexto ni licencia de Qwen3.8-Flash-Next en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de cuantizacion no alcanza la paridad con el modelo bf16 ni con Qwen3.8-Flash-Next; el autor lo califica como mejora clara sobre round-to-nearest, no como paridad.
- Las proyecciones de Engram y el borrador DFly2 no estan calibradas con GPTQ porque la calibracion degradaba el recuerdo en contexto largo; esto puede afectar a tareas que dependan intensamente del modulo Engram.
- El formato MLS4 y el motor Malleus son especificos de AMD RDNA 3.5 (gfx1150/gfx1151); no hay soporte documentado en otras plataformas, lo que limita la portabilidad.
- La licencia Tencent Hy License 1.0 es Apache-2.0 con terminos adicionales de MaaS; es necesario revisar `LICENSE` y `NOTICE` del modelo base antes de uso comercial o de servicio gestionado.
- El modelo razona por defecto (etiquetas think activas); para respuestas directas hay que desactivar `enable_thinking`, lo que anade latencia si no se configura.
- El contexto de 1M requiere elevar el watchdog de peticiones a 2 h y un estado de sesion de ~18,4 GiB, lo que puede ser prohibitivo en equipos con poca memoria.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/hy4-flash-mls4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Malleus: https://github.com/duckpage/malleus
- Golden set de evaluacion: `duckpage/malleus-golden` (referenciado en la model card)
