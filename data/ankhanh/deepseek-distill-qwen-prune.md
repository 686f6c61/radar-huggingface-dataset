# AnKhanh/Deepseek-Distill-Qwen-prune

## Resumen

Deepseek-Distill-Qwen-prune es una colección de checkpoints derivados de los modelos DeepSeek-R1-Distill-Qwen en sus variantes de 1.5B, 7B y 14B, publicada por el usuario AnKhanh en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un experimento de poda (pruning) estructurada/no estructurada aplicada con la técnica SparseGPT, que genera versiones del modelo con distintos niveles de dispersión: 10 %, 20 %, 30 %, 60 %, 70 %, 80 % y 90 % de pesos eliminados. El objetivo es estudiar hasta qué punto se puede comprimir un modelo de razonamiento destilado de R1 sin colapsar su capacidad.

El repositorio se organiza en subcarpetas, cada una correspondiente a un checkpoint independiente en formato Hugging Face (config.json, safetensors y tokenizer). La relevancia de esta publicación es fundamentalmente experimental: permite a investigadores analizar la degradación de capacidades de razonamiento y generación de código en función de la tasa de poda, y sirve como referencia para pipelines de compresión de modelos. No hay información publicada sobre métricas de calidad tras la poda, ni sobre el proceso exacto de calibración empleado por SparseGPT.

El tamaño del repositorio (1007,2 GB) es desproporcionado para los parámetros implicados, lo que sugiere que contiene múltiples checkpoints completos con pesos sin comprimir y posiblemente artefactos intermedios. La licencia es MIT, lo que facilita su reutilización, aunque la ausencia de evaluación publicada limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 para 1.5B y 7B; Qwen2.5 para 14B, según los modelos base de DeepSeek-R1-Distill) |
| Parametros totales | 1.5B, 7B y 14B (según subcarpeta); el pruning no reduce el número de parámetros almacenados, solo pone pesos a cero |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los modelos base DeepSeek-R1-Distill-Qwen soportan hasta 131 072 tokens, pero no se confirma que se preserve tras la poda |
| Tipos de cuantizacion | no disponible (solo safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints derivan de la familia DeepSeek-R1-Distill-Qwen, que son modelos Qwen (2 y 2.5) ajustados por DeepSeek mediante destilación de trazas de razonamiento del modelo R1. La innovación de esta publicación no está en el entrenamiento, sino en el post-procesado: se aplica SparseGPT, un método de poda one-shot basado en la aproximación de la Hessiana de la matriz de pesos para eliminar conexiones con mínimo impacto en la salida, sin reentrenamiento posterior.

El autor no documenta el dataset de calibración, el número de muestras usadas, ni si hubo ajuste fino tras la poda. Tampoco se especifica si la poda se aplicó a todas las capas o solo a las lineales, ni si se preservaron ciertas componentes (por ejemplo, embeddings o cabezas de atención). Esta falta de detalle metodológico impide reproducir el experimento con rigor. No se han publicado curvas de pérdida, métricas de perplejidad ni evaluaciones de razonamiento para ninguna de las tasas de dispersión.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas de los modelos base DeepSeek-R1-Distill-Qwen (con etiquetas think en las variantes originales).
- Generación de código y matemáticas, capacidades típicas de los modelos destilados de R1.
- Soporte de tool calling: no confirmado en esta publicación; depende de si el tokenizer y la plantilla de chat se preservan intactos.
- Capacidades multilingües: no documentadas en esta ficha.
- No se documenta ninguna capacidad adicional (visión, audio, agentes) más allá de las heredadas del modelo base.
- A tasas de poda altas (80-90 %), es esperable una degradación severa de todas las capacidades, aunque no hay evaluación publicada que lo cuantifique.

## Casos de uso

- Investigación sobre compresión de modelos: comparar la degradación de razonamiento entre las distintas tasas de dispersión (10 % frente a 60 % frente a 90 %) usando el mismo prompt y midiendo consistencia de la cadena de pensamiento.
- Estudio de robustez de SparseGPT en modelos destilados de razonamiento: analizar si la poda afecta desproporcionadamente a las capas responsables de las trazas de razonamiento largas.
- Benchmarking de pipelines de poda: usar los checkpoints como referencia para validar implementaciones propias de SparseGPT u otros métodos de pruning.
- Prototipado en entornos con restricciones de memoria: las variantes de 1.5B con poda alta podrían caber en GPUs de consumo, aunque la falta de evaluación impide garantizar calidad.
- Docencia y experimentación: ilustrar en cursos de eficiencia de modelos el efecto de la dispersión sobre la calidad de salida.
- Base para ajuste fino posterior: partir de un checkpoint podado al 30-60 % y aplicar un fine-tuning ligero para recuperar capacidad, comparando con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, los modelos base en fp16 requieren aproximadamente 3 GB (1.5B), 14 GB (7B) y 28 GB (14B); el pruning no reduce el almacenamiento en safetensors densos, por lo que el ahorro real solo se materializa con kernels de sparsity o formatos comprimidos no incluidos.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes 1.5B y 7B; A100 40/80 GB o H100 para la variante 14B.
- Cabe en GPU de consumo: sí, las variantes 1.5B y potencialmente 7B en cuantización, aunque no se proporcionan pesos cuantizados.
- Opciones de despliegue: vLLM, TGI o transformers estándar; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; la poda no garantiza aceleración sin kernels específicos de sparsity.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Deepseek-Distill-Qwen-prune | 1.5B / 7B / 14B (podados) | no disponible | MIT | Hugging Face | Sin evaluación publicada |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 131 072 | MIT | Hugging Face | Modelo base original, con benchmarks publicados |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | 131 072 | MIT | Hugging Face | Modelo base original |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14B | 131 072 | MIT | Hugging Face | Modelo base original |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay métricas de perplejidad, MMLU, GSM8K ni HumanEval para ninguna tasa de poda, lo que impide saber si los checkpoints son utilizables.
- Metodología incompleta: no se documenta el dataset de calibración, el número de muestras ni si hubo recuperación tras la poda.
- Tamaño del repositorio anómalo (1007,2 GB) para los parámetros declarados; conviene verificar la integridad de los ficheros antes de descargar.
- La poda no reduce el tamaño en disco de los safetensors densos, por lo que el beneficio de memoria solo se obtiene con kernels de sparsity específicos.
- Riesgo elevado de alucinación y degradación de la cadena de razonamiento a partir de tasas de poda del 60-70 %, no cuantificado.
- Idiomas soportados no documentados; se desconoce si la poda afecta de forma desigual a idiomas distintos del inglés.
- Licencia MIT permite uso comercial, pero la falta de evaluación hace desaconsejable su uso en producción sin validación propia.
- Sin garantías de mantenimiento ni soporte por parte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/AnKhanh/Deepseek-Distill-Qwen-prune
- Modelo base 1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base 7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base 14B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Paper de SparseGPT: https://arxiv.org/abs/2301.00774
