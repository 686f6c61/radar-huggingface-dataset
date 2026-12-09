# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT es un checkpoint derivado del modelo Qwen4-35B-A3B-FP8 de Qwen, publicado por el usuario ai-v5. Se trata de un ajuste fino supervisado (SFT) de parámetros completos sobre una versión del modelo base cuyos pesos de expertos enrutados han sido cuantizados a MXFP4. El objetivo declarado del ajuste es mejorar la validez silogística en inglés, una tarea de razonamiento lógico formal evaluada en el benchmark SemEval-2026 Task 11.

El modelo es de tipo MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del nombre. El contexto, la composición exacta del dataset de entrenamiento y los detalles de la arquitectura no se detallan en la model card. El ajuste consistió en 99 pasos de SFT sobre el checkpoint cuantizado, manteniendo la licencia Apache 2.0 del modelo base.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva (MXFP4 en pesos, MXFP8 dinámico en activaciones) combinada con un ajuste fino ligero para una tarea concreta, con una mejora medida de +19,90 puntos porcentuales en SemEval y +0,45 pp en MMLU-Pro. Es un artefacto de investigación más que un modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 en pesos de expertos enrutados; MXFP8 dinámico en activaciones (W4A8) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 63,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Tipo de ajuste | SFT de parámetros completos, 99 pasos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, con 35B parámetros totales y unos 3B activos por token. La model card no detalla el número de expertos, la dimensión oculta, el número de capas ni el mecanismo de atención. La innovación técnica principal de este checkpoint es la cuantización: los pesos de los expertos enrutados se almacenan en MXFP4 y las activaciones se cuantizan dinámicamente a MXFP8 durante la inferencia, lo que se denomina W4A8 en la ruta de expertos evaluada.

El entrenamiento consistió en 99 pasos de SFT de parámetros completos sobre el checkpoint MXFP4, orientados a la tarea de validez silogística en inglés. No se especifican el tamaño del dataset, la composición de los datos, el uso de RLHF/DPO ni la tasa de aprendizaje. La model card indica que los prompts y el criterio de puntuación se mantuvieron fijos en cada comparación pareada antes y después del ajuste. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento lógico formal, específicamente validez silogística en inglés (tarea objetivo del ajuste).
- Razonamiento de conocimiento general evaluado mediante MMLU-Pro.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio razonamiento del modelo.
- Capacidades multilingües limitadas a inglés y chino según los tags de la model card.
- No se documentan capacidades de visión, audio ni modo thinking.
- Modelo solo de texto (text-only).

## Casos de uso

- Evaluación de razonamiento silogístico: el modelo puede emplearse como componente en pipelines de investigación que necesiten determinar la validez formal de silogismos en inglés, aprovechando la mejora de +19,90 pp en SemEval-2026 Task 11.
- Investigación en cuantización: sirve como artefacto para estudiar el impacto de MXFP4 en pesos y MXFP8 dinámico en activaciones sobre tareas de razonamiento, comparando contra el checkpoint FP8 sin ajustar.
- Clasificación de argumentos lógicos: en sistemas de verificación de argumentación, el modelo puede puntuar la corrección formal de inferencias en textos en inglés.
- Filtrado de datos de entrenamiento: puede usarse para etiquetar pares premisa-conclusión como válidos o inválidos en la curación de datasets de razonamiento.
- Evaluación comparativa de modelos MoE cuantizados: como referencia en estudios que midan la degradación o mejora de modelos MoE de 35B bajo cuantización agresiva.
- Prototipado de asistentes de lógica en inglés: en entornos de investigación donde se requiera un modelo de 35B con licencia Apache 2.0 para experimentar con razonamiento deductivo.

## Benchmarks y rendimiento

| Benchmark | MXFP4 sin ajustar | SFT completo | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) | 98,43% (188/191) | +19,90 pp |
| MMLU-Pro | 56,67% (6.819/12.032) | 57,12% (6.873/12.032) | +0,45 pp |

La evaluación de SemEval usa generación greedy sobre 191 ítems de validez silogística en inglés, contando como incorrectas las respuestas no parseables. MMLU-Pro se evalúa por la puntuación del siguiente token más alta entre las opciones disponibles sobre 12.032 ítems. La mejora en MMLU-Pro tiene un intervalo de confianza del 95% pareado de [−0,06, +0,96], lo que indica que el cambio no es estadísticamente significativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 63,7 GB en safetensors, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos completos en MXFP4, más overhead de activaciones y KV cache.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o GPUs con al menos 80 GB de VRAM para carga completa. Para GPUs de menor memoria sería necesario sharding o cuantización adicional.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantización adicional o descarga parcial a CPU.
- Opciones de despliegue: no se documentan en la model card. Al ser safetensors, es compatible con frameworks como vLLM, TGI o transformers, pero no se confirma soporte de MXFP4 en todos ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT | 35B totales / 3B activos | no disponible | Apache 2.0 | Ajuste SFT para silogismos, cuantización MXFP4 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Checkpoint base en FP8, sin ajuste |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita a los valores de la tabla de benchmarks de esta ficha.

## Limitaciones y advertencias

- El ajuste se centra en una tarea muy específica (validez silogística en inglés) y podría degradar otras capacidades no evaluadas.
- La mejora en MMLU-Pro no es estadísticamente significativa (IC 95% incluye el cero).
- Riesgo de alucinación y de respuestas incorrectas o sesgadas, según advierte la propia model card.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- No se documentan el contexto máximo, la composición del dataset de entrenamiento ni los detalles de la arquitectura MoE.
- La cuantización MXFP4 puede degradar el rendimiento frente al modelo en FP8 o BF16 en tareas distintas de la evaluada.
- El modelo se publica como artefacto de investigación; la model card recomienda validar independientemente los modelos y sus salidas antes de confiar en ellos.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor.

## Enlaces

- [Hugging Face: ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT](https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT)
- [Upstream Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [SemEval-2026 Task 11](https://github.com/neuro-symbolic-ai/semeval_2026_task_11)
- [MMLU-Pro dataset](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
