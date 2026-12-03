# GenueAI/HyperCube-17B

## Resumen

HyperCube-17B es un modelo de lenguaje de tipo decoder-only construido por GenueAI mediante la fusión de dos modelos Qwen2.5 de 14B: DeepSeek-R1-Distill-Qwen-14B (modelo ancla, que aporta el comportamiento de razonamiento estilo R1) y Qwen2.5-Coder-14B-Instruct (modelo secundario, que aporta conocimiento de código y matemáticas). El resultado se sometió a un upscaling de profundidad de 48 a 56 capas y a un ajuste fino supervisado con LoRA sobre 6.000 muestras del dataset DeepMath-103K.

El modelo tiene 16.972.182.528 parámetros reales (aproximadamente 17B) y hereda la arquitectura Qwen2.5: decoder-only con Grouped Query Attention, vocabulario de 152.064 tokens y dimensión oculta de 5.120. Se distribuye en bf16 (safetensors) y en cuantizaciones GGUF Q8_0 y Q4_K_M.

Es relevante como artefacto de investigación: la model card documenta de forma inusualmente transparente el pipeline de construcción (fusión DARE-TIES con schedule de pesos cosine fade, upscaling de profundidad, SFT con Unsloth) y también las limitaciones de su evaluación, realizada sobre subconjuntos pequeños y con métodos no estándar. No es un modelo para producción ni para comparar en leaderboards, sino una exploración reproducible de técnicas de merging y depth upscaling sobre la familia Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 decoder-only, GQA, 56 capas (upscaled desde 48), hidden 5.120, vocab 152.064 |
| Parametros totales | 16.972.182.528 (~17B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5; no confirmada en la model card) |
| Tipos de cuantizacion | bf16 (pesos originales), GGUF Q8_0 (17 GB), GGUF Q4_K_M (9,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, repo principal); GGUF en repo hermano |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2.5 con Grouped Query Attention. El proceso de construcción tuvo tres fases. Primero, una fusión DARE-TIES con un schedule de pesos en coseno (cosine fade) a lo largo de la profundidad de la red: el modelo secundario (Qwen2.5-Coder-14B-Instruct) recibe pesos altos en las capas tempranas y se desvanece en las tardías, preservando las capas finales de DeepSeek-R1-Distill-Qwen-14B y, con ellas, el comportamiento de razonamiento estilo R1. El resultado fueron 8 shards, 29,5 GB y 579 tensores.

Segundo, un upscaling de profundidad de 48 a 56 capas mediante replicación e interpolación de bloques, que elevó el modelo a 33,94 GB y 675 tensores. El autor reconoce explícitamente que esta técnica es especulativa y que no hay ablación controlada que demuestre mejora de calidad. Tercero, un SFT con LoRA (r=16, alpha=32, bf16) mediante Unsloth sobre 6.000 muestras de zwhe99/DeepMath-103K, 1 epoch, 188 pasos, acumulación de gradiente 16, micro-batch 2, longitud de secuencia 1792, aproximadamente 80 minutos en una única A6000 de 48 GB. Se aplicó enmascaramiento manual de tokens del asistente (el tokenizador de DeepSeek carece de `<|im_start|>`) y se desactivó el packing para no corromper las filas enmascaradas. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento estilo R1 (etiquetas think heredadas del modelo ancla).
- Resolución de problemas matemáticos, reforzada por el SFT sobre DeepMath-103K.
- Generación y comprensión de código, heredada de Qwen2.5-Coder-14B-Instruct.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking permite cadenas de razonamiento largas.
- Capacidades multilingües: no disponibles (no documentadas).
- Capacidades especiales: modo thinking (razonamiento CoT), cuantizaciones GGUF listas para llama.cpp.

## Casos de uso

- Investigación sobre merging de modelos: sirve como caso reproducible para estudiar el efecto de DARE-TIES con cosine fade y del depth upscaling sobre el comportamiento de razonamiento, ya que el pipeline completo está documentado paso a paso.
- Experimentación con razonamiento matemático: el SFT sobre DeepMath-103K y el modo thinking lo hacen adecuado para probar pipelines de generación de soluciones paso a paso en entornos de investigación, no en producción.
- Evaluación de cuantizaciones GGUF: las versiones Q8_0 y Q4_K_M permiten medir la degradación de calidad del razonamiento al cuantizar en llama.cpp u Ollama.
- Generación de código asistida en prototipos: el conocimiento de Qwen2.5-Coder permite usarlo en tareas de autocompletado o explicación de código en entornos de desarrollo internos, con validación humana.
- Estudio de robustez ante few-shot: dado que el autor observó que los ejemplos few-shot provocan regurgitación de plantillas, es útil para investigar sensibilidad a prompts en modelos destilados de razonamiento.
- Baseline en experimentos de destilación: al combinar un modelo de razonamiento y uno de código, sirve como punto de comparación en estudios sobre fusión de capacidades en modelos de ~14-17B.

## Benchmarks y rendimiento

Los resultados provienen de subconjuntos pequeños y de un harness interno; el propio autor advierte que no son comparables a leaderboards.

| Benchmark | Resultado | Muestras | Metodo |
|---|---|---|---|
| GSM8K | 90,0% (36/40) | 40 | 5-shot, greedy |
| ARC-Challenge | 57,5% acc / 52,5% acc_norm | 40 | 0-shot, log-likelihood (lm-eval) |
| BBH (27 tareas) | 63,2% (256/405) | 15/tarea | 0-shot, greedy, vLLM |
| Hendrycks MATH | 35,2% (37/105) | 15/asignatura | 0-shot, greedy, max 2048 tokens, vLLM |

Notas del autor: MATH en 4-shot bajó a 21,0% frente al 35,2% en 0-shot con 2048 tokens; ARC se evaluó sobre 40 filas de las 1.172 totales; los errores estándar son grandes y variaciones de ±5 puntos porcentuales deben tratarse como ruido.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 34 GB de pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 40-48 GB.
- VRAM en GGUF Q8_0: unos 17 GB de pesos; viable en GPUs de 24 GB (RTX 3090/4090) con contexto moderado.
- VRAM en GGUF Q4_K_M: unos 9,6 GB; cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) y en 8 GB solo con contexto muy reducido.
- GPUs recomendadas: A6000 48 GB (usada por el autor para el SFT), A100 40/80 GB, H100 para bf16; RTX 4090 para Q8_0.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors bf16 (el autor usó vLLM en parte de la evaluación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HyperCube-17B | ~17B | no disponible | Apache 2.0 | Fusion de R1-Distill-Qwen-14B y Qwen2.5-Coder-14B con depth upscaling; evaluacion parcial |
| DeepSeek-R1-Distill-Qwen-14B | ~14,8B | 128K (segun model card original) | MIT (segun publicacion original) | Modelo ancla; razonamiento R1 sobre base Qwen2.5 |
| Qwen2.5-Coder-14B-Instruct | ~14,8B | 128K (segun model card original) | Apache 2.0 | Modelo secundario; fuerte en codigo y matematicas |
| Qwen2.5-14B-Instruct | ~14,8B | 128K (segun model card original) | Apache 2.0 | Alternativa generalista de la misma familia |

Los datos de contexto y licencia de los modelos comparados provienen de sus fichas originales; los de HyperCube-17B no están confirmados en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente; no está pensado para producción.
- Evaluación con muestras muy pequeñas (40/40/405/105) y métodos no estándar (0-shot en MATH y BBH); los números no son comparables con leaderboards.
- El depth upscaling de 48 a 56 capas es especulativo y sin ablación controlada que demuestre mejora.
- Riesgo de regurgitación de plantillas few-shot: el autor observó que los ejemplos few-shot hacen que el modelo repita el formato en lugar de razonar.
- Posible degradación del razonamiento por el enmascaramiento manual de tokens y por la fusión; el autor verificó la supervivencia del modo thinking con un smoke test, no con una evaluación sistemática.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; esperable en modelos de este tamaño y en tareas matemáticas fuera de distribución.
- Idiomas soportados: no documentados; no se garantiza un rendimiento multilingüe más allá de lo heredado de Qwen2.5.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de DeepSeek-R1-Distill-Qwen-14B conviene verificar las condiciones de los modelos base.
- Solo 35 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GenueAI/HyperCube-17B
- Modelo ancla: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Modelo secundario: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Dataset de SFT: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Repo GGUF hermano: no disponible (mencionado en la model card sin enlace)
- Paper, blog o demo: no disponible
