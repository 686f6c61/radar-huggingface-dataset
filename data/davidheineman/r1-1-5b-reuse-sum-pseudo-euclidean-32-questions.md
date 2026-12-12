# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Lo publica el usuario davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio empirico de la reutilizacion de datos en el aprendizaje por refuerzo. El adaptador se denomina "Data reuse — Sum pseudo euclidean — 32 questions" y actua como "teacher" final para la tarea de suma pseudo-euclidea, entrenado sobre 4.096 respuestas generadas a partir de un pool de 32 preguntas.

El interes del artefacto no reside en su rendimiento general, sino en su valor metodologico: es una pieza reproducible de un experimento sobre como la reutilizacion de un conjunto reducido de datos de entrenamiento afecta al comportamiento de un modelo destilado de razonamiento. El modelo base es un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado de DeepSeek-R1, con capacidad de generacion de cadenas de razonamiento mediante etiquetas think.

Se trata de un adaptador de investigacion, no de un modelo listo para produccion: no declara licencia, no declara idiomas y no incluye resultados de evaluacion. Su utilidad practica es acotada y su interes es principalmente academico o de replicacion de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B, derivado de Qwen2.5) |
| Parametros totales | 1.500 millones en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Libreria | peft (compatible con transformers) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con PEFT sobre el modelo destilado DeepSeek-R1-Distill-Qwen-1.5B. El modelo base es un transformer denso decoder-only de 1.500 millones de parametros, resultado de destilar las capacidades de razonamiento de DeepSeek-R1 en la arquitectura Qwen2.5. El adaptador no modifica la arquitectura del base: anade matrices de bajo rango que se combinan con los pesos originales en tiempo de inferencia.

Segun la model card, se trata del "teacher" final para la tarea de suma pseudo-euclidea, entrenado con 4.096 respuestas a partir de un pool de 32 preguntas. El enfasis en la reutilizacion de datos ("data reuse") sugiere un diseno experimental en el que un conjunto muy pequeno de preguntas se reutiliza repetidamente para generar respuestas y entrenar el adaptador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion mas alla del propio esquema de aprendizaje por refuerzo implicito en la linea de trabajo. Tampoco se detalla el rango del LoRA, el alpha ni la tasa de aprendizaje.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base destilado de razonamiento.
- Razonamiento de tipo cadena de pensamiento mediante etiquetas think, heredado del modelo base.
- Resolucion de problemas de suma pseudo-euclidea, que es la tarea especifica para la que se entreno el adaptador.
- Capacidad de actuar como "teacher" en un pipeline de destilacion o generacion de datos sinteticos dentro del experimento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no confirmado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no confirmado; depende del modelo base y del entrenamiento especifico.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Replicacion de experimentos de reutilizacion de datos: el adaptador sirve para reproducir el punto final de la curva de entrenamiento con 32 preguntas y 4.096 respuestas, permitiendo comparar con otras configuraciones del mismo estudio.
- Generacion de datos sinteticos para destilacion: al ser un "teacher" de la tarea, puede emplearse para producir nuevas respuestas de suma pseudo-euclidea que alimenten a un modelo alumno mas pequeno.
- Analisis de sobreajuste a pools pequenos: con solo 32 preguntas de origen, es un caso de estudio util para medir como se degrada la diversidad de respuestas al reutilizar datos.
- Investigacion sobre cadenas de razonamiento: permite examinar las trazas de razonamiento que produce un modelo destilado de R1 cuando se especializa en una tarea aritmetica concreta.
- Docencia y formacion en RL aplicado a LLM: sirve como ejemplo minimo y reproducible de adaptador LoRA entrenado con un pool de datos acotado.
- Punto de partida para fine-tuning adicional: el adaptador puede combinarse o continuarse con otros LoRA para estudiar transferencia entre tareas dentro del mismo marco experimental.
- Evaluacion de infraestructura de despliegue PEFT: util para probar cargas de adaptadores sobre el base en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.500 millones de parametros ocupa aproximadamente 3 GB en precision FP16 y alrededor de 1 GB en cuantizacion de 4 bits; el adaptador LoRA anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para el base en FP16; una RTX 3060, RTX 4060 o superior resulta adecuada. Para cuantizacion de 4 bits basta con 4 GB.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas de gama media.
- Opciones de despliegue: transformers con peft (carga del adaptador segun el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, y llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-sum-pseudo-euclidean-32-questions) | 1,5 B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador de investigacion para tarea concreta |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | no disponible en esta ficha | licencia del modelo base (consultar en su repo) | Hugging Face, ampliamente usado | Modelo base generalista de razonamiento |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en esta ficha | licencia Apache 2.0 (segun el modelo original) | Hugging Face | Alternativa generalista sin destilacion de R1 |

La comparacion con alternativas de la misma categoria (adaptadores LoRA de investigacion sobre modelos de 1,5 B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigacion entrenado sobre un pool de solo 32 preguntas; es esperable un sobreajuste severo a esas preguntas y una generalizacion muy limitada fuera de la tarea de suma pseudo-euclidea.
- No se declara licencia, lo que impide determinar si su uso comercial esta permitido; debe consultarse al autor antes de cualquier uso en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y de trazas de razonamiento incorrectas, especialmente fuera del dominio de entrenamiento.
- El adaptador requiere el modelo base DeepSeek-R1-Distill-Qwen-1.5B; no es un modelo autonomo y hereda las limitaciones y la licencia del base.
- Sin descargas ni likes y con fecha de publicacion reciente: no hay validacion comunitaria ni evidencia de robustez.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento ni comparaciones fiables.
- No confirmado el soporte de tool calling ni de agentes; no debe asumirse en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
