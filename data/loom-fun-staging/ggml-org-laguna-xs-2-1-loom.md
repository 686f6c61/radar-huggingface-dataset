# loom-fun-staging/ggml-org-Laguna-XS-2.1-loom

## Resumen

Laguna-XS-2.1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Laguna-XS-2.1-Q4_K_M.gguf`, publicado originalmente por el colectivo ggml-org y atribuido en el ejemplo de petición al espacio `poolside/Laguna-XS-2.1`. El paquete lo genera el flujo de trabajo loom-skills y lo distribuye la cuenta loom-fun-staging, y su objetivo no es ofrecer un modelo nuevo, sino un artefacto listo para servir el modelo base sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

La relevancia del artefacto es de infraestructura más que de modelado: incluye presets de memoria, comandos de `loom-serve` y mediciones de rendimiento comparadas con llama.cpp (ROCm y Vulkan) usando el mismo GGUF y el mismo tipo de runner. Incorpora además decodificación especulativa con un drafter DFlash (`dev7a/Laguna-XS-2.1-DFlash-GGUF`, cuantización Q8_0) y un interruptor de modo de razonamiento opcional en la plantilla de chat.

Conviene subrayar que la información disponible describe el paquete y su rendimiento de servicio, no las características internas del modelo base (arquitectura, número de parámetros, datos de entrenamiento o benchmarks de calidad). Por tanto, los apartados que dependen de esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ggml-org/Laguna-XS-2.1; el paquete no documenta la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65536 tokens configurados en los argumentos de llama.cpp del benchmark (`-c 65536`); no confirmado como máximo del modelo |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; Q8_0 para el drafter DFlash |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Laguna-XS-2.1-Q4_K_M.gguf`), empaquetado como artefacto Loom (`.loom` + `model.json`) |
| Identificador del modelo en API | `poolside/Laguna-XS-2.1` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Version de herramienta | `hrx-loom[hf]==0.3.0` |
| Decodificacion especulativa | DFlash, profundidad de borrador 3 en Loom (`--spec-draft-n-max 15` en llama.cpp) |
| Modo de razonamiento | opcional, desactivable con `chat_template_kwargs.enable_thinking=false` |

## Arquitectura y entrenamiento

No disponible. La model card del paquete no describe la arquitectura del modelo base (transformer, MoE, híbrido u otra), ni el número de parámetros, ni el volumen o composición de los datos de entrenamiento, ni si hubo fases de RLHF o DPO. El paquete se limita a envolver el checkpoint GGUF Q4_K_M publicado por ggml-org sin modificarlo.

La única información técnica relevante a nivel de sistema es la del stack de servicio: Loom ejecuta el GGUF sobre ROCm con un pool de memoria de asignación fija (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), parámetro que consume CPU mientras hay trabajo en vuelo en la GPU y que se usa en todas las mediciones de rendimiento de la card. El paquete integra decodificación especulativa con un modelo borrador DFlash independiente en Q8_0, con profundidad de borrador 3 en Loom. La plantilla de chat expone un modo de razonamiento opcional (etiquetas think) que el ejemplo de petición desactiva explícitamente.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`), con soporte multi-turno mediante el campo `messages`.
- Modo de razonamiento opcional, controlable por petición con `chat_template_kwargs.enable_thinking`; el ejemplo de la card lo desactiva.
- Decodificación especulativa con drafter DFlash para reducir latencia en generación de un solo flujo.
- Servicio multi-flujo: la card reporta pruebas con 4 peticiones paralelas y throughput agregado.
- Procesamiento de contextos largos: se miden prefijos de hasta 32k tokens y decodificación tras 32k tokens de contexto.
- Despliegue en GPUs AMD de consumo profesional y en APU Strix Halo mediante ROCm.
- Capacidades de código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: servir el paquete con `loom-serve` en una Radeon AI PRO R9700 permite exponer un endpoint compatible con OpenAI en `127.0.0.1:8080` sin depender de CUDA ni de servicios en la nube.
- Prototipado en APU Strix Halo: el preset para gfx1151 permite ejecutar el modelo en un equipo compacto con memoria unificada, útil para demos y desarrollo offline con 42,7 tok/s en decodificación de prompt corto.
- Procesamiento de documentos largos: con prefijos de hasta 32k tokens medidos a 1482,6 tok/s de prefill, el paquete es adecuado para resumir o extraer información de documentos extensos en una sola pasada.
- Servicio multiusuario ligero: con 4 flujos paralelos y 171,2 tok/s agregados en Strix Halo (frente a 148,4 de llama.cpp ROCm), puede atender un pequeño equipo interno con un único nodo.
- Evaluación comparativa de motores de inferencia: al incluir metodología, comandos y enlaces a las ejecuciones de DevLab, sirve como base reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF.
- Integración en pipelines internos vía API HTTP: el endpoint compatible con OpenAI permite conectar el modelo a orquestadores, frameworks de agentes o scripts existentes sin adaptadores propios.
- Pruebas de decodificación especulativa en hardware AMD: el paquete documenta el uso del drafter DFlash y su tasa de aceptación (6 % en las mediciones), útil para calibrar configuraciones de speculative decoding.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia (no de calidad del modelo), medidos en runners AMD DevLab Dispatch con Strix Halo. Loom se compara con llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, con el mismo GGUF y los mismos prompts; valores medianos de 3 sesiones (2 en el caso de 4 flujos).

| Metrica | Loom | Roofline | % de roofline | llama.cpp Vulkan | Margen vs mejor llama.cpp |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,7 | 66,4 | 64 % | — | — |
| Decode tok/s, contexto 2k | 33,4 | 57,4 | 58 % | — | — |
| Decode tok/s, contexto 32k | 16,6 | 61,6 | 27 % | — | — |
| Prefill tok/s, documento 1k | 1959,8 | 7465,3 | 26 % | — | — |
| Prefill tok/s, documento 2k | 2105,5 | 7248,3 | 29 % | — | — |
| Prefill tok/s, documento 8k | 2231,8 | 6234,1 | 36 % | — | — |
| Prefill tok/s, documento 16k | 1792,3 | 5254,0 | 34 % | — | — |
| Prefill tok/s, documento 32k | 1482,6 | 3997,1 | 37 % | — | — |
| 4 flujos, decode agregado tok/s | 171,2 | 367,6 | 47 % | 151,6 | +13 % vs ROCm (148,4) |
| Speculative decoding, tokens aceptados | 6 % | n/a | n/a | — | — |

Notas de metodología relevantes: llama.cpp se midió el 2026-11-13 y Loom el 2026-12-01, con el mismo tipo de runner pero ejecuciones distintas; no hubo barrido de ajuste en ninguno de los dos motores. El drafter DFlash no carga en llama.cpp b1374 (ROCm) ni b12211 (Vulkan), por lo que las filas de un solo flujo no tienen comparación válida en esos backends. Un margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM) o APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada).
- VRAM estimada: no disponible de forma explícita; el paquete incluye presets por GPU y el preset de la R9700 asume 32 GB. El tamaño del GGUF Q4_K_M no se detalla en la card.
- Memoria del drafter: el DFlash se sirve en Q8_0 como modelo auxiliar, con consumo adicional no cuantificado en la información disponible.
- Cabe en GPU de consumo: sí, al menos en la R9700 (32 GB) y en Strix Halo; no hay datos para GPUs NVIDIA ni para modelos AMD de gama inferior.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (flujo documentado); llama.cpp ROCm y llama.cpp Vulkan como alternativas medidas; vLLM, TGI, Ollama y llama.cpp CUDA no se mencionan en la información disponible.
- Throughput medido: 42,7 tok/s de decodificación con prompt corto y 16,6 tok/s con contexto de 32k en Strix Halo; 171,2 tok/s agregados con 4 flujos.
- Prefill medido: entre 1482,6 y 2231,8 tok/s según longitud del documento en Strix Halo.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de la misma familia o tamaño (parámetros, contexto, benchmarks de calidad o licencia), por lo que no es posible establecer una comparativa de modelo. La única comparación documentada es de motores de inferencia sobre el mismo checkpoint.

| Motor | Versión | Estado en la comparación | Throughput 4 flujos (Strix Halo) |
|---|---|---|---|
| Loom | hrx-loom 0.3.0 | Medido el 2026-12-01 | 171,2 tok/s |
| llama.cpp ROCm | b1374 | Medido el 2026-11-13 | 148,4 tok/s |
| llama.cpp Vulkan | b12211 | Medido el 2026-11-13 | 151,6 tok/s |

## Limitaciones y advertencias

- El paquete no modifica el modelo: cualquier limitación de sesgo, alucinación o calidad del modelo base Laguna-XS-2.1 se hereda sin cambios, y la card no documenta ninguna.
- Idiomas soportados no declarados; no hay garantía de cobertura multilingüe más allá del comportamiento del modelo base.
- Las mediciones de rendimiento proceden de ejecuciones en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y de runners que difieren entre sesiones, por lo que los márgenes deben tomarse con cautela; el propio autor fija el ruido en ±3 %.
- El drafter DFlash no carga en las versiones de llama.cpp probadas (b1374 ROCm y b12211 Vulkan), de modo que la decodificación especulativa solo está verificada en Loom.
- La tasa de aceptación del drafter es baja (6 %), lo que limita la ganancia real de la decodificación especulativa.
- El rendimiento cae con contextos largos: 16,6 tok/s a 32k frente a 42,7 tok/s con prompt corto, y solo el 27 % de la roofline.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua mientras hay trabajo en GPU; en entornos con CPU limitada puede degradar otras cargas.
- El paquete está acotado a dos GPUs AMD concretas; no hay evidencia de funcionamiento en otras GPU AMD, NVIDIA o CPU.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero la licencia del modelo base debe verificarse en su repositorio original antes de producción.
- Artefacto de un repositorio de staging con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-01): madurez y soporte no verificables.
- El contexto máximo real del modelo no se declara; los 65536 tokens son la configuración usada en el benchmark, no una especificación confirmada.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Laguna-XS-2.1-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Laguna-XS-2.1-GGUF
- Modelo de referencia citado en la API: `poolside/Laguna-XS-2.1` (sin URL verificada en la información disponible)
- Drafter DFlash: https://huggingface.co/dev7a/Laguna-XS-2.1-DFlash-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ejecución de medición de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975620
- Ejecución de medición de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46557011160
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
