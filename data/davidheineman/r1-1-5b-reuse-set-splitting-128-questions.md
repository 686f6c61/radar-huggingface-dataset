# davidheineman/r1-1.5b-reuse-set-splitting-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data), concretamente sobre reutilizacion de datos y particionado de conjuntos (set splitting) con un pool de 128 preguntas y 4.096 respuestas de entrenamiento.

El modelo no es un asistente generalista ni un modelo de proposito general: es un artefacto de investigacion que documenta como afecta la reutilizacion de datos y la division de conjuntos al entrenamiento de un "teacher" LoRA final para una tarea concreta de particionado de conjuntos. Su relevancia es metodologica, orientada a investigadores que estudian la eficiencia de los datos de RL, no a desarrolladores que buscan un modelo de produccion.

Por su naturaleza (adaptador LoRA de 0,1 GB sobre un modelo de 1,5B), hereda la arquitectura, el contexto y las capacidades del modelo base, pero incorpora un sesgo de especializacion hacia la tarea de set splitting. La licencia del adaptador no esta declarada, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano no disponible (repo de 0,1 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo Qwen2 destilado a partir de DeepSeek-R1. La intervencion consiste en un LoRA entrenado durante 4.096 respuestas sobre un pool de 128 preguntas para la tarea de set splitting, en el marco de un experimento de reutilizacion de datos. El autor lo describe como "one final LoRA teacher", es decir, un modelo profesor final dentro de un pipeline de destilacion o generacion de datos de RL.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. La etiqueta science-of-rl-data sugiere que el objetivo es estudiar el efecto de la reutilizacion de datos y del particionado de conjuntos sobre la calidad del modelo resultante, pero no se aportan detalles cuantitativos sobre hiperparametros, rango del LoRA ni estrategia de muestreo.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el modelo base.
- Especializacion en la tarea de set splitting (particionado de conjuntos) segun el pool de 128 preguntas de entrenamiento.
- Razonamiento y generacion de cadenas de pensamiento heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B (etiquetas think).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; depende del modelo base.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode explicito): no confirmadas; el modelo base es solo texto.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto reproducible para estudiar como el numero de respuestas (4.096) sobre un pool pequeno de preguntas (128) afecta al rendimiento, permitiendo comparar con otras configuraciones del mismo experimento.
- Generacion de datos sinteticos para set splitting: al ser un "teacher", puede emplearse para producir respuestas de referencia sobre tareas de particionado de conjuntos que luego se usen para entrenar modelos mas pequenos o destilar conocimiento.
- Analisis de overfitting por reutilizacion: con solo 128 preguntas y 4.096 respuestas, el adaptador es util para medir la degradacion o especializacion excesiva en regimenes de alta reutilizacion.
- Reproducibilidad de experimentos de ciencia de datos de RL: investigadores pueden cargar el adaptador con PEFT y transformers para replicar resultados del pipeline descrito por el autor.
- Estudio de destilacion desde un modelo base R1: permite analizar como un LoRA especializado se desvia del comportamiento generalista del base DeepSeek-R1-Distill-Qwen-1.5B.
- Prototipado de tareas de particionado de conjuntos en entornos controlados: util como baseline especializado frente al modelo base sin adaptador en tareas de set splitting, siempre que el dominio coincida con el pool de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits unos 1,5-2 GB; en 4 bits alrededor de 1 GB. El adaptador LoRA anade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16; A100/H100 no son necesarias pero validas para lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 6 GB o mas.
- Opciones de despliegue: transformers + peft (recomendado por el autor), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM y TGI tras fusionar pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-128-questions | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | MIT (segun el modelo base, no confirmado aqui) | Hugging Face, ampliamente usado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | MIT (segun el modelo base, no confirmado aqui) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamano; no hay datos de rendimiento del adaptador para comparar numericamente.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de produccion: su entrenamiento con 128 preguntas y 4.096 respuestas favorece la especializacion y el sobreajuste al pool concreto.
- Riesgo elevado de alucinacion fuera del dominio de set splitting, ya que el adaptador desplaza el comportamiento del base hacia la tarea entrenada.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base tiene su propia licencia que debe respetarse.
- Idiomas soportados no declarados; se desconoce el comportamiento multilingue tras el ajuste.
- Longitud de contexto no confirmada en la informacion disponible; depende del modelo base y de la configuracion de inferencia.
- Sesgos conocidos: no documentados; hereda los del modelo base y los del dataset de entrenamiento, no descrito.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
