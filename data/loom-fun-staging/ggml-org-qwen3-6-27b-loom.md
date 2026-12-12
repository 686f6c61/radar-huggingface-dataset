# loom-fun-staging/ggml-org-Qwen3.6-27B-loom

## Resumen

Qwen3.6-27B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen3.6-27B-GGUF`, concretamente la cuantización `Qwen3.6-27B-Q4_K_M.gguf`. Lo publica la cuenta `loom-fun-staging` dentro del ecosistema Loom, una pila de inferencia de AMD orientada a GPUs Radeon y APUs Ryzen AI Max, y está pensado para ejecutarse en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y en la AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Qwen3.6-27B, un modelo multimodal de tipo image-text-to-text con 27.000 millones de parámetros, según se deduce del nombre del checkpoint. El paquete no modifica los pesos: se limita a empaquetar el GGUF original junto con presets de ejecución optimizados para el backend `loom-serve`, incluyendo decodificación especulativa con un modelo borrador DFlash y una plantilla de chat con modo thinking opcional.

Su relevancia actual es doble: por un lado, ofrece una vía de despliegue de un modelo de 27B con visión sobre hardware AMD de consumo y profesional; por otro, publica mediciones comparativas frente a llama.cpp (ROCm y Vulkan) que muestran mejoras de entre el 22 % y el 49 % en decodificación y prefill sobre Strix Halo. La licencia del paquete es MIT, aunque la del modelo base debe verificarse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), según el pipeline declarado; detalles internos no disponibles |
| Parámetros totales | 27.000 millones (27B, según el nombre del checkpoint) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el preset de 1 stream (argumento `-c 65536`); 36.864 en el preset Vulkan de referencia; no confirmado como límite del modelo |
| Tipos de cuantización | Q4_K_M (GGUF); otras cuantizaciones del modelo base no detalladas en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no verificada en la información disponible |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` + `model.json` |
| Modelo base | `ggml-org/Qwen3.6-27B-GGUF` |
| Modelo borrador (speculative decoding) | `Anbeeld/Qwen3.6-27B-DFlash-GGUF` (Q4_K_M) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom[hf]==0.3.0` (`loom-fetch`, `loom-serve`) |
| API | Servidor compatible con `/v1/chat/completions` (estilo OpenAI) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text y su tamaño de 27B. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de atención (linear attention, SSM híbrido, etc.) en la documentación proporcionada.

Lo que sí está documentado es la capa de despliegue. El paquete Loom incluye presets de ejecución con decodificación especulativa mediante un modelo borrador DFlash: en las pruebas de 1 stream se usa profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 15` en llama.cpp), con una tasa de aceptación del 77 % de tokens redactados. El servidor expone un parámetro `chat_template_kwargs` con `enable_thinking` para activar o desactivar el modo de razonamiento del modelo. La gestión de memoria usa `--pool_backing=fixed`, que reserva el pool por adelantado, y `completion_spin_ns=4294967295`, que activa espera activa en las finalizaciones de GPU.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imágenes junto a prompts textuales.
- Modo thinking opcional, controlable por petición con `enable_thinking: false`.
- Decodificación especulativa integrada con modelo borrador DFlash (77 % de aceptación de tokens redactados en las pruebas publicadas).
- Servicio concurrente: el preset admite múltiples streams (las mediciones incluyen 4 streams en paralelo).
- Contexto largo: presets de hasta 65.536 tokens en 1 stream y 147.456 tokens agregados en 4 streams (Vulkan de referencia).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Asistente conversacional multimodal en estación de trabajo AMD: servir el modelo con `loom-serve` en una Radeon AI PRO R9700 de 32 GB permite atender chat con imágenes a través de la API OpenAI, sin salir del ecosistema ROCm.
- Análisis de documentos largos: con contexto de hasta 65.536 tokens en 1 stream, el modelo puede procesar informes extensos o transcripciones completas en una sola petición; el prefill medido (464,8 tok/s a 32k en Strix Halo) hace viable el procesamiento de documentos de decenas de miles de tokens.
- Prototipado en hardware de consumo: la APU Ryzen AI Max+ 395 ejecuta el modelo Q4_K_M con 22,8 tok/s de decodificación en contexto corto, suficiente para demos interactivas y desarrollo local sin GPU dedicada.
- Atención al cliente con contexto conversacional: los 4 streams agregados a 43,8 tok/s permiten servir varias conversaciones simultáneas en una sola máquina Strix Halo.
- Descripción y etiquetado de imágenes: el pipeline image-text-to-text sirve para generar descripciones, alt-text o metadatos a partir de imágenes en lotes.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm y Vulkan, útil como referencia reproducible para decidir el runtime en hardware AMD.
- Inferencia de baja latencia con decodificación especulativa: el preset con borrador DFlash y 77 % de aceptación reduce el coste por token generado en cargas de 1 stream.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Strix Halo (gfx1151), mediana de 3 sesiones (4 streams: mediana de 2), mismas prompts y mismo GGUF:

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 15,8 | 22,8 | +44 % | 28,0 | 82 % | 9,2 |
| Decode tok/s, contexto 2k | 15,0 | 21,2 | +41 % | 27,4 | 77 % | 8,9 |
| Decode tok/s, contexto 32k | 13,5 | 16,5 | +22 % | 21,9 | 75 % | 7,4 |
| Prefill tok/s, documento 1k | 354,7 | 528,2 | +49 % | 895,7 | 59 % | 294,9 |
| Prefill tok/s, documento 2k | 366,7 | 533,8 | +46 % | 892,1 | 60 % | 301,9 |
| Prefill tok/s, documento 8k | 369,4 | 540,1 | +46 % | 871,2 | 62 % | 303,2 |
| Prefill tok/s, documento 16k | 351,5 | 513,6 | +46 % | 844,7 | 61 % | 287,8 |
| Prefill tok/s, documento 32k | 317,2 | 464,8 | +47 % | 796,4 | 58 % | 260,7 |
| 4 streams, decode agregado tok/s | 36,3 | 43,8 | +20 % | 49,5 | 88 % | 36,5 |
| Speculative decoding, tokens aceptados | — | 77 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 27B ocupa aproximadamente 16-17 GB de pesos; con contexto de 65.536 tokens y pool fijo, la reserva total debe caber en 32 GB (Radeon AI PRO R9700) o en la memoria unificada de la APU Strix Halo.
- GPUs validadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada).
- No hay evidencia en la información disponible de soporte para GPUs NVIDIA ni para GPUs de consumo AMD distintas de las listadas.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve` con `--pool_backing=fixed` y `completion_spin_ns=4294967295`.
- Throughput medido en Strix Halo: 22,8 tok/s de decodificación en contexto corto y 528,2 tok/s de prefill con documento de 1k; 43,8 tok/s agregados con 4 streams.
- No se dispone de mediciones de latencia para la Radeon AI PRO R9700 en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B (este paquete, Q4_K_M) | 27B | Hasta 65.536 tokens en preset | 22,8 tok/s decode en Strix Halo; +44 % vs llama.cpp ROCm | MIT (paquete) | Hugging Face, ecosistema Loom |
| Qwen3.6-27B vía llama.cpp ROCm | 27B | Configurable (`-c 65536` en las pruebas) | 15,8 tok/s decode en Strix Halo | Según modelo base | llama.cpp `llamacpp-rocm/b1374` |
| Qwen3.6-27B vía llama.cpp Vulkan | 27B | Configurable (`-c 36864` en 1 stream) | 9,2 tok/s decode en Strix Halo | Según modelo base | llama.cpp `llamacpp-vulkan/b12211` |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales de ~27B) en la documentación proporcionada.

## Limitaciones y advertencias

- Paquete de despliegue, no un modelo nuevo: los pesos son el GGUF sin modificar de `ggml-org/Qwen3.6-27B-GGUF`; cualquier limitación del modelo base aplica íntegramente.
- La licencia MIT declarada corresponde al paquete Loom; la licencia del modelo base Qwen3.6-27B no se verifica en esta ficha y debe comprobarse antes de uso comercial.
- Soporte de hardware restringido a GPUs AMD concretas (gfx1151 y gfx1201); no hay indicios de funcionamiento en NVIDIA u otras GPUs.
- Las mediciones comparativas no se ejecutaron en la misma sesión para ambos motores (llama.cpp el 2026-11-13, Loom el 2026-12-01), con runners distintos aunque del mismo tipo; el margen tiene una tolerancia de ±3 % por ruido.
- El preset de 4 streams se midió con decodificación especulativa desactivada; no se extrapolan ganancias de DFlash a cargas concurrentes.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es una cuenta de staging (`loom-fun-staging`): tratar como artefacto en fase temprana, no como release estable.
- El commit de `hrx-system` usado en las mediciones no está identificado, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Qwen3.6-27B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Ejecución de referencia de llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300448
- Ejecución de referencia de Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/46554906061
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
