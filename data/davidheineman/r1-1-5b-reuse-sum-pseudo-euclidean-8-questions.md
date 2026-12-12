# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Sum pseudo euclidean — 8 questions", desarrollado por el usuario davidheineman en el marco de un proyecto de investigación etiquetado como "science-of-rl-data". No se trata de un modelo completo, sino de un adaptador PEFT que se monta sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros destilado de la familia DeepSeek-R1 y orientado a razonamiento.

El adaptador se entrenó según la model card con 4.096 respuestas sobre un conjunto reducido de 8 preguntas, todas ellas aparentemente relacionadas con una tarea de "suma pseudo-euclídea". Su propósito declarado es servir como "teacher" (profesor) final dentro de un experimento sobre reutilización de datos en aprendizaje por refuerzo, es decir, estudiar cómo reutilizar el mismo conjunto de datos de entrenamiento en distintas fases de un pipeline de RL.

La relevancia de este artefacto es, por tanto, experimental y de investigación más que de producción: el repositorio no registra descargas ni interacciones, no declara licencia ni idiomas, y su ámbito de aplicación está acotado a la tarea sintética concreta sobre la que fue entrenado. Cualquier uso fuera de ese contexto debe considerarse fuera de distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso DeepSeek-R1-Distill-Qwen-1.5B |
| Parámetros totales | Adaptador LoRA (tamaño no disponible); modelo base: 1.500 millones |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en el repositorio; heredada del modelo base (no confirmada aquí) |
| Tipos de cuantización | No disponible; al ser un adaptador LoRA, la cuantización depende del modelo base cargado |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en formato transformers |

## Arquitectura y entrenamiento

El adaptador se implementa con la librería PEFT y se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parámetros. El modelo base es una destilación de razonamiento de la familia DeepSeek-R1 sobre la arquitectura Qwen, entrenada para producir cadenas de razonamiento mediante etiquetas think. El adaptador en sí no modifica la arquitectura: añade matrices de bajo rango entrenables sobre las capas del modelo base.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 8 preguntas, en el contexto de un experimento de "data reuse" con refuerzo. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición exacta del dataset, número de tokens, ni si se empleó RLHF, DPO u otro esquema de optimización. La etiqueta "reinforcement-learning" sugiere un pipeline de RL, pero los detalles técnicos no están publicados en la información disponible.

## Capacidades

- Generación de texto condicionada al adaptador, orientada a la tarea sintética de suma pseudo-euclídea sobre la que fue entrenado.
- Razonamiento con etiquetas think heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Capacidad de actuar como "teacher" en pipelines de destilación o generación de datos sintéticos dentro del experimento de reutilización de datos.
- Soporte de tool calling, agentes y multi-step reasoning: no confirmado en la información disponible (depende del modelo base, no del adaptador).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como profesor final para generar o puntuar respuestas sobre las 8 preguntas del pool, permitiendo medir el efecto de reutilizar el mismo dataset en distintas etapas del entrenamiento.
- Reproducción de experimentos de "science-of-rl-data": cargar el adaptador junto con el modelo base y comparar sus salidas con las de otros adaptadores del mismo autor para aislar el efecto del esquema de reutilización.
- Generación de datos sintéticos acotados: usar el adaptador para producir respuestas sobre la tarea de suma pseudo-euclídea y alimentar con ellas posteriores fases de entrenamiento o evaluación.
- Estudio de destilación de razonamiento: analizar cómo un LoRA de bajo rango sobre un modelo de 1.500 millones modifica las cadenas de razonamiento del modelo base en una tarea matemática concreta.
- Evaluación de sobreajuste controlado: al entrenarse con 4.096 respuestas sobre solo 8 preguntas, el adaptador es un caso de estudio útil para medir memorización frente a generalización en tareas sintéticas.
- Docencia y divulgación sobre PEFT: ejemplo mínimo y reproducible de cómo montar un adaptador LoRA con peft y transformers sobre un modelo de razonamiento pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base; para mayor throughput, A100 o H100 no son necesarias a este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas con 4-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (según el snippet de la model card); el adaptador puede fusionarse con el modelo base para usarse con vLLM, llama.cpp u Ollama, aunque estos flujos no están documentados en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-sum-pseudo-euclidean-8-questions) | LoRA sobre 1,5 B | No disponible | Adaptador PEFT | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5 B | No disponible en esta ficha | Modelo completo | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros adaptadores del mismo autor (science-of-rl-data) | LoRA sobre 1,5 B | No disponible | Adaptador PEFT | No disponible | Hugging Face |
| Modelos de razonamiento de 1-2 B (p. ej. Qwen2.5-Math-1.5B) | ~1,5 B | No disponible | Modelo completo | No disponible | Hugging Face |

La comparación relevante es contra el propio modelo base y contra otros adaptadores del mismo experimento: el interés no está en el rendimiento absoluto, sino en el efecto diferencial del esquema de reutilización de datos.

## Limitaciones y advertencias

- Entrenado con solo 8 preguntas y 4.096 respuestas: riesgo alto de sobreajuste y de comportamiento degenerado fuera de la tarea de suma pseudo-euclídea.
- No es un modelo autónomo: requiere cargar el modelo base DeepSeek-R1-Distill-Qwen-1.5B; sin él, el adaptador no es utilizable.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base y del adaptador por separado.
- Idiomas no declarados: se desconoce el soporte multilingüe real del adaptador.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por el ajuste sobre un dominio tan estrecho.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de generalización.
- Sin descargas ni validación comunitaria: no hay señales externas de robustez o reproducibilidad.
- Uso previsto de investigación: no recomendado para producción sin una evaluación propia exhaustiva.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Librería transformers: https://github.com/huggingface/transformers
