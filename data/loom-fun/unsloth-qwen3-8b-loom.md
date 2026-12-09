# loom-fun/unsloth-Qwen3-8B-loom

## Resumen

`loom-fun/unsloth-Qwen3-8B-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen3-8B-Q4_K_M.gguf` de Unsloth, derivado del modelo Qwen3-8B de Alibaba. No es un modelo nuevo ni un fine-tuning: el autor (loom-fun) distribuye los pesos sin modificar junto con programas `.loom` y una tarjeta `model.json` que permiten servirlos con `loom-serve` sobre GPUs AMD concretas, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interes practico esta en el rendimiento y la integracion: el paquete incluye decodificacion especulativa mediante un modelo borrador DFlash (`Qwen3-8B-DFlash.Q8_0.gguf`) y una configuracion de memoria fija, y el autor publica comparativas frente a llama.cpp ROCm y Vulkan sobre el mismo hardware. Segun sus mediciones, Loom alcanza 66,5 tok/s de decodificacion en prompt corto (+27 % frente al mejor llama.cpp) y 1.606 tok/s de prefill con documento de 1k (+36 %), aunque pierde un 20 % en decodificacion con contexto de 32k.

El modelo subyacente, Qwen3-8B, es un transformer denso de 8 mil millones de parametros con modo de razonamiento opcional y ventana de contexto nativa de 32.768 tokens (extensible). La licencia del paquete es MIT. La relevancia ahora mismo es la via que abre para ejecutar modelos de 8B con buen throughput en GPUs AMD de consumo y estaciones de trabajo, un segmento tradicionalmente peor atendido que el ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); paquete de despliegue para runtime AMD Loom |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servido con `-c 65536` en llama.cpp; contexto nativo de Qwen3-8B de 32.768, extensible) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado); borrador DFlash en Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-8B-Q4_K_M.gguf) mas programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8 mil millones de parametros desarrollado por Alibaba, con atencion por query/key normalizada, RoPE y un modo de razonamiento opcional que se activa o desactiva por peticion (en el ejemplo de la model card se usa `enable_thinking: false`). El checkpoint empaquetado es la cuantizacion Q4_K_M publicada por Unsloth, sin modificaciones: el autor indica explicitamente que el GGUF es "unmodified".

La contribucion del paquete no esta en el entrenamiento sino en el runtime. Loom sirve el modelo con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de completaciones de GPU (`completion_spin_ns=4294967295`), ajustes con los que se obtuvieron las cifras de rendimiento publicadas. Ademas integra decodificacion especulativa con un modelo borrador DFlash especifico para Qwen3-8B, con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 15` en llama.cpp) y una tasa de aceptacion del 55 % de tokens borradorados. No se dispone de datos sobre volumen o composicion del dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think), desactivable por peticion mediante `chat_template_kwargs`.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3-8B.
- Servicio compatible con la API de chat completions de OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa integrada con modelo borrador DFlash para acelerar la generacion token a token.
- Multiplexacion de peticiones: soporta multiples streams en paralelo (la comparativa usa 4 streams con 165,8 tok/s agregados).
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el paquete solo cubre texto.

## Casos de uso

- Servicio de chat en estaciones de trabajo AMD: desplegar Qwen3-8B con `loom-serve` en una Radeon AI PRO R9700 de 32 GB permite atender conversaciones multi-turno con la API de OpenAI sin depender de CUDA; el contexto configurable de hasta 64k cubre dialogos largos.
- Asistente de codigo local en equipos Strix Halo: con 66,5 tok/s de decodificacion en prompt corto, el modelo es usable para autocompletado y explicacion de codigo en un portatil o mini-PC con GPU integrada, manteniendo los datos en local.
- Procesamiento de documentos largos: el prefill de 1.606 tok/s con documentos de 1k y 947 tok/s con 32k permite resumir o extraer informacion de informes extensos en pocos segundos por documento.
- Razonamiento por lotes con thinking desactivado: para tareas de clasificacion o extraccion estructurada donde la latencia importa, desactivar el modo de pensamiento reduce tokens generados y aprovecha la decodificacion especulativa.
- Despliegue en infraestructura AMD existente: organizaciones con flotas de GPUs Radeon o aceleradores integrados pueden servir el modelo sin reescribir la capa de inferencia, usando el paquete como preset reproducible.
- Evaluacion y benchmarking de runtimes: el paquete incluye metodologia y enlaces a ejecuciones de CI (DevLab Dispatch), lo que lo hace util como referencia reproducible para comparar Loom frente a llama.cpp en el mismo hardware.
- Prototipado de agentes con multiples streams: los 165,8 tok/s agregados con 4 peticiones concurrentes permiten servir varios usuarios o subagentes desde una sola GPU.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151) frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 66,5 | +27 % | 64 % |
| Decodificacion tok/s, contexto 2k | 55,7 | +12 % | 58 % |
| Decodificacion tok/s, contexto 32k | 22,5 | -20 % | 93 % |
| Prefill tok/s, documento 1k | 1.606,4 | +36 % | 52 % |
| Prefill tok/s, documento 2k | 1.669,6 | +39 % | 55 % |
| Prefill tok/s, documento 8k | 1.468,3 | +40 % | 54 % |
| Prefill tok/s, documento 16k | 1.228,8 | +40 % | 52 % |
| Prefill tok/s, documento 32k | 947,0 | +44 % | 50 % |
| 4 streams, decodificacion agregada tok/s | 165,8 | +20 % | 87 % |
| Tokens borradorados aceptados (especulativa) | 55 % | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente 5 GB de pesos; con cache KV para contexto largo y el borrador DFlash en Q8_0 hay que sumar varios GB adicionales. El paquete esta pensado para GPUs de 32 GB (R9700) y para la memoria unificada del Strix Halo.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para GPUs NVIDIA.
- GPU de consumo: no disponible en la informacion proporcionada; el paquete no lista tarjetas consumer AMD concretas.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3-8B-loom`). La comparativa usa llama.cpp ROCm y Vulkan como referencia, pero el paquete esta disenado para Loom.
- Throughput: 66,5 tok/s de decodificacion en prompt corto y 165,8 tok/s agregados con 4 streams en Strix Halo; en contexto de 32k la decodificacion cae a 22,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (GGUF Unsloth, este paquete) | 8B denso | 32.768 (hasta 64k en servido) | MIT | Empaquetado para Loom en AMD; 66,5 tok/s en Strix Halo |
| Qwen3-8B servido con llama.cpp ROCm | 8B denso | 32.768 | MIT | Mismo GGUF; referencia de la comparativa, ~52 tok/s en prompt corto segun el margen publicado |
| Qwen3-8B servido con llama.cpp Vulkan | 8B denso | 32.768 | MIT | Alternativa multiplataforma; peor en prefill segun las cifras del autor |
| Modelos densos de 7-9B de otras familias (p. ej. Llama 3.1 8B, Gemma 2 9B) | 7-9B | 8k-128k segun modelo | licencias propias | No comparados en la informacion disponible; contexto y licencia varian |

La comparativa de rendimiento solo es valida para el hardware y las versiones concretas medidas (llama.cpp ROCm b1374 el 2026-11-13, Loom 0.3.0 el 2026-12-01, ejecuciones distintas del mismo tipo de runner).

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion de Qwen3-8B se hereda sin cambios; el paquete solo altera el servido.
- Las cifras de rendimiento son del autor, con runners distintos entre sesiones y sin barrido de ajustes en ninguno de los dos motores; el margen de ruido declarado es de +-3 %.
- En decodificacion con contexto de 32k el paquete rinde un 20 % por debajo del mejor llama.cpp, por lo que cargas con contexto muy largo y generacion intensiva pueden no beneficiarse.
- El soporte esta limitado a dos GPUs AMD concretas; no hay datos de funcionamiento en otras tarjetas ni en NVIDIA.
- La licencia MIT del paquete no sustituye a la del modelo base; conviene verificar los terminos de Qwen3-8B para uso comercial.
- Idiomas soportados, soporte de tool calling y calidad en benchmarks no estan documentados en la informacion disponible.
- El paquete depende de `hrx-loom` 0.3.0 y de un commit de hrx-system no identificado; la reproducibilidad a largo plazo no esta garantizada.
- La model card cita el repositorio `ROCm/hrx-system` y herramientas de terceros (Lemonade, DFlash de AtomicChat) cuya disponibilidad y mantenimiento pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3-8B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Modelo borrador DFlash: AtomicChat/Qwen3-8B-DFlash-GGUF (referenciado en la model card, sin URL directa disponible)
- Ejecucion de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46574433270
- Ejecucion de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300419
