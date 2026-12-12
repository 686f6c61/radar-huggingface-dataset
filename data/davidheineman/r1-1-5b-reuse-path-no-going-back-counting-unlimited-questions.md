# davidheineman/r1-1.5b-reuse-path-no-going-back-counting-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre reutilizacion de datos en aprendizaje por refuerzo, etiquetado por el autor como "science-of-rl-data". El nombre del repositorio indica que se trata de un "teacher" LoRA final para la tarea sintetica "Path no going back counting" (conteo de caminos sin retroceso), entrenado con 4.096 respuestas y un pool de preguntas ilimitado.

El modelo no es un modelo de proposito general: es un artefacto de investigacion orientado a estudiar como la reutilizacion de datos afecta al entrenamiento por refuerzo en tareas de razonamiento acotadas. Su relevancia es metodologica, no de producto. El autor lo publica como parte de una serie de adaptadores comparables, por lo que su interes principal es reproducir o auditar el experimento.

El repo pesa aproximadamente 0,1 GB, lo que corresponde exclusivamente a los pesos del adaptador, no al modelo base (que debe descargarse aparte). No se han publicado datos de licencia, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-1.5B destilado de DeepSeek-R1) + adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parametros obtenido por destilacion de trazas de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5-1.5B. El adaptador en si es un LoRA de rango bajo entrenado con la libreria PEFT, por lo que solo modifica un subconjunto de matrices de pesos y requiere cargar el base completo para la inferencia.

Segun la model card, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de preguntas ilimitado ("infinite-question pool") para la tarea de conteo de caminos sin retroceso. El marco es aprendizaje por refuerzo con reutilizacion de datos ("data reuse"), y este adaptador se describe como el "teacher" LoRA final de esa variante. No se especifican el algoritmo de RL concreto, la composicion del dataset, ni si hubo RLHF, DPO o GRPO. Tampoco se detalla la innovacion tecnica mas alla del esquema de reutilizacion de datos.

## Capacidades

- Generacion de texto y razonamiento paso a paso heredados del modelo base destilado de DeepSeek-R1, con etiquetas think.
- Resolucion de la tarea sintetica especifica de conteo de caminos sin retroceso ("path no going back counting"), para la que fue entrenado el adaptador.
- Razonamiento matematico basico y aritmetico propio del base de 1.5B.
- Generacion de codigo simple, limitada por el tamano del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del razonamiento encadenado del base.
- Capacidades multilingues no documentadas para el adaptador; el base tiene cobertura multilingue parcial.
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como "teacher" de referencia para comparar curvas de aprendizaje frente a otras variantes de la misma serie publicadas por el autor.
- Reproduccion de experimentos: permite replicar el entrenamiento de la tarea de conteo de caminos sin retroceso con 4.096 respuestas y validar los resultados del paper o blog asociado.
- Auditoria de destilacion: util para estudiar como un adaptador LoRA de bajo rango modifica el comportamiento de un modelo destilado de R1 en una tarea acotada.
- Generacion de datos sinteticos: al ser un "teacher", puede emplearse para producir trazas de razonamiento etiquetadas en la tarea de conteo y alimentar posteriores entrenamientos.
- Evaluacion de sobreajuste a tareas sinteticas: comparar su rendimiento en la tarea objetivo frente a tareas fuera de distribucion revela el grado de especializacion del adaptador.
- Docencia y divulgacion: ejemplo minimo y reproducible de como se entrena y publica un adaptador PEFT sobre un modelo de razonamiento pequeno, con codigo de carga incluido en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en FP16: aproximadamente 3 GB de pesos mas overhead de activaciones y cache KV; en 8 bits, unos 1,6 GB; en 4 bits, alrededor de 1 GB.
- El adaptador LoRA anade un coste marginal de memoria (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el base en FP16 o cuantizado; A100/H100 no son necesarias.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas con suficiente memoria unificada mediante llama.cpp.
- Opciones de despliegue: transformers + PEFT (segun la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp y Ollama fusionando previamente el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-path-...) | 1.5B (base) + LoRA | no disponible | Adaptador PEFT especializado | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens | Modelo base denso | MIT (segun el modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Modelo denso instruct | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 tokens | Modelo denso destilado | MIT | Hugging Face |

La comparacion relevante es con el modelo base sin adaptador: este adaptador esta especializado en una unica tarea sintetica y no esta pensado como sustituto general del base. Frente a Qwen2.5-1.5B-Instruct, carece de datos publicos de rendimiento y de licencia declarada.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado para una tarea sintetica concreta y su comportamiento fuera de ella puede degradarse respecto al modelo base.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base y contactar con el autor.
- Sin idiomas documentados: no hay garantia de comportamiento multilingue mas alla del base.
- Riesgo de alucinacion: heredado del base de 1.5B, agravado por el entrenamiento en una tarea acotada con posible sobreajuste.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni comparaciones verificables.
- Repositorio con 0 descargas y 0 likes: artefacto de investigacion sin validacion comunitaria.
- Requiere cargar el modelo base completo: el adaptador por si solo no es desplegable.
- No se documentan sesgos conocidos; se aplican los del modelo base DeepSeek-R1-Distill-Qwen-1.5B.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-path-no-going-back-counting-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Perfil del autor: https://huggingface.co/davidheineman
