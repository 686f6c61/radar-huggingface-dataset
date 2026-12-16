# 1bit-MONSTER/q35-upstream-loom

## Resumen

q35-upstream-loom es un paquete de despliegue para el runtime Loom de AMD que empaqueta el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo Qwen3.5-35B-A3B-MTP de Qwen. No es un modelo entrenado desde cero, sino una distribucion optimizada (programas `.loom` y una tarjeta `model.json`) generada con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El objetivo es servir el modelo en hardware AMD de consumo con un rendimiento superior a llama.cpp ROCm en la misma maquina.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35B parametros totales y 3B activos por token, con soporte de vision (pipeline `image-text-to-text`), modo de razonamiento opcional y decodificacion especulativa mediante DFlash (profundidad 3) usando el drafter `Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`. La relevancia actual reside en que demuestra que un MoE de 35B en cuantizacion Q4_K_XL puede alcanzar 86 tok/s de decodificacion y 2.680 tok/s de prefill en un APU AMD con 228 GB/s de ancho de banda efectivo, con API compatible con OpenAI.

La licencia es Apache 2.0 y el paquete esta pensado para el ecosistema Loom (`hrx-loom`, `loom-fetch`, `loom-serve`), no para vLLM ni llama.cpp directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con soporte de vision, base Qwen3.5-35B-A3B-MTP |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible explicitamente; el benchmark mide decodificacion tras 32k tokens de contexto, lo que implica soporte de al menos 32k |
| Tipos de cuantizacion | GGUF Q4_K_XL (UD-Q4_K_XL); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato `.loom` con `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-35B-A3B-MTP, un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token. El sufijo MTP hace referencia a multi-token prediction, una tecnica de entrenamiento que predice varios tokens futuros por paso y que facilita la decodificacion especulativa. El checkpoint base es `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` en cuantizacion Q4_K_XL, y el paquete de este repositorio no modifica los pesos: solo anade los programas `.loom` y la configuracion de serving.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa DFlash con profundidad 3, activada por defecto, usando el drafter `Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`. El runtime Loom incluye ademas un modo de espera activa para completions de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que se reserva al arrancar en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (desactivable con `chat_template_kwargs: {"enable_thinking": false}`).
- Entrada de imagenes: pipeline `image-text-to-text`, con soporte de vision confirmado en la tabla de caracteristicas.
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`, servida por `loom-serve`.
- Decodificacion especulativa DFlash con profundidad 3, activada por defecto.
- Soporte de multiple flujo concurrente: el benchmark mide 4 streams en paralelo con 164,8 tok/s agregados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no documentado explicitamente, aunque el tool calling y el modo thinking lo habilitan.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo se sirve con `loom-serve` en un Ryzen AI Max+ 395 y expone una API OpenAI-compatible, permitiendo integrarlo en clientes de chat existentes sin cambios de codigo. El modo thinking activado por defecto mejora respuestas de razonamiento.
- Procesamiento de documentos largos con vision: al soportar entrada de imagenes y al menos 32k tokens de contexto, puede usarse para extraer informacion de PDFs escaneados, capturas o diagramas tecnicos combinados con texto.
- Pipelines de agentes con tool calling: la API compatible con OpenAI (`tools` y `tool_calls`) permite conectar el modelo a funciones externas, bases de datos o APIs REST en flujos multi-paso.
- Generacion de codigo asistida en IDE local: con 86 tok/s de decodificacion en prompt corto, es viable como backend de autocompletado o chat de codigo en un entorno de desarrollo sin GPU dedicada.
- Servicio multi-cliente en un solo APU: los 4 streams concurrentes con 164,8 tok/s agregados permiten atender a varios usuarios o procesos en paralelo en una unica maquina Strix Halo.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm en la misma maquina, lo que lo convierte en una referencia reproducible para comparar motores de inferencia en hardware AMD.
- Prototipado de decodificacion especulativa: al incluir el drafter DFlash y la configuracion de profundidad 3, sirve para estudiar el impacto de la decodificacion especulativa en latencia y throughput.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W, el 2026-12-03, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 62,5 | 86,0 | +38 % | 81,2 | 106 % |
| Decode tok/s, contexto 2k | 52,8 | 75,8 | +44 % | 80,0 | 95 % |
| Decode tok/s, contexto 32k | 41,1 | 43,2 | +5 % | 65,8 | 66 % |
| Prefill tok/s, documento 1k | 1321,1 | 2268,0 | +72 % | 8611,7 | 26 % |
| Prefill tok/s, documento 2k | 1281,2 | 2443,8 | +91 % | 8475,2 | 29 % |
| Prefill tok/s, documento 8k | 1298,3 | 2680,0 | +106 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1159,3 | 2462,5 | +112 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 988,3 | 2089,2 | +111 % | 5743,8 | 36 % |
| 4 streams, decode agregado tok/s | 136,8 | 164,8 | +20 % | 322,5 | 51 % |
| Tokens aceptados en decodificacion especulativa | — | — | — | n/a | n/a |

Notas metodologicas relevantes: Loom uso DFlash profundidad 3 en las filas de un solo stream, mientras que llama.cpp ROCm no uso drafting (no es la misma eleccion en ambos motores). Las filas de 4 streams se midieron sin drafting en ambos motores. Los valores son medianas de una sesion. La carga de la maquina al inicio y al final de la sesion fue de 3,84 y 5,26 de load average en 32 nucleos, por lo que los numeros son un suelo y no una medicion en maquina ociosa. El valor de 106 % del roofline en prompt corto esta por encima del techo modelado, que es una estimacion basada en 228 GB/s de ancho de banda efectivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint Q4_K_XL de un MoE de 35B con 3B activos suele rondar los 20-22 GB de pesos, pero el dato no figura en la informacion proporcionada.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo, gfx1151), con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Es el unico hardware con mediciones publicadas en el paquete.
- Compatibilidad con GPU de consumo: no disponible. El paquete esta orientado a AMD Strix Halo; no se documenta soporte para RTX 4090, A100, H100 u otras GPU.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0`, instalable con `pipx`. El flujo es `loom-fetch huggingface:1bit-MONSTER/q35-upstream-loom:chat --materialize=copy --output=Qwen3.5-35B-A3B` seguido de `loom-serve --model=Qwen3.5-35B-A3B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Latencia y throughput: 86,0 tok/s de decode en prompt corto, 75,8 tok/s a 2k de contexto, 43,2 tok/s a 32k; prefill de 2.089 a 2.680 tok/s segun longitud del documento; 164,8 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q35-upstream-loom (este paquete) | 35B totales / 3B activos (MoE) | Al menos 32k (medido) | 86,0 tok/s decode, 2.680 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face, formato `.loom` |
| Qwen3.5-35B-A3B-MTP-GGUF (Unsloth, base) | 35B / 3B activos (MoE) | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face, GGUF |
| llama.cpp ROCm con el mismo GGUF | 35B / 3B activos (MoE) | No disponible | 62,5 tok/s decode, 1.321 tok/s prefill en Strix Halo | Apache 2.0 (del modelo base) | Runtime llama.cpp |

La comparativa directa disponible es frente a llama.cpp ROCm ejecutando el mismo checkpoint en la misma maquina: Loom obtiene entre un +5 % y un +44 % en decode y entre un +72 % y un +112 % en prefill, con la salvedad de que Loom uso decodificacion especulativa DFlash y llama.cpp no. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta acoplado al runtime Loom y a hardware AMD Strix Halo (gfx1151); no se documenta funcionamiento en GPU NVIDIA ni en otros backends.
- Las mediciones de rendimiento son medianas de una sola sesion y se tomaron con la maquina bajo carga (load average 3,84 a 5,26 en 32 nucleos), por lo que son un suelo y no un numero en condiciones ideales.
- La comparativa frente a llama.cpp no es completamente homogenea: Loom activo DFlash profundidad 3 en las filas de un solo stream y llama.cpp ROCm no uso drafting.
- El valor de 106 % del roofline en prompt corto supera el techo modelado, lo que sugiere que la estimacion de 228 GB/s de ancho de banda efectivo es conservadora o que la medicion tiene ruido.
- El paquete no modifica los pesos: los sesgos, el riesgo de alucinacion y las limitaciones idiomaticas son los del modelo Qwen3.5-35B-A3B-MTP subyacente, sobre el que no se proporciona informacion en este repositorio.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash deben verificarse por separado antes de desplegar en produccion.
- El modo de razonamiento esta activado por defecto; en produccion conviene desactivarlo con `chat_template_kwargs: {"enable_thinking": false}` si no se necesita, para reducir latencia y consumo de tokens.
- En hosts con memlock de 8 MiB es necesario usar `systemd-run` con el filtro de `io_uring_setup` o elevar `ulimit -l`; de lo contrario el arranque falla.
- El paquete tiene 60 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de validacion comunitario bajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/q35-upstream-loom
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
