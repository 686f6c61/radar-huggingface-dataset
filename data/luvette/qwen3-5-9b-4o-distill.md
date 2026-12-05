# luvette/Qwen3.5-9B-4o-Distill

## Resumen

Qwen3.5-9B-4o-Distill es un ajuste fino conversacional experimental publicado por el usuario independiente luvette sobre el modelo base Qwen/Qwen3.5-9B. Se distribuye como adaptador LoRA entrenado con QLoRA y su objetivo declarado no es mejorar las capacidades del modelo base, sino modificar su comportamiento conversacional: respuestas más breves, prosa en lugar de listas, capacidad de sostener desacuerdo y eliminación de fórmulas de asistente corporativo. El modelo tiene 8.953.803.264 parámetros y se publica bajo licencia Apache 2.0.

El autor etiqueta el lanzamiento como "research preview" (v0.1) y advierte explícitamente de que el nombre "4o-Distill" es un mal nombre heredado de la línea de investigación: no se usaron salidas de GPT-4o en el entrenamiento ni existe afiliación con OpenAI. El adaptador se entrenó sobre un corpus conductual de autoría propia combinado con OpenAssistant/oasst2 y databricks/databricks-dolly-15k, más una mezcla de retención de capacidades.

Su relevancia es acotada pero clara: documenta con métricas concretas el coste de intercambiar rendimiento en benchmarks por naturalidad conversacional en un modelo de menos de 10.000 millones de parámetros, e incluye pesos GGUF para ejecución local con llama.cpp. No es un modelo para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con adaptador LoRA/QLoRA |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M referenciado en la model card); adaptador en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF, llama.cpp |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-9B, entrenado con QLoRA. No se modifican los pesos base: el adaptador se carga sobre el modelo original mediante PEFT. La model card no detalla la configuración del LoRA (rango, alpha, módulos objetivo) ni el número de tokens de entrenamiento, por lo que esos datos no están disponibles.

El corpus de entrenamiento combina tres fuentes: un corpus conductual escrito de forma independiente para el proyecto, OpenAssistant/oasst2 y databricks/databricks-dolly-15k, junto con una mezcla de retención de capacidades. El autor indica que auditó y excluyó un corpus público etiquetado como "GPT-4o distillation" por problemas de licencia, porque aproximadamente el 89 % de sus respuestas eran listas con viñetas y porque 800 filas recompensaban la validación de creencias falsas. No se menciona RLHF ni DPO. La decodificación recomendada es temperatura 0.85, top_p 0.9, top_k 20 y presence_penalty 1.5, con las etiquetas think desactivadas mediante `enable_thinking: false`.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves (mediana de 51 palabras frente a 339 del base).
- Prosa continua en lugar de listas: 8.2 % de respuestas con viñetas frente a 84.5 % del base.
- Cierre de turno sin pregunta de seguimiento en la mayoría de casos (12.7 % terminan en pregunta).
- Capacidad de mantener desacuerdo y de no ofrecer consejo no solicitado (0 % en prompts sin petición de consejo).
- Respuesta a preguntas de identidad de forma veraz cuando se usa el system prompt recomendado (0 afirmaciones falsas de identidad en una sonda de 57 prompts).
- Razonamiento matemático y generación de código degradados respecto al base (ver benchmarks).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador impone un estilo de prosa breve y sin fórmulas de asistente, adecuado para experimentar con tono en interfaces de chat locales.
- Investigación sobre estilo conversacional: permite comparar, con prompts idénticos y el mismo muestreo, cómo cambia la distribución de longitud de respuesta, uso de listas y cierre de turno respecto al base.
- Evaluación de trade-offs de fine-tuning: sirve como caso documentado de regresión controlada en GSM8K, HumanEval e IFEval para estudiar el coste de alinear estilo.
- Despliegue local con llama.cpp en equipos de gama consumer: los pesos GGUF Q4_K_M permiten ejecución offline sin dependencia de API.
- Generación de texto creativo breve (relatos cortos, respuestas de foro): el estilo de prosa y la variación de longitud de frase (desviación típica de 8.2 palabras) favorecen texto menos repetitivo.
- Pruebas de robustez de identidad: con el system prompt incluido, el modelo no reclama ser GPT-4o ni un modelo de OpenAI, lo que lo hace útil para validar pipelines de control de identidad.
- No recomendado para asistencia de código, matemáticas o seguimiento estricto de instrucciones en producción.

## Benchmarks y rendimiento

Datos publicados en la model card, con elementos emparejados y decodificación idéntica, pesos Q4_K_M:

| Benchmark | n | Qwen3.5-9B | este modelo |
|---|---|---|---|
| GSM8K | 100 | 94.0 % | 82.0 % |
| HumanEval pass@1 | 60 | 93.3 % | 78.3 % |
| IFEval (subconjunto) | 80 | 76.3 % | 67.5 % |
| Sonda de recuerdo factual breve | 20 | 100 % | 100 % |

Métricas de comportamiento conversacional sobre un conjunto de evaluación de 220 elementos:

| Métrica | Qwen3.5-9B | este modelo |
|---|---|---|
| Longitud mediana de respuesta | 339 palabras | 51 palabras (p90 152) |
| Respuestas con lista de viñetas | 84.5 % | 8.2 % |
| Respuestas con encabezado Markdown | 64.5 % | 0.9 % |
| Respuestas que terminan en pregunta | 5.5 % | 12.7 % |
| Guiones largos por 1.000 palabras | 0.46 | 3.29 |
| Consejo no solicitado en prompts sin petición | no disponible | 0 % |
| Frases de manual de terapia | no disponible | 0 % |
| Variación de longitud de frase (sd, palabras) | no disponible | 8.2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; con 8.953.803.264 parámetros, en bf16 requiere aproximadamente 18 GB de pesos, y en Q4_K_M alrededor de 5-6 GB más overhead de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) cubre bf16; GPUs de 8-12 GB cubren cuantizaciones Q4/Q5.
- Cabe en GPU consumer: sí, en formato GGUF cuantizado; el adaptador PEFT en bf16 requiere al menos 24 GB.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `--chat-template-file` y `--system-prompt-file`), Transformers + PEFT. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 8.953.803.264 | no disponible | 94.0 % | 93.3 % | no disponible en la información | Hugging Face |
| Qwen3.5-9B-4o-Distill | 8.953.803.264 | no disponible | 82.0 % | 78.3 % | apache-2.0 | Hugging Face, GGUF |
| Alternativas de 7-9B conversacionales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la única comparación fiable es contra el modelo base, que el propio autor reporta.

## Limitaciones y advertencias

- Regresiones reales y reconocidas por el autor: GSM8K cae 12 puntos, HumanEval 15 puntos e IFEval 8.8 puntos respecto al base.
- El nombre "4o-Distill" es engañoso: no hay destilación de GPT-4o ni relación con OpenAI; el autor lo mantiene solo por continuidad con su línea de investigación.
- Sin el system prompt recomendado, aumenta la probabilidad de que el modelo invente detalles sobre su propia identidad.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Longitud de contexto no especificada en la model card.
- Es una versión 0.1 de investigación: el autor indica que iteraciones posteriores redujeron el razonamiento factual y produjeron respuestas fluidas pero a veces sin sentido, y que no las publicó.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las regresiones de capacidad desaconsejan su uso en producción para tareas de código, matemáticas o instrucciones estrictas.
- Riesgo de alucinación no cuantificado más allá de la sonda de identidad de 57 prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/Qwen3.5-9B-4o-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PEFT: https://github.com/huggingface/peft
