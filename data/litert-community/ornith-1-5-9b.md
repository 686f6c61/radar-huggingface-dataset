# litert-community/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de razonamiento de 9B parámetros (denso) postentrenado por Ornith a partir de Qwen/Qwen3.5-9B. Se presenta como "el miembro más ligero de la familia Ornith-1.5", diseñado para despliegue eficiente en una sola GPU, y aplica como método propio la autogeneración de tareas de entrenamiento y el descubrimiento de estrategias de resolución mediante refuerzo (un proceso que el autor describe como auto-mejora end-to-end). La configuración arquitectónica y los nombres de pesos equivalen a los de Qwen3.5-9B.

Esta ficha documenta concretamente la conversión de `litert-community` al formato LiteRT-LM (`.litertlm`) para el runtime de Google LiteRT-LM: un archivo int8 para CPU y cinco archivos para GPU, incluyendo la variante "mixed INT4". Los archivos contienen únicamente el decodificador de texto (8.953.803.264 de los 9.653.104.368 parámetros de la release, unos 19 GB en bf16): la torre de visión y la cabeza de predicción multi-token del checkpoint original no están incluidas. El repositorio ocupa 66,9 GB, con cerca de 2.700 descargas y 0 likes en el momento de la consulta.

La relevancia práctica de esta conversión es que permite ejecutar el modelo en dispositivos *edge* y en Mac con GPU mediante LiteRT-LM, con un contexto recortado a 4.096 tokens (frente a los 262.144 tokens del modelo original) y con el modo "thinking" desactivado de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 32 capas, 24 de atención lineal GatedDeltaNet y 8 de atención completa (una de cada cuatro) |
| Parametros totales | 8.953.803.264 en los archivos LiteRT-LM (texto); 9.653.104.368 en la release completa (incluye torre de visión y cabeza MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en estos archivos; 262.144 en el modelo original |
| Tipos de cuantizacion | int8 (CPU); mixed INT4 con activaciones GPU en fp16 o fp32 (GPU) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); decodificador de texto únicamente |

Detalles arquitectónicos adicionales: tamaño oculto 4.096; 16 cabezas de atención con 4 KV heads de 256; atención lineal con 16 heads de clave y 32 de valor de 128; vocabulario de 248.320 tokens con embeddings separados (untied). Solo las 8 capas de atención completa mantienen caché KV creciente (presupuesto de 4.096 tokens); las 24 capas de atención lineal usan estado convolucional y recurrente de tamaño constante.

## Arquitectura y entrenamiento

La arquitectura es la híbrida de Qwen3.5: alterna 24 capas de atención lineal GatedDeltaNet con 8 capas de atención completa, combinación que reduce el coste de memoria de la caché KV a largo plazo al mantener un estado recurrente de dimensión fija en la mayoría de capas. El checkpoint original es multimodal e incluye una cabeza de predicción multi-token (MTP). Los archivos LiteRT-LM incluyen solo el decodificador de texto, con la misma carga de "solo texto" que `Qwen3_5ForCausalLM` upstream.

El postentrenamiento de Ornith extiende Ornith-1.0 (postentrenado sobre Qwen3.5 y Gemma4) mediante un ciclo en el que el propio modelo genera tareas de entrenamiento, descubre estrategias para resolverlas y mejora su política por refuerzo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO.

Se trata de un modelo de razonamiento cuyo turno de asistente comienza con un bloque `think` por defecto. En esta conversión el razonamiento está desactivado: la plantilla de chat de los archivos escribe el bloque `think` vacío, equivalente a `enable_thinking=False` de Ornith. No se ofrece interruptor de modo razonamiento porque la plantilla con interruptor de la conversión de Qwen3.5-4B elimina el bloque de los turnos previos y divergiría del formato de entrenamiento; sin herramientas, los renders son idénticos byte a byte a los de Ornith con `enable_thinking=False`.

## Capacidades

- Generación de texto multiturno con un contexto de 4.096 tokens en esta conversión (262.144 en el modelo original).
- Razonamiento desactivado de serie en estos archivos (bloque `think` vacío); no hay interruptor de modo razonamiento.
- Capacidad orientada a programación agéntica (etiqueta `agentic-coding` del repositorio).
- Sin capacidades de visión en estos archivos: la torre multimodal del checkpoint original no se incluye.
- Sin cabeza MTP (predicción multi-token) en estos archivos.
- Soporte de *tool calling*: no confirmado en la información disponible; la model card solo referencia conversaciones "sin herramientas" en la comparación de plantillas.

## Casos de uso

- Extracción de entidades e información estructurada en local, el ejemplo exacto de la propia model card ("extraer fechas de un enunciado"): el modelo responde sin bloque de razonamiento y cabe en 6,03 GB en GPU, por lo que puede ejecutarse en un portátil.
- Asistentes de código integrados en un IDE o editor en una estación Mac: la conversión está validada en un Mac Studio M4 Max con LiteRT-LM y decodifica a 45,6 tok/s en GPU, lo que la hace apta para autocompletado y explicación de fragmentos compactos.
- Automatización de tareas de agente de un solo paso o de contexto corto: con 4.096 tokens de ventana y modo razonamiento off, encaja en flujos de decisión rápidos (clasificación de intención, extracción de parámetros) pero no en agentes de múltiples pasos con historial largo.
- Procesamiento en *edge* sin servidor GPU dedicado: el archivo int8 para CPU (`Ornith-1.5-9B_int8.litertlm`) permite inferencia en CPU dentro del runtime LiteRT-LM.
- Prototipado offline de aplicaciones sobre LiteRT-LM mediante `uvx --from litert-lm`, sin necesidad de instalar el stack completo de PyTorch.
- Uso comercial dentro de productos propietarios: licencia MIT, sin restricción de uso comercial, siempre que se cumplan las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión. Los únicos datos que aparecen en la model card son de Ornith sobre el modelo original (no ejecutados sobre esta cuantización) y de rendimiento de la conversión:

| Evaluación | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B |
|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 |

Estos resultados son proporcionados por el vendedor, media de cinco ejecuciones, y no han sido verificados por el autor de la conversión. Rendimiento medido de la conversión: 45,6 tok/s en GPU con `Ornith-1.5-9B_mixed_int4.litertlm` sobre litert-lm 0.18.0, Mac Studio M4 Max (medido el 2026-10-15). Estado en teléfono: no disponible.

## Requisitos de hardware

- VRAM estimada: 6,03 GB para los archivos mixed INT4 de GPU (`Ornith-1.5-9B_mixed_int4_fp16_gpu_composite_v0200.litertlm` y equivalentes, 6.025.592.832 bytes el primero). El archivo int8 para CPU no consume VRAM.
- GPU recomendadas: la única plataforma verificada en la model card es Apple Mac Studio M4 Max; no se documentan pruebas con GPUs NVIDIA o AMD ni con GPUs móviles.
- GPU de consumo: compatible con Apple Silicon (validado en M4 Max); no hay datos de VRAM real en GPUs de consumo convencionales.
- Opciones de despliegue: LiteRT-LM (0.20.0 o posterior para los archivos `_v0200`; 0.19.x para los `_v0190` y el `int8`). Lanzamiento con `uvx --from litert-lm==0.21.0 litert-lm run --from-huggingface-repo=litert-community/Ornith-1.5-9B <archivo>.litertlm --backend gpu`. La primera ejecución descarga 6,03 GB.
- Latencia y throughput: 45,6 tok/s en GPU con el archivo mixed INT4 sobre litert-lm 0.18.0 en M4 Max; no se publica latencia ni throughput para CPU ni para móvil.
- Advertencia de compatibilidad: en LiteRT-LM 0.19.x no deben usarse los tres archivos `_v0200` (dos de ellos producen texto corrupto en GPU sin error); los archivos `_v0190` declaran `min_runtime_version` 0.19.0 y en la GPU de 0.18.1 responden con secuencias de signos de exclamación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Relación con esta conversión |
|---|---|---|---|---|
| Ornith-1.5-9B (litert-community, esta ficha) | 8,95 B (texto) | 4.096 | MIT | Formato LiteRT-LM, solo texto, reasoning off |
| ornith-ai/Ornith-1.5-9B (original) | 9,65 B (completa) | 262.144 | MIT | Modelo de referencia completo, multimodal con cabeza MTP |
| Ornith-1.0-9B (litert-community) | No disponible | No disponible | MIT | Conversión previa con la misma ruta de conversión |
| Qwen3.5-9B (litert-community) | No disponible | No disponible | MIT (según repositorio) | Base de Ornith-1.5; conversión equivalente en formato |

En benchmarks reportados por el vendedor, Ornith-1.5-9B supera a Ornith-1.0-9B en Terminal-Bench 2.1 (46,2 frente a 43,1) y SWE-bench Verified (70,6 frente a 69,4), y a Qwen3.5-9B en ambos (21,3 y 53,2 respectivamente). No se han publicado comparativas de memoria ni de latencia entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Contexto recortado de 262.144 a 4.096 tokens en esta conversión; no apta para tareas que requieran ventanas largas.
- Modo razonamiento desactivado de serie y sin interruptor; el comportamiento difiere del modelo original en el que el asistente razona antes de responder.
- Solo texto: sin visión ni predicción multi-token, aunque el checkpoint original las incorpore.
- Compatibilidad estricta de runtime: los archivos `_v0200` fallan silenciosamente (texto corrupto) en LiteRT-LM 0.19.x; los `_v0190` no funcionan en GPU con 0.18.1. Hay que fijar la versión del runtime.
- Rendimiento verificado únicamente en Apple Silicon (M4 Max); no hay datos de rendimiento en móvil ni en otros aceleradores.
- Riesgo de alucinación: es un modelo de razonamiento postentrenado con RL sobre tareas autogeneradas; la model card no documenta evaluaciones de fidelidad ni de sesgo.
- Sesgos conocidos y evaluación de idiomas: no disponibles.
- Licencia MIT: permite uso comercial y redistribución, pero no se detallan restricciones adicionales de datos de entrenamiento.
- Variante "Ornith-1.5-9B-Mobile" mencionada en la model card sin repositorio público en el momento de la consulta; estos archivos no son esa variante.
- Los resultados de Terminal-Bench y SWE-bench son datos del vendedor y no han sido replicados por el autor de la conversión.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/litert-community/Ornith-1.5-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Base arquitectónica Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión previa Ornith-1.0-9B: https://huggingface.co/litert-community/Ornith-1.0-9B
- Conversiones Qwen3.5 relacionadas: https://huggingface.co/litert-community/Qwen3.5-4B, https://huggingface.co/litert-community/Qwen3.5-2B, https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Utilidad uv/uvx: https://github.com/astral-sh/uv
