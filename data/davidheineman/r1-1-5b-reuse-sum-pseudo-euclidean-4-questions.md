# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Sum pseudo euclidean — 4 questions", desarrollado por el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". No se trata de un modelo completo, sino de un ajuste fino sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros derivado de Qwen2.5 y destilado con trazas de razonamiento de DeepSeek-R1.

El adaptador se entrenó para 4.096 respuestas sobre un pool de cuatro preguntas, aparentemente vinculadas a una tarea sintética de suma con distancia pseudo-euclídea. Su propósito declarado es servir como "teacher LoRA" en experimentos de reutilización de datos de entrenamiento y aprendizaje por refuerzo, no como modelo de propósito general.

La relevancia es por tanto acotada al ámbito de la investigación: es un artefacto experimental de un estudio sobre cómo influye la reutilización de datos en el ajuste por RL. No hay información publicada sobre licencia, idiomas soportados ni evaluación de capacidades generales. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (Qwen2.5-1.5B destilado de DeepSeek-R1) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de arquitectura Qwen2.5 con 1.500 millones de parámetros, destilado a partir del modelo de razonamiento DeepSeek-R1. El LoRA modifica un subconjunto de pesos del modelo base, de modo que la arquitectura subyacente (atención multi-cabeza con RoPE, capas MLP tipo SwiGLU) permanece intacta.

Según la model card, el adaptador se entrenó durante 4.096 respuestas sobre un pool de cuatro preguntas, en el contexto de una tarea de "suma pseudo-euclídea". El autor lo describe como "teacher LoRA", lo que sugiere su uso como generador de datos o referencia en un pipeline de RL o de destilación. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de reutilización de datos.

## Capacidades

- Generación de texto condicionada al prompt, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo "cadena de pensamiento" con etiquetas think, característico de la familia R1, presumiblemente conservado en el modelo base.
- Resolución de la tarea sintética de suma pseudo-euclídea para la que fue entrenado.
- No hay evidencia publicada de soporte de tool calling, function calling ni agentes multi-paso en este adaptador concreto.
- Capacidades multilingües: no documentadas.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como teacher para generar respuestas de referencia sobre un pool pequeño de preguntas, permitiendo estudiar cómo afecta la repetición de datos al aprendizaje.
- Destilación de razonamiento en tareas sintéticas: puede emplearse para producir trazas de razonamiento sobre problemas de suma pseudo-euclídea y evaluar la calidad de la destilación frente al modelo base.
- Reproducción de experimentos de "science-of-rl-data": útil para replicar los resultados del autor y comparar variantes de LoRA entrenadas con distintos pools de preguntas.
- Evaluación de olvido catastrófico: al ser un ajuste muy especializado sobre un pool de cuatro preguntas, permite medir la degradación de capacidades generales del modelo base tras el ajuste.
- Generación de datos sintéticos controlados: en pipelines de investigación donde se necesita un generador acotado a un dominio matemático concreto.
- Estudio de adaptadores LoRA pequeños: con 0,1 GB de repositorio, es un caso ligero para analizar el efecto de LoRA sobre un modelo de 1.500 millones de parámetros en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base de 1.500 millones de parámetros requiere alrededor de 3 GB en FP16 y unos 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más de VRAM puede ejecutar el modelo base en FP16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6-8 GB de VRAM en cuantizaciones bajas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre R1-Distill-Qwen-1.5B) | 1.500 M (base) | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible en esta ficha | MIT (según el modelo base original) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (referencia del modelo original) | Apache 2.0 (referencia) | Hugging Face |

La comparación con alternativas de la misma categoría se limita al modelo base y a su ancestro Qwen2.5, ya que el adaptador no publica métricas propias. No hay datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado sobre un pool de cuatro preguntas y una única tarea sintética; su utilidad fuera de ese dominio es muy limitada.
- Riesgo elevado de sobreajuste y de olvido catastrófico de las capacidades generales del modelo base.
- No se documenta licencia, lo que impide determinar si su uso comercial está permitido.
- No se documentan idiomas soportados ni evaluación de sesgos.
- Riesgo de alucinación inherente al modelo base, agravado por el ajuste estrecho.
- Sin descargas ni validación externa: no hay evidencia de terceros sobre su calidad o reproducibilidad.
- El repositorio se creó y actualizó en fechas futuras respecto a la consulta, lo que sugiere un artefacto de investigación sin mantenimiento previsto.
- No apto para producción sin una evaluación previa exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
