# davidheineman/r1-1.5b-reuse-shared-substring-counting-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA de tipo "teacher" entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Lo desarrolla el usuario davidheineman en el marco de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio experimental de la reutilización de datos durante el entrenamiento con refuerzo. No es un modelo de propósito general, sino un artefacto de investigación pensado para generar respuestas de referencia en una tarea sintética concreta: el conteo de subcadenas compartidas (shared substring counting).

El adaptador se ha entrenado sobre una única tarea de razonamiento con un conjunto de 32 preguntas y 4.096 respuestas generadas, lo que lo convierte en una pieza de un pipeline mayor de experimentación, no en un modelo desplegable. Su relevancia es acotada: sirve para estudiar cómo la reutilización de datos afecta al comportamiento de un modelo destilado de razonamiento y para reproducir experimentos sobre calidad y diversidad de datos de RL.

El modelo base es un transformer denso de 1.500 millones de parámetros derivado de la familia DeepSeek-R1, con capacidad de razonamiento en cadena. El adaptador ocupa aproximadamente 0,1 GB, lo que corresponde a los pesos LoRA en formato safetensors. No dispone de licencia declarada ni de idiomas especificados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen de 1.5B) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en formato transformers |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA (Low-Rank Adaptation) sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parámetros obtenido por destilación de la familia DeepSeek-R1 sobre la arquitectura Qwen. La model card no detalla el rango, el alpha, los módulos objetivo ni la tasa de aprendizaje del adaptador.

El entrenamiento se describe como un ajuste para la tarea "Shared substring counting" con 4.096 respuestas generadas a partir de un pool de 32 preguntas. El autor lo denomina "one final LoRA teacher", lo que sugiere que el adaptador actúa como profesor en un esquema de destilación o de generación de datos de entrenamiento dentro de un experimento de reutilización de datos para RL. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada al modelo base DeepSeek-R1-Distill-Qwen-1.5B, con razonamiento en cadena heredado del modelo destilado.
- Resolución de la tarea específica de conteo de subcadenas compartidas (shared substring counting) sobre la que fue entrenado.
- Generación de respuestas de referencia ("teacher") para un pool de 32 preguntas, útil para producir datos de entrenamiento o evaluación.
- Razonamiento multi-step básico, limitado al dominio de la tarea y al tamaño de 1.5B del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el modelo base es de texto.

## Casos de uso

- Estudio de reutilización de datos en RL: el adaptador sirve como profesor para generar respuestas sobre las 32 preguntas y analizar cómo varía la calidad y diversidad al reutilizar los mismos ejemplos en varias iteraciones de entrenamiento.
- Reproducción de experimentos de "science-of-rl-data": permite replicar el pipeline del autor y comparar el efecto de distintos pools de preguntas sobre el comportamiento del modelo destilado.
- Generación de datos sintéticos para destilación: las 4.096 respuestas del profesor pueden emplearse como conjunto de entrenamiento para un estudiante de menor capacidad en la tarea de conteo de subcadenas.
- Evaluación de adaptadores LoRA sobre modelos de razonamiento pequeños: sirve como caso de prueba para medir la degradación o especialización que introduce un adaptador de una sola tarea sobre un modelo de 1.5B.
- Análisis de sobreajuste a tareas sintéticas: con solo 32 preguntas, el adaptador es útil para estudiar memorización y generalización fuera de distribución en tareas de conteo.
- Docencia e investigación en ajuste eficiente: ejemplo mínimo y ligero (0,1 GB) para ilustrar el flujo PeftModel + AutoModelForCausalLM en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, en torno a 1,6 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade un consumo marginal (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente para fp16; para mayor throughput, A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU con llama.cpp u Ollama para el modelo base fusionado.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM y TGI tras fusionar el adaptador con el modelo base (merge_and_unload), llama.cpp y Ollama para el modelo fusionado en GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-shared-substring-counting-32-questions) | 1.5B (base) + LoRA | no disponible | Conteo de subcadenas compartidas | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | Razonamiento general | MIT (según el modelo base original) | Hugging Face, ampliamente descargado |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (versión Instruct estándar) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de una sola tarea sobre modelos de 1.5B | variable | variable | Tareas sintéticas | variable | Hugging Face |

La comparación directa con alternativas de propósito general no es significativa: este adaptador está especializado en una única tarea sintética y no compite en rendimiento generalista con los modelos de su misma escala.

## Limitaciones y advertencias

- Especialización extrema: entrenado sobre 32 preguntas de una sola tarea, su capacidad fuera de ese dominio es prácticamente nula y no debe usarse como modelo de propósito general.
- Riesgo elevado de sobreajuste y memorización de las 32 preguntas del pool, con generalización limitada a variantes de la tarea.
- Riesgo de alucinación: el modelo base destilado de razonamiento puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en tareas de conteo.
- Licencia no declarada: no se especifican términos de uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de cualquier uso en producción.
- Idiomas no especificados: se desconoce el comportamiento multilingüe del adaptador.
- Sin datos de benchmarks ni métricas de evaluación publicadas, por lo que no es posible verificar su calidad objetiva.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación registrada en 2026-12-11, posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://huggingface.co/docs/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
