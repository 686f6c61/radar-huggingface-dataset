# bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-FP8 es la cuantización en FP8 del modelo ThinkingCap-Qwen4-35B-A3B, un ajuste fino (finetune) de Qwen4-35B-A3B desarrollado por BottleCap AI sobre el modelo base de Qwen Team (2026). El objetivo del modelo es reducir el número de tokens de salida en un 29% de media respecto al modelo base manteniendo una precisión media del 76,7% frente al 77,9% del base, ambos medidos en la versión bf16. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parámetros totales y 3B activos, orientado a razonamiento eficiente en tokens.

Esta versión FP8 reduce el peso total de 113,7 GB (bf16) a 60,2 GB, manteniendo en bf16 todo lo que no son expertos enrutados: atención, atención lineal, expertos compartidos, router, pesos de hiperconexión, torre de visión, embeddings y `lm_head`. La cuantización sigue el mismo layout que el build FP8 oficial de Qwen (Qwen/Qwen4-35B-A3B-FP8), con expertos enrutados en FP8 E4M3 con escalas de bloque 128×128 y escalado dinámico de activaciones, y la tabla de embeddings N-gram también en FP8.

El modelo es multimodal (image-text-to-text), soporta modo de razonamiento con etiquetas think y está pensado para despliegue en vLLM con endpoints compatibles. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención y atención lineal, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) con escalas de bloque 128×128 en expertos enrutados y tabla N-gram; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con atención estándar y atención lineal, expertos compartidos y router, pesos de hiperconexión, torre de visión, embeddings, `lm_head` y una cabeza MTP (multi-token prediction). La cuantización FP8 afecta únicamente a los expertos enrutados (en todas las capas y en la cabeza MTP) y a la tabla de embeddings N-gram; el resto de componentes permanece en bf16. Los expertos enrutados usan FP8 E4M3 con escalas de bloque 128×128 (`weight_scale_inv`, `weight_block_size: [128, 128]`) y escalado dinámico de activaciones.

El ajuste fino de ThinkingCap sobre Qwen4-35B-A3B está orientado a la eficiencia en tokens de razonamiento: reduce la salida en un 29% de media con una pérdida de precisión de 1,2 puntos porcentuales (76,7% frente a 77,9%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo base es Qwen4-35B-A3B (Qwen Team, 2026) y que el build FP8 replica el layout del FP8 oficial de Qwen.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (`low`, entre otros).
- Procesamiento multimodal image-text-to-text mediante torre de visión.
- Razonamiento eficiente en tokens: reduce la longitud de salida un 29% de media respecto al modelo base.
- Capacidades de código y matemáticas inferidas de su categoría como modelo de razonamiento, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Compatible con endpoints de vLLM.

## Casos de uso

- Razonamiento en producción con presupuesto de tokens ajustado: el modelo reduce la salida un 29% de media frente al base, lo que abarata el coste por consulta en aplicaciones de razonamiento donde la latencia y el coste de tokens son críticos.
- Atención al cliente automatizada: al ser multimodal (image-text-to-text) y soportar modo de razonamiento, puede gestionar conversaciones con imágenes adjuntas (capturas, documentos) y respuestas razonadas.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto.
- Despliegue en vLLM con FP8: el formato FP8 reduce el peso de 113,7 GB a 60,2 GB, lo que permite servir el modelo en GPUs con menos VRAM que la versión bf16 manteniendo el layout oficial de Qwen.
- Pipelines de razonamiento con esfuerzo configurable: el parámetro de esfuerzo de razonamiento (`low` en las evaluaciones) permite ajustar el equilibrio entre precisión y tokens generados según el caso de uso.
- Evaluación comparativa de eficiencia de razonamiento: útil para investigadores que estudian técnicas de reducción de tokens de pensamiento manteniendo precisión (76,7% frente a 77,9% del base).

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados son los del modelo bf16 base de ThinkingCap, no específicos de esta cuantización FP8:

| Metrica | ThinkingCap bf16 | Qwen4-35B-A3B base |
|---|---|---|
| Precision media (esfuerzo `low`) | 76,7% | 77,9% |
| Reduccion de tokens de salida | 29% (media) | referencia |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que la descripción completa y los resultados de evaluación están en la model card del modelo principal bf16.

## Requisitos de hardware

- Peso total del repo FP8: 60,2 GB (frente a 113,7 GB en bf16).
- Solo el modelo de lenguaje (sin tabla N-gram, torre de visión ni cabeza MTP): 37,9 GB en FP8.
- Tabla N-gram: 20,5 GB en FP8; torre de visión: 0,9 GB.
- VRAM estimada para inferencia: al menos ~60 GB para cargar todos los pesos FP8, más overhead de activaciones y KV cache; no se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no disponible explícitamente; por tamaño de pesos, requiere GPUs de clase H100 (80 GB) o A100 (80 GB) para la carga completa, o configuraciones multi-GPU.
- Cabe en consumer GPU: no con la carga completa de 60,2 GB; no disponible información sobre variantes GGUF de menor tamaño en esta ficha (existen builds GGUF y MLX en el ecosistema ThinkingCap).
- Opciones de despliegue: vLLM (soporte FP8 nativo y endpoints compatibles), transformers; existen builds GGUF, MLX 4-bit/8-bit y NVFP4 en repos separados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-FP8 (este) | 56,8B totales / 3B activos | no disponible | 76,7% medio (bf16, esfuerzo `low`), -29% tokens | Apache 2.0 | Hugging Face, FP8 |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales / 3B activos | no disponible | 76,7% medio (esfuerzo `low`), -29% tokens | Apache 2.0 | Hugging Face, bf16 (113,7 GB) |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | 77,9% medio (esfuerzo `low`) | no disponible | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

La ventaja principal de esta versión frente al bf16 es la reducción de peso (60,2 GB frente a 113,7 GB) manteniendo el layout oficial de Qwen; frente al base, el trade-off es -1,2 puntos de precisión a cambio de -29% de tokens de salida.

## Limitaciones y advertencias

- La precisión media cae 1,2 puntos porcentuales respecto al modelo base (76,7% frente a 77,9%), medido en bf16; el impacto de la cuantización FP8 sobre la precisión no se detalla en la información disponible.
- La cuantización FP8 deja en bf16 atención, atención lineal, expertos compartidos, router, hiperconexión, torre de visión, embeddings y `lm_head`, por lo que el ahorro de memoria es parcial (60,2 GB frente a 113,7 GB).
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este modelo.
- La longitud de contexto no está documentada en la información disponible.
- El soporte de tool calling, agentes y capacidades multilingües no está confirmado en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen4-35B-A3B.
- Los benchmarks de la model card están medidos con esfuerzo de razonamiento `low`; el rendimiento con otros niveles de esfuerzo no se detalla.
- El modelo tiene fecha de creación 2026-12-09 y actualización 2026-12-17, con 521 descargas y 4 likes en el momento de la consulta; el ecosistema de builds asociados (GGUF, MLX, NVFP4, Basalt) sugiere un proyecto en evolución activa.

## Enlaces

- Hugging Face (este repo FP8): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo principal bf16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Build MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Build Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://www.bottlecapai.com/
