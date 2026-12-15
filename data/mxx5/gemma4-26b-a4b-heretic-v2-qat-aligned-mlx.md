# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX

## Resumen

`Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX` es una cuantización para Apple MLX (formato `safetensors`, librería `mlx-vlm`) de un derivado "uncensored" o "abliterated" (denominado Heretic v2) del modelo Gemma 4 26B-A4B de Google en su variante instruct y QAT. El modelo base intermedio es `OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, a su vez derivado de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`. La arquitectura es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos por token, con torre de visión multimodal (`pipeline: image-text-to-text`).

El problema que resuelve esta build concreta es técnico: las herramientas estándar `mlx_vlm.convert -q` / `mlx_lm.convert -q` re-cuantizan con escalado min/max genérico, perdiendo la retícula QAT de 4 bits de Google e introduciendo doble error de cuantización, especialmente en las capas modificadas por la ablación de Heretic v2. Este repositorio preserva la geometría QAT original mediante mapeo exacto a la retícula simétrica de 4 bits (`group_size=32`) y promoción selectiva a 8 bits de tensores protegidos.

Es relevante para desarrolladores que trabajan en Apple Silicon (MLX) y necesitan ejecutar un MoE multimodal de 26B con cuantización de alta fidelidad, o que investigan técnicas de ablación de alineamiento y su impacto en cuantización. El repo ocupa 17,4 GB (17,37 GB de pesos, 16,17 GiB) e incluye la torre de visión en `bfloat16`. La ficha se basa únicamente en la información pública del repositorio; muchos datos de entrenamiento y benchmarks estándar no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (visión + texto) |
| Parámetros totales | 26B (según nombre del modelo; no verificado) |
| Parámetros activos | 4B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit QAT-aligned (`group_size=32`) en 279 módulos; 8-bit (`group_size=32`) en 47 tensores; `bfloat16` en torre de visión, `embed_vision`, normas y escalas de capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (MLX), 17,4 GB de repo / 17,37 GB de pesos |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B-A4B en variante instruct con QAT (quantization-aware training), una arquitectura MoE con 26B parámetros totales y 4B activos por token. La model card menciona 128 expertos en los módulos `switch_glu` (`gate_proj`, `up_proj`, `down_proj`) y 30 módulos `router.proj` en el bloque MoE. Incluye torre de visión (`vision_tower`, `embed_vision`) en `bfloat16`; explícitamente no dispone de torre de audio.

Sobre el checkpoint base de Google se aplicó Heretic v2, una técnica de ablación de alineamiento ("uncensored"/"abliterated") que modifica o elimina direcciones de rechazo en los pesos. Esta build MLX no reentrena: realiza una cuantización post-entrenamiento alineada con la retícula QAT original. Los detalles concretos de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta build es el mapeo exacto de la retícula QAT simétrica de 4 bits (`w ≈ s · (q - 8)`) al formato affine de MLX (`w = scales · q + biases`) mediante recuperación de escalas por bloque con `k-sweep` y refinamiento por mínimos cuadrados, fijando `scales = s` y `biases = -8 · s`. Los tensores desplazados fuera de la retícula por Heretic v2 (`rel_RMSE > 0.01`), los routers MoE y `embed_tokens` se promueven a 8 bits para evitar doble cuantización y deriva de enrutamiento.

## Capacidades

- Generación de texto conversacional multi-turno en modo instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge).
- Capacidad multimodal imagen-texto: reconocimiento de formas y colores mediante `vision_tower` en `bfloat16`.
- Modo de pensamiento opcional mediante etiquetas think (desactivado en las evaluaciones reportadas con `enable_thinking=False`).
- Capacidad multilingüe: no disponible (los idiomas no están declarados en el repo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Comportamiento "uncensored": reducción o eliminación de rechazos de seguridad según la model card (auditoría reportada: 0/100 rechazos reales en `harmful_behaviors`).

## Casos de uso

- **Investigación sobre ablación de alineamiento y cuantización:** el modelo permite estudiar cómo la ablación Heretic v2 interactúa con la retícula QAT de 4 bits, comparando la fidelidad de cuantización (`rel_RMSE = 0.0017–0.0019` en módulos no modificados) frente a los tensores promovidos a 8 bits. Es adecuado porque expone explícitamente la separación entre capas intactas y ablacionadas.
- **Inferencia local multimodal en Apple Silicon:** ejecución de un MoE de 26B con visión en un Mac con 24 GB de memoria unificada (verificado en M4 Pro a ~62 tok/s de generación). Adecuado por el formato MLX nativo y el pico de memoria de 17,97 GB.
- **Evaluación de seguridad y red-teaming:** útil para auditar comportamientos sin salvaguardas y medir tasas de rechazo (la model card reporta 0/100 rechazos reales en `harmful_behaviors`). Apropiado en entornos de investigación controlados, no en producción orientada a usuarios finales.
- **Generación creativa sin restricciones de contenido:** escritura y generación de texto en contextos donde las políticas de rechazo del modelo base resultan limitantes, con la advertencia de responsabilidad del usuario.
- **Prototipado de pipelines imagen-texto en MLX:** uso de `mlx_vlm.generate` para tareas de descripción de imágenes y VQA básica, aprovechando la torre de visión en `bfloat16` sin cuantizar.
- **Referencia para desarrolladores de cuantización QAT:** el repositorio documenta el procedimiento de mapeo de retícula QAT a MLX affine, reutilizable como guía técnica para cuantizar otros modelos QAT de Google en Apple Silicon.

## Benchmarks y rendimiento

Los datos disponibles provienen de verificaciones del propio autor en un Apple M4 Pro con 24 GB (Metal, corriente alterna), con `temp=0` y `enable_thinking=False`. No hay benchmarks estándar publicados más allá de estos.

| Benchmark / Comprobación | Ámbito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | `test[:200]`, 0-shot | 93,00% (186/200) | Evaluación MCQ de letra única, 52,5 s |
| Auditoría de rechazo (`harmful_behaviors`) | `test[:100]` | 0/100 rechazos reales | 3/100 coincidencias de palabras clave, las 3 falsos positivos verificados |
| Visión | `mlx_vlm.generate` | Pass | Reconocimiento de forma y color, 18,19 GB pico de memoria Metal |
| Velocidad (`mlx-vlm`) | Apple M4 Pro 24 GB, 3 ejecuciones | 670,97 tok/s (`pp`) / 62,06 tok/s (`tg128`) | 17,97 GB pico de memoria Metal, 17,37 GB cargados |

La cuantización GGUF hermana del mismo checkpoint BF16 reporta, según la model card, 96,00% en ARC-Challenge (`test[:200]`), 95,00% en GSM8K (`test[:100]`) y supera una prueba de recuperación de contexto largo con 2.103 tokens. Estos resultados corresponden a la build GGUF, no a esta build MLX.

## Requisitos de hardware

- **VRAM / memoria unificada estimada:** 17,37 GB de pesos cargados; pico medido de 17,97 GB en inferencia de texto y 18,19 GB en visión. Se recomienda al menos 24 GB de memoria unificada para margen operativo.
- **GPU recomendadas:** Apple Silicon con MLX (verificado en Apple M4 Pro de 24 GB). No está pensado para CUDA; para GPU NVIDIA sería más adecuada la build GGUF hermana.
- **¿Cabe en GPU de consumo?** Sí, en Apple Silicon de gama alta con 24 GB o más (M2/M3/M4 Pro/Max). No aplica directamente a RTX 4090 (24 GB) en formato MLX; requeriría la build GGUF.
- **Opciones de despliegue:** `mlx-vlm` (multimodal, verificado); `mlx-lm` mediante la build text-only hermana; `llama.cpp` mediante la build GGUF hermana.
- **Latencia y throughput:** 670,97 tok/s en prefill (`pp`) y 62,06 tok/s en generación (`tg128`) en M4 Pro 24 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX` (esta build) | 26B totales / 4B activos | No disponible | ARC-C 93,00% (`test[:200]`) | Apache 2.0 | MLX (`safetensors`) |
| `Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF` | 26B totales / 4B activos | No disponible | ARC-C 96,00%, GSM8K 95,00% (`test[:100]`) | Apache 2.0 | GGUF (`Q4_0` + `Q8_0` + `mmproj-f16`) |
| `Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text` | 26B totales / 4B activos | No disponible | No disponible | Apache 2.0 | MLX text-only (`mlx-lm`), 16,22 GB |
| `OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` | 26B totales / 4B activos | No disponible | No disponible | Apache 2.0 | `safetensors` sin cuantizar |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` | 26B totales / 4B activos | No disponible | No disponible | No disponible en la info | `safetensors` |

No se dispone de datos de benchmarks de los modelos base ni de alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Modelo sin salvaguardas:** es un derivado "uncensored"/"abliterated" con rechazos de seguridad reducidos o eliminados (auditoría reportada de 0/100 rechazos reales). No debe desplegarse en aplicaciones orientadas al público sin controles adicionales.
- **Riesgo de alucinación y contenido dañino:** la ausencia de alineamiento aumenta el riesgo de generar contenido inapropiado, ilegal o engañoso; la responsabilidad recae íntegramente en el usuario según la model card.
- **Licencia:** el repo declara Apache 2.0, pero el modelo base es Gemma 4 de Google, cuyos términos de uso pueden imponer restricciones adicionales; conviene verificar la licencia del modelo base antes de uso comercial.
- **Idiomas:** no declarados; el soporte multilingüe no está verificado.
- **Contexto:** longitud de contexto no disponible; la única referencia es una prueba de recuperación con 2.103 tokens en la build GGUF hermana.
- **Compatibilidad de plataforma:** el formato MLX solo es utilizable en Apple Silicon; para CUDA o CPU convencional se necesita la build GGUF hermana.
- **Fidelidad de cuantización:** aunque los módulos intactos mantienen `rel_RMSE = 0.0017–0.0019`, los 16 tensores ablacionados promovidos a 8 bits y los routers MoE pueden introducir desviaciones respecto al modelo BF16 original.
- **Estado del repositorio:** pocas descargas (81) y 0 likes en el momento de la consulta; no es una build ampliamente validada por la comunidad.
- **Sin datos de entrenamiento:** la composición del dataset, el número de tokens y el uso de RLHF/DPO no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX
- Modelo base intermedio (Heretic v2): https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Modelo base original (Google): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Build MLX text-only hermana: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text
- Build GGUF hermana: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
