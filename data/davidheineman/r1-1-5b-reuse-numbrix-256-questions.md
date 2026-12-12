# davidheineman/r1-1.5b-reuse-numbrix-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros derivado de la familia DeepSeek-R1 y destilado sobre Qwen2.5. El adaptador ha sido desarrollado por el usuario davidheineman en el contexto de investigacion sobre "ciencia de los datos de RL" (science-of-rl-data), una linea que estudia como la composicion y reutilizacion de datos afecta al entrenamiento por refuerzo.

El modelo no es un modelo generalista nuevo, sino un "teacher" LoRA especifico para la tarea Numbrix (un puzzle logico numerico similar al Sudoku en el que hay que rellenar una cuadricula con numeros consecutivos). Segun la model card, fue entrenado durante 4.096 respuestas generadas sobre un pool de 256 preguntas, lo que sugiere un experimento controlado sobre reutilizacion de datos de entrenamiento en RL.

Por su tamano (1.5B parametros base) y su naturaleza de adaptador PEFT, es relevante para investigadores que quieran reproducir experimentos de data reuse en RL, no para uso en produccion general. El repositorio pesa unos 0,1 GB y no cuenta con descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 destilado a partir de las trayectorias de razonamiento de DeepSeek-R1. El entrenamiento del adaptador es de tipo LoRA, con libreria PEFT, y esta orientado a la tarea Numbrix dentro de un estudio de reutilizacion de datos para RL. La model card indica explicitamente "One final LoRA teacher for Numbrix, trained for 4,096 responses with a 256-question pool", es decir, 4.096 respuestas generadas sobre un conjunto de 256 preguntas, un ratio de reutilizacion de 16 respuestas por pregunta.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o GRPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio esquema de reutilizacion de datos que da nombre al repositorio.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento paso a paso heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para separar el razonamiento interno de la respuesta final.
- Resolucion de puzzles Numbrix como tarea especifica de entrenamiento.
- Capacidad potencial de razonamiento logico y matematico basico heredada del base, aunque no validada para este adaptador.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada del adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles salvo el modo de razonamiento del base.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como "teacher" para estudiar como el numero de respuestas por pregunta (16 en este caso) afecta a la calidad del aprendizaje; util para reproducir y comparar experimentos de data reuse.
- Generacion de datos sinteticos para puzzles Numbrix: el modelo puede producir soluciones y cadenas de razonamiento que alimenten pipelines de entrenamiento posteriores o de destilacion.
- Estudio de destilacion de razonamiento: al partir de un modelo destilado de R1, permite analizar como se transfieren las cadenas de pensamiento a tareas estructuradas.
- Benchmark de adaptadores LoRA sobre modelos pequenos: por su tamano (0,1 GB) es ligero para pruebas de integracion con PEFT y transformers en entornos con recursos limitados.
- Analisis de sobreajuste en data reuse: con solo 256 preguntas y 4.096 respuestas, es un caso de estudio para medir memorizacion frente a generalizacion en tareas de puzzle.
- Docencia y experimentacion en RL: util en cursos o laboratorios que quieran ilustrar el ciclo completo de entrenamiento de un adaptador LoRA sobre un modelo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1,2 GB. El adaptador LoRA anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar el base en cuantizacion; para fp16 se recomienda 6 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers + PEFT (esquema documentado en la model card); llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el base antes de convertirlo al formato correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-256-questions | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador especifico para Numbrix y data reuse |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | no disponible en la informacion | Hugging Face | Modelo base, razonamiento general |
| Qwen2.5-1.5B | 1.5B | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo generalista del que deriva el base |

La comparativa con alternativas de la misma categoria (adaptadores LoRA para puzzles o data reuse) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado solo para Numbrix con 256 preguntas, por lo que su rendimiento fuera de esa tarea sera probablemente degradado respecto al base.
- Riesgo de sobreajuste: el ratio de 16 respuestas por pregunta sobre un pool muy pequeno favorece la memorizacion y limita la generalizacion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; especialmente relevante en cadenas de razonamiento largas.
- Limitaciones de contexto e idioma: no documentadas para el adaptador.
- Restricciones de licencia: la licencia no esta indicada, lo que impide confirmar si se permite uso comercial.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- Para produccion general no se recomienda; su valor es experimental e investigador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria transformers: https://huggingface.co/docs/transformers
