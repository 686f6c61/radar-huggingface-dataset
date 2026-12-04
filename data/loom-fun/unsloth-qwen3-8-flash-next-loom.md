# loom-fun/unsloth-Qwen3.8-Flash-Next-loom

## Resumen

Loom-fun/unsloth-Qwen3.8-Flash-Next-loom es un paquete de distribucion para el runtime Loom (ecosistema ROCm de AMD) que empaqueta el checkpoint GGUF sin modificar unsloth/Qwen3.8-Flash-Next-GGUF, en su cuantizacion UD-Q4_K_XL. No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue que incluye programas `.loom` y una tarjeta `model.json` para servir el modelo sobre hardware AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" (GPU integrada Radeon 8060S, gfx1151). El autor del paquete es loom-fun, mientras que el modelo base procede de Unsloth.

El modelo subyacente, Qwen3.8-Flash-Next, es un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada) con soporte de decodificacion especulativa mediante una cabeza MTP (multi-token prediction) empaquetada aparte en Q8_0. El paquete tiene como objetivo demostrar y facilitar el despliegue de este checkpoint en GPUs integradas AMD, con un enfoque explicito en rendimiento frente a llama.cpp (ROCm y Vulkan) y Gufo 0.35.0.

La relevancia actual del paquete es doble: por un lado, valida el rendimiento de un runtime alternativo (Loom) sobre hardware consumer de AMD; por otro, ofrece cifras medidas de decode y prefill en un equipo real, con una metodologia detallada. La licencia del paquete es MIT. El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que los pesos se descargan bajo demanda mediante `loom-fetch` en lugar de alojarse en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.8-Flash-Next; el paquete es un artefacto de despliegue Loom sobre GGUF) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65.536 tokens en las pruebas de llama.cpp ROCm (`-c 65536`); Loom sirve el preset del paquete, valor exacto no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (checkpoint principal); MTP en Q8_0 (cabeza de decodificacion especulativa) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: `Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf`), mas cabeza MTP GGUF; paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no define arquitectura propia: es una capa de despliegue sobre el GGUF de Qwen3.8-Flash-Next publicado por Unsloth. La unica innovacion tecnica documentada en la model card es el uso de una cabeza MTP (multi-token prediction) para decodificacion especulativa, empaquetada como `MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf`. Esta cabeza compartida se usa en ambos motores (Loom y llama.cpp) con profundidad de borrador 3 en Loom y el valor por defecto de llama.cpp (`--spec-draft-n-max`). Segun las mediciones, la tasa de aceptacion de tokens redactados es del 83 %.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la arquitectura interna (transformer denso o MoE, atencion, etc.) en la informacion proporcionada. El paquete incluye un preset `vision-mtp` que combina capacidades de vision con decodificacion especulativa MTP, y requiere aproximadamente 118 GB de memoria segun la propia model card, lo que excluye su uso en GPUs de 32 GB como la Radeon AI PRO R9700.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada multimodal image-text-to-text (procesamiento de imagenes junto con texto).
- Modo thinking opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa con cabeza MTP (83 % de tokens aceptados en las pruebas).
- Servicio multi-stream: hasta 4 peticiones en paralelo con decodificacion agregada medida.
- Despliegue local en GPU integrada AMD (Strix Halo, gfx1151) mediante `loom-serve`.
- Integracion con Lemonade (`lemonade pull`) y con el flujo `loom-skills`.

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, matematicas o codigo especificas del modelo base.

## Casos de uso

- Despliegue local de un modelo multimodal en un equipo Strix Halo: el paquete permite servir Qwen3.8-Flash-Next con vision y MTP en una GPU integrada AMD sin configurar llama.cpp manualmente, usando `loom-serve` con el preset incluido.
- Prototipado de asistentes con entrada de imagen: al ser image-text-to-text, se puede usar para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un entorno local.
- Evaluacion de runtimes alternativos: util para comparar Loom frente a llama.cpp ROCm/Vulkan con el mismo GGUF, misma maquina y mismos prompts, gracias a la metodologia publicada.
- Servicio multi-usuario ligero: con 4 streams en paralelo y 71,6 tok/s agregados en Strix Halo, sirve para pequenos equipos o demos internas.
- Procesamiento de documentos largos: el prefill medido de 1.379 a 1.621 tok/s en documentos de 1k a 32k tokens permite indexar o resumir documentos extensos en local.
- Investigacion sobre decodificacion especulativa: el paquete incluye la cabeza MTP y cifras de aceptacion, lo que facilita reproducir experimentos de drafting en hardware AMD.
- Integracion via Lemonade: para entornos que ya usan Lemonade como gestor de modelos, `lemonade pull` simplifica la instalacion y el arranque del servicio.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, en un Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 26.04, modo de 123 W, mediana de 3 sesiones (6 en 4 streams):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline | Margen vs Gufo 0.35.0 |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 44,1 | +23 % | 68 % | -3 % |
| Decode tok/s, contexto 2k | 39,6 | +21 % | 66 % | +15 % |
| Decode tok/s, contexto 32k | 37,8 | +41 % | 69 % | -9 % |
| Prefill tok/s, documento 1k | 1.379,2 | +197 % | 35 % | -4 % |
| Prefill tok/s, documento 2k | 1.621,6 | +232 % | 41 % | +8 % |
| Prefill tok/s, documento 8k | 1.422,6 | +194 % | 37 % | -11 % |
| Prefill tok/s, documento 16k | 1.547,9 | +236 % | 41 % | -8 % |
| Prefill tok/s, documento 32k | 1.545,6 | +275 % | 41 % | -8 % |
| 4 streams, decode agregado | 71,6 | +23 % | 50 % | +9 % |
| Drafting, tokens aceptados | 83 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el preset `vision-mtp` necesita aproximadamente 118 GB; no cabe en una Radeon AI PRO R9700 de 32 GB (explicitamente fuera de alcance segun el autor).
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151). Las pruebas se hicieron en un GMKtec EVO-X2 con 128 GB de RAM.
- Consumo de memoria por motor (maquina de 128 GB): Loom 0,4 GiB de RSS anonima y 23 GiB de MemAvailable minima; llama.cpp ROCm 27,8 GiB de RSS y 7 GiB de MemAvailable minima; llama.cpp Vulkan 27,6 GiB de RSS y 8 GiB de MemAvailable minima.
- GPU consumer: cabe en equipos Strix Halo con memoria unificada suficiente; no cabe en GPUs discretas de 32 GB como la R9700.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), Lemonade (`lemonade pull`) y llama.cpp (ROCm o Vulkan) usando el mismo GGUF y la cabeza MTP.
- Latencia y throughput: decode de 37,8 a 44,1 tok/s en un stream; 71,6 tok/s agregados con 4 streams; prefill de 1.379 a 1.622 tok/s.

## Comparativa con modelos similares

| Motor / modelo | Tipo | Contexto probado | Decode (prompt corto) | Prefill (32k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom (este paquete) | Runtime + GGUF UD-Q4_K_XL | Preset del paquete; llama.cpp comparable a 65.536 | 44,1 tok/s | 1.545,6 tok/s | MIT | Hugging Face + Lemonade |
| llama.cpp ROCm b1371 | Runtime | 65.536 | ~35,8 tok/s (inferido de +23 %) | ~412 tok/s (inferido de +275 %) | MIT | GitHub |
| llama.cpp Vulkan b12211 | Runtime | 36.864 (1 stream) / 147.456 (4 streams) | No disponible | No disponible | MIT | GitHub |
| Gufo 0.35.0 | Runtime | No disponible | ~45,5 tok/s (inferido de -3 %) | ~1.680 tok/s (inferido de -8 %) | No disponible | No disponible |

No se dispone de comparativas con otros modelos de la misma categoria (mismo tamano o tarea), solo con runtimes alternativos sobre el mismo checkpoint.

## Limitaciones y advertencias

- El paquete no es un modelo entrenado: cualquier limitacion de calidad, sesgo o alucinacion proviene del modelo base Qwen3.8-Flash-Next, sobre el que no se aporta informacion en la model card.
- Requiere aproximadamente 118 GB de memoria para el preset `vision-mtp`, lo que restringe su uso a equipos con memoria unificada muy alta (Strix Halo de 128 GB o superior).
- Las cifras de rendimiento se midieron en un unico equipo (GMKtec EVO-X2, 123 W) y no en los runners oficiales de AMD DevLab (85 W), por lo que pueden no ser representativas de otros equipos.
- llama.cpp no puede cargar la cabeza MTP compartida incluida en el paquete (carece de `token_embd`); solo es compatible con la cabeza completa `mtp-Qwen3.8-Flash-Next-Q8_0.gguf`.
- llama.cpp ROCm carga por defecto una tabla de embeddings por capa de 27,5 GB en RAM, lo que eleva el consumo de memoria frente a Loom.
- El rendimiento de prefill esta lejos del roofline (35-41 %), lo que limita el procesamiento de documentos muy largos en comparacion con el decode.
- La licencia MIT del paquete no necesariamente cubre los terminos del modelo base; conviene verificar la licencia de Qwen3.8-Flash-Next antes de uso comercial.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Algunas mediciones de potencia quedaron fuera de la banda esperada (por ejemplo, 103,8 W y 111,5 W frente al rango de 120-125 W), lo que introduce incertidumbre en la comparativa energetica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
