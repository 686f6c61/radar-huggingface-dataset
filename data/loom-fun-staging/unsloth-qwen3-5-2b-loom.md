# loom-fun-staging/unsloth-Qwen3.5-2B-loom

## Resumen

Qwen3.5-2B-loom es un paquete de despliegue distribuido por el usuario `loom-fun-staging` que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3.5-2B-GGUF` (concretamente el fichero `Qwen3.5-2B-Q4_K_M.gguf`) para su ejecucion sobre GPUs AMD mediante el runtime Loom. No es un modelo nuevo ni un fine-tuning: es una distribucion (un conjunto de programas `.loom` y una tarjeta `model.json`) generada con el flujo de trabajo `loom-skills`, orientada a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Qwen3.5-2B, un transformer multimodal de 2 mil millones de parametros con capacidad de vision (pipeline `image-text-to-text`), cuantizado a Q4_K_M. El interes de esta publicacion no esta en el modelo en si, sino en la infraestructura: la model card documenta mediciones de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF, con ganancias de entre el 11 % y el 62 % en decodificacion y prefill segun la GPU.

Es relevante ahora porque demuestra una via de inferencia alternativa para hardware AMD de consumo y profesional, con metricas reproducibles y una licencia permisiva (MIT) que facilita su adopcion. El contexto maximo del checkpoint es de 65.536 tokens segun los argumentos de servidor documentados (`-c 65536`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2 mil millones (Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun `-c 65536` en la metodologia de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-2B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-2B: se sabe que es un modelo multimodal de tipo image-text-to-text con 2 mil millones de parametros, pero no se detallan la composicion de capas, el tipo de atencion ni si incorpora mecanismos híbridos. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El paquete no modifica los pesos: sirve el checkpoint GGUF original de Unsloth tal cual.

La innovacion tecnica destacable esta en el runtime Loom, no en el modelo. La model card documenta el uso de espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`) y de un pool de memoria preasignado (`--pool_backing=fixed`), ajustes con los que se obtienen las cifras de rendimiento publicadas. No se menciona decodificacion especulativa: la propia tabla indica "n/a" en la fila de tokens drafted aceptados, y se explica que el GGUF no incluye cabecera MTP ni existe un drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`), segun los tags del repositorio.
- Modo thinking opcional, desactivable por peticion con `chat_template_kwargs: {"enable_thinking": false}`; la model card menciona etiquetas think para este modo.
- Servicio concurrente: la configuracion medida soporta 4 streams en paralelo con decodificacion agregada.
- Contexto largo de hasta 65.536 tokens, con rendimiento medido especificamente a 2k y 32k tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` en un Radeon AI PRO R9700 o un Strix Halo y expone una API compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y un prefill medido de 5.432 a 6.672 tokens/s en Strix Halo, es adecuado para resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite enviar capturas o fotografias junto a una pregunta y obtener una respuesta en lenguaje natural, util para accesibilidad o catalogacion.
- Servicio multiinquilino de baja concurrencia: la configuracion de 4 streams con 489,6 tokens/s agregados en Strix Halo permite atender a varios usuarios simultaneos en un solo equipo sin GPU dedicada de datacenter.
- Prototipado y evaluacion de modelos en hardware AMD: al ser un paquete reproducible con mediciones publicadas frente a llama.cpp, sirve para comparar runtimes antes de comprometerse con un stack de inferencia.
- Generacion de respuestas en tiempo real en el borde: los 327,1 tokens/s de decodificacion en R9700 permiten interacciones fluidas de chat o autocompletado en local, sin depender de la nube.
- Chat con modo thinking desactivable: para aplicaciones donde la latencia importa, se puede desactivar el razonamiento extendido por peticion y reservarlo para consultas que lo requieran.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente al mejor llama.cpp (ROCm `llamacpp-rocm/b1374` o Vulkan `llamacpp-vulkan/b12211`), mismo GGUF y mismos prompts. Medianas de 6 sesiones (4 sesiones para 4 streams).

Strix Halo (gfx1151, 216 GB/s, 59 TFLOP/s):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 138,1 | +11 % | 81 % |
| Decode tok/s, contexto 2k | 131,8 | +11 % | 79 % |
| Decode tok/s, contexto 32k | 104,6 | +11 % | 80 % |
| Prefill tok/s, documento 1k | 6.296,4 | +50 % | 30 % |
| Prefill tok/s, documento 2k | 6.439,2 | +45 % | 31 % |
| Prefill tok/s, documento 8k | 6.672,1 | +49 % | 33 % |
| Prefill tok/s, documento 16k | 6.165,1 | +51 % | 33 % |
| Prefill tok/s, documento 32k | 5.432,5 | +56 % | 33 % |
| 4 streams, decode agregado | 489,6 | +62 % | 74 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Radeon AI PRO R9700 (gfx1201, 32 GB):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 327,1 | +39 % | 68 % |
| Decode tok/s, contexto 2k | 311,8 | +36 % | 66 % |
| Decode tok/s, contexto 32k | 257,6 | +31 % | 70 % |
| Prefill tok/s | no disponible (tabla truncada en la informacion) | no disponible | no disponible |
| 4 streams, decode agregado | no disponible (tabla truncada en la informacion) | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 2B ocupa aproximadamente 1,5-2 GB de pesos, pero el pool de memoria preasignado (`--pool_backing=fixed`) y el contexto de hasta 65.536 tokens incrementan el consumo real.
- Cabe en GPU de consumo: si, en las dos plataformas AMD enumeradas; no se documenta compatibilidad con GPUs NVIDIA ni con iGPUs distintas de Strix Halo.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI dentro del paquete, aunque el mismo GGUF puede cargarse con llama.cpp segun la metodologia comparativa.
- Throughput: 138,1 tok/s de decodificacion y hasta 6.672,1 tok/s de prefill en Strix Halo; 327,1 tok/s de decodificacion en R9700.
- Latencia: no disponible de forma directa; puede inferirse del throughput de decodificacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria. La comparativa disponible es de runtime, no de modelo:

| Runtime | Hardware | Decode tok/s (corto) | Prefill tok/s (8k) | Licencia |
|---|---|---|---|---|
| Loom 0.3.0 | Strix Halo | 138,1 | 6.672,1 | MIT |
| llama.cpp ROCm b1374 | Strix Halo | hasta un 11 % inferior | hasta un 49 % inferior | MIT |
| llama.cpp Vulkan b12211 | Strix Halo | hasta un 11 % inferior | hasta un 49 % inferior | MIT |
| Loom 0.3.0 | R9700 | 327,1 | no disponible | MIT |
| llama.cpp (mejor backend) | R9700 | hasta un 39 % inferior | no disponible | MIT |

Comparacion con otros modelos de 2B (Qwen2.5-2B, Gemma 2B, Llama 3.2 1B/3B): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo incluye la cuantizacion Q4_K_M; no se ofrecen variantes Q8, Q5 o de mayor precision dentro del repositorio.
- Compatibilidad de hardware restringida a Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no se documenta soporte para otras GPUs AMD, NVIDIA o Apple Silicon.
- Las mediciones comparativas no son estrictamente contemporaneas: llama.cpp se midio el 2026-11-13 y Loom el 2026-12-03, en jobs distintos del mismo tipo de runner, y llama.cpp no se volvio a medir para este paquete.
- El dispositivo exacto de medicion no quedo registrado y la version del commit de hrx-system es desconocida, lo que limita la reproducibilidad fina.
- El repositorio tiene 32 descargas y 0 likes, y el autor es una cuenta de staging (`loom-fun-staging`); no hay evidencia de validacion por la comunidad.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El contexto maximo de 65.536 tokens se infiere de los argumentos de llama.cpp; no se confirma como limite nativo del modelo ni se mide el rendimiento mas alla de 32k.
- La licencia MIT del paquete no exime de verificar la licencia del checkpoint original de Qwen3.5-2B para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen3.5-2B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion Loom (DevLab Dispatch run 47161341529): https://github.com/loom-fun/loom-skills/actions/runs/47161341529
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300476
