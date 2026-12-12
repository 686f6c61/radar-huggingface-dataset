# loom-fun-staging/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

Qwen3.6-35B-A3B-loom es un paquete de despliegue para el punto de control GGUF `Qwen3.6-35B-A3B-Q4_K_M.gguf` del repositorio ggml-org, empaquetado por loom-fun-staging para su ejecución en GPUs AMD mediante el runtime Loom. No se trata de un modelo nuevo ni de un fine-tune de pesos: el checkpoint subyacente se distribuye sin modificar y el valor anadido del paquete reside en los programas `.loom` y la tarjeta `model.json` que permiten servir el modelo en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo base es un Qwen3.6 con 35 000 millones de parametros totales y 3 000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE) con activacion dispersa. El paquete incluye decodificacion especulativa mediante el drafter DFlash y soporte de vision (pipeline image-text-to-text), y se distribuye bajo licencia MIT.

La relevancia de esta ficha es practica: documenta el rendimiento medido del runtime Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y el mismo hardware, con ganancias de hasta el 108 % en prefill y del 58 % en decodificacion de contexto corto. Es informacion util para quien evalue servir modelos MoE grandes en GPUs AMD de consumo y workstation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el patron de nombrado A3B del modelo base; detalles finos no disponibles |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | Hasta 65 536 tokens en la configuracion de llama.cpp ROCm del paquete; contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); drafter DFlash en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.6-35B-A3B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El punto de control base sigue una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos, lo que permite un coste de inferencia por token comparable al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo mucho mayor. El paquete no modifica los pesos: se limita a aportar los programas `.loom` y la configuracion de servicio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa mediante DFlash (drafter `Qwen3.6-35B-A3B-DFlash-Q8_0.gguf`, derivado de z-lab/Qwen3.6-35B-A3B-DFlash), con una profundidad de borrador de 3 en Loom y 7 en llama.cpp. La tasa de aceptacion medida de tokens redactados es del 74 %. El runtime Loom anade ademas un modo de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y una reserva de memoria fija (`--pool_backing=fixed`) que commit el pool por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita entrada multimodal.
- Decodificacion especulativa integrada para acelerar la generacion token a token.
- Servicio concurrente con hasta 4 streams paralelos medidos en el paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en GPU AMD de workstation: el paquete arranca con `loom-serve` sobre Radeon AI PRO R9700 (32 GB) o Strix Halo y expone una API compatible con OpenAI, adecuada para prototipos y entornos de desarrollo internos.
- Procesamiento de documentos largos: con contexto de hasta 65 536 tokens y un prefill de 2 123 tok/s a 32k en Strix Halo, resulta viable resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo, y el modo thinking opcional permite respuestas rapidas cuando no se requiere razonamiento explicito.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos de documentacion tecnica.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, util para decidir el motor de inferencia en hardware AMD antes de desplegar en produccion.
- Generacion de codigo asistida en local: un modelo MoE de 35B con 3B activos cabe en 32 GB de VRAM en Q4_K_M y puede servir como asistente de codigo en estaciones de trabajo sin depender de la nube.
- Despliegue multi-stream en servidores pequenos: con 165,2 tok/s agregados en 4 streams sobre Strix Halo, es adecuado para equipos reducidos que necesiten atencion concurrente moderada.

## Benchmarks y rendimiento

Rendimiento medido sobre Strix Halo (gfx1151), Loom frente a llama.cpp ROCm b1374 y llama.cpp Vulkan b12211, mismo GGUF y mismos prompts. Medianas de 3 sesiones (4 streams: mediana de 2).

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 57,1 | 90,5 | +58 % | 129,8 | 70 % | 50,7 |
| Decode tok/s, contexto 2k | 50,2 | 67,2 | +34 % | 111,6 | 60 % | 46,8 |
| Decode tok/s, contexto 32k | 45,3 | 49,6 | +10 % | 103,1 | 48 % | 36,0 |
| Prefill tok/s, documento 1k | 1222,5 | 2306,4 | +89 % | 8835,7 | 26 % | 930,6 |
| Prefill tok/s, documento 2k | 1316,3 | 2482,5 | +89 % | 8692,1 | 29 % | 1032,8 |
| Prefill tok/s, documento 8k | 1331,6 | 2774,4 | +108 % | 7919,6 | 35 % | 1061,7 |
| Prefill tok/s, documento 16k | 1229,9 | 2452,4 | +99 % | 7080,6 | 35 % | 979,6 |
| Prefill tok/s, documento 32k | 1048,3 | 2123,2 | +103 % | 5842,6 | 36 % | 843,4 |
| 4 streams, decode agregado tok/s | 127,6 | 165,2 | +29 % | 336,4 | 49 % | 124,6 |
| Decodificacion especulativa, tokens aceptados | — | 74 % | — | n/a | n/a | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 35B parametros ocupa aproximadamente 20-22 GB, mas el drafter DFlash Q8_0 y el contexto. La Radeon AI PRO R9700 dispone de 32 GB, suficiente para el preset del paquete.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo AMD o NVIDIA en este paquete; el runtime Loom esta orientado a las arquitecturas AMD indicadas.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI para este paquete, aunque el GGUF subyacente puede cargarse en llama.cpp segun la metodologia comparativa.
- Latencia y throughput: 90,5 tok/s en decodificacion de prompt corto y 2 774,4 tok/s de prefill a 8k en Strix Halo; 165,2 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (este paquete, Loom) | 35B | 3B | hasta 65 536 en la config del paquete | MIT | GGUF Q4_K_M | Runtime Loom, drafter DFlash, vision |
| Qwen3.6-35B-A3B (llama.cpp ROCm) | 35B | 3B | 65 536 | MIT | GGUF Q4_K_M | Mismo checkpoint, 57,1 tok/s decode corto |
| Qwen3.6-35B-A3B (llama.cpp Vulkan) | 35B | 3B | 36 864 (1 stream) / 147 456 (4 streams) | MIT | GGUF Q4_K_M | Mismo checkpoint, 50,7 tok/s decode corto |
| Modelos MoE de ~30-40B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

La comparativa relevante en la informacion disponible es entre motores de inferencia sobre el mismo checkpoint, no entre modelos distintos.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion del checkpoint Qwen3.6-35B-A3B subyacente se hereda sin cambios.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en el paquete.
- El soporte de idiomas no esta declarado; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia MIT se aplica al paquete de despliegue; conviene verificar la licencia del checkpoint base y del drafter DFlash antes de uso comercial.
- El runtime Loom solo esta documentado para las GPUs AMD indicadas (gfx1151 y gfx1201); no hay garantia de funcionamiento en otras arquitecturas.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en entornos con CPU limitada puede ser contraproducente.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un entorno de staging; no hay evidencia de uso en produccion.
- Las mediciones comparativas se tomaron en fechas distintas para llama.cpp (2026-11-13) y Loom (2026-12-01), con el mismo tipo de runner pero jobs diferentes.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Qwen3.6-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia DevLab (llama.cpp): https://github.com/loom-fun/loom-skills/actions/runs/43400168275/job/131800803291
- Ejecucion de referencia DevLab (Loom): https://github.com/loom-fun/loom-skills/actions/runs/46592080682
