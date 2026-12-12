# loom-fun-staging/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo nuevo entrenado desde cero, sino un paquete de despliegue para el checkpoint GGUF `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` de Qwen, empaquetado en el formato propietario `.loom` (programas `.loom` más una tarjeta `model.json`) por el usuario `loom-fun-staging`. El objetivo es servir el modelo sin modificaciones sobre GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), mediante el runtime Loom (`hrx-loom`), parte del ecosistema ROCm/hrx-system.

El modelo subyacente, Qwen3-Coder-30B-A3B-Instruct, es un transformer de tipo mezcla de expertos (MoE) con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, orientado a generación de código, razonamiento y uso de herramientas. El paquete incluye presets de decodificación especulativa con el draft model DFlash (Qwen3-Coder-30B-A3B-DFlash) y mediciones comparativas frente a llama.cpp en ROCm y Vulkan.

La relevancia de esta ficha es doble: por un lado, documenta el rendimiento real del modelo en hardware AMD de consumo y estación de trabajo; por otro, ilustra un caso de empaquetado reproducible para inferencia en GPUs AMD, un ecosistema tradicionalmente menos cubierto que el de NVIDIA. La licencia del paquete es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30B (30 mil millones) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion medida (llama.cpp `-c 65536`); contexto nativo del modelo base no disponible en esta informacion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete distribuye este unico checkpoint |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado en formato `.loom` |
| Modelo base | ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF |
| Runtime | Loom (`hrx-loom[hf]==0.3.0`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash (Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de Qwen (familia Qwen3-Coder), con 30B parámetros totales y ~3B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. El paquete no modifica los pesos: sirve el GGUF Q4_K_M tal cual. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO; esos datos pertenecen a la model card original de Qwen3-Coder-30B-A3B-Instruct, que no se incluye aquí.

La innovación técnica del paquete es el runtime Loom y su integración de decodificación especulativa con DFlash. Según las mediciones del autor, la decodificación especulativa acepta el 76 % de los tokens propuestos por el draft model, lo que explica parte de la mejora de throughput. Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), parámetros que el autor indica que son los usados en las mediciones.

## Capacidades

- Generación de texto y código: el modelo base Qwen3-Coder está especializado en tareas de programación, razonamiento y matemáticas.
- Razonamiento multi-paso y uso de herramientas: el sufijo "Instruct" del modelo base indica ajuste para seguir instrucciones y, en la familia Qwen3-Coder, soporte de tool calling y flujos de agente; el paquete no añade capacidades propias.
- Conversación multi-turno: el endpoint compatible con la API de OpenAI (`/v1/chat/completions`) permite integrarlo en clientes existentes.
- Contexto largo: las mediciones cubren prompts de hasta 32k tokens y la configuración de llama.cpp usa 65.536 tokens de contexto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en esta información; el paquete solo expone el checkpoint de texto/código.

## Casos de uso

- Asistente de código en local sobre AMD: servir el modelo con Loom en una Strix Halo o R9700 permite autocompletado y generación de código sin depender de la nube, con 67,7 tok/s de decodificación en prompt corto según las mediciones del autor.
- Revisión y refactorización de repositorios: con 65k tokens de contexto configurados y 34,6 tok/s de decodificación a 32k de contexto, el modelo puede analizar archivos y módulos completos en una sola pasada.
- Procesamiento por lotes de documentación técnica: el prefill de 2.280 tok/s en documentos de 1k y 958,7 tok/s en 32k hace viable indexar o resumir corpus grandes en hardware de estación de trabajo.
- Agentes de codificación con tool calling: el modelo base soporta llamadas a funciones; combinado con el endpoint compatible con OpenAI, se puede integrar en pipelines de CI/CD o en asistentes que ejecutan comandos y editan ficheros.
- Servicio multi-usuario ligero: con 4 streams en paralelo y 186,8 tok/s agregados, puede atender a un pequeño equipo de desarrollo en una única GPU R9700.
- Evaluación de hardware AMD para inferencia: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Prototipado de decodificación especulativa: al incluir el draft model DFlash y presets de drafting, es útil para medir el impacto de la aceptación de tokens (76 %) en latencia.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151), mediana de 3 sesiones, comparando Loom frente a llama.cpp ROCm b1374 y Vulkan b12211 con el mismo GGUF:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 28,9 | 67,7 | +134 % | 77 % |
| Decode tok/s, contexto 2k | 33,5 | 59,1 | +76 % | 63 % |
| Decode tok/s, contexto 32k | 18,9 | 34,6 | +83 % | 84 % |
| Prefill tok/s, documento 1k | 1.498,6 | 2.280,5 | +52 % | 30 % |
| Prefill tok/s, documento 2k | 1.517,0 | 2.320,2 | +53 % | 33 % |
| Prefill tok/s, documento 8k | 1.256,0 | 2.052,6 | +63 % | 40 % |
| Prefill tok/s, documento 16k | 963,3 | 1.522,0 | +58 % | 41 % |
| Prefill tok/s, documento 32k | 648,4 | 958,7 | +48 % | 39 % |
| 4 streams, decode agregado tok/s | 131,7 | 186,8 | +37 % | 50 % |
| Drafting, tokens aceptados | — | 76 % | — | n/a |

No se han publicado en la información disponible resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) para este paquete ni para el modelo base.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 30B ocupa aproximadamente 18-19 GB de pesos; el paquete está pensado para GPUs con al menos 32 GB (R9700) o memoria unificada amplia (Strix Halo).
- GPU soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo tipo RTX 4090 ni Radeon RX; el runtime es específico de AMD y de los targets indicados.
- Despliegue: `hrx-loom[hf]==0.3.0`, con `loom-fetch` para descargar el preset y `loom-serve` para servir la API compatible con OpenAI en el puerto 8080.
- Latencia y throughput: ver la tabla de benchmarks; con decodificación especulativa activa y espera activa de completions, 67,7 tok/s en prompt corto y 34,6 tok/s a 32k de contexto en Strix Halo.
- Alternativas de despliegue: el mismo GGUF puede servirse con llama.cpp ROCm o Vulkan, aunque con rendimiento inferior según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (este paquete, Q4_K_M) | 30B totales, ~3B activos | Hasta 65.536 configurado | MIT | Paquete Loom para AMD; GGUF en ggml-org | Optimizado para AMD Strix Halo y R9700 con DFlash |
| Qwen3-Coder-30B-A3B-Instruct (GGUF original en llama.cpp) | 30B totales, ~3B activos | Configurable | MIT | GGUF estándar, multiplataforma | Referencia de rendimiento en la tabla; 28,9 tok/s en prompt corto en Strix Halo |
| Qwen3-Coder-30B-A3B-Instruct (llama.cpp Vulkan) | 30B totales, ~3B activos | Configurable | MIT | Multiplataforma | 17,7 tok/s en prompt corto en Strix Halo según el autor |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de código de 30B); esos datos no están disponibles.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitación del modelo base Qwen3-Coder-30B-A3B-Instruct se hereda, incluida la posible alucinación en código y explicaciones técnicas.
- No se dispone de información sobre sesgos del modelo base en esta ficha; deben consultarse la model card original de Qwen.
- El soporte de idiomas no está documentado en la información proporcionada; no se garantiza un rendimiento óptimo en castellano.
- El runtime Loom es específico de AMD y de los targets gfx1151/gfx1201; no funcionará en GPUs NVIDIA ni en Radeon de consumo sin validación adicional.
- Las mediciones comparativas proceden del propio autor y de sesiones distintas para llama.cpp (2026-11-13) y Loom (2026-12-01); el margen de ruido admitido es de ±3 %.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base y del draft model DFlash antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; es un artefacto de staging, no un release estable.
- El contexto máximo efectivo en producción depende de la memoria disponible; a 32k el throughput de decodificación cae a aproximadamente la mitad que en prompt corto.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun-staging/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Draft model DFlash: https://huggingface.co/Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de benchmarks llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975653
- Ejecución de benchmarks Loom: https://github.com/loom-fun/loom-skills/actions/runs/46580008808
