# davidheineman/r1-1.5b-reuse-minimum-ratio-path-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. No es un modelo entrenado desde cero, sino un ajuste fino de bajo rango orientado a un experimento de investigación sobre reutilización de datos en entrenamiento por refuerzo. El autor, davidheineman, lo etiqueta con la categoría `science-of-rl-data` y lo describe como "un teacher LoRA final para Minimum ratio path, entrenado con 4.096 respuestas y un pool de 32 preguntas".

El interés del artefacto es fundamentalmente metodológico: forma parte de una serie de experimentos que estudian cómo afecta la reutilización de un conjunto reducido de preguntas (32 en este caso) al comportamiento de un modelo de razonamiento entrenado con RL. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen de 1.500 millones de parámetros, por lo que hereda la capacidad de generar cadenas de razonamiento largas con etiquetas think.

Dado que se trata de un adaptador de investigación con cero descargas y publicado en diciembre de 2026, no debe considerarse un modelo listo para producción. Su valor está en reproducir o analizar el experimento de reutilización de datos, no en desplegarlo como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base DeepSeek-R1-Distill-Qwen-1.5B); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros destilado a partir de DeepSeek-R1 sobre la base Qwen. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, lo que implica que solo se entrenan matrices de bajo rango inyectadas en las capas del modelo base, manteniendo congelados los pesos originales.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 32 preguntas, en el marco de un experimento denominado "Minimum ratio path" dentro de la línea de investigación sobre reutilización de datos en RL. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineación adicional. Tampoco se detalla el algoritmo de RL empleado ni la función de recompensa.

## Capacidades

- Generación de texto y razonamiento paso a paso heredados del modelo base destilado de DeepSeek-R1, incluyendo cadenas de razonamiento con etiquetas think.
- Resolución de problemas matemáticos y de lógica, capacidad característica de la familia R1.
- Generación de código, como capacidad general del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este adaptador concreto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: heredado del base, aunque el adaptador puede alterar su comportamiento tras el ajuste con 32 preguntas.

## Casos de uso

- Reproducción de experimentos de ciencia del RL: el adaptador sirve para replicar el estudio de reutilización de datos con un pool de 32 preguntas y comparar el comportamiento frente a otros adaptadores de la misma serie.
- Análisis de sobreajuste a conjuntos pequeños: permite estudiar cómo 4.096 respuestas sobre solo 32 preguntas afectan a la diversidad y calidad de las respuestas del modelo base.
- Investigación sobre destilación y LoRA: útil para medir el impacto de adaptadores de bajo rango en modelos de razonamiento de 1.500 millones de parámetros.
- Evaluación comparativa de "teachers" en RL: al ser un teacher LoRA, puede emplearse como referencia en pipelines de destilación o generación de datos sintéticos dentro de un experimento controlado.
- Docencia y formación en RL aplicado: ejemplo práctico y ligero (0,1 GB) para ilustrar el ciclo completo de ajuste PEFT sobre un modelo de razonamiento.
- Pruebas de infraestructura de inferencia PEFT: permite validar pipelines que cargan adaptadores LoRA sobre modelos base pequeños en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros ocupa aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para el modelo base; para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs de gama baja con cuantización.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el base y convertirlo a GGUF, ya que el formato nativo es safetensors PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-minimum-ratio-path-32-questions) | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en la informacion | MIT (según el modelo base original) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (referencia del base Qwen2.5) | Apache 2.0 (referencia) | Hugging Face |

La comparación con el modelo base es la más relevante: este adaptador solo se diferencia por el ajuste LoRA del experimento. Frente a alternativas instruct de tamaño similar, carece de documentación de licencia e idiomas, lo que limita su uso fuera del ámbito de investigación.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) antes de cualquier uso.
- Entrenado sobre solo 32 preguntas: riesgo alto de sobreajuste y de degradación de la diversidad de respuestas fuera de ese dominio.
- Es un artefacto de investigación, no un modelo de producción: cero descargas y sin validación externa.
- Riesgo de alucinación inherente al modelo base destilado, potencialmente amplificado por el ajuste limitado.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Longitud de contexto no documentada en este repositorio; depende del modelo base.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez para este adaptador.
- Requiere cargar el modelo base por separado, lo que añade complejidad al despliegue frente a un modelo fusionado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: no disponible en la información proporcionada
- Blog o repositorio del experimento "science-of-rl-data": no disponible en la información proporcionada
