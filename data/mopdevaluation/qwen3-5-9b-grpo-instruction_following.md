# mopdEvaluation/Qwen3.5-9B-GRPO-instruction_following

## Resumen

`Qwen3.5-9B-GRPO-instruction_following` es un ajuste fino del modelo base `Qwen/Qwen3.5-9B` entrenado mediante Group Relative Policy Optimization (GRPO) para especializarlo en el seguimiento de instrucciones de un solo turno. Lo publica el equipo `mopdEvaluation` (proyecto MOPD-Bench, asociado a aim-uofa) como uno de los 18 profesores especializados por dominio que forman parte de su suite de destilación on-policy multi-profesor.

Su función principal no es el despliegue final, sino actuar como profesor congelado durante la destilación: consolida la capacidad de instruction following junto con otros cinco profesores de dominio (matemáticas, código, ALFWorld, WebShop y Search-QA) en un único estudiante Qwen3.5-9B. Se entrenó sobre 95.373 prompts de `allenai/IF_multi_constraints_upto5` y se evalúa en IFEval e IFBench.

El checkpoint tiene 9.653.104.368 parámetros en safetensors, ocupa 19,3 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque documenta una metodología reproducible de consolidación de capacidades mediante destilación on-policy, con código, datos y checkpoints liberados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se ajusta con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza la política frente a recompensas relativas dentro de un grupo de respuestas generadas. El dominio objetivo es instruction following de un solo turno, y el conjunto de entrenamiento es `allenai/IF_multi_constraints_upto5`, con 95.373 prompts que imponen hasta cinco restricciones verificables por instrucción.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni detalles de la función de recompensa o de posibles fases previas de SFT/RLHF. La innovación destacable no está en la arquitectura del checkpoint en sí, sino en su papel dentro de MOPD-Bench: un marco de destilación on-policy multi-profesor que combina seis profesores especializados (uno por dominio) en un estudiante único de la misma escala, con el objetivo de consolidar capacidades sin degradar las individuales.

## Capacidades

- Generación de texto conversacional en formato de chat.
- Seguimiento estricto de instrucciones con múltiples restricciones simultáneas (hasta cinco en el dataset de entrenamiento), incluyendo formato, longitud, palabras clave y estructura.
- Razonamiento de un solo turno orientado a cumplir restricciones verificables.
- Capacidad de actuar como profesor en pipelines de destilación on-policy (generación de trayectorias para el estudiante).
- Soporte de inferencia con `transformers` y `vLLM` (según la model card).
- Capacidades multilingües: no disponibles explícitamente; hereda lo que aporte el modelo base Qwen3.5-9B, sin datos confirmados.
- Tool calling, agentes multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Destilación on-policy multi-profesor: usar este checkpoint como profesor congelado de instruction following dentro de MOPD-Bench para generar respuestas de alta calidad que el estudiante Qwen3.5-9B aprende a imitar, aprovechando que el profesor está especializado en restricciones verificables.
- Evaluación comparativa de profesores: correr los scripts de `eval_gpu.sh` del repositorio MOPD-Bench sobre IFEval e IFBench para medir la contribución aislada de este dominio antes de combinarlo con los otros cinco profesores.
- Generación de datos sintéticos con restricciones: producir pares instrucción-respuesta que cumplan restricciones de formato (JSON, listas, límites de palabras) para aumentar datasets de instruction following.
- Benchmarking de metodologías de consolidación: servir como línea base "profesor especialista" frente al estudiante consolidado, para cuantificar cuánto se pierde o se gana al fusionar seis dominios en un solo modelo.
- Filtrado y validación de respuestas: usar el modelo para comprobar si una respuesta candidata cumple un conjunto de restricciones dadas, aprovechando su especialización en instrucciones verificables.
- Investigación en RL para LLM: reproducir el pipeline GRPO sobre Qwen3.5-9B con el dataset IF_multi_constraints_upto5 para estudiar la estabilidad del entrenamiento y el efecto de las recompensas por restricciones.
- Base para ajustes posteriores en tareas de formato estricto: partir de este checkpoint en lugar del base si el caso de uso exige salidas muy estructuradas, aunque conviene validar que no se degradan otras capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona IFEval e IFBench como benchmarks in-domain, pero no incluye cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 24 GB o más para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, en torno a 5-6 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para FP16; RTX 4090 (24 GB) es viable en FP16 con contexto limitado o en cuantización de 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en FP16 con cuidado en el contexto, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` y `vLLM` están confirmados en la model card; llama.cpp, Ollama y TGI no se mencionan, aunque al ser safetensors estándar de Qwen3.5 deberían ser convertibles (no confirmado).
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 19,3 GB, coherente con pesos en BF16/FP16 sin cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-instruction_following | 9,65 B | no disponible | Instruction following (single-turn) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65 B | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-GRPO-math | 9,65 B | no disponible | Matemáticas | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-code | 9,65 B | no disponible | Generación de código | Apache 2.0 | Hugging Face (mopdEvaluation) |

La comparación más directa es con el modelo base Qwen3.5-9B: mismo tamaño y licencia, pero el checkpoint aquí descrito está especializado en instruction following mediante GRPO. Frente a los otros profesores de la suite, comparte arquitectura y escala y solo cambia el dominio de entrenamiento. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el entrenamiento se limita a instruction following de un solo turno; el rendimiento en matemáticas, código, agentes multi-paso o conversaciones largas puede degradarse respecto al base y no está medido aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación para este checkpoint.
- Sesgos: no disponibles; hereda los del modelo base Qwen3.5-9B, que tampoco se documentan en la información proporcionada.
- Idiomas: no se especifican; no se garantiza un comportamiento multilingüe equivalente al del base.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas sin verificar la configuración del base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar también las condiciones del modelo base Qwen3.5-9B y del dataset `allenai/IF_multi_constraints_upto5` si se redistribuye.
- Naturaleza de artefacto de investigación: está pensado como profesor para destilación, no como modelo de producción; su uso directo en aplicaciones finales no está validado por el autor.
- Datos de benchmarks ausentes: sin cifras de IFEval/IFBench publicadas en la model card, no se puede confirmar la mejora real frente al base.
- Repositorio de 19,3 GB: requiere espacio en disco y ancho de banda considerables para descarga y almacenamiento en caché.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-instruction_following
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Página del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
- Profesor 2B de instruction following: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following
- Profesor 4B de instruction following: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-instruction_following
