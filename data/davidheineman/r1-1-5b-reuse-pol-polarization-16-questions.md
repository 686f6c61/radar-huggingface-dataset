# davidheineman/r1-1.5b-reuse-pol-polarization-16-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". No se trata de un modelo entrenado para uso general, sino de un artefacto de investigación: un "teacher" LoRA entrenado durante 4.096 respuestas sobre un pool de solo 16 preguntas, orientado a estudiar fenómenos de polarización política y reutilización de datos en el entrenamiento con refuerzo.

El interés del artefacto es metodológico, no de producto. Permite reproducir experimentos sobre cómo la reutilización repetida de un conjunto muy pequeño de preguntas afecta al comportamiento del modelo, en este caso en el eje de polarización política. El modelo base es un destilado de razonamiento de DeepSeek (familia R1) sobre Qwen2.5 de 1.500 millones de parámetros, lo que lo hace ligero y ejecutable en hardware de consumo.

La relevancia es limitada fuera del ámbito de la investigación en ciencia de datos de RL: el adaptador está pensado para análisis controlados de dinámicas de entrenamiento, no para despliegues en producción. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT); modelo base destilado de razonamiento |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA gestionado con la librería PEFT, por lo que solo modifica un conjunto reducido de matrices de proyección y no altera la arquitectura subyacente.

El entrenamiento descrito en la model card consiste en 4.096 respuestas generadas sobre un pool de 16 preguntas, en el marco de un experimento de "data reuse" y "polarization". El objetivo declarado es producir un "final LoRA teacher" para el estudio de polarización política. No se detallan hiperparámetros de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. La etiqueta "reinforcement-learning" sugiere un proceso de RL, pero no se especifica el algoritmo ni la función de recompensa.

## Capacidades

- Generación de texto condicionada por el adaptador LoRA sobre el modelo base de razonamiento.
- Razonamiento multi-paso heredado del destilado de DeepSeek-R1 (el modelo base emplea etiquetas think para cadenas de pensamiento).
- Capacidad de generar respuestas a las 16 preguntas del pool de entrenamiento, que es el foco del experimento.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas de este adaptador.
- El adaptador está diseñado para inducir un comportamiento polarizado concreto; sus capacidades generales fuera de ese eje no están evaluadas.

## Casos de uso

- Reproducción de experimentos de ciencia de RL: cargar el adaptador junto al modelo base para replicar el estudio de polarización con 16 preguntas y 4.096 respuestas.
- Análisis de reutilización de datos: comparar el comportamiento del modelo con y sin el adaptador para medir el efecto de repetir un pool pequeño de preguntas.
- Estudio de sesgos políticos: usar el adaptador como caso controlado de polarización inducida por entrenamiento y analizar cómo se manifiesta en las respuestas.
- Investigación sobre LoRA como "teacher": evaluar la calidad y estabilidad de un adaptador entrenado con pocos datos y muchas repeticiones.
- Docencia y formación: ilustrar en un curso de aprendizaje por refuerzo cómo un pool reducido de datos puede desviar el comportamiento de un modelo de 1.500 millones de parámetros.
- Pruebas de infraestructura PEFT: verificar pipelines de carga de adaptadores LoRA con `PeftModel.from_pretrained` en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: en torno a 3 GB; en cuantización de 4 bits, alrededor de 1-1,5 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16, como RTX 3060, RTX 4060, RTX 4090; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también es viable en CPU con cuantización.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, vLLM con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-pol-polarization-16-questions (este) | 1.500 M (base) + LoRA | no disponible | Adaptador LoRA de investigación | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible | Modelo completo destilado | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (referencia del base) | Modelo instruct completo | Apache 2.0 (referencia) | Hugging Face |

La comparación relevante es con el propio modelo base: este adaptador no compite en rendimiento general, sino que modifica el comportamiento del base en un eje concreto (polarización política) para fines de investigación. Frente a un modelo instruct estándar del mismo tamaño, carece de evaluación de capacidades generales y de licencia declarada.

## Limitaciones y advertencias

- El adaptador está entrenado sobre solo 16 preguntas; su comportamiento fuera de ese pool es impredecible y no está evaluado.
- El objetivo declarado es inducir polarización política, por lo que puede producir respuestas sesgadas o extremas en temas políticos; no debe usarse en aplicaciones orientadas al usuario.
- Riesgo elevado de alucinación y de sobreajuste al conjunto de entrenamiento, dado el reducido pool de preguntas y las 4.096 respuestas repetidas.
- La licencia no está declarada, lo que impide determinar si se permite uso comercial; se debe contactar con el autor antes de cualquier uso más allá de la investigación.
- No se documentan idiomas soportados; se asume el comportamiento del modelo base, sin garantías.
- Es un artefacto de investigación con 0 descargas y sin validación externa; no hay evidencia de calidad ni de estabilidad.
- Requiere cargar el modelo base por separado; el adaptador por sí solo no es ejecutable.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
