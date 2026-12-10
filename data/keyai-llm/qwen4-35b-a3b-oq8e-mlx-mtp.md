# KeyAI-LLM/Qwen4-35B-A3B-oQ8e-MLX-MTP

## Resumen

Qwen4-35B-A3B-oQ8e-MLX-MTP es una versión cuantizada a 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, adaptada específicamente para Apple Silicon mediante la librería MLX y el ecosistema oMLX. El autor de esta conversión es KeyAI-LLM, que aplica una cuantización oQ8e guiada por una matriz de importancia (imatrix) para minimizar la degradación de precisión en cargas críticas como código, uso estructurado de herramientas, razonamiento visual y flujos agénticos. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) que activa aproximadamente 3.000 millones de parámetros por token de un total de 35.000 millones, lo que reduce la presión sobre el ancho de banda de memoria y mantiene una alta eficiencia computacional.

Esta release incorpora la arquitectura actualizada de Multi-Token Prediction (MTP) del upstream oficial de Qwen 4, lo que habilita decodificación especulativa nativa en MLX y acelera la generación de tokens por segundo en hardware Apple. El modelo es de tipo image-text-to-text, con capacidades de visión, razonamiento, código y tool calling, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en equipos Apple Silicon con memoria unificada, algo que resultaría inviable con pesos en precisión completa. No obstante, la model card advierte de un bug crítico de `presence_penalty` que corrompe la generación en idiomas distintos del inglés, lo que obliga a ajustar los parámetros de muestreo en despliegues multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con MTP (Multi-Token Prediction) |
| Parámetros totales | 56.823.261.843 (según safetensors); el modelo base se denomina 35B-A3B |
| Parámetros activos | ~3.000 millones por token |
| Longitud de contexto | hasta 128k tokens (según requisitos de hardware recomendados) |
| Tipos de cuantización | 8 bits (oQ8e guiada por imatrix) |
| Idiomas soportados | no disponible (la model card menciona generación multilingüe pero no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |
| Librería | mlx (mlx-vlm, omlx) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 104,0 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal que combina procesamiento de visión y lenguaje. Activa alrededor de 3.000 millones de parámetros por token de un total de 35.000 millones, lo que mantiene la eficiencia computacional y baja la presión sobre el ancho de banda de memoria. Esta conversión concreta no reentrena el modelo, sino que aplica una cuantización oQ8e a 8 bits guiada por una matriz de importancia (imatrix) para preservar la precisión en tareas críticas como código, tool-use estructurado, razonamiento visual y flujos agénticos.

La innovación técnica destacable es la incorporación de la arquitectura actualizada de Multi-Token Prediction (MTP) del upstream oficial de Qwen 4, que permite decodificación especulativa nativa en pipelines MLX sin sobrecarga de fallback. Esto se traduce en aceleraciones significativas de tokens por segundo en Apple Silicon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking y modo no-thinking configurables mediante parámetros de muestreo.
- Procesamiento de imagen y texto (image-text-to-text): descripción de imágenes, razonamiento visual y respuesta a consultas multimodales.
- Generación de código y tareas de programación, con énfasis en precisión preservada por la cuantización imatrix.
- Tool calling / function calling estructurado, orientado a flujos agénticos.
- Soporte de agentes y razonamiento multi-paso (tags agentic, tool-use).
- Capacidades multilingües, aunque con la advertencia crítica de corrupción de tokens en idiomas distintos del inglés si se usa `presence_penalty=1.5`.
- Decodificación especulativa nativa mediante MTP para acelerar la generación.
- Procesamiento de múltiples imágenes y contexto largo (hasta 128k tokens con memoria recomendada de 48-64 GB+).

## Casos de uso

- Asistente de atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128k tokens) e interpretar imágenes enviadas por el usuario, como capturas de pantalla o fotos de productos, gracias a su pipeline image-text-to-text.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática, con la precisión en código preservada por la cuantización imatrix.
- Agentes autónomos de escritorio: con MTP y decodificación especulativa en oMLX Desktop, puede ejecutar flujos agénticos multi-paso con latencia reducida en equipos Apple Silicon.
- Análisis de documentos e imágenes en local: investigadores pueden procesar lotes de imágenes y texto sin enviar datos a la nube, ejecutando el modelo en un Mac con memoria unificada de 48-64 GB.
- Automatización de flujos profesionales: la model card cita benchmarks como Work360 y AutomationBench-AA, orientados a evaluar capacidades en flujos industriales y profesionales, lo que sugiere uso en automatización de tareas de oficina y análisis.
- Prototipado rápido en Apple Silicon: desarrolladores que necesitan evaluar un MoE multimodal de 35B sin infraestructura GPU pueden usar oMLX Desktop o la CLI de mlx-vlm para pruebas interactivas con imágenes.
- Razonamiento visual y descripción de imágenes: mediante `mlx_vlm.generate` con `--image`, se puede usar para catalogación de imágenes, accesibilidad o moderación de contenido visual.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que cita puntuaciones de Artificial Analysis, el leaderboard de Mercor (APEX-Agents v1.1), el benchmark interno Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden presentar en tabla.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada mínima: 36 GB de memoria unificada en Apple Silicon (contextos estándar y resoluciones moderadas).
- Memoria recomendada: 48 GB a 64 GB+ para generación de contexto largo hasta 128k tokens, procesamiento multi-imagen y alto throughput concurrente.
- GPU: exclusivamente Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA (A100, H100, RTX 4090) en este formato MLX.
- Cabe en consumer hardware Apple: sí, en equipos con 36 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M-series Pro/Max/Ultra).
- Opciones de despliegue: MLX (mlx-vlm), oMLX Desktop, CLI `python -m mlx_vlm.generate`, API Python `mlx_vlm`.
- Latencia y throughput: no disponible numéricamente; la model card indica aceleración por decodificación especulativa MTP, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-MLX-MTP (este) | 56,8B totales / ~3B activos | hasta 128k | 8-bit oQ8e MLX | apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | precisión original | apache-2.0 | multiplataforma |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Bug crítico de `presence_penalty`: con el valor recomendado por Qwen de 1,5, la generación en idiomas distintos del inglés sufre corrupción de tokens. En alemán y francés las fugas de caracteres extranjeros pasan del 25% al 70%; en japonés las fugas de caracteres chinos o hangul se vuelven 13,8 veces más densas. Es obligatorio usar `presence_penalty=0.0` en generación no inglesa.
- Riesgo de alucinación: no se documenta mitigación específica; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de razonamiento visual o agentes multi-paso.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: la model card no lista los idiomas soportados y advierte de problemas de corrupción multilingüe, lo que desaconseja despliegues en producción en idiomas no ingleses sin validación exhaustiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B y de las dependencias MLX.
- Dependencia de hardware: solo funciona en Apple Silicon con memoria unificada; no es desplegable en GPUs NVIDIA ni en entornos sin MLX.
- El tamaño del repo (104 GB) y la cuantización 8-bit implican requisitos de almacenamiento y memoria considerables.
- La fecha de creación (2026-12-04) y la referencia a Qwen 4 sugieren un modelo muy reciente; la madurez del ecosistema oMLX y la validación comunitaria pueden ser limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ8e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Análisis comunitario verificado (bug de presence_penalty): https://x.com/bebuu_ai/status/2129860661790527731
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
