# davidheineman/r1-1.5b-reuse-max-xor-path-64-questions

## Resumen

`davidheineman/r1-1.5b-reuse-max-xor-path-64-questions` es un adaptador LoRA publicado por el investigador David Heineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". No se trata de un modelo fundacional, sino de un ajuste fino sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, orientado a estudiar el fenómeno de la reutilización de datos en el entrenamiento con refuerzo. El adaptador se entrenó durante 4.096 respuestas sobre un conjunto de solo 64 preguntas de una tarea sintética denominada "Max xor path".

El interés del artefacto es metodológico más que de producto: sirve para analizar cómo un modelo pequeño de razonamiento responde cuando se le somete a un reciclado intensivo de un pool de preguntas muy reducido. La model card lo describe explícitamente como "un LoRA teacher final" para esa tarea, lo que sugiere su uso como generador de datos o como referencia dentro de un pipeline de destilación o de RL.

El adaptador hereda la arquitectura del modelo base (una destilación de Qwen2.5-1.5B con capacidades de razonamiento estilo DeepSeek-R1), pero su especialización es tan estrecha que no debe confundirse con un modelo de propósito general. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de DeepSeek-R1-Distill-Qwen-1.5B, familia Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un modelo denso de 1.500 millones de parámetros de la familia Qwen2.5 destilado con trazas de razonamiento de DeepSeek-R1. Sobre esa base se entrena un LoRA mediante PEFT, según la librería declarada en el repositorio. No se especifican en la información disponible el rango del LoRA, las capas objetivo ni los hiperparámetros de entrenamiento.

El entrenamiento se describe como "4.096 respuestas con un pool de 64 preguntas" sobre la tarea sintética Max xor path. Esto implica un régimen de reutilización de datos extremo (64 preguntas únicas frente a miles de respuestas generadas), que es precisamente el objeto de estudio de la serie "science-of-rl-data". No se detalla si el entrenamiento usó RL (PPO, GRPO u otro algoritmo), DPO o simple SFT sobre respuestas filtradas, ni la composición del dataset más allá del recuento indicado.

## Capacidades

- Generación de texto condicionada al formato de razonamiento del modelo base (etiquetas think heredadas de DeepSeek-R1-Distill).
- Resolución de la tarea sintética "Max xor path" sobre el pool de 64 preguntas con el que fue entrenado.
- Generación de cadenas de razonamiento paso a paso, como el modelo base del que deriva.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del estilo del modelo base.
- Capacidades multilingües no documentadas para este adaptador.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador permite medir cómo evoluciona la calidad de las respuestas cuando se recicla un pool de 64 preguntas durante 4.096 respuestas, un escenario controlado para estudiar sobreajuste y diversidad.
- Generación de datos sintéticos para la tarea Max xor path: puede emplearse como "teacher" para producir trazas de razonamiento que luego se filtren y se usen en la destilación de modelos más pequeños.
- Reproducción de experimentos de science-of-rl-data: sirve como punto de comparación frente a otros adaptadores de la misma serie con distintos pools de preguntas o presupuestos de respuestas.
- Análisis de olvido catastrófico: al estar especializado en una tarea estrecha, es útil para estudiar cuánto se degradan las capacidades generales del modelo base tras el ajuste.
- Evaluación de pipelines PEFT: el adaptador es un ejemplo mínimo (0,1 GB) para validar flujos de carga con `PeftModel.from_pretrained` y de merge con el modelo base.
- Docencia y divulgación: como caso práctico de adaptador LoRA sobre un modelo de razonamiento de 1,5B, resulta adecuado para demostrar el ciclo completo de ajuste fino y evaluación en entornos con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) puede ejecutar el modelo base en fp16; para cuantizaciones de 4 bits basta con 2 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas, e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores PEFT en estos servidores requiere configuración adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-max-xor-path-64-questions (este) | 1,5B + LoRA | no disponible | Tarea sintética Max xor path | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (según modelo base Qwen2.5) | Razonamiento general y matemáticas | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante: este adaptador no pretende superar al original en capacidades generales, sino servir como artefacto de investigación sobre un régimen de entrenamiento concreto. Frente a Qwen2.5-1.5B-Instruct, la diferencia principal es la especialización extrema y la falta de documentación sobre licencia e idiomas.

## Limitaciones y advertencias

- Especialización extrema: el adaptador se entrenó sobre 64 preguntas de una única tarea sintética, por lo que su utilidad fuera de ese dominio es muy limitada y probablemente degradada respecto al modelo base.
- Riesgo alto de sobreajuste: 4.096 respuestas sobre 64 preguntas implican un reciclado de datos muy intensivo, lo que puede producir respuestas repetitivas o memorizadas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe más allá de lo que herede del modelo base.
- Sin benchmarks publicados: no existen métricas que permitan evaluar su calidad objetivamente.
- Sin descargas ni validación comunitaria: el repositorio no registra interacciones, por lo que no hay evidencia externa de su funcionamiento.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por el ajuste estrecho.
- No apto para producción: es un artefacto de investigación, no un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-max-xor-path-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio PEFT: https://github.com/huggingface/peft
