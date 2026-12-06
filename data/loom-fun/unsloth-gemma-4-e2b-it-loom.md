# loom-fun/unsloth-gemma-4-E2B-it-loom

## Resumen

`loom-fun/unsloth-gemma-4-E2B-it-loom` es un paquete de despliegue para el ecosistema Loom (AMD HRX) que empaqueta el checkpoint GGUF `gemma-4-E2B-it-Q4_K_M.gguf` de Unsloth, derivado del modelo Gemma 4 E2B instruct de Google. No se trata de un nuevo entrenamiento ni de un fine-tune adicional: el autor (loom-fun) publica programas `.loom` y un `model.json` que permiten servir el GGUF sin modificaciones sobre GPUs AMD concretas, concretamente la Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la Radeon AI PRO R9700 (gfx1201, 32 GB) y GPUs gfx1201 de 16 GB como la RX 9070 XT y la RX 9070.

El interes de esta ficha no esta en el modelo base (Gemma 4 E2B, un transformer multimodal de vision y texto de la familia Gemma, con cuantizacion Q4_K_M), sino en el stack de inferencia que lo acompana: `loom-serve` con decodificacion especulativa mediante un modelo asistente (`gemma-4-E2B-it-assistant.Q8_0.gguf` de AtomicChat) y presets de memoria preasignada. La model card reporta mejoras de hasta un 98 % en prefill y un 78 % en decode con contexto de 32k frente a llama.cpp ROCm/Vulkan sobre el mismo hardware.

Es relevante ahora porque demuestra que el hardware AMD de consumo y de estacion de trabajo puede ejecutar modelos multimodales con cuantizacion de 4 bits a velocidades competitivas (170 tok/s de decode en Strix Halo) cuando se usa un runtime especializado con drafting especulativo, en lugar de un backend generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision y texto); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (la nomenclatura E2B del modelo base sugiere un tamano efectivo de 2B, sin confirmacion en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32k tokens (se miden escenarios de decode y prefill a 32k); limite maximo no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo); Q8_0 (modelo asistente de drafting) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-E2B-it-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `gemma-4-E2B-it`, de la familia Gemma 4 de Google, en su variante instruct y multimodal (pipeline `image-text-to-text`). El paquete Loom no modifica los pesos: distribuye el GGUF Q4_K_M generado por Unsloth junto con presets de servido. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento; esos detalles corresponden a la model card original de Google y no se incluyen aqui.

La innovacion tecnica del paquete es el stack de inferencia: `loom-serve` sobre ROCm con `--pool_backing=fixed` (reserva anticipada del pool de memoria), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa con un modelo asistente separado (`gemma-4-E2B-it-assistant.Q8_0.gguf`), con profundidad de draft 2. La model card reporta una tasa de aceptacion de tokens redactados del 63 % en el escenario de un solo stream.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Entrada de imagen y texto (pipeline `image-text-to-text`), lo que permite tareas de descripcion de imagenes y VQA.
- Modo thinking opcional, controlable via `chat_template_kwargs.enable_thinking` en la API compatible con OpenAI.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`).
- Decodificacion especulativa con modelo asistente para acelerar la generacion.
- Soporte de multiples streams concurrentes (se miden 4 streams en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: servir el modelo con `loom-serve` en una Radeon AI PRO R9700 y exponer la API compatible con OpenAI para un chat interno, aprovechando los 170 tok/s de decode medidos en hardware equivalente.
- Procesamiento de documentos largos: el modelo mantiene 132,7 tok/s de decode tras 32k tokens de contexto y procesa prompts de 32k a 8.525 tok/s de prefill, lo que lo hace util para resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Analisis de imagenes en local: al ser un modelo `image-text-to-text`, puede describir capturas, diagramas o fotos sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- Prototipado de aplicaciones sobre ROCm: el paquete incluye presets para tres clases de GPU AMD, lo que permite validar pipelines de inferencia en gfx1151 y gfx1201 sin ajustar argumentos de servidor manualmente.
- Servicio multiusuario ligero: con 4 streams concurrentes agregando 416,9 tok/s de decode en Strix Halo, es viable atender a un pequeno equipo con una sola GPU de consumo.
- Evaluacion comparativa de runtimes: sirve como referencia reproducible para medir llama.cpp frente a Loom con el mismo GGUF y los mismos prompts, gracias a la metodologia documentada con enlaces a las ejecuciones de CI.
- Despliegue en hardware de consumo: la variante de 16 GB (`chat-16gb`) con presupuesto de memoria de 15 GB permite ejecutar el modelo en una RX 9070 XT o RX 9070 sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados reportados en la model card para Strix Halo (gfx1151), Loom frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts. Medianas de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 170,9 | +40 % | 64 % |
| Decode tok/s, contexto 2k | 171,7 | +36 % | 60 % |
| Decode tok/s, contexto 32k | 132,7 | +78 % | 61 % |
| Prefill tok/s, documento 1k | 13.228,8 | +88 % | 37 % |
| Prefill tok/s, documento 2k | 13.793,6 | +88 % | 40 % |
| Prefill tok/s, documento 8k | 13.684,0 | +98 % | 44 % |
| Prefill tok/s, documento 16k | 11.245,9 | +90 % | 41 % |
| Prefill tok/s, documento 32k | 8.525,8 | +92 % | 39 % |
| 4 streams, decode agregado tok/s | 416,9 | +54 % | 69 % |
| Decodificacion especulativa, tokens aceptados | 63 % | n/a | n/a |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) para el modelo base.

## Requisitos de hardware

- VRAM estimada: el preset de 16 GB usa un presupuesto de memoria de 15.000.000.000 bytes (`--memory_bytes=15000000000`) con slabs de estado de 4 MiB y de pesos de 64 MiB; el modelo Q4_K_M mas el asistente Q8_0 deben caber en ese margen.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada), AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en RX 9070 XT y RX 9070 mediante el preset `chat-16gb`.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-fun/unsloth-gemma-4-E2B-it-loom`). No se documenta soporte de vLLM, TGI, llama.cpp u Ollama para este paquete concreto, aunque el GGUF subyacente es compatible con llama.cpp segun la comparativa.
- Throughput medido en Strix Halo: 170,9 tok/s de decode en prompt corto, 132,7 tok/s a 32k de contexto, 8.525 a 13.793 tok/s de prefill segun longitud, y 416,9 tok/s agregados con 4 streams.
- Latencia: no se reportan valores de latencia por peticion (TTFT) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it (este paquete, via Loom) | no disponible (E2B) | al menos 32k | MIT | loom-serve, Lemonade | Multimodal; 170,9 tok/s decode en Strix Halo con drafting |
| gemma-4-E2B-it (mismo GGUF via llama.cpp ROCm/Vulkan) | no disponible (E2B) | al menos 32k | MIT | llama.cpp | Referencia de la comparativa: 36-98 % mas lento segun metrica |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos E2B comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete es especifico de hardware AMD: los presets estan escritos para gfx1151 y gfx1201; en otras GPUs o en CPU no hay instrucciones de despliegue documentadas.
- Las mediciones comparativas no se re-midieron en el mismo trabajo: llama.cpp se midio el 2026-11-13 y Loom el 2026-12-02, con el mismo tipo de runner pero ejecuciones distintas; los margenes de +-3 % se consideran empate.
- La decodificacion especulativa depende de un modelo asistente externo (`AtomicChat/gemma-4-E2B-it-assistant-GGUF`); su disponibilidad y calidad afectan al rendimiento real.
- La tasa de aceptacion de drafts del 63 % implica que aproximadamente un tercio de los tokens redactados se descartan, con el coste de computo asociado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin verificar la model card original de Gemma 4.
- La licencia MIT del paquete cubre los artefactos de despliegue; el uso comercial del modelo base Gemma 4 debe verificarse contra los terminos de Google, que no se detallan aqui.
- El repositorio tiene 0,0 GB de tamano reportado y 80 descargas, lo que sugiere que los pesos se resuelven en tiempo de `loom-fetch` y no se almacenan completos en el repo.
- No se documentan capacidades de tool calling ni de agente; no asumir su disponibilidad en produccion sin probarlas.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-E2B-it-loom
- Modelo base en GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Modelo asistente de drafting: https://huggingface.co/AtomicChat/gemma-4-E2B-it-assistant-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de CI con mediciones de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300494
- Ejecucion de CI con mediciones de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46790685869/job/143152116547
