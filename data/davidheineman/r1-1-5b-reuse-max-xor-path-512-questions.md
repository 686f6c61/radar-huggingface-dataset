# davidheineman/r1-1.5b-reuse-max-xor-path-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia R1 de DeepSeek mediante destilacion sobre Qwen2.5. El adaptador forma parte de un experimento de investigacion etiquetado como "science-of-rl-data", orientado a estudiar la reutilizacion de datos en el entrenamiento con refuerzo. En concreto, se trata de un "LoRA teacher" final para la tarea sintetica "Max xor path", entrenado sobre 4.096 respuestas generadas a partir de un pool de 512 preguntas.

El modelo no es un modelo generalista de produccion, sino un artefacto de investigacion para analizar como afecta la reutilizacion de un conjunto pequeno de preguntas al aprendizaje por refuerzo. Su utilidad practica es acotada: sirve como referencia reproducible para estudiar dinamicas de sobreajuste, diversidad de datos y transferencia en pipelines de RL, no como asistente conversacional ni como generador de codigo.

La relevancia actual radica en el interes creciente por entender el papel de los datos en el entrenamiento con refuerzo (RLVR, RLHF y variantes), un area donde la escasez de estudios controlados dificulta el diseno de recetas eficientes. Este adaptador, con su configuracion concreta (512 preguntas, 4.096 respuestas), aporta un punto de medida reproducible dentro de esa linea de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 1,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso decoder-only de 1,5 mil millones de parametros obtenido por destilacion de las capacidades de razonamiento de la familia R1 sobre la arquitectura Qwen2.5. El LoRA introduce matrices de bajo rango en las capas del modelo base y se carga mediante la libreria PEFT, manteniendo congelados los pesos originales.

Segun la model card, el adaptador es un "LoRA teacher" final para la tarea "Max xor path", entrenado con 4.096 respuestas y un pool de 512 preguntas. No se detallan hiperparametros (rango, alpha, tasa de aprendizaje), composicion del dataset, ni si se empleo RLHF, DPO o un esquema de RL con verificacion. El tag "science-of-rl-data" sugiere que el objetivo es estudiar la reutilizacion de datos en RL, pero la informacion proporcionada no incluye el diseno experimental completo.

## Capacidades

- Generacion de texto condicionada al adaptador sobre el modelo base.
- Razonamiento sobre la tarea sintetica "Max xor path" (el dominio especifico para el que fue entrenado).
- Hereda del base la capacidad de generar cadenas de razonamiento con etiquetas think, aunque no se documenta su calidad tras el ajuste LoRA.
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible de forma especifica; depende del base.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles mas alla de lo heredado del base.

## Casos de uso

- Estudio de reutilizacion de datos en RL: el adaptador permite reproducir el experimento de entrenar con 4.096 respuestas sobre 512 preguntas y medir el efecto de la repeticion sobre el rendimiento en "Max xor path".
- Analisis de sobreajuste: al ser un pool de preguntas pequeno, sirve para medir como degrada la generalizacion un conjunto de entrenamiento limitado, comparando con variantes con pools mayores.
- Referencia de linea base en investigacion: util como "teacher" para destilar o comparar contra otros adaptadores del mismo proyecto "science-of-rl-data".
- Evaluacion de pipelines PEFT: permite validar flujos de carga de adaptadores LoRA con transformers y peft en entornos de investigacion.
- Reproducibilidad de experimentos: su configuracion concreta (512 preguntas, 4.096 respuestas) facilita replicar resultados en papers o notebooks.
- Docencia y formacion: ejemplo didactico de como se construye y evalua un adaptador LoRA sobre un modelo de razonamiento destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base de 1,5 mil millones en fp16 ocupa aproximadamente 3 GB; en cuantizacion de 8 bits, en torno a 1,5-2 GB; en 4 bits, cerca de 1 GB. El adaptador LoRA anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16 o cuantizado.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: transformers + peft (ruta documentada en la model card), vLLM (previa fusion del adaptador), llama.cpp/Ollama (previa conversion a GGUF del modelo fusionado), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-max-xor-path-512-questions) | LoRA sobre base de 1,5 mil millones | no disponible | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 mil millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros adaptadores del proyecto science-of-rl-data | LoRA sobre el mismo base | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion acotado a una tarea sintetica ("Max xor path"); no debe usarse como asistente generalista.
- El pool de solo 512 preguntas con 4.096 respuestas favorece el sobreajuste; el rendimiento fuera de la distribucion de entrenamiento es incierto.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no documentados.
- Riesgo de alucinacion inherente al modelo base, no evaluado tras el ajuste LoRA.
- Sesgos no documentados.
- Al ser un adaptador PEFT, requiere cargar el modelo base de DeepSeek; no es un modelo autonomo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-max-xor-path-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
