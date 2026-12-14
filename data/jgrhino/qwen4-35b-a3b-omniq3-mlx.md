# JGrhino/Qwen4-35B-A3B-OmniQ3-MLX

## Resumen
Qwen4-35B-A3B-OmniQ3-MLX es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario JGrhino bajo la marca teamJupiter. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, cuantizado directamente desde el checkpoint oficial en FP8 mediante el motor OmniGPTQ de teamJupiter.

El modelo está empaquetado en safetensors con `config.json` para su uso con `mlx-lm` en Apple Silicon, e incluye una tabla N-gram Engram de 20.48B, un cabezal MTP para decodificación especulativa y un codificador de visión. Su relevancia radica en ofrecer una alternativa de muy baja precisión (3 bits) para ejecución local en memoria unificada de Mac, con un núcleo de texto residente de 14.89 GiB cuando se usa el runtime propietario de teamJupiter con la tabla N-gram en SSD.

La ficha se publica en diciembre de 2026 y cuenta con 426 descargas y 1 like en Hugging Face. La información disponible es limitada y procede principalmente de la model card del autor, que incluye benchmarks internos y comparativas con cuantizaciones comunitarias de 3 y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con atención transformer, tabla N-gram Engram y cabezal MTP |
| Parametros totales | ~35B (según nombre del modelo; incluye 20.48B de tabla N-gram Engram) |
| Parametros activos | ~3B (según nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B en FP8, una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización OmniQ3-MLX se realizó con el motor OmniGPTQ de teamJupiter directamente desde el checkpoint FP8 oficial, reduciendo los pesos a 3 bits y manteniendo componentes adicionales: una tabla N-gram Engram de 20.48B parámetros (12.82 GB en disco), un cabezal MTP (0.48 GB) para decodificación especulativa y un codificador de visión (0.89 GB).

El tamaño total en disco es de 30.18 GB (28.11 GiB), con un núcleo de texto residente de 15.99 GB (14.89 GiB). La model card menciona que el entrenamiento del modelo base no se detalla en la información proporcionada; no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de la tabla N-gram Engram respaldada en SSD para reducir el footprint en memoria, junto con decodificación especulativa mediante MTP y verificación de vocabulario completo.

## Capacidades
- Generación de texto en modo conversacional y de razonamiento (la model card menciona "thinking disabled" en las evaluaciones, lo que sugiere soporte de modo pensamiento).
- Generación de código, con benchmarks internos medidos en tareas de generación de código.
- Capacidades matemáticas, evaluadas con subconjuntos de GSM8K.
- Capacidades multilingües, con evaluaciones en coreano y conjuntos "Multi-Lang + Code".
- Entrada de imágenes mediante el codificador de visión incluido (0.89 GB).
- Decodificación especulativa con cabezal MTP y verificación de vocabulario completo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Ejecución local en Mac con Apple Silicon: el modelo está diseñado para `mlx-lm` en macOS, con un núcleo de texto residente de 14.89 GiB si se usa el runtime de teamJupiter con la tabla N-gram en SSD, lo que permite inferencia en equipos de 32 GB o más.
- Generación de código en local: la model card reporta 53.2 tok/s en generación de código en un M6 de 32 GB con el runtime propietario, adecuado para asistentes de programación offline.
- Razonamiento matemático en entornos sin conexión: los benchmarks internos con GSM8K (92/100 en el build TJ-Mix3-Math) indican capacidad para resolver problemas aritméticos de varios pasos.
- Procesamiento de imágenes: el codificador de visión de 0.89 GB permite tareas de comprensión visual, aunque no se detallan benchmarks específicos.
- Evaluación de cuantizaciones de baja precisión: útil para investigadores que comparan técnicas de cuantización de 3 bits frente a 4 bits en modelos MoE.
- Prototipado de decodificación especulativa: el cabezal MTP incluido permite experimentar con draft tokens y verificación completa de vocabulario.
- Atención al cliente o chat multi-turno: la velocidad de 77.2 tok/s en respuestas cortas de chat en M6 de 32 GB lo hace viable para interacciones conversacionales locales.

## Benchmarks y rendimiento
La model card incluye mediciones internas del autor. Las comparativas de la sección "Published checkpoint" corresponden a OmniQ3-MLX; las de "M6 research update" corresponden a un build experimental separado (TJ-Mix3-Math) y no deben confundirse con este checkpoint.

Comparativa 1:1 frente a `mlx-community/Qwen4-35B-A3B-oQ3e-mtp` (misma máquina, mismo script, 2026-12-12, Apple M6 Mac mini 32 GB, top_k=8, runtime teamJupiter):

| Modelo | Pesos de texto residentes | WikiText-2 PPL | Multi-Lang + Code PPL |
|---|---:|---:|---:|
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 16.68 GB | 2.6593 | 9.4815 |
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | 16.01 GB | 2.6550 | 9.0812 |

Velocidad de decodificación (Apple M6 base, 32 GB, runtime teamJupiter, top_k=8, un usuario):

| Tipo de prompt | Velocidad |
|---|---:|
| Generación de código | 53.2 tok/s |
| Explicación larga en coreano | 61.7 tok/s |
| Respuesta corta de chat | 77.2 tok/s |
| Texto con mucha repetición | 102.1 tok/s |

Benchmarks del build experimental TJ-Mix3-Math (no es este checkpoint) frente a MLX 4-bit comunitario en 100 preguntas GSM8K:

| Métrica | TJ-Mix3-Math | MLX 4-bit comunitario |
|---|---:|---:|
| Pesos de texto (2.930 tensores) | 20.78 GB | 31.24 GB |
| Prefill | 360.63 tok/s | 330.37 tok/s |
| Decode (incluyendo primer token) | 84.54 tok/s | 78.24 tok/s |
| Decode (excluyendo primer token) | 83.53 tok/s | 77.32 tok/s |
| Respuestas correctas | 92/100 | 96/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completos) para el checkpoint OmniQ3-MLX en la información disponible.

## Requisitos de hardware
- Tamaño total en disco: 30.18 GB (28.11 GiB).
- Núcleo de texto residente: 15.99 GB (14.89 GiB) con runtime teamJupiter y tabla N-gram en SSD.
- Con `mlx-lm` estándar se carga todo en memoria unificada (~31 GB), por lo que se recomienda un Mac con 48 GB o más de memoria unificada.
- En un Mac de 32 GB el modelo carga pero la generación falla con error de memoria Metal (límite de GPU cableada ~25.6 GB) usando `mlx-lm` estándar.
- El footprint de ~16 GB residente requiere el runtime propietario de teamJupiter, no incluido en el repositorio.
- GPU recomendadas: Apple Silicon (M6 base 32 GB en las mediciones del autor; también se mencionan M3/M4 Pro 24–32 GB con GGUF Unsloth como referencia comunitaria).
- No cabe en GPU consumer NVIDIA estándar (24 GB) en formato MLX; el formato MLX es específico de Apple Silicon. Existe un repo GGUF en progreso (`JGrhino/Qwen4-35B-A3B-OmniQ3-GGUF`) para llama.cpp, LM Studio y Ollama, pero no se ha publicado.
- Opciones de despliegue: `mlx-lm` (estándar, ~31 GB de memoria) o runtime propietario de teamJupiter (no incluido). GGUF en progreso para llama.cpp, LM Studio y Ollama.
- Latencia y throughput: 53–102 tok/s en decodificación según tipo de prompt en M6 de 32 GB con runtime teamJupiter; prefill 360.63 tok/s en el build TJ-Mix3-Math (no este checkpoint).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | ~35B totales, ~3B activos | no disponible | 2.6550 | Apache 2.0 | MLX (este repo) |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | ~35B totales, ~3B activos | no disponible | 2.6593 | no disponible | MLX (comunidad) |
| MLX 4-bit comunitario (referenciado en M6) | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | MLX (comunidad) |

La comparativa se limita a variantes de cuantización del mismo modelo base Qwen4-35B-A3B. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- La cuantización de 3 bits introduce pérdida de precisión: en el build TJ-Mix3-Math se reportó 92/100 frente a 96/100 del 4-bit en GSM8K (4 puntos porcentuales menos).
- El footprint de ~16 GB residente solo se logra con el runtime propietario de teamJupiter, que no está incluido en el repositorio; con `mlx-lm` estándar se necesita un Mac de 48 GB o más.
- En Mac de 32 GB con `mlx-lm` estándar el modelo carga pero falla en generación por límite de memoria Metal.
- Los benchmarks publicados son internos, con conjuntos de evaluación pequeños (~2.8K y ~0.6K caracteres en PPL; 100 preguntas en GSM8K) y no constituyen una evaluación completa.
- La comparativa de WikiText-2 (-0.004) está dentro del ruido; solo la de Multi-Lang + Code (-0.40) es más significativa.
- Los datos de velocidad dependen del runtime propietario y de la aceptación de drafts especulativos; el texto repetitivo es el más rápido.
- El repo GGUF está en progreso y solo se publicará si supera a los GGUF de 16 GB existentes; no hay disponibilidad confirmada para llama.cpp, LM Studio u Ollama.
- No se dispone de información sobre sesgos, idiomas soportados, tool calling, agentes ni contexto máximo.
- La licencia Apache 2.0 permite uso comercial, pero el runtime propietario de teamJupiter tiene sus propias condiciones no detalladas.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo de lenguaje, existe riesgo inherente.

## Enlaces
- Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repo GGUF en progreso: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-GGUF
- GSM8K (referenciado en la model card): https://github.com/openai/grade-school-math
- Comparativa comunitaria MLX 3-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
