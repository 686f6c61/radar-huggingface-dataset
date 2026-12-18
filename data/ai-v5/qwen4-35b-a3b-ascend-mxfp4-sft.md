# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-SFT

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-SFT es un checkpoint de solo texto derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario ai-v5. Se trata de un ajuste fino supervisado (SFT) de parámetros completos de 99 pasos orientado a una tarea concreta: la validez silogística en inglés, evaluada en SemEval-2026 Task 11 (Subtask 1). El modelo mantiene la arquitectura MoE del modelo base (35B parámetros totales, 3B activos, según la nomenclatura del identificador) y emplea cuantización MXFP4 en los pesos de los expertos enrutados, con activaciones MXFP8 cuantizadas dinámicamente (W4A8) en la ruta de expertos evaluada.

Su relevancia radica en que demuestra que un ajuste fino muy corto (99 pasos) sobre un checkpoint cuantizado en MXFP4 puede producir una mejora muy grande en una tarea específica: +19,90 puntos porcentuales en SemEval-2026 Task 11 (de 78,53% a 98,43%), con un impacto mínimo en MMLU-Pro (+0,45 pp en el conjunto completo de 12.032 ítems). Es un artefacto de investigación, con licencia Apache 2.0, pensado para validar técnicas de cuantización y SFT en hardware Ascend, no como un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de tipo transformer, según la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según el identificador del modelo) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en pesos de expertos enrutados; activaciones MXFP8 cuantizadas dinámicamente (W4A8) en la ruta de expertos evaluada |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 63,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B en su variante FP8, un modelo de mezcla de expertos con 35B parámetros totales y 3B activos. Sobre ese checkpoint se aplicó una cuantización MXFP4 en los pesos de los expertos enrutados, con activaciones MXFP8 cuantizadas dinámicamente en la ruta de expertos evaluada (denotada W4A8). El checkpoint resultante se sometió a 99 pasos de ajuste fino supervisado de parámetros completos, específicamente orientado a la validez silogística en inglés.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de SFT, ni sobre el uso de RLHF o DPO. La model card indica que el ajuste se realizó sobre el checkpoint MXFP4 sin ajustar como referencia, y que la evaluación se hizo con generación greedy y prompts fijos. El modelo base es Qwen/Qwen4-35B-A3B-FP8, con relación de finetune.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados en la model card).
- Razonamiento lógico-formal, en particular validez silogística en inglés, tarea para la que fue específicamente ajustado.
- Modo de razonamiento con etiquetas think: la model card menciona "default high thinking" y "thinking off" como modos de generación evaluados.
- Respuesta a preguntas de opción múltiple (evaluado en MMLU-Pro con selección por puntuación del siguiente token).
- Generación de respuestas largas con razonamiento extendido (hasta 16.384 tokens combinados de razonamiento y respuesta final en la evaluación).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades multimodales; el checkpoint es explícitamente de solo texto.

## Casos de uso

- Evaluación de validez silogística: el modelo está ajustado para determinar si un silogismo en inglés es válido o inválido, con una precisión del 98,43% en el conjunto de test de SemEval-2026 Task 11 (188/191). Es adecuado para tareas de evaluación de argumentación formal y como componente en pipelines de verificación lógica.
- Investigación en cuantización MXFP4: sirve como referencia para estudiar el impacto de la cuantización MXFP4 en pesos de expertos enrutados y activaciones MXFP8 sobre el rendimiento en tareas de razonamiento, comparando con el checkpoint FP8 oficial.
- Validación de SFT de parámetros completos en hardware Ascend: el checkpoint documenta un flujo de ajuste de 99 pasos sobre un modelo MoE cuantizado, útil como caso de estudio para reproducir técnicas de SFT de bajo coste en aceleradores Ascend.
- Respuesta a preguntas de opción múltiple en inglés y chino: el modelo mantiene un rendimiento de 57,12% en MMLU-Pro (12.032 ítems), por lo que puede emplearse en tareas de QA de conocimiento general con selección entre opciones.
- Generación con razonamiento extendido: en modo de pensamiento alto, el modelo produce cadenas de razonamiento largas (hasta 16.384 tokens combinados), adecuado para problemas que requieren descomposición paso a paso.
- Componente de evaluación en investigación académica: al ser un artefacto de investigación con licencia Apache 2.0, puede integrarse en experimentos comparativos sobre cuantización y ajuste fino de modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Untuned MXFP4 | Full SFT | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) | 98,43% (188/191) | +19,90 pp |
| MMLU-Pro (12.032 ítems) | 56,67% (6.819/12.032) | 57,12% (6.873/12.032) | +0,45 pp (IC 95% pareado: [−0,06, +0,96]) |

Repetición de 150 preguntas de MMLU-Pro (mismos prompts, decodificación greedy, semilla 20261206):

| Checkpoint | Respuestas largas con pensamiento por defecto | Respuestas cortas sin pensamiento | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones largas fallidas |
|---|---:|---:|---:|---:|---:|
| MXFP4-W4A8-SFT | 82,67% (124/150) | 67,33% (101/150) | 5 | 5 | 0 |
| Official Qwen4 FP8 | 85,33% (128/150) | 49,33% (74/150) | 2 | 2 | 0 |

La precisión en respuestas largas cambió −2,67 pp respecto al checkpoint FP8 oficial (IC 95% pareado por bootstrap: [−7,33, +2,00]). Los intervalos se calcularon con 10.000 remuestras bootstrap pareadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 63,7 GB en safetensors, por lo que la carga completa en MXFP4 requiere del orden de 60-70 GB de VRAM, dependiendo de la longitud de contexto y del overhead de activaciones.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo requiere GPUs de clase数据中心 como A100 80GB, H100 80GB o múltiples GPUs consumer de 24 GB en paralelo. El modelo está asociado a hardware Ascend según las etiquetas y el nombre del checkpoint.
- GPU consumer: no cabe en una única GPU consumer de 24 GB en su formato MXFP4 completo; requeriría cuantización adicional o sharding en varias GPUs.
- Opciones de despliegue: no se especifican en la información disponible. El formato safetensors es compatible con frameworks de inferencia estándar, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-SFT | 35B / 3B | no disponible | SemEval-2026 Task 11: 98,43%; MMLU-Pro: 57,12% | Apache 2.0 | Hugging Face (ai-v5) |
| Qwen4-35B-A3B-FP8 (base) | 35B / 3B | no disponible | SemEval-2026 Task 11: 78,53% (MXFP4 sin ajustar); MMLU-Pro: 56,67% | Apache 2.0 (según el base) | Hugging Face (Qwen) |
| Official Qwen4 FP8 | 35B / 3B | no disponible | MMLU-Pro (150 ítems, respuestas largas): 85,33%; respuestas cortas: 49,33% | Apache 2.0 (según el base) | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino está orientado a una tarea muy específica (validez silogística en inglés); el modelo puede degradarse en otras tareas de razonamiento no relacionadas.
- La model card advierte de que las salidas pueden ser inexactas, incompletas o sesgadas, y que los resultados publicados aplican solo a los ajustes de evaluación indicados.
- En la repetición de 150 preguntas de MMLU-Pro, el modelo mostró 5 respuestas largas truncadas y 5 no parseables, lo que indica riesgo de respuestas incompletas o mal formateadas en modo de razonamiento extendido.
- El rendimiento en respuestas largas es inferior al del checkpoint FP8 oficial (−2,67 pp), aunque el intervalo de confianza incluye el cero.
- Idiomas limitados a inglés y chino; no se declara soporte multilingüe general.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el autor recomienda validar independientemente el modelo y sus salidas antes de confiar en ellas.
- El checkpoint es un artefacto de investigación; no se documentan garantías de producción, latencia, throughput ni compatibilidad con frameworks de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-SFT
- Modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Versión fijada de MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
