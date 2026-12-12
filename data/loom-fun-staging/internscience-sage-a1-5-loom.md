# loom-fun-staging/InternScience-Sage-A1.5-loom

## Resumen

InternScience-Sage-A1.5-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `InternScience/Sage-A1.5-Q4_K_M-GGUF` (fichero `Sage-A1.5-Q4_K_M.gguf`) para su ejecución sobre GPUs AMD. Lo publica la organización `loom-fun-staging` y está orientado específicamente al AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y a la AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se trata de un modelo nuevo entrenado, sino de una receta de inferencia optimizada para el runtime `hrx-loom` (versión 0.3.0) sobre ROCm.

El modelo subyacente es multimodal de tipo image-text-to-text, con soporte de decodificación especulativa mediante MTP (multi-token prediction) y modo de razonamiento opcional controlable con la etiqueta `enable_thinking`. La información pública disponible no detalla arquitectura interna, número de parámetros, longitud de contexto nativa ni composición del dataset de entrenamiento del modelo base; la model card se centra casi por completo en el rendimiento del runtime Loom frente a llama.cpp en hardware AMD.

La relevancia actual del paquete es doble: por un lado, demuestra que es posible servir un GGUF multimodal con decodificación especulativa en GPUs AMD de consumo y de estación de trabajo (Strix Halo y R9700); por otro, publica mediciones comparativas reproducibles frente a llama.cpp ROCm y Vulkan, con mejoras de hasta +113 % en prefill de 32k tokens y +23 % en decodificación de prompt corto. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; soporta MTP para decodificación especulativa) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información del modelo; las pruebas de rendimiento usan contextos de hasta 32k tokens |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Sage-A1.5-Q4_K_M.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | InternScience/Sage-A1.5-Q4_K_M-GGUF |
| Runtime | hrx-loom 0.3.0 sobre ROCm |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Modalidad | image-text-to-text |
| Fecha de publicación | 2026-12-01 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o dimensión oculta) en la documentación proporcionada. La model card describe únicamente el envoltorio de despliegue: un paquete Loom generado con el flujo `loom-skills` que contiene programas `.loom` y una tarjeta `model.json` para servir el GGUF original sin modificarlo. El checkpoint se distribuye en cuantización Q4_K_M, lo que sugiere que el modelo base se publicó originalmente en precisión superior y se ha cuantizado para inferencia en hardware con memoria limitada.

El aspecto técnico más destacable es el soporte de decodificación especulativa mediante MTP (multi-token prediction), con una profundidad de borrador de 3 tokens en Loom. En las pruebas, el 55 % de los tokens redactados por el mecanismo especulativo fueron aceptados, lo que explica parte de la mejora en decodificación. El runtime Loom permite además activar la espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y fijar el pool de memoria por adelantado (`pool_backing=fixed`), ajustes que la model card indica que se usaron para las mediciones. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificación especulativa con MTP para acelerar la generación.
- Servicio multi-stream: la model card reporta pruebas con 4 peticiones paralelas y throughput agregado.
- Soporte de contextos largos en la práctica: se han medido prefill de documentos de hasta 32k tokens.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés (los ejemplos de la card están en inglés).

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: el paquete se sirve con `loom-serve` en una Radeon AI PRO R9700 de 32 GB y expone una API compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambios de código.
- Procesamiento de documentos largos con imágenes: al ser image-text-to-text y soportar prefill de documentos de 32k tokens a más de 2000 tok/s en Strix Halo, es adecuado para resumir o extraer información de informes con figuras y tablas.
- Despliegue en equipos de sobremesa con GPU integrada: Strix Halo (Ryzen AI Max+ 395) permite ejecutar el modelo en un mini-PC sin GPU dedicada, con 87,9 tok/s de decodificación en prompt corto.
- Servicio multi-usuario ligero: con 4 streams paralelos y 170,6 tok/s agregados en Strix Halo, puede atender a un pequeño equipo interno con latencias aceptables.
- Prototipado de aplicaciones multimodales: la API OpenAI-compatible y el modo de razonamiento opcional facilitan experimentar con prompts que alternan imagen y texto sin infraestructura en la nube.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología y enlaces a ejecuciones de DevLab, por lo que sirve como referencia reproducible para medir Loom frente a llama.cpp en el mismo hardware.
- Inferencia con razonamiento controlado: el flag `enable_thinking` permite desactivar el modo de razonamiento en producción para reducir latencia cuando no se necesita cadena de pensamiento.

## Benchmarks y rendimiento

Rendimiento de Loom frente a llama.cpp en Strix Halo (gfx1151), según la model card:

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | llama.cpp Vulkan |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 71,2 | 87,9 | +23 % | 70,3 |
| Decode tok/s, contexto 2k | 69,5 | 77,1 | +11 % | 63,1 |
| Decode tok/s, contexto 32k | 76,3 | 69,8 | -8 % | 65,1 |
| Prefill tok/s, documento 1k | 1200,6 | 2223,6 | +85 % | 902,6 |
| Prefill tok/s, documento 2k | 1284,3 | 2506,8 | +95 % | 1000,8 |
| Prefill tok/s, documento 8k | 1291,5 | 2674,9 | +107 % | 1013,2 |
| Prefill tok/s, documento 16k | 1175,5 | 2441,2 | +108 % | 929,1 |
| Prefill tok/s, documento 32k | 993,6 | 2116,4 | +113 % | 793,5 |
| 4 streams, decode agregado tok/s | 140,4 | 170,6 | +21 % | 132,6 |
| Decodificación especulativa, tokens aceptados | — | 55 % | — | — |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M y el hardware de referencia incluye una GPU de 32 GB (Radeon AI PRO R9700) y una APU con memoria unificada (Strix Halo).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para GPUs NVIDIA ni para otras AMD.
- GPU de consumo: Strix Halo es una APU de sobremesa/portátil con memoria unificada, por lo que el modelo cabe en un equipo consumer de gama alta; no se confirma compatibilidad con GPUs discretas de consumo como RX 7900 XTX.
- Despliegue: runtime propietario `hrx-loom` 0.3.0 (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. No se menciona compatibilidad con vLLM, TGI, Ollama ni llama.cpp para este paquete concreto (aunque el GGUF base sí podría usarse con llama.cpp).
- Throughput medido: 87,9 tok/s de decodificación en prompt corto y 2223,6 tok/s de prefill de 1k en Strix Halo; 170,6 tok/s agregados con 4 streams.
- Ajustes de rendimiento: espera activa de la GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`pool_backing=fixed`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---|---|---|
| InternScience-Sage-A1.5-loom | no disponible | no disponible (probado a 32k) | MIT | GGUF + Loom | AMD Strix Halo, R9700 | 87,9 tok/s decode, 2674,9 tok/s prefill 8k (Strix Halo) |
| Sage-A1.5-Q4_K_M-GGUF (base) | no disponible | no disponible | no disponible | GGUF | Genérico | Sin optimizaciones Loom |
| llama.cpp ROCm (runtime) | n/a | configurable hasta 65536 | MIT | n/a | AMD vía ROCm | 71,2 tok/s decode, 1291,5 tok/s prefill 8k |
| llama.cpp Vulkan (runtime) | n/a | configurable hasta 147456 | MIT | n/a | AMD vía Vulkan | 70,3 tok/s decode, 1013,2 tok/s prefill 8k |

No se dispone de información sobre modelos comparables de la misma categoría (multimodales image-text-to-text de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- El paquete está atado al runtime `hrx-loom` 0.3.0 y a hardware AMD específico; no es un modelo portable a otras plataformas sin usar el GGUF base con otro motor.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-01, por lo que no hay validación de la comunidad ni histórico de uso.
- La model card no documenta sesgos, riesgos de alucinación ni evaluación de calidad; no hay benchmarks de precisión (MMLU, HumanEval, etc.) que permitan valorar la fiabilidad del modelo.
- El rendimiento en decodificación con contexto de 32k es un 8 % inferior al de llama.cpp ROCm, por lo que en escenarios de generación tras contextos muy largos Loom no es la opción más rápida.
- Las mediciones comparan ejecuciones en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y en jobs distintos del mismo tipo de runner, no en la misma sesión; el margen de ruido aceptado es de ±3 %.
- No se especifican los idiomas soportados; los ejemplos y la documentación están en inglés.
- La licencia MIT del paquete aplica al envoltorio Loom; no se detalla la licencia del checkpoint base, por lo que conviene verificarla antes de un uso comercial.
- El modelo se distribuye en Q4_K_M, cuantización que puede degradar la calidad frente a precisiones superiores; no se ofrecen otras variantes en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun-staging/InternScience-Sage-A1.5-loom
- Modelo base en Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-Q4_K_M-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de medición Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46559022722
- Ejecución de medición llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300401
