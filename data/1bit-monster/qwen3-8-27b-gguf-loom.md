# 1bit-MONSTER/Qwen3.8-27B-GGUF-loom

## Resumen

Qwen3.8-27B-GGUF-loom es un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) creado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `Qwen3.8-27B-UD-Q4_K_XL.gguf` de unsloth, derivado a su vez del modelo Qwen3.8-27B. No es un modelo nuevo ni un fine-tune: el autor empaqueta los pesos cuantizados en Q4_K_XL para ejecutarlos con el runtime `loom-serve` de ROCm, orientado a GPUs AMD y, en concreto, al sistema Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S, gfx1151).

El interés del paquete es de rendimiento e integración: incluye una configuración preajustada con decodificación especulativa MTP (Multi-Token Prediction, profundidad 3) activada por defecto, un pool de memoria fijo y una API compatible con OpenAI en `/v1/chat/completions`. El autor publica mediciones frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con mejoras de entre el 12 % y el 23 % en decodificación y del 75 % al 84 % en prefill, además de soporte de tool calling, modo de razonamiento con niveles de esfuerzo y 262.144 tokens de contexto por petición.

El modelo subyacente es un transformer de 27.000 millones de parámetros en cuantización Q4_K_XL, con licencia Apache 2.0. La relevancia actual está en ofrecer una vía de inferencia de un LLM grande de 27B en hardware AMD de consumo profesional (APU con memoria unificada) sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Qwen3.8-27B; no se detalla en la información disponible) |
| Parametros totales | 27 000 millones (27B, según el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens por petición |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, GGUF); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-UD-Q4_K_XL.gguf`) empaquetado como programa `.loom` + `model.json` |
| Modelo base | unsloth/Qwen3.8-27B-GGUF |
| Runtime | loom-serve (hrx-loom 0.3.0, ecosistema ROCm/HRX) |
| Plataforma objetivo | AMD Ryzen AI Max+ 395 "Strix Halo", Radeon 8060S (gfx1151) |
| Decodificación especulativa | MTP, profundidad 3, activada por defecto |
| Concurrencia | 4 peticiones simultáneas |
| Máximo de tokens de salida | 4 096 (valor `max_tokens` del preset) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El paquete no aporta información propia sobre el entrenamiento: hereda íntegramente el checkpoint de unsloth/Qwen3.8-27B-GGUF, cuantizado en UD-Q4_K_XL, sin modificaciones en los pesos. La model card no documenta número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, por lo que esos datos figuran como no disponibles.

La aportación técnica del paquete es de inferencia. Se sirve mediante `loom-serve` sobre ROCm con dos ajustes clave: `completion_spin_ns=4294967295`, que activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es la configuración usada en las mediciones publicadas), y `--pool_backing=fixed`, que reserva el pool de memoria completo al arrancar en lugar de crecer de forma elástica. Además, el preset activa decodificación especulativa MTP con profundidad 3, lo que explica buena parte de la mejora en decodificación frente a llama.cpp ROCm sin drafting. En hosts con el límite por defecto de 8 MiB de memlock, el autor recomienda lanzar `loom-serve` con `systemd-run` y bloquear `io_uring_setup` para que IREE caiga a su proactor POSIX, o bien elevar `ulimit -l`.

## Capacidades

- Generación de texto conversacional con API compatible con OpenAI.
- Modo de razonamiento (thinking) activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`. El autor menciona etiquetas think en la plantilla de chat.
- Niveles de esfuerzo de razonamiento configurables mediante `reasoning_effort`: low, medium, high y xhigh (por defecto xhigh).
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa MTP con profundidad 3, activada por defecto.
- Contexto de 262.144 tokens por petición y hasta 4 peticiones concurrentes.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"` y se sirve con `loom-serve`, exponiendo un endpoint compatible con OpenAI que cualquier cliente existente puede consumir sin cambios de código.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por petición, el modelo puede analizar contratos, informes o bases de código completas en una sola pasada; el prefill medido de 459 a 542 tok/s en documentos de 8k a 32k tokens hace viable este escenario en hardware Strix Halo.
- Agentes con uso de herramientas: el soporte de `tools`/`tool_calls` en formato OpenAI permite integrar el modelo en bucles de agente que invocan APIs externas, consultan bases de datos o ejecutan comandos, con el modo thinking y `reasoning_effort` ajustables según la complejidad de la tarea.
- Atención al cliente automatizada: las 4 peticiones concurrentes y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso; el modo thinking puede desactivarse para reducir latencia en respuestas simples.
- Generación de código en pipelines locales: el modelo puede servir como backend de asistentes de programación o revisiones de código en entornos sin GPU NVIDIA, aprovechando la API compatible con OpenAI para conectar con extensiones de editor.
- Evaluación y benchmarking de runtimes: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (decode, prefill, 4 streams), lo que lo convierte en una referencia práctica para comparar motores de inferencia sobre gfx1151.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre una APU con memoria unificada, los datos no salen de la máquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

El autor publica una comparativa de Loom frente a llama.cpp ROCm sobre el mismo GGUF, la misma máquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W) y las mismas peticiones. Las cifras son la mediana de una sesión; Loom usa MTP profundidad 3 y llama.cpp ROCm sin drafting en las filas de un stream.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 21,7 | 26,2 | +21 % | 13,5 | 194 % |
| Decode tok/s, contexto 2k | 21,3 | 26,1 | +23 % | 13,4 | 195 % |
| Decode tok/s, contexto 32k | 20,1 | 22,5 | +12 % | 12,0 | 188 % |
| Prefill tok/s, documento 1k | 286,7 | 519,2 | +81 % | 880,4 | 59 % |
| Prefill tok/s, documento 2k | 294,6 | 516,5 | +75 % | 876,9 | 59 % |
| Prefill tok/s, documento 8k | 294,2 | 542,2 | +84 % | 856,7 | 63 % |
| Prefill tok/s, documento 16k | 275,6 | 506,4 | +84 % | 831,1 | 61 % |
| Prefill tok/s, documento 32k | 251,6 | 459,6 | +83 % | 784,3 | 59 % |
| 4 streams, decode agregado tok/s | 39,5 | 46,4 | +17 % | 53,7 | 86 % |
| Tokens redactados aceptados (speculative decoding) | — | — | no disponible | n/a | n/a |

Notas de metodología del autor: los valores de Loom se midieron con espera activa; llama.cpp se cronometró desde su servidor y Loom desde el cliente; la máquina estaba efectivamente inactiva (load average de 1,84 a 3,73 en 32 núcleos); los valores por encima del roofline se marcan porque el roofline es una estimación. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra explícita; el checkpoint Q4_K_XL de un modelo de 27B ocupa aproximadamente entre 15 y 17 GB en disco, y el paquete usa un pool de memoria fijo (`--pool_backing=fixed`). En Strix Halo la memoria es unificada, por lo que el modelo reside en la memoria del sistema compartida con la GPU.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics (gfx1151, Strix Halo), con 228 GB/s de ancho de banda efectivo.
- Otras GPUs: no se documentan requisitos para NVIDIA u otras AMD; el runtime es ROCm/HRX.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalado con pipx). El GGUF base también puede ejecutarse con llama.cpp ROCm, que es la referencia usada en la comparativa.
- Descarga e instalación: `loom-fetch huggingface:1bit-MONSTER/Qwen3.8-27B-GGUF-loom:chat --materialize=copy --output=Qwen3.8-27B`, seguido de `loom-serve --model=Qwen3.8-27B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput estimados: 26,2 tok/s de decode con prompt corto, 22,5 tok/s con 32k de contexto, 459 a 542 tok/s de prefill según longitud del documento y 46,4 tok/s agregados con 4 streams (cifras del autor en Strix Halo).
- Concurrencia máxima configurada: 4 peticiones simultáneas; salida máxima de 4.096 tokens por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF-loom (este paquete) | 27B | 262 144 tokens | Apache 2.0 | Hugging Face (96 descargas) | Preset Loom para Strix Halo, MTP profundidad 3, API OpenAI |
| unsloth/Qwen3.8-27B-GGUF (base) | 27B | no disponible en la información | Apache 2.0 | Hugging Face | Mismo checkpoint GGUF sin empaquetar; ejecutable con llama.cpp, Ollama y similares |
| llama.cpp ROCm (motor, no modelo) | n/a | limitado por la configuración del servidor | MIT (no confirmado en la información) | Repositorio público | Referencia de rendimiento en la comparativa: 12-23 % menos en decode y 75-84 % menos en prefill que Loom en Strix Halo |

No se dispone de datos de otros modelos de 27B comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete es específico de un runtime y una plataforma: `loom-serve` sobre ROCm y, en la práctica, GPUs AMD gfx1151 (Strix Halo). No hay indicios de soporte para CUDA ni para otras arquitecturas.
- La entrada de imagen del modelo original no está soportada por Loom; si se necesita visión, hay que usar otro runtime.
- Las mediciones publicadas son la mediana de una sola sesión, con llama.cpp sin drafting y Loom con MTP profundidad 3, por lo que la comparación no es simétrica en configuración. Además, los valores de decode superan el roofline estimado, lo que el propio autor señala como indicio de que el modelo de roofline es aproximado.
- Los argumentos del servidor llama.cpp ROCm no están registrados en la model card, lo que dificulta reproducir exactamente la comparativa.
- En hosts con el límite por defecto de 8 MiB de memlock es necesario lanzar el servidor con `systemd-run` y bloquear `io_uring_setup`, o elevar `ulimit -l`; de lo contrario puede fallar el arranque.
- El modo thinking está activado por defecto con `reasoning_effort` en xhigh, lo que incrementa la latencia y el consumo de tokens si no se ajusta o desactiva.
- El límite de salida del preset es de 4.096 tokens por petición, inferior al contexto total de 262.144 tokens.
- No se documentan idiomas soportados ni sesgos conocidos; al ser un paquete sobre un modelo de terceros, esos riesgos son los del modelo base.
- El paquete tiene 96 descargas y 0 likes en el momento de la consulta: es un artefacto poco validado por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base de unsloth y del modelo Qwen3.8-27B subyacente antes de producción.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio de HRX/Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
