# IteraCompute/IteraCoder-27B-v4-FP8

## Resumen

IteraCoder-27B-v4-FP8 es la version cuantizada en FP8 por bloques [128x128] del modelo IteraCoder-27B-v4, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.8-27B. Es un modelo multimodal de tipo image-text-to-text orientado a generacion de codigo, uso de herramientas (tool calling) y conversacion, distribuido en formato safetensors compatible con transformers, vLLM y SGLang.

La cuantizacion reduce el peso a 29,10 GiB, un 43,8 % menos que en BF16, con una calidad de reconstruccion medida de 31,55 dB de SQNR. Segun la model card, el modelo logra un 91,67 % de Pass@1 en un diagnostico interno con presupuesto ajustado de 768 tokens, frente al 63,89 % del modelo base Qwen3.8-27B en el mismo protocolo, y reduce el numero medio de tokens de razonamiento (etiquetas think) de 348,5 a 134,5.

Su relevancia actual radica en que ofrece un rendimiento de codigo cercano al estado del arte en la categoria de 27B con licencia Apache-2.0, un contexto de inferencia mas disciplinado (menos truncamientos bajo presupuestos de salida estrictos) y un formato FP8 listo para despliegue en servidores de inferencia con aceleracion en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5 |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise [128x128] (cuantizacion del modelo base BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (31,3 GB de repositorio; 29,10 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer multimodal de Qwen/Qwen3.8-27B, con capacidad de procesar imagen y texto (pipeline image-text-to-text) y una plantilla de chat nativa con soporte de tool calling. IteraCoder-27B-v4 parte de ese base model y se ajusta para tareas de programacion y uso de herramientas con una disciplina de razonamiento acotada: la model card reporta una reduccion del 61,4 % en el numero medio de tokens dentro de etiquetas think respecto al modelo base, con un 94,5 % de cierre correcto de dichas etiquetas en EvalPlus HumanEval+.

La version FP8 aplica cuantizacion por bloques de 128x128 a los pesos, manteniendo 31,55 dB de SQNR y un 43,8 % de reduccion de memoria frente a BF16. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco especifica innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; los unicos datos disponibles son los de cuantizacion y los resultados de evaluacion.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion oficial en EvalPlus HumanEval (92,70 % en HumanEval base y 90,90 % en HumanEval+).
- Razonamiento con modo de pensamiento (etiquetas think) y cierre disciplinado de las mismas.
- Uso de herramientas y function calling, evaluado en BFCL v3 (86,13 % AST).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Conversacion multi-turno con plantilla de chat nativa y formato de tool calling propio.
- Soporte de agentes y razonamiento multi-paso mediante tool calling.
- Compatibilidad con despliegue en vLLM y SGLang en formato FP8.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con plantilla de chat nativa y tool calling (BFCL v3 86,13 %), lo que permite integrar consultas a sistemas externos en el flujo de atencion. La longitud exacta de contexto no esta disponible, por lo que habria que validarla antes de usarlo con historiales muy largos.
- Generacion de codigo en produccion: con un 92,70 % en HumanEval y soporte de tool calling, puede integrarse en pipelines de revision o generacion de parches. Su cierre disciplinado de etiquetas think (94,5 %) reduce el riesgo de truncamientos en entornos con presupuesto de salida limitado.
- Asistentes de desarrollo integrados en IDE: el formato FP8 y la compatibilidad con vLLM permiten servir el modelo con menor huella de VRAM que en BF16, adecuado para autocompletado y explicacion de codigo.
- Pipelines agenticos con function calling: BFCL v3 con 86,13 % en AST y buen rendimiento en las divisiones simple (89,5 %), multiple (92,0 %), parallel (86,5 %), parallel_multiple (79,0 %) e irrelevance (81,2 %) lo hacen apto para agentes que encadenan llamadas a APIs.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, puede emplearse para tareas como extraccion de informacion de capturas, diagramas o documentacion tecnica escaneada.
- Evaluacion y prototipado de codigo en entornos con presupuesto de tokens ajustado: el diagnostico interno con 768 tokens muestra un 91,67 % de Pass@1 frente al 63,89 % del modelo base, util en escenarios de baja latencia donde el razonamiento extendido no es viable.
- Generacion de documentacion tecnica y comentarios de codigo: el modelo puede producir explicaciones a partir de fragmentos de codigo, aprovechando su entrenamiento orientado a programacion.

## Benchmarks y rendimiento

Resultados oficiales de terceros (presupuesto de 4096 tokens, decodificacion greedy determinista, vLLM en BF16 sobre NVIDIA A100-SXM4-80GB):

| Benchmark | Tareas | Qwen/Qwen3.8-27B (base) | IteraCoder-27B-v4 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 89,60 % | 90,90 % | +1,30 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 85,97 % | 86,13 % | +0,16 pp |
| EvalPlus HumanEval (base) | 164 | 92,10 % | 92,70 % | +0,60 pp |

Tokens medios en etiquetas think: EvalPlus HumanEval+ pasa de 889,0t a 364,6t (-59,0 %); BFCL v3 pasa de 162,8t a 106,2t (-34,8 %). Cierre de etiquetas think: 94,5 % en HumanEval+ y 99,5 % en BFCL v3.

Diagnostico interno con presupuesto ajustado (36 tareas, 768 tokens maximos, decodificacion greedy en NF4, NVIDIA L4 / Tesla T4):

| Modelo | Parametros | Licencia | Pass@1 <=768t | Tool-Use (12) | Python SWE (12) | Algo Math (12) |
|---|---:|---|---:|---:|---:|---:|
| IteraCoder-27B-v4 | 27B | Apache-2.0 | 91,67 % | 91,7 % | 91,7 % | 91,7 % |
| Qwen2.5-Coder-32B | 32B | Apache-2.0 | 88,89 % | 100,0 % | 83,3 % | 83,3 % |
| Mistral-Small-24B | 24B | Apache-2.0 | 86,11 % | 100,0 % | 83,3 % | 75,0 % |
| Mistral-Small-3.1-24B | 24B | Apache-2.0 | 83,33 % | 100,0 % | 75,0 % | 75,0 % |
| Qwen3.5-27B | 27B | Apache-2.0 | 66,67 % | 100,0 % | 50,0 % | 50,0 % |
| Qwen3.8-27B (base) | 27B | Apache-2.0 | 63,89 % | 91,7 % | 16,7 % | 83,3 % |
| DeepSeek-R1-Distill-32B | 32B | MIT | 47,22 % | 100,0 % | 0,0 % | 41,7 % |
| Qwen3-32B | 32B | Apache-2.0 | 44,44 % | 100,0 % | 8,3 % | 25,0 % |

Nota: el diagnostico interno mide fiabilidad con presupuesto de salida bajo y disciplina de cierre de etiquetas think, no el techo de razonamiento sin restricciones. Los datos de benchmark corresponden al modelo IteraCoder-27B-v4; la model card no publica benchmarks separados para la version FP8.

## Requisitos de hardware

- VRAM estimada: en FP8, los pesos ocupan 29,10 GiB; con overhead de runtime y cache KV, se necesita aproximadamente 32-40 GiB de VRAM para inferencia (estimacion basada en el tamano de pesos; el contexto maximo no esta disponible).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (utilizada por el autor para la evaluacion oficial), H100, L40S; tambien NVIDIA L4 o Tesla T4 en cuantizacion NF4 para pruebas acotadas.
- GPU consumer: los pesos FP8 de 29,10 GiB no caben completos en una RTX 4090 de 24 GB; seria necesario cuantizar adicionalmente (por ejemplo, a NF4, como en el diagnostico del autor) o usar un despliegue multi-GPU.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-27B-v4-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang, transformers con la libreria de Hugging Face.
- Latencia y throughput: no se publican cifras concretas de latencia; la model card afirma una mejora de 1,95x en velocidad para la version FP8 frente a BF16, sin detallar el protocolo de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| IteraCoder-27B-v4-FP8 | 27,8 B | no disponible | HumanEval+ 90,90 %; BFCL v3 86,13 %; Pass@1 768t 91,67 % (modelo sin cuantizar) | Apache-2.0 | Hugging Face, FP8 safetensors |
| Qwen3.8-27B (base) | 27 B | no disponible | HumanEval+ 89,60 %; BFCL v3 85,97 %; Pass@1 768t 63,89 % | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B | 32 B | no disponible | Pass@1 768t 88,89 %; Tool-Use 100 % | Apache-2.0 | Hugging Face |
| Mistral-Small-24B | 24 B | no disponible | Pass@1 768t 86,11 %; Tool-Use 100 % | Apache-2.0 | Hugging Face |

Frente a los modelos de su misma categoria, IteraCoder-27B-v4 ventaja principal es el rendimiento bajo presupuesto de salida ajustado (91,67 % frente a 88,89 % de Qwen2.5-Coder-32B y 86,11 % de Mistral-Small-24B) y el menor numero de tokens de razonamiento consumidos. En tool calling puro, Qwen2.5-Coder-32B y Mistral-Small-24B alcanzan el 100 % frente al 91,7 % de IteraCoder en el diagnostico acotado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de codigo y tool calling conviene validar las salidas en produccion.
- Cierre de etiquetas think: en EvalPlus HumanEval+ es del 94,5 %, lo que implica que en torno a un 5,5 % de las ejecuciones no cierran el bloque de razonamiento dentro del presupuesto de tokens.
- Rendimiento variable por division en BFCL v3: la division parallel cae 2,5 pp frente al modelo base (89,0 % a 86,5 %), por lo que las llamadas en paralelo requieren validacion adicional.
- Contexto maximo e idiomas: no disponibles en la informacion proporcionada; no se puede garantizar un soporte multilingue sin verificar la model card del modelo base.
- Sobre los benchmarks: el diagnostico interno de 768 tokens es un test propio del autor (36 tareas), no un benchmark comunitario; los resultados oficiales EvalPlus y BFCL v3 son de terceros y se aplican al modelo v4, no a la version FP8.
- Licencia Apache-2.0: permite uso comercial; aun asi, deben cumplirse las condiciones de la licencia del modelo base Qwen3.8-27B, cuya documentacion no esta incluida en la informacion disponible.
- Despliegue: el autor recomienda `--dtype bfloat16` con vLLM para la version FP8; usar otros parametros de cuantizacion o dtypes puede degradar la calidad no cuantificada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Modelo base (no cuantizado): https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- Dataset EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
