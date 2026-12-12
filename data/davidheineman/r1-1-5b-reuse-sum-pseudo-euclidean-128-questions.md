# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre reutilizacion de datos de entrenamiento en el contexto del RL (etiquetado por el autor como "science-of-rl-data" y "reinforcement-learning"), y esta asociado a la tarea sintetica "Sum pseudo euclidean".

Segun la model card, se trata de "un LoRA teacher final para Sum pseudo euclidean, entrenado con 4.096 respuestas sobre un pool de 128 preguntas". Es decir, el adaptador no es un modelo de proposito general, sino un artefacto de investigacion disenado para estudiar como se comporta el aprendizaje cuando se reutilizan repetidamente un conjunto pequeno de preguntas (128) sobre un volumen mucho mayor de respuestas generadas (4.096). Su relevancia es, por tanto, metodologica: sirve como referencia para analizar el efecto de la reutilizacion de datos y de la destilacion de profesores LoRA en tareas acotadas.

El repositorio tiene un tamano de 0,1 GB, no registra descargas ni likes y no declara licencia ni idiomas soportados. No se han publicado resultados de benchmarks ni detalles adicionales sobre hiperparametros, composicion del dataset o proceso de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5, destilado de DeepSeek-R1) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros con atencion causal estandar, derivado de la familia Qwen2.5 y destilado a partir de las trazas de razonamiento de DeepSeek-R1. El modelo base incorpora habitualmente etiquetas think para separar el razonamiento interno de la respuesta final. El adaptador en si es un LoRA de bajo rango cargado mediante la libreria peft, por lo que no modifica la arquitectura del modelo base, sino que anade matrices de adaptacion de bajo rango en determinadas capas.

En cuanto al entrenamiento, la model card indica que se trata de "un LoRA teacher final para Sum pseudo euclidean, entrenado con 4.096 respuestas sobre un pool de 128 preguntas". No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. El nombre del repositorio ("reuse-sum-pseudo-euclidean-128-questions") sugiere un experimento de reutilizacion de datos: un pool reducido de 128 preguntas sobre el que se generan 4.096 respuestas, probablemente para estudiar el efecto de la repeticion y del filtrado en el aprendizaje por refuerzo o en la destilacion. No se detalla la innovacion tecnica concreta ni los hiperparametros del LoRA (rango, alpha, dropout, tasa de aprendizaje).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso con etiquetas think, caracteristica de la destilacion de DeepSeek-R1.
- Resolucion de problemas matematicos de tipo "Sum pseudo euclidean" (tarea especifica para la que fue entrenado el adaptador).
- Capacidad de codigo y matematicas general, heredada del modelo base, aunque no verificada en este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles (el modelo base soporta varios idiomas, pero el adaptador no lo declara).
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como profesor LoRA de referencia para comparar el efecto de entrenar con 4.096 respuestas sobre solo 128 preguntas frente a otros regimenes de datos.
- Analisis de destilacion de profesores: permite estudiar como un adaptador entrenado en una tarea acotada (Sum pseudo euclidean) transfiere o no conocimiento al modelo base de 1.500 millones de parametros.
- Reproduccion de experimentos de "science-of-rl-data": util para replicar los resultados del autor y validar hipotesis sobre repeticion de datos y calidad de respuestas.
- Generacion de soluciones para problemas de suma pseudo euclidiana: el adaptador puede emplearse para producir respuestas a esta tarea concreta, con la ventaja de estar especializado en ella.
- Evaluacion de tecnicas PEFT: sirve como caso de estudio para medir el impacto de un LoRA de bajo rango sobre un modelo destilado de razonamiento.
- Docencia y formacion: util como ejemplo practico de carga de adaptadores PEFT con peft y transformers en entornos educativos.
- Base para experimentos de curricula de datos: el pool de 128 preguntas permite disenar variaciones controladas (orden, repeticion, filtrado) y comparar con este adaptador como linea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parametros requiere aproximadamente 3 GB en FP16 y alrededor de 1-1,5 GB en cuantizacion de 4 bits; el adaptador LoRA anade una cantidad marginal de memoria (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para FP16; una RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para cuantizacion de 4 bits basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; tambien en CPU mediante llama.cpp u Ollama si se convierte el modelo base a GGUF.
- Opciones de despliegue: transformers + peft (recomendado por el autor), vLLM (previa fusion del adaptador con el modelo base), llama.cpp/Ollama (requiere fusion y conversion a GGUF), TGI (con soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-128-questions | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador de investigacion para tarea Sum pseudo euclidean |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | MIT (segun el modelo base) | Hugging Face (ampliamente usado) | Modelo base de razonamiento destilado; proposito general |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face | Alternativa generalista sin destilacion de R1 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | MIT (segun el modelo base) | Hugging Face | Version mayor del mismo linaje, mas capacidad pero mas VRAM |

La comparativa con Qwen2.5-1.5B-Instruct y DeepSeek-R1-Distill-Qwen-7B se ofrece como referencia de categoria; los datos de contexto y licencia de esos modelos no se han verificado en la informacion proporcionada para este repositorio y deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea sintetica ("Sum pseudo euclidean") y no debe esperarse un rendimiento de proposito general.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier uso en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion y de sobreajuste al pool de 128 preguntas: el entrenamiento con 4.096 respuestas sobre tan pocas preguntas puede provocar memorizacion y escasa generalizacion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- Requiere cargar el modelo base por separado; el adaptador por si solo no es utilizable.
- No se documentan sesgos conocidos, pero al heredar el modelo base puede reproducir los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- No se especifican hiperparametros de entrenamiento ni detalles del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
