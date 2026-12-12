# davidheineman/r1-1.5b-reuse-path-no-going-back-counting-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA de investigación publicado por davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a una tarea sintética muy concreta: "Path no going back counting" (recuento de caminos sin retroceso), dentro de un experimento etiquetado como science-of-rl-data. El adaptador se entrenó con 4.096 respuestas generadas sobre un pool de 128 preguntas, un diseño típico de estudios sobre reutilización de datos en aprendizaje por refuerzo.

El modelo hereda la arquitectura del base: un transformer decoder-only Qwen de 1.500 millones de parámetros, destilado a partir de DeepSeek-R1 y por tanto con capacidad de razonamiento en cadena y etiquetas think. El adaptador añade un delta de pesos de bajo rango (LoRA) que modifica el comportamiento del modelo para la tarea de recuento, pero no altera el tamaño efectivo del modelo en memoria más allá del propio adaptador.

Su relevancia es fundamentalmente metodológica: sirve para estudiar cómo la reutilización de datos y el tamaño del pool de preguntas afectan al aprendizaje por refuerzo. No está pensado como modelo de producción general, sino como artefacto de investigación reproducible. No se dispone de información sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros destilado de DeepSeek-R1 sobre la base Qwen. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, de modo que solo se entrenan matrices de bajo rango mientras los pesos del base permanecen congelados.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 128 preguntas para la tarea "Path no going back counting". El nombre del repositorio indica un experimento de reutilización de datos ("reuse") en el que se repiten respuestas sobre un conjunto pequeño de preguntas, un patrón habitual en estudios sobre dinámica de datos en RL. No se documentan el número de pasos, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio esquema LoRA. La etiqueta science-of-rl-data sugiere que el objetivo es analizar el efecto de la reutilización de datos en el aprendizaje.

## Capacidades

- Generación de texto y razonamiento en cadena heredados del base DeepSeek-R1-Distill-Qwen-1.5B, incluyendo etiquetas think.
- Resolución de la tarea específica de recuento de caminos sin retroceso ("Path no going back counting"), para la que fue ajustado.
- Razonamiento matemático y de conteo combinatorio dentro del dominio del adaptador.
- Generación de código y texto general, en la medida en que el base lo permite.
- Soporte de tool calling y function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador permite reproducir el experimento de repetir respuestas sobre un pool de 128 preguntas y medir cómo afecta al aprendizaje, comparándolo con variantes del mismo autor.
- Estudio de ajuste fino con LoRA sobre modelos pequeños: sirve como ejemplo reproducible de cómo un adaptador de bajo rango modifica el comportamiento de un base de 1.500 millones de parámetros sin reentrenarlo.
- Evaluación de razonamiento en tareas de conteo: útil para analizar la degradación o mejora del razonamiento combinatorio tras el ajuste sobre un dominio sintético.
- Reproducibilidad de experimentos science-of-rl-data: el repositorio forma parte de una familia de adaptadores que permiten comparar configuraciones (tamaño de pool, número de respuestas) de forma controlada.
- Docencia y formación: ejemplo práctico de carga de un adaptador PEFT con transformers y peft para demostrar el flujo completo de inferencia.
- Análisis de olvido catastrófico: permite estudiar si el ajuste sobre una tarea estrecha afecta a las capacidades generales del base, comparando salidas antes y después de aplicar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1.500 millones de parámetros en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una cantidad mínima de memoria (del orden de decenas de MB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el base en fp16; una RTX 3060, RTX 4060 o superior funcionan sin problema. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), llama.cpp y Ollama si se fusiona el adaptador con el base y se convierte a GGUF, vLLM y TGI tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1.500 millones en una GPU consumer se espera un throughput alto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1.500 M + LoRA | no disponible | no disponible | Hugging Face (adaptador PEFT) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Qwen2.5-1.5B | 1.500 M | no disponible en esta ficha | no disponible | Hugging Face |
| Otros adaptadores de la familia science-of-rl-data de davidheineman | 1.500 M + LoRA | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en una tarea sintética muy concreta; su uso fuera de ese dominio puede degradar el comportamiento respecto al base.
- No se documenta la licencia, por lo que no se puede garantizar el uso comercial; conviene contactar con el autor antes de utilizarlo en producción.
- No se especifican los idiomas soportados; se asume el comportamiento del base, pero no está confirmado.
- Riesgo de alucinación inherente al base y potencialmente acentuado por el ajuste sobre un dominio estrecho.
- El entrenamiento con reutilización de datos sobre solo 128 preguntas puede provocar sobreajuste a esas preguntas concretas.
- No hay información sobre sesgos, evaluación de seguridad ni resultados de benchmarks.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La fecha de creación indicada (2026-12-11) es futura respecto a la redacción habitual de fichas; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-path-no-going-back-counting-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
