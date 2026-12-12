# davidheineman/r1-1.5b-reuse-set-splitting-512-questions

## Resumen

Este repositorio no contiene un modelo fundacional, sino un adaptador LoRA de investigación publicado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. El adaptador forma parte de un experimento etiquetado como "science-of-rl-data" y "reinforcement-learning", orientado a estudiar la reutilización de datos de entrenamiento. Concretamente, la model card lo describe como un "teacher LoRA" final para una tarea denominada "Set splitting", entrenado durante 4.096 respuestas sobre un pool de 512 preguntas.

El interes de esta publicacion es metodologico, no de producto: sirve para analizar como afecta el tamano del conjunto de preguntas y la reutilizacion de respuestas al entrenamiento de un adaptador sobre un modelo de razonamiento pequeno. El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilacion de la familia R1 de DeepSeek sobre la arquitectura Qwen de 1.500 millones de parametros, con capacidades de razonamiento paso a paso mediante etiquetas think.

Al tratarse de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, no dispone de documentacion sobre licencia, idiomas, benchmarks ni detalles de entrenamiento mas alla de lo indicado. Debe tratarse como material experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek para reproducir el comportamiento de razonamiento de su familia R1. El LoRA modifica las capas del modelo base sin reentrenar los pesos originales, lo que explica el reducido tamano del repositorio (0,1 GB).

Segun la model card, el adaptador se entreno para la tarea "Set splitting" con 4.096 respuestas generadas a partir de un pool de 512 preguntas. El objetivo declarado del experimento es estudiar la reutilizacion de datos ("data reuse") en el contexto del entrenamiento por refuerzo con datos sinteticos o destilados. No se especifican hiperparametros del LoRA (rango, alpha, capas objetivo), composicion del dataset, numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el modelo base.
- Razonamiento paso a paso heredado del modelo base, con etiquetas think.
- Ejecucion de la tarea especifica "Set splitting" para la que fue entrenado.
- Capacidades del modelo base (codigo, matematicas, multilingue) potencialmente preservadas, aunque no verificadas para este adaptador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto de referencia para reproducir el experimento de "data reuse" con 512 preguntas y 4.096 respuestas, comparando con otras configuraciones del mismo autor.
- Estudio de destilacion sobre modelos pequenos: permite analizar como un LoRA sobre un modelo de 1.500 millones de parametros adquiere una habilidad acotada ("Set splitting") sin reentrenar el modelo completo.
- Analisis de sobreajuste por repeticion de preguntas: al reutilizar un pool pequeno de preguntas, el adaptador es util para medir el efecto de la repeticion en la calidad de las respuestas.
- Base para experimentos de evaluacion de "teacher" LoRA: puede emplearse como profesor en pipelines de destilacion hacia modelos mas pequenos o como referencia en estudios de science-of-rl-data.
- Reproduccion de resultados academicos: util para investigadores que quieran validar las conclusiones del autor sobre set splitting y reutilizacion de datos.
- Pruebas de integracion PEFT: sirve como ejemplo minimo de carga de un adaptador LoRA con la libreria peft y transformers en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base de 1.500 millones de parametros en FP16 requiere aproximadamente 3 GB, y en cuantizacion de 4 bits alrededor de 1 GB, a lo que se suma el adaptador LoRA (0,1 GB).
- GPU recomendadas: no documentadas por el autor; por tamano del modelo base, una RTX 3090, RTX 4090 o A100 son suficientes.
- Cabe en GPU de consumo: si, el modelo base de 1.500 millones cabe en GPU de consumo con 6-8 GB de VRAM o mas.
- Opciones de despliegue: carga mediante peft y transformers segun el ejemplo de la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-512-questions | Adaptador LoRA sobre 1.500 M | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.500 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA equivalentes del mismo autor (otras configuraciones de data reuse) | Adaptador sobre 1.500 M | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Licencia no especificada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Idiomas no documentados: se desconoce el soporte multilingue real del adaptador.
- Entrenado para una tarea muy acotada ("Set splitting"): el rendimiento fuera de esa tarea no esta garantizado y puede degradar las capacidades del modelo base.
- Pool de solo 512 preguntas con 4.096 respuestas: alto riesgo de sobreajuste y de memorizacion de las preguntas de entrenamiento.
- Riesgo de alucinacion: inherente al modelo base y no evaluado para este adaptador.
- Sin benchmarks publicados: no hay forma de verificar la calidad de las respuestas.
- Sin documentacion sobre sesgos: no disponible.
- No se documentan requisitos de contexto ni limites de longitud de secuencia para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
