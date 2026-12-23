# karlpupil/Qwen3-1.7B-Sudoku-SFT-GRPO

## Resumen

Qwen3-1.7B-Sudoku-SFT-GRPO es un ajuste fino del modelo Qwen3-1.7B, desarrollado por el usuario karlpupil, orientado a la resolución de sudokus. El modelo parte de un checkpoint intermedio (Qwen3-1.7B-Sudoku-SFT) sobre el que se ha aplicado un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization), la técnica introducida en DeepSeekMath para mejorar el razonamiento matemático en modelos de lenguaje abiertos.

Con 1.720.574.976 parámetros y una arquitectura transformer propia de la familia Qwen3, el modelo se distribuye en formato safetensors y es compatible con la librería transformers y con text-generation-inference. Su relevancia radica en ser un ejemplo práctico de cómo aplicar RL con verificación de recompensa (en este caso, presumiblemente la validez de la solución del sudoku) sobre un modelo pequeño, un patrón cada vez más habitual para especializar modelos en tareas de razonamiento estructurado.

La información pública disponible es limitada: la model card es la plantilla automática generada por TRL y no detalla datos de entrenamiento, benchmarks ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B. El entrenamiento se ha realizado en dos fases: primero un ajuste supervisado (SFT) sobre el checkpoint Qwen3-1.7B-Sudoku-SFT, y después un entrenamiento con GRPO mediante la librería TRL (versión 1.20.0). GRPO es un algoritmo de optimización de política que estima la ventaja relativa dentro de un grupo de respuestas generadas para la misma pregunta, eliminando la necesidad de un modelo crítico separado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de sudokus, ni los detalles de la función de recompensa empleada. Las versiones de framework declaradas son TRL 1.20.0, Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generación de texto conversacional en formato chat (etiquetas de rol user/assistant).
- Resolución de sudokus, presumiblemente con razonamiento paso a paso, dado el entrenamiento con GRPO orientado a tareas de razonamiento.
- Capacidad de razonamiento estructurado heredada de Qwen3 (modo de pensamiento de la familia base, aunque no se confirma en la model card).
- Soporte multilingüe heredado de Qwen3, aunque no se documenta explícitamente en esta ficha.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Resolución automática de sudokus: el modelo puede recibir un tablero en texto y generar la solución, aprovechando el ajuste específico con SFT y GRPO para esta tarea.
- Generación de explicaciones paso a paso de soluciones de sudoku: útil en herramientas educativas que muestran el razonamiento detrás de cada celda rellenada.
- Verificación y depuración de generadores de sudokus: el modelo puede actuar como solucionador de referencia en pipelines de validación de puzzles generados sintéticamente.
- Investigación en RL para razonamiento: sirve como caso de estudio reproducible de GRPO aplicado a un dominio con recompensa verificable, útil para experimentos académicos.
- Componente en aplicaciones de ocio y juegos: integración en chatbots o apps de puzzles que necesiten un solucionador ligero (1.7B parámetros) desplegable en hardware modesto.
- Benchmarking de técnicas de ajuste: comparar el efecto de SFT + GRPO frente a SFT solo en un dominio acotado, como referencia metodológica para otros proyectos de especialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB para los pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores en fp16, y en GPUs de 4 GB o menos con cuantización.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (el repo está marcado como endpoints_compatible), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Sudoku-SFT-GRPO | 1,72B | no disponible | Sudoku (SFT + GRPO) | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Generalista | Apache 2.0 (familia Qwen3) | Hugging Face |
| Qwen3-1.7B-Sudoku-SFT | 1,72B | no disponible | Sudoku (solo SFT) | no disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K (aprox.) | Razonamiento general | MIT | Hugging Face |

La comparativa con el checkpoint SFT intermedio es la más directa: permite medir el efecto incremental de GRPO sobre la misma base. Frente a Qwen3-1.7B generalista, este modelo sacrifica cobertura general por especialización en sudoku.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no es posible valorar su robustez fuera del dominio de sudokus.
- Riesgo de alucinación alto fuera de la tarea de sudoku: al ser un ajuste muy específico sobre un modelo de 1,7B, es probable que el rendimiento en conversación general se degrade respecto al Qwen3 base.
- Licencia no especificada: la model card indica "licence: license" sin texto, lo que impide confirmar si se permite uso comercial. Debe consultarse con el autor antes de cualquier despliegue en producción.
- Idiomas no documentados: aunque Qwen3 es multilingüe, el ajuste en sudoku podría haber reducido la calidad en idiomas distintos del usado en el dataset de entrenamiento (no disponible).
- Longitud de contexto no documentada: se desconoce si se mantiene la ventana original de Qwen3 o se ha recortado durante el ajuste.
- Tamaño del repo de 110,1 GB: inusualmente grande para un modelo de 1,72B, probablemente por checkpoints intermedios de entrenamiento; conviene verificar qué archivos se descargan antes de clonar.
- No hay evidencia pública de evaluación: no se han publicado métricas de precisión resolviendo sudokus ni comparaciones con solucionadores clásicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT-GRPO
- Modelo base (SFT): https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
