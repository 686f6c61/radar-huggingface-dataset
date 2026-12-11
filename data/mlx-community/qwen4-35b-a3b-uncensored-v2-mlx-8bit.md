# mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-v2-MLX-8bit es una conversión a formato MLX del checkpoint BF16 de Jackrong (v2) del modelo Qwen4-35B-A3B de Alibaba, publicada por la comunidad mlx-community. Se trata de un modelo MoE (mezcla de expertos) multimodal con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token, que combina un transformer con atención estándar, un encoder de visión y una cabeza MTP (multi-token prediction) integrada. El pipeline declarado es image-text-to-text, por lo que acepta tanto prompts de texto como entradas de imagen.

La particularidad de esta variante es que parte de una edición de "ablación de dirección de rechazo": se ha restado una única dirección global (actualización de rango 1) en 122 puntos de escritura del flujo residual, estimada a partir de un conjunto de contraste inglés de prompts dañinos y benignos. Esto reduce deliberadamente el comportamiento de rechazo del modelo original y lo convierte en un artefacto de investigación para estudio, red-teaming y experimentación local controlada, no en un modelo ajustado para seguridad.

La conversión MLX aplica cuantización afín de 8 bits con tamaño de grupo 64 y redondeo al más cercano a los pesos del lenguaje y a las 128 particiones n-gram del PLE, mientras mantiene en BF16 el encoder de visión y las 31 tensores MTP originales. El resultado ocupa 61,6 GB en el repositorio y está pensado para ejecutarse en hardware Apple Silicon mediante MLX-VLM, con decodificación especulativa habilitada a través de la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con encoder de visión y cabeza MTP; atención estándar |
| Parametros totales | 56.823.261.843 (≈56,8 B según safetensors; el nombre comercial indica 35B) |
| Parametros activos | ≈3 B por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín, group size 64, round-to-nearest (pesos de lenguaje y PLE); BF16 para visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 61,6 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos que activa aproximadamente 3000 millones de parámetros por token sobre un total de unos 56 800 millones (el nombre "35B" responde a la convención comercial de Qwen, no al recuento real de safetensors). Incluye un encoder de visión para entradas image-text-to-text, una tabla PLE (probabilistic lookup embeddings) dividida en 128 particiones n-gram y una cabeza MTP de predicción multi-token que permite decodificación especulativa con el mismo checkpoint como modelo borrador. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La edición "Uncensored v2" aplicada por Jackrong consiste en una actualización de rango 1: se estima una única dirección unitaria de rechazo a partir de un conjunto de contraste inglés de pares dañino/benigno leído en el último token del prompt, y se resta con una fuerza uniforme en 122 puntos de escritura del flujo residual (proyecciones de salida de atención, down projections de expertos compartidos y enrutados, embedding de tokens y proyección de valores PLE). Es una edición de una sola pasada, sin entrenamiento adicional, horneada en los pesos BF16. La conversión MLX cuantiza los pesos de lenguaje y las particiones PLE a 8 bits y conserva en BF16 el encoder de visión y los 31 tensores MTP, verificada con MLX 0.32.5, MLX-LM 0.32.2 y MLX-VLM 0.8.4 en NVIDIA GB10 con CUDA 13.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta image-text-to-text (encoder de visión incluido).
- Razonamiento y matemáticas (heredados del modelo base Qwen4-35B-A3B).
- Generación de código (capacidad del modelo base, no verificada en esta ficha).
- Decodificación especulativa mediante la cabeza MTP integrada, con block size configurable (por ejemplo 3).
- Comportamiento de rechazo reducido de forma deliberada en inglés, orientado a investigación y red-teaming.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo se comporta un LLM con la dirección de rechazo ablacionada en 122 sitios, comparándolo con el Qwen4-35B-A3B original para medir el efecto de la edición sobre las tasas de rechazo.
- Investigación sobre alineación y direcciones de rechazo: sirve para reproducir y analizar la técnica de ablación rank-1 con fuerza uniforme, evaluando si una sola dirección global captura el comportamiento de rechazo en un MoE multimodal.
- Experimentación local en Apple Silicon: la cuantización 8-bit MLX y el soporte de MLX-VLM permiten ejecutar un MoE de ~56,8 B parámetros con ~3 B activos en hardware Apple, algo inviable en BF16.
- Pruebas de decodificación especulativa: la cabeza MTP integrada permite medir aceleraciones de throughput con `--draft-kind mtp` y distintos block sizes sin necesitar un modelo borrador separado.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para validar pipelines de descripción de imágenes y conversación image-text-to-text en entornos de desarrollo controlados.
- Estudio de cuantización: comparar esta conversión 8-bit (grupo 64) frente a los GGUF Q8_0, Q6_K y Q5_K_M del mismo checkpoint BF16 permite analizar el impacto de la cuantización en calidad y tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card original menciona "métricas de comportamiento" del checkpoint BF16 compartido, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de las pruebas de rechazo.

## Requisitos de hardware

- VRAM/espacio estimado: 61,6 GB de pesos en el repositorio; en inferencia se necesita memoria adicional para KV cache, activaciones y el encoder de visión.
- Hardware validado: NVIDIA GB10 con CUDA 13 (según la model card), aunque el formato MLX está orientado a Apple Silicon.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) en esta cuantización 8-bit; requeriría al menos ~64 GB de memoria unificada o VRAM.
- Apple Silicon: viable en equipos con memoria unificada de 64 GB o superior (M2/M3/M4 Max o Ultra); no verificado en la información disponible para modelos concretos.
- Despliegue: MLX-VLM (versión parcheada del repositorio Neywa-Labs en el commit b62c1b5). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión MLX; los GGUF del autor original sí están pensados para llama.cpp.
- Latencia y throughput: no disponibles; la cabeza MTP permite decodificación especulativa con block size 3 según el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-MLX-8bit | ≈56,8 B (35B nominal) | ≈3 B | no disponible | 8-bit MLX | Apache-2.0 | Hugging Face (mlx-community) |
| Qwen/Qwen4-35B-A3B (base) | ≈56,8 B (35B nominal) | ≈3 B | no disponible | BF16 | Apache-2.0 | Hugging Face (Qwen) |
| Jackrong/Qwen4-35B-A3B-Uncensored-v2-GGUF | ≈56,8 B (35B nominal) | ≈3 B | no disponible | Q8_0, Q6_K, Q5_K_M | Apache-2.0 | Hugging Face (Jackrong) |

La diferencia principal frente al base es la ablación de rechazo (122 sitios, rango 1) y la cuantización; frente al GGUF de Jackrong, el formato (MLX vs GGUF), el backend de ejecución (MLX-VLM vs llama.cpp) y el empaquetado del encoder de visión y la cabeza MTP.

## Limitaciones y advertencias

- Modelo sin ajuste de seguridad: el rechazo se ha reducido intencionadamente; no debe desplegarse en producción orientada a usuarios finales sin capas de moderación externas.
- Artefacto de investigación: el autor lo declara explícitamente para estudio, red-teaming y experimentación local controlada.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas para esta variante.
- Sesgos: la dirección de rechazo se estimó con un conjunto de contraste en inglés, por lo que el efecto de la ablación puede no transferirse de forma uniforme a otros idiomas; no hay datos sobre sesgos del modelo base en la información disponible.
- Idiomas soportados: no disponibles; la estimación de la dirección se hizo en inglés.
- Contexto: longitud de contexto no disponible.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de safety tuning traslada al desplegador la responsabilidad legal y ética del uso.
- Requisitos de memoria elevados (61,6 GB) que limitan su ejecución a equipos con memoria unificada grande o GPUs de datacenter.
- Dependencia de una versión parcheada de MLX-VLM (commit b62c1b5); otras versiones pueden no cargar la cabeza MTP o el encoder de visión correctamente.
- Nota de linaje: Qwen actualizó los pesos MTP el 7 de diciembre de 2026, por lo que cabezas MTP de snapshots anteriores no son equivalentes a la empaquetada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original (Jackrong): https://huggingface.co/Jackrong/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Model card del GGUF: https://huggingface.co/Jackrong/Qwen4-35B-A3B-Uncensored-v2-GGUF/blob/829f24a9e629317f70a06963dc0285087cf65d60/README.md
- Repositorio MLX-VLM parcheado (commit b62c1b5): https://github.com/Neywa-Labs/mlx-vlm/commit/b62c1b58fcec9f091ac49991f11f14b5bc6d8704
