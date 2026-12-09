# loom-fun-staging/unsloth-gemma-4-E2B-it-loom

## Resumen

El modelo `loom-fun-staging/unsloth-gemma-4-E2B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/gemma-4-E2B-it-GGUF`, en su variante `gemma-4-E2B-it-Q4_K_M.gguf`. Lo publica el usuario `loom-fun-staging` dentro del ecosistema Loom, una pila de inferencia para GPUs AMD que se apoya en el runtime `hrx-loom` y en el flujo de trabajo `loom-skills`. No es por tanto un modelo nuevo entrenado desde cero, sino un artefacto de empaquetado y optimizacion de un modelo Gemma de cuarta generacion ya existente.

El modelo subyacente es un Gemma 4 E2B instruction-tuned con capacidades multimodales (pipeline `image-text-to-text`), es decir, acepta entradas de imagen y texto y genera texto. La variante E2B pertenece a la familia de modelos eficientes de Gemma, pensada para ejecutarse en hardware de consumo y en aceleradores integrados. El paquete incorpora decodificacion especulativa mediante un modelo asistente (`gemma-4-E2B-it-assistant.Q8_0.gguf`) y presets de memoria especificos para cada GPU objetivo.

La relevancia actual del paquete es que ofrece una via de despliegue optimizada para GPUs AMD (Strix Halo, Radeon AI PRO R9700 y gfx1201 de 16 GB), un segmento tradicionalmente peor cubierto por las pilas de inferencia convencionales. La model card reporta mejoras de rendimiento frente a llama.cpp ROCm y llama.cpp Vulkan en el mismo hardware, con incrementos de hasta el 98 % en prefill y del 40-78 % en decodificacion, lo que lo convierte en una opcion interesante para quienes trabajan con aceleradores AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; transformer multimodal, detalle no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden escenarios de hasta 32k tokens en los benchmarks) |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); el modelo asistente usa Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-E2B-it-Q4_K_M.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Gemma 4 E2B en la informacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros totales o activos. Lo que si se conoce es que el pipeline declarado es `image-text-to-text`, lo que implica un codificador visual acoplado a un decodificador de lenguaje, y que existe una variante instruction-tuned (`-it`). Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en la pila de inferencia: Loom implementa decodificacion especulativa con un modelo asistente separado (profundidad de borrador 2) y presets de memoria por GPU (`--pool_backing=fixed`, `--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`). Ademas, el modo de espera activa (`completion_spin_ns=4294967295`) reduce la latencia de sincronizacion con la GPU a costa de consumir CPU mientras hay trabajo en vuelo. La model card reporta una tasa de aceptacion del 63 % de tokens redactados por el asistente.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (endpoint compatible con `/v1/chat/completions`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`), lo que habilita tareas de descripcion de imagenes, VQA y extraccion de informacion visual.
- Modo de razonamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`), desactivado por defecto en el ejemplo de la model card.
- Decodificacion especulativa integrada para acelerar la generacion en un solo flujo.
- Servicio concurrente: la model card mide hasta 4 flujos paralelos con agregacion de throughput.
- Soporte de contexto largo: se evaluan escenarios de prefill y decodificacion con contextos de hasta 32k tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de escritorio con vision: el modelo puede procesar capturas de pantalla o imagenes junto a texto en un equipo con GPU AMD de 16 GB, sirviendo como asistente multimodal sin depender de la nube.
- Analisis de documentos escaneados: gracias al pipeline `image-text-to-text` y a un prefill medido de 8.525-13.793 tok/s en Strix Halo, es viable procesar lotes de imagenes de documentos y extraer texto estructurado.
- Chatbot de atencion al cliente con contexto largo: la ventana de contexto permite mantener conversaciones extensas; en Strix Halo se mantienen 132,7 tok/s de decodificacion a 32k de contexto, suficiente para respuestas interactivas.
- Servicio de inferencia en estaciones de trabajo AMD: con `loom-serve` exponiendo una API compatible con OpenAI, se puede desplegar como backend de aplicaciones existentes en entornos con Radeon AI PRO R9700 o RX 9070.
- Prototipado de agentes con razonamiento controlado: el flag `enable_thinking` permite activar o desactivar el modo de razonamiento segun la tarea, lo que facilita alternar entre respuestas rapidas y respuestas mas elaboradas.
- Evaluacion comparativa de pilas de inferencia: el paquete incluye mediciones frente a llama.cpp ROCm y Vulkan, por lo que sirve como banco de pruebas reproducible para decidir el motor de serving en hardware AMD.
- Despliegue en portatiles y mini-PC con Strix Halo: el preset para gfx1151 y el uso de Q4_K_M permiten ejecutar un modelo multimodal instruction-tuned en hardware integrado con memoria unificada.

## Benchmarks y rendimiento

La model card reporta mediciones de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1374`) y llama.cpp Vulkan (`llamacpp-vulkan/b12211`) en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el mismo GGUF y los mismos prompts.

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 108,6 | 170,9 | +40 % | 268,8 | 64 % |
| Decode tok/s, contexto 2k | 113,5 | 171,7 | +36 % | 288,1 | 60 % |
| Decode tok/s, contexto 32k | 72,8 | 132,7 | +78 % | 217,5 | 61 % |
| Prefill tok/s, documento 1k | 7.033,7 | 13.228,8 | +88 % | 35.638,8 | 37 % |
| Prefill tok/s, documento 2k | 7.319,3 | 13.793,6 | +88 % | 34.907,3 | 40 % |
| Prefill tok/s, documento 8k | 6.920,8 | 13.684,0 | +98 % | 31.236,4 | 44 % |
| Prefill tok/s, documento 16k | 5.931,3 | 11.245,9 | +90 % | 27.395,3 | 41 % |
| Prefill tok/s, documento 32k | 4.432,1 | 8.525,8 | +92 % | 21.987,6 | 39 % |
| 4 flujos, decode agregado tok/s | 247,9 | 416,9 | +54 % | 601,7 | 69 % |
| Decodificacion especulativa, tokens aceptados | — | 63 % | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset de 16 GB fija un presupuesto de servicio de 15.000.000.000 bytes (`--memory_bytes=15000000000`), lo que sugiere que el modelo Q4_K_M mas el asistente Q8_0 caben en 16 GB con margen ajustado.
- GPUs soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en RX 9070 XT y RX 9070 mediante el preset `chat-16gb`. No se menciona soporte para GPUs NVIDIA o Intel.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` (instalacion via pipx), `loom-fetch` para descargar el paquete y `loom-serve` para servir la API. Tambien se compara con llama.cpp ROCm y llama.cpp Vulkan como alternativas.
- Latencia y throughput: en Strix Halo, 170,9 tok/s de decodificacion con prompt corto, 132,7 tok/s a 32k de contexto y 416,9 tok/s agregados con 4 flujos. El prefill alcanza 13.793,6 tok/s en documentos de 2k tokens. No hay mediciones publicadas para R9700 ni para gfx1201 de 16 GB.
- Ajustes relevantes de despliegue: `completion_spin_ns=4294967295` (espera activa), `--pool_backing=fixed` (pool de memoria reservado por adelantado) y parametros de slab (`--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib` en el preset de 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-fun-staging/unsloth-gemma-4-E2B-it-loom` (este paquete) | no disponible | no disponible (probado hasta 32k) | 170,9 tok/s decode y 13.793,6 tok/s prefill en Strix Halo | MIT | Hugging Face, 36 descargas |
| `unsloth/gemma-4-E2B-it-GGUF` (modelo base) | no disponible | no disponible | Mismo GGUF; sin optimizaciones Loom | no disponible en la informacion | Hugging Face |
| llama.cpp ROCm `b1374` sirviendo el mismo GGUF | no disponible | no disponible | 108,6 tok/s decode y 7.319,3 tok/s prefill en Strix Halo | no disponible en la informacion | Open source |
| llama.cpp Vulkan `b12211` sirviendo el mismo GGUF | no disponible | no disponible | 122,0 tok/s decode y 6.909,1 tok/s prefill en Strix Halo | no disponible en la informacion | Open source |

No se dispone de datos para comparar con otros modelos de la misma categoria (mismo tamano o misma tarea) distintos del modelo base y de los motores de inferencia alternativos.

## Limitaciones y advertencias

- El paquete esta orientado exclusivamente a GPUs AMD (gfx1151 y gfx1201); no se documenta soporte para NVIDIA, Intel ni CPU pura.
- El preset de 16 GB fija un presupuesto de memoria de 15 GB, lo que deja poco margen; en GPUs con menos VRAM efectiva puede fallar el arranque.
- El uso de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua mientras hay trabajo en la GPU; en sistemas con CPU limitada puede degradar otras cargas.
- Las mediciones de rendimiento comparan trabajos ejecutados en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-02) y con configuraciones por defecto de cada motor, sin barrido de ajustes; los margenes pueden variar con otra configuracion.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base en la informacion disponible.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- La licencia del paquete es MIT, pero la del modelo base Gemma puede imponer condiciones adicionales de uso comercial; conviene verificar la licencia de `unsloth/gemma-4-E2B-it-GGUF` antes de un despliegue en produccion.
- El repositorio tiene 0,0 GB de tamano declarado y solo 36 descargas, lo que sugiere un artefacto reciente o poco validado por la comunidad.
- No hay informacion sobre soporte de tool calling ni sobre el comportamiento en modo agente, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-gemma-4-E2B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Modelo asistente para decodificacion especulativa: https://huggingface.co/AtomicChat/gemma-4-E2B-it-assistant-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de benchmarks llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300494
- Ejecucion de benchmarks Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46790685869/job/143152116547
