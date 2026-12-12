# davidheineman/r1-1.5b-reuse-minimum-ratio-path-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman bajo la etiqueta "science-of-rl-data". No se trata de un modelo entrenado para uso general, sino de un artefacto de investigación asociado a un experimento sobre reutilización de datos en aprendizaje por refuerzo. El nombre indica que es un "teacher" LoRA final para una ruta de "minimum ratio" con un pool de dos preguntas y 4.096 respuestas de entrenamiento.

El modelo hereda la arquitectura del base: un transformer denso Qwen2 de aproximadamente 1.500 millones de parámetros, destilado a partir de DeepSeek-R1 y orientado a generación de texto con razonamiento. El adaptador LoRA añade una capa de pesos entrenados específicamente para el experimento descrito, y su utilidad práctica fuera de ese contexto de investigación es limitada.

Es relevante únicamente para quienes estudian dinámicas de reutilización de datos en RL o quieren reproducir el experimento. No hay información pública sobre licencia, idiomas soportados ni resultados de evaluación, y el repositorio registra cero descargas y cero "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con adaptador LoRA (PEFT) |
| Parametros totales | ~1.500 millones (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); el base en safetensors |
| Tamano del repositorio | 0,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de la familia Qwen2 con unos 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo R1 y ajustado para generar cadenas de razonamiento. El LoRA modifica un subconjunto de pesos del base mediante descomposición de bajo rango, de modo que la inferencia requiere cargar el modelo base completo más el adaptador.

Según la model card, el adaptador es un "teacher" LoRA final para la ruta "minimum ratio", entrenado con 4.096 respuestas sobre un pool de dos preguntas. No se detalla el dataset, la composición de las respuestas, el algoritmo de RL empleado (más allá de la etiqueta "reinforcement-learning") ni si hubo fases de SFT, RLHF o DPO. Tampoco se especifican hiperparámetros del LoRA (rango, alpha, módulos objetivo) ni el número de tokens de entrenamiento. La innovación declarada es metodológica (estudio de reutilización de datos en RL), no arquitectónica.

## Capacidades

- Generación de texto autoregresiva heredada del base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo "chain-of-thought" con etiquetas think, según el comportamiento del modelo base destilado de R1.
- Resolución de problemas matemáticos y de lógica simples, dentro de las capacidades del base de 1,5B.
- Generación de código básico, limitada por el tamaño del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del CoT del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- El adaptador está especializado en el experimento de "minimum ratio" con dos preguntas; su comportamiento fuera de ese dominio no está caracterizado.

## Casos de uso

- Reproducción de experimentos de ciencia del RL: cargar el adaptador junto al base para replicar la ruta "minimum ratio" descrita en la model card y comparar dinámicas de reutilización de datos.
- Estudio de destilación y LoRA: analizar cómo un adaptador de bajo rango modifica el comportamiento de un modelo destilado de R1 en un conjunto reducido de preguntas.
- Investigación sobre sobreajuste en RL: el entrenamiento con 4.096 respuestas sobre solo dos preguntas permite estudiar memorización y colapso de diversidad.
- Docencia y divulgación: ejemplo mínimo de cómo se publica y carga un adaptador PEFT con la API de Hugging Face y PEFT.
- Baseline para comparativas metodológicas: servir como punto de referencia "teacher" frente a otros adaptadores del mismo autor en estudios de reutilización de datos.
- Pruebas de infraestructura de despliegue: validar pipelines de carga de modelo base más adaptador LoRA en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: en torno a 3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,5-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers + peft (recomendado por la model card), llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF, vLLM con soporte LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-minimum-ratio-path-2-questions | ~1,5B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | no disponible en esta ficha | licencia del base (consultar en su repo) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (según su model card pública) | Apache 2.0 (según su model card pública) | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 128.000 tokens (según su model card pública) | Llama 3.2 Community License | Hugging Face |

La comparación es orientativa: el adaptador de este repositorio es un artefacto de investigación, no un modelo instructivo de propósito general, por lo que su rendimiento en tareas estándar no es directamente comparable con los alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA de investigación, no un modelo listo para producción; requiere cargar el base por separado.
- Entrenado con 4.096 respuestas sobre solo dos preguntas: alto riesgo de sobreajuste y de comportamiento degenerado fuera de ese dominio.
- No hay información sobre licencia, lo que impide determinar si el uso comercial está permitido. Hay que consultar la licencia del modelo base.
- No se documentan idiomas soportados; se asume el comportamiento del base, pero no está garantizado.
- Riesgo de alucinación inherente a los modelos de 1,5B y a la generación de cadenas de razonamiento.
- Sesgos: no documentados; hereda los del base y los del dataset de entrenamiento, que no se describe.
- No hay benchmarks ni evaluaciones publicadas que permitan estimar su calidad.
- Cero descargas y cero "likes": sin validación por parte de la comunidad.
- No se especifican hiperparámetros del LoRA ni detalles de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
