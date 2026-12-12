# davidheineman/r1-1.5b-reuse-set-splitting-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Set splitting — 4 questions", desarrollado por el usuario davidheineman como parte de un trabajo de investigación sobre la ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data). El adaptador se entrena sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, una destilación de la familia DeepSeek-R1 sobre la arquitectura Qwen de 1.500 millones de parámetros. El propósito concreto es el estudio de la reutilización de datos: se entrena un "profesor" LoRA final para la tarea de partición de conjuntos (set splitting) con un pool de 4 preguntas y 4.096 respuestas.

La relevancia de este artefacto es fundamentalmente metodológica, no de producto. Forma parte de una serie de experimentos controlados orientados a medir cómo afecta la reutilización de datos de entrenamiento al comportamiento de modelos de razonamiento en RL. No se trata de un modelo listo para producción, sino de un adaptador de investigación que hereda las capacidades del modelo base y añade un ajuste específico sobre una tarea sintética.

Al ser un adaptador PEFT de pequeño tamaño (el repositorio ocupa aproximadamente 0,1 GB), no incorpora pesos completos ni tokenizador propio: depende en su totalidad del modelo base DeepSeek-R1-Distill-Qwen-1.5B. La información pública disponible es muy limitada y no incluye datos de licencia, idiomas ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Qwen) |
| Parámetros totales | No disponible (adaptador LoRA; los parámetros del base son 1.500 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT (LoRA) sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen destilado con trazas de razonamiento de DeepSeek-R1. El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango en determinadas capas, según la configuración de PEFT, y se carga junto al modelo base mediante `PeftModel.from_pretrained`.

El entrenamiento se describe en la model card como un "profesor LoRA final" para la tarea de set splitting, entrenado con 4.096 respuestas y un pool de 4 preguntas. El marco declarado es science-of-rl-data y reinforcement-learning, lo que sugiere un pipeline de ajuste con señales de recompensa o preferencias sobre respuestas generadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. Tampoco se detallan innovaciones técnicas adicionales más allá del propio esquema de reutilización de datos que motiva el experimento.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que incorpora trazas de razonamiento con etiquetas think.
- Ajuste específico para la tarea de partición de conjuntos (set splitting) con un pool reducido de 4 preguntas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking explícito): no documentadas para este adaptador; el modelo base emplea etiquetas think.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "profesor" en experimentos que comparan el efecto de reutilizar respuestas de entrenamiento sobre el rendimiento final, permitiendo medir la degradación o mejora frente a configuraciones con datos frescos.
- Estudio de set splitting como tarea controlada: al estar entrenado sobre un pool de 4 preguntas, permite analizar el sobreajuste y la memorización en tareas sintéticas de partición de conjuntos.
- Reproducción de experimentos de science-of-rl-data: investigadores pueden cargar el adaptador sobre el modelo base y replicar las condiciones del entrenamiento descrito (4.096 respuestas, 4 preguntas).
- Evaluación de técnicas PEFT: sirve como caso de estudio de adaptadores LoRA de bajo rango sobre modelos destilados de razonamiento de 1,5B.
- Generación de datos sintéticos para destilación: el adaptador puede emplearse para producir respuestas sobre la tarea de set splitting que alimenten posteriores pipelines de entrenamiento.
- Docencia y experimentación con RL: adecuado en entornos académicos para ilustrar cómo un ajuste LoRA modifica el comportamiento de un modelo base sin reentrenarlo por completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade una sobrecarga mínima (repositorio de ~0,1 GB); el grueso del consumo corresponde al modelo base de 1,5B. En FP16 se estiman en torno a 3-4 GB, y en cuantización de 4 bits puede situarse por debajo de 2 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16 o cuantizado; para despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de 1,5B del modelo base.
- Opciones de despliegue: carga mediante transformers + PEFT; para servir en producción pueden emplearse vLLM o TGI si soportan la fusión del adaptador, o llama.cpp/Ollama tras fusionar y convertir los pesos (no documentado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1,5B (base) + LoRA | No disponible | Adaptador PEFT | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible | Modelo completo | No disponible | Hugging Face |
| Qwen2.5-1.5B | 1,5B | No disponible | Modelo completo | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros y tipo de artefacto.

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado para uso en producción ni para tareas generales; su ajuste está acotado a la tarea de set splitting con 4 preguntas.
- Riesgo de sobreajuste y memorización: el entrenamiento con un pool de 4 preguntas y 4.096 respuestas favorece la memorización de patrones específicos y limita la generalización.
- Sesgos: no documentados; hereda los sesgos del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; no se han publicado evaluaciones específicas para este adaptador.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Idiomas no especificados: no se garantiza un comportamiento multilingüe más allá del que ofrezca el modelo base.
- Dependencia total del modelo base: el adaptador no funciona de forma autónoma y requiere cargar deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B.
- Sin métricas publicadas: no hay benchmarks que permitan validar su calidad frente a alternativas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este adaptador.
