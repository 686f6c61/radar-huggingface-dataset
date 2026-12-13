# loom-draft/ggml-org-Laguna-XS-2.1-loom

## Resumen

Laguna-XS-2.1 es un modelo de lenguaje publicado por poolside (el checkpoint original es `ggml-org/Laguna-XS-2.1-GGUF`). Esta ficha concreta, `loom-draft/ggml-org-Laguna-XS-2.1-loom`, no es un modelo nuevo ni un reentrenamiento: es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) que envuelve el checkpoint GGUF original cuantizado en Q4_K_M, sin modificarlo. El autor del paquete es `loom-draft`, y su objetivo es servir el modelo en GPUs AMD concretas (Ryzen AI Max+ 395 «Strix Halo», gfx1151, y Radeon AI PRO R9700, gfx1201) mediante el runtime Loom, con decodificación especulativa activada por defecto.

La relevancia de este artefacto es de infraestructura más que de modelado: demuestra cómo empaquetar un GGUF existente para un motor alternativo a llama.cpp y ofrece mediciones reproducibles de rendimiento (decode, prefill, multi-stream) frente a llama.cpp ROCm y Vulkan sobre el mismo hardware. El contexto nativo del modelo es de 262.144 tokens, aunque el preset para la R9700 limita cada petición a 24.576 tokens por restricciones de memoria del pool.

Al tratarse de una envoltura de despliegue, los datos de arquitectura, entrenamiento y benchmarks de calidad del modelo subyacente no se detallan en la información disponible; esta ficha los marca como no disponibles y se centra en lo que el paquete sí documenta: requisitos, comandos de servicio y cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente: Laguna-XS-2.1, checkpoint GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; preset R9700 limitado a 24.576 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint servido); borrador especulativo DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo subyacente (transformer, MoE, híbrido u otra), el número de parámetros, el volumen de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del paquete Loom no incluye esos datos y remite al checkpoint original de ggml-org, cuyos detalles no forman parte de la información proporcionada.

Lo que sí documenta el paquete es la capa de inferencia: un preset de Loom con pool de memoria de tamaño fijo (`--pool_backing=fixed`), carga de pesos en modo `preload` y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. La decodificación especulativa se implementa con un modelo borrador DFlash independiente (`dev7a/Laguna-XS-2.1-DFlash-GGUF`, cuantización Q8_0), con profundidad de borrador 3 en Loom frente a `--spec-draft-n-max 15` en llama.cpp. El modelo expone además un modo de razonamiento opcional controlado mediante `chat_template_kwargs` (`enable_thinking`), que en los ejemplos de la model card aparece desactivado.

## Capacidades

- Generación de texto conversacional multi-turno mediante una API compatible con `/v1/chat/completions` (formato OpenAI).
- Modo de razonamiento opcional activable por petición mediante el parámetro `enable_thinking` de la plantilla de chat.
- Decodificación especulativa con modelo borrador DFlash, que acelera la generación en un solo flujo.
- Servicio multi-stream: el preset soporta peticiones paralelas (medido con 4 flujos agregados).
- Contexto largo: hasta 262.144 tokens nativos, con límite práctico de 24.576 tokens por petición en el preset de la R9700.
- Soporte de tool calling, function calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con Strix Halo: el paquete permite servir el modelo en un APU Ryzen AI Max+ 395 con un único comando `loom-serve`, sin compilar llama.cpp ni gestionar dependencias de CUDA, lo que facilita prototipos en hardware AMD integrado.
- Inferencia en GPUs de gama profesional AMD: en la Radeon AI PRO R9700 (32 GB) el preset reserva el pool de memoria por adelantado, lo que da un comportamiento de memoria predecible para servicios de larga duración.
- Evaluación comparativa de motores de inferencia: las tablas de rendimiento incluidas (decode, prefill, 4 streams frente a llama.cpp ROCm y Vulkan) permiten reproducir la comparación en el mismo tipo de runner y decidir qué motor usar para un GGUF dado.
- Chat interactivo con contexto moderado: con 24.576 tokens por petición en la R9700, encaja en asistentes de documentación o análisis de conversaciones largas sin superar la memoria del pool.
- Procesamiento por lotes de documentos de hasta 32k tokens: las cifras de prefill medidas (1.474,8 tok/s a 32k en Strix Halo) permiten estimar el coste de ingerir documentos extensos antes de generar respuestas.
- Servicio multi-usuario ligero: con 4 flujos agregando 171,5 tok/s en Strix Halo, el paquete es viable para equipos pequeños que compartan una única máquina AMD.
- Experimentación con decodificación especulativa: al incluir el borrador DFlash y parámetros de profundidad, sirve para medir la tasa de aceptación (9 % en las pruebas del autor) y ajustar la configuración en hardware AMD.

## Benchmarks y rendimiento

Rendimiento del paquete Loom en Strix Halo (gfx1151), mediana de 3 sesiones (6 para 4 streams), frente a la roofline teórica:

| Metrica | Loom | Roofline | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 42,6 | 62,9 | 68 % |
| Decode tok/s, contexto 2k | 33,0 | 54,7 | 60 % |
| Decode tok/s, contexto 32k | 15,7 | 58,3 | 27 % |
| Prefill tok/s, documento 1k | 1.966,4 | 10.055,9 | 20 % |
| Prefill tok/s, documento 2k | 2.113,6 | 9.763,7 | 22 % |
| Prefill tok/s, documento 8k | 2.190,3 | 8.397,6 | 26 % |
| Prefill tok/s, documento 16k | 1.780,8 | 7.077,2 | 25 % |
| Prefill tok/s, documento 32k | 1.474,8 | 5.384,2 | 27 % |
| 4 streams, decode agregado | 171,5 | 322,4 | 53 % |
| Tokens borrador aceptados (especulativa) | 9 % | n/a | n/a |

Comparación con llama.cpp en el mismo hardware:

| Metrica | llama.cpp ROCm | llama.cpp Vulkan | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|---|
| 4 streams, decode agregado (tok/s) | 148,4 | 151,6 | 171,5 | +13 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPUs soportadas explícitamente por el paquete: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada: no disponible de forma explícita; el preset de la R9700 reserva un pool fijo que limita cada petición a 24.576 tokens, lo que da una idea del presupuesto de memoria en 32 GB.
- GPU consumer: no se documenta compatibilidad con RTX 4090 ni otras GPUs NVIDIA; el paquete está orientado a AMD vía ROCm.
- Despliegue: runtime Loom (`hrx-loom[hf]==0.2.0`), instalado con pipx; descarga con `loom-fetch` y servicio con `loom-serve`.
- Latencia y throughput: decode de 42,6 tok/s con prompt corto y 15,7 tok/s a 32k de contexto en Strix Halo; prefill de 1.474,8 a 2.190,3 tok/s según longitud; 171,5 tok/s agregados con 4 flujos.
- Alternativa de despliegue: el mismo GGUF puede servirse con llama.cpp ROCm o Vulkan, con decodificación especulativa DFlash y `--spec-draft-n-max 15`.

## Comparativa con modelos similares

No hay información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea). La comparación disponible es de motores de inferencia sobre el mismo checkpoint:

| Motor | Hardware | 4 streams (tok/s) | Decode corto (tok/s) | Notas |
|---|---|---|---|---|
| Loom | Strix Halo (gfx1151) | 171,5 | 42,6 | Espera activa de GPU, pool fijo |
| llama.cpp ROCm (b1374) | Strix Halo | 148,4 | no disponible | Servidor con `-np 4` |
| llama.cpp Vulkan (b12211) | Strix Halo | 151,6 | no disponible | Servidor con `-np 4` |

## Limitaciones y advertencias

- El paquete es una envoltura de despliegue, no un modelo nuevo: cualquier limitación de calidad, sesgo o alucinación del modelo subyacente Laguna-XS-2.1 se hereda sin cambios.
- Las mediciones de rendimiento se tomaron en trabajos distintos para llama.cpp (2026-11-13) y Loom (2026-11-17), aunque con el mismo tipo de runner; no es una comparación en la misma ejecución.
- En la R9700 el preset limita cada petición a 24.576 tokens pese a un contexto nativo de 262.144: prompts más largos no se sirven con esta configuración.
- La tasa de aceptación del borrador especulativo es baja (9 %), por lo que la ganancia de la decodificación especulativa puede ser limitada en este hardware.
- El rendimiento cae con el contexto: decode pasa de 42,6 tok/s en prompt corto a 15,7 tok/s a 32k, y el porcentaje de roofline baja del 68 % al 27 %.
- Compatibilidad restringida a las GPUs AMD documentadas (gfx1151 y gfx1201); no hay datos para otras GPUs ni para CPU.
- La licencia MIT del paquete no implica necesariamente los mismos términos para el checkpoint base; conviene verificar la licencia del modelo original antes de uso comercial.
- No hay información sobre idiomas soportados ni sobre evaluación de sesgos; no se recomienda asumir buen rendimiento en castellano sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del paquete.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Laguna-XS-2.1-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Laguna-XS-2.1-GGUF
- Modelo borrador DFlash: https://huggingface.co/dev7a/Laguna-XS-2.1-DFlash-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia llama.cpp (DevLab, 2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975620
- Ejecución de referencia Loom (DevLab, 2026-11-17): https://github.com/loom-fun/loom-skills/actions/runs/44088677167/job/134057871341
