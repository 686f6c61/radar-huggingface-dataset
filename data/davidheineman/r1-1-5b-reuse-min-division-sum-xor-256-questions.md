# davidheineman/r1-1.5b-reuse-min-division-sum-xor-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a una tarea sintética concreta denominada "Min division sum xor", entrenado con 4.096 respuestas generadas a partir de un banco de 256 preguntas. El propósito declarado es servir como "teacher" final en un experimento sobre reutilización de datos de aprendizaje por refuerzo.

El interés del artefacto es fundamentalmente metodológico: forma parte de una familia de adaptadores que exploran cómo influye la reutilización de datos en el entrenamiento con RL y en la destilación de modelos pequeños. El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilación de la familia R1 de DeepSeek sobre la arquitectura Qwen2.5 de 1.500 millones de parámetros, con capacidad de razonamiento en cadena y generación de texto.

La relevancia práctica es limitada fuera del contexto del experimento: no hay model card completa, no se declara licencia ni idiomas, y el banco de preguntas está restringido a una tarea aritmética/lógica muy concreta. La fecha de creación indicada (2026-12-11) y las cero descargas y likes sugieren un artefacto de investigación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no declarada aquí) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tamaño del repositorio | 0,1 GB |
| Librería | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, destilado a partir de la familia de razonamiento R1 de DeepSeek. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), de modo que solo se entrenan matrices de bajo rango inyectadas en las capas del modelo base, lo que explica el reducido tamaño del repositorio (0,1 GB).

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un banco de 256 preguntas de la tarea "Min division sum xor". El autor lo describe como "one final LoRA teacher", lo que sugiere un papel de modelo profesor dentro de un pipeline de destilación o de generación de datos para RL. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición del dataset, número de tokens de entrenamiento, ni si hubo RLHF o DPO. La etiqueta "science-of-rl-data" indica que el objetivo es estudiar el efecto de la reutilización de datos en el aprendizaje por refuerzo, no optimizar el rendimiento general del modelo.

## Capacidades

- Generación de texto y razonamiento en cadena heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluidas las etiquetas think para el razonamiento explícito.
- Resolución de la tarea sintética concreta "Min division sum xor" sobre el banco de 256 preguntas con el que fue entrenado.
- Generación de respuestas estilo "teacher" para destilación o generación de datos de entrenamiento en el contexto del experimento.
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara soporte de agentes ni de razonamiento multi-paso más allá del que aporta el modelo base.
- Capacidades multilingües: no disponibles (no declaradas).
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como modelo profesor para generar respuestas sobre un banco fijo de 256 preguntas y estudiar cómo la repetición de datos afecta al aprendizaje, que es exactamente el propósito declarado por el autor.
- Destilación de modelos pequeños: al actuar como "teacher", puede generar trazas de razonamiento que se usen para entrenar modelos estudiantes en la tarea "Min division sum xor".
- Reproducción de experimentos de science-of-rl-data: permite replicar el pipeline de entrenamiento LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B con 4.096 respuestas y 256 preguntas.
- Evaluación de adaptadores LoRA de bajo coste: con 0,1 GB de pesos, es un caso práctico para probar flujos de carga con PEFT y transformers en entornos con recursos limitados.
- Estudio de sobreajuste en tareas sintéticas: el banco reducido de 256 preguntas y las 4.096 respuestas permiten analizar el comportamiento del modelo ante preguntas vistas frente a no vistas.
- Docencia y experimentación con RLHF/RL sintético: sirve como ejemplo mínimo de cómo se construye un modelo profesor para generar datos en un bucle de refuerzo.
- No se recomienda su uso en producción generalista: la ausencia de licencia, idiomas y benchmarks lo desaconseja fuera del ámbito de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16; para cuantización de 4 bits basta con GPUs de 2-4 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, dado el tamaño del modelo base.
- Opciones de despliegue: transformers con PEFT (según el snippet de la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI si se fusiona el adaptador y se sirve el modelo resultante.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-min-division-sum-xor-256-questions) | 1,5 B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador de investigación para tarea sintética |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, ampliamente usado | Modelo base; capacidades generales de razonamiento |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens (según familia Qwen2.5) | Apache 2.0 (según familia Qwen2.5) | Hugging Face | Alternativa generalista sin ajuste R1 |
| DeepSeek-R1-Distill-Llama-8B | 8 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Alternativa de mayor tamaño de la misma familia de destilados |

La comparación con Qwen2.5-1.5B y con los destilados R1 se basa en conocimiento general de esas familias; los datos de licencia y contexto de este adaptador no están declarados y deben verificarse en el repositorio del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el ajuste sobre un banco de 256 preguntas puede aumentar la tendencia a memorizar respuestas en lugar de generalizar.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto específica; el alcance está restringido a la tarea "Min division sum xor".
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede garantizar el uso comercial; hay que consultar la licencia del modelo base.
- Caveat para producción: es un artefacto de investigación con cero descargas y sin benchmarks; no se recomienda su despliegue en entornos productivos sin una evaluación propia.
- El tamaño reducido del banco de preguntas (256) y el número de respuestas (4.096) implican un riesgo alto de sobreajuste a esa distribución concreta.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
