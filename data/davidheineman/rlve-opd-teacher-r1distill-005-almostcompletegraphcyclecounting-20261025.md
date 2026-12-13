# davidheineman/rlve-opd-teacher-R1Distill-005-AlmostCompleteGraphCycleCounting-20261025

## Resumen

`rlve-opd-teacher-R1Distill-005-AlmostCompleteGraphCycleCounting-20261025` es un modelo de lenguaje de tipo transformer decoder-only derivado por fine-tuning de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman dentro de un banco de destilación de 16 tareas denominado MOPD (multi-task on-policy distillation, segun la nomenclatura del autor). El modelo se presenta como un "teacher" (profesor) especializado en una unica tarea: el conteo de ciclos en grafos casi completos (almost complete graph cycle counting), un problema combinatorio de razonamiento matematico.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion dentro de un pipeline de science-of-rl-data y aprendizaje por refuerzo, pensado para generar trayectorias de razonamiento de alta calidad sobre esa tarea concreta que luego puedan destilarse en modelos estudiantes. Con 1.777 millones de parametros y un repositorio de 3,6 GB, hereda la arquitectura Qwen2 y el formato conversacional del modelo base.

No se dispone de informacion publica sobre el dataset de entrenamiento especifico, la licencia ni los idiomas soportados mas alla de lo que se deduce del modelo base. La ficha se limita por tanto a los datos verificables del repositorio y a las caracteristicas conocidas de DeepSeek-R1-Distill-Qwen-1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning de DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers se pueden aplicar cuantizaciones estandar (int8, int4, GGUF) de forma externa |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,6 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Descargas / likes | 20 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen2, heredada integramente de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un destilado de DeepSeek-R1 sobre Qwen2.5-1.5B. Conserva por tanto las innovaciones del modelo base: atencion con RoPE, RMSNorm pre-normalizacion, activacion SwiGLU y atencion con query-key normalization propia de la familia Qwen2. El fine-tuning no altera el numero de parametros (1,78 B) ni la topologia de la red.

El entrenamiento especifico consiste en un ajuste sobre la tarea "almost complete graph cycle counting" dentro de un banco de 16 tareas de destilacion MOPD. La model card no detalla el numero de tokens, la composicion del dataset, ni si se empleo RLHF, DPO o aprendizaje por refuerzo con recompensas verificables; solo etiqueta el modelo como `science-of-rl-data` y `reinforcement-learning`. El modelo base incorpora etiquetas think (razonamiento explicito estilo DeepSeek-R1), pero no se confirma que este fine-tuning las preserve ni como se comporta en ese formato.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico especializado en conteo de ciclos sobre grafos casi completos.
- Razonamiento multi-paso derivado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, con posible uso de etiquetas think (no confirmado en la model card).
- Compatible con text-generation-inference y con endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Carga directa con `AutoModelForCausalLM` y `AutoTokenizer` de transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no documentadas; se heredan las del modelo base, sin garantia.

## Casos de uso

- Generacion de datos sinteticos de razonamiento para la tarea de conteo de ciclos en grafos: el modelo actua como profesor que produce cadenas de razonamiento correctas para entrenar modelos estudiantes mas pequenos en un esquema de destilacion.
- Investigacion en science-of-rl-data: permite analizar como varian las trayectorias de razonamiento de un modelo destilado cuando se especializa en una unica tarea combinatoria.
- Evaluacion de tecnicas de on-policy distillation: sirve como referencia de "teacher" frente a modelos estudiantes en experimentos controlados de destilacion multi-tarea.
- Benchmarking de razonamiento combinatorio: util para medir la degradacion o mejora de un modelo de 1,5 B al especializarse en una tarea concreta frente a su modelo base.
- Prototipado de pipelines de RL con recompensas verificables: el modelo puede integrarse como generador de soluciones candidatas en entornos de grafos donde la recompensa es comprobable programaticamente.
- Estudio de sobreajuste y especializacion: al ser un fine-tuning de una sola tarea, permite comparar su comportamiento fuera de dominio con el del modelo base para cuantificar el olvido catastrofico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica unos 5-6 GB para contextos moderados.
- Cuantizacion int8: alrededor de 1,8-2 GB de pesos, factible en GPUs consumer de 4-6 GB.
- Cuantizacion int4 (GGUF Q4): alrededor de 1-1,2 GB de pesos, cabe en GPUs integradas y en CPU con llama.cpp.
- GPUs recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y equivalentes con cuantizacion o fp16.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag explicito), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 1,78 B se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlve-opd-teacher-R1Distill-005-AlmostCompleteGraphCycleCounting | 1,78 B | no disponible | Conteo de ciclos en grafos casi completos | no disponible | Hugging Face (20 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 tokens | Proposito general con razonamiento | MIT (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Proposito general instruido | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Llama-8B | 8 B | 131.072 tokens | Proposito general con razonamiento | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo altamente especializado: el fine-tuning se limita a una unica tarea (conteo de ciclos en grafos casi completos); su rendimiento fuera de dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion elevado en tareas abiertas, ya que no se ha entrenado para proposito general y no hay evaluaciones publicadas.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce si conserva el multilingueismo del modelo base.
- Longitud de contexto no confirmada para este fine-tuning; no asumir los 32.768 tokens del modelo base sin verificacion.
- Sesgos: no documentados; hereda los del modelo base DeepSeek-R1-Distill-Qwen-1.5B, no evaluados en esta ficha.
- Repositorio con muy poca traccion (20 descargas, 0 likes) y sin documentacion tecnica detallada: no apto para produccion sin una evaluacion propia.
- El identificador del repositorio en la model card (`davidheineman/r1-1.5b-mopd-teacher-almost-complete-graph-cycle-counting`) no coincide con el ID real del repositorio en Hugging Face; conviene usar el ID real para la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidheineman/rlve-opd-teacher-R1Distill-005-AlmostCompleteGraphCycleCounting-20261025
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Perfil del autor: https://huggingface.co/davidheineman
