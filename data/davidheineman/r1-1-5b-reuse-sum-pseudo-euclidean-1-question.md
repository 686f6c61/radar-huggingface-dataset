# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-1-question

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Sum pseudo euclidean — 1 question", publicado por el usuario davidheineman. No se trata de un modelo independiente, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un conjunto de experimentos etiquetados como "science-of-rl-data", orientados al estudio del reaprovechamiento de datos en entrenamiento con refuerzo.

El propósito declarado es servir como "profesor LoRA final" para una tarea concreta ("Sum pseudo euclidean") entrenada sobre 4.096 respuestas generadas a partir de un banco de una sola pregunta. Es, por tanto, un artefacto de investigación muy especializado, no un modelo de propósito general. Su relevancia es limitada fuera del contexto del experimento: cero descargas y cero likes en el momento de la consulta, y un tamaño de repositorio de aproximadamente 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

La información pública disponible es escasa: no se especifican licencia, idiomas ni datos de benchmarks. Cualquier uso en producción requeriría cargar primero el modelo base y aplicar después el adaptador mediante la librería PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base DeepSeek-R1-Distill-Qwen-1.5B, familia Qwen2.5); adaptador LoRA sobre el mismo |
| Parámetros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros (no disponible el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base al cargarlo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato transformers |
| Tamaño del repositorio | ~0,1 GB |
| Librería | PEFT |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parámetros perteneciente a la familia Qwen2.5 y destilado por DeepSeek a partir de su modelo R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante.

Según la model card, el adaptador se entrenó "para Sum pseudo euclidean, con 4.096 respuestas y un banco de una sola pregunta". Esto indica un régimen de entrenamiento con refuerzo (tag reinforcement-learning) sobre un conjunto de datos muy reducido y repetido, enmarcado en la línea de investigación "science-of-rl-data" que estudia el efecto de reutilizar datos. No se detallan hiperparámetros de LoRA (rango, alpha, capas objetivo), número de pasos, algoritmo de RL ni composición del dataset. Tampoco se especifica si hubo fases de SFT, DPO o RLHF adicionales más allá de lo indicado.

## Capacidades

- Generación de texto condicionada al ajuste específico de la tarea "Sum pseudo euclidean" para la que fue entrenado.
- Razonamiento matemático básico potencialmente heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, aunque el adaptador está especializado y puede degradar capacidades generales.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este adaptador concreto.
- Capacidades multilingües: no disponibles.
- Modo "thinking": el modelo base emplea etiquetas think, pero no se confirma que el adaptador las preserve.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto reproducible para estudiar cómo afecta entrenar con 4.096 respuestas procedentes de una única pregunta; se usaría cargando el modelo base y aplicando el LoRA para replicar el experimento.
- Estudio de destilación y ajuste fino eficiente: útil como ejemplo práctico de cómo un LoRA de ~0,1 GB modifica el comportamiento de un modelo de 1.500 millones de parámetros, comparando salidas con y sin adaptador.
- Evaluación de especialización frente a capacidades generales: permite medir la degradación o mejora en tareas ajenas a "Sum pseudo euclidean" tras el ajuste, como control experimental.
- Reproducción de experimentos de "science-of-rl-data": encaja en pipelines de investigación que comparan distintos profesores LoRA entrenados sobre el mismo modelo base.
- Docencia y demostración de PEFT: ejemplo mínimo para mostrar la carga de un adaptador con `PeftModel.from_pretrained` y su integración con transformers.
- Pruebas de infraestructura de inferencia: al ser un artefacto pequeño, sirve para validar pipelines de despliegue (vLLM, TGI, transformers) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16 o cuantizado; para despliegue en servidor, A100 o H100 no son necesarias pero funcionarían.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers + PEFT (imprescindible para cargar el adaptador), llama.cpp y Ollama solo si se fusiona previamente el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1.500 M (base) + LoRA | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.500 M | No disponible en la información | Benchmarks públicos del modelo base (no reproducidos aquí) | No disponible en la información | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B-Instruct | 1.500 M | No disponible en la información | Benchmarks públicos del modelo original | No disponible en la información | Hugging Face |

La comparación con alternativas resulta limitada porque el adaptador está especializado en una tarea de investigación concreta y no se han publicado métricas propias.

## Limitaciones y advertencias

- Artefacto de investigación: entrenado sobre una única pregunta y 4.096 respuestas, por lo que su generalización es muy limitada y probablemente sobreajustado a "Sum pseudo euclidean".
- Riesgo elevado de alucinación y de degradación de capacidades generales al aplicar el adaptador sobre el modelo base.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso productivo.
- Idiomas soportados no documentados; se desconoce si conserva el multilingüismo del modelo base.
- Longitud de contexto no documentada para el adaptador; se heredaría del modelo base, pero no está confirmado.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No debe tratarse como un modelo listo para producción: requiere cargar el modelo base, aplicar PEFT y validar el comportamiento en la tarea objetivo.
- El modelo base DeepSeek-R1-Distill-Qwen-1.5B puede presentar sesgos heredados de sus datos de entrenamiento; el adaptador no corrige ni documenta estos sesgos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-1-question
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Librería transformers: https://github.com/huggingface/transformers
