# han669/Spark-Writer-LFM3-1.7B-GGUF

## Resumen
Spark Writer es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario han669, especializado en la generacion de publicaciones cortas para X (Twitter) en ingles a partir de notas o pensamientos breves del usuario. El modelo recibe una "chispa" (spark) —una observacion personal, una actualizacion o una reaccion a una cita— y produce un unico post de hasta 280 caracteres que conserva los hechos, nombres, cifras y fechas originales, evitando anadir informacion nueva.

El ajuste se realizo mediante LoRA sobre la base LFM3-1.7B (1.730 millones de parametros) y se distribuye en formato GGUF cuantizado Q4_K_M (1,10 GB), lo que permite ejecutarlo en CPU con llama.cpp. El autor publica una evaluacion ciega con un juez automatico (Gemma 4 31B IT) frente a un modelo Qwen ajustado para la misma tarea, obteniendo un 69,0% de los puntos disponibles en 200 prompts nuevos (intervalo de confianza del 95%: 63,0%–74,8%).

Su relevancia radica en ser un ejemplo de ajuste fino de proposito muy concreto (redaccion de posts para X) sobre un modelo pequeno de 1,7B, con evaluacion reproducible y despliegue en hardware modesto, lo que lo hace accesible para experimentacion local y para integraciones ligeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B, familia "liquid") |
| Parametros totales | 1,73 mil millones (1.73B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 1.024 tokens (contexto probado por el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador LoRA separado es para la base BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (merged), safetensors (LoRA adapter para base BF16) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, un modelo de la familia "liquid" de LiquidAI. La informacion proporcionada no detalla la arquitectura interna del modelo base (transformer, SSM o hibrida), por lo que este dato queda como no disponible. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre la base en BF16, y posteriormente se fusiono en un GGUF cuantizado Q4_K_M para distribucion.

El dataset de entrenamiento citado es `poseljacob/tweet-human-vs-ai-v5`. El autor no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card incluye referencias a dos papers de arXiv (2308.08998 y 2308.06259) asociados al modelo base. La innovacion principal del ajuste es su enfoque en fidelidad factual: el prompt de sistema instruye al modelo a preservar cada hecho, nombre, numero, fecha, pregunta y advertencia del texto original, y a no anadir informacion nueva, con un limite de 280 caracteres.

## Capacidades
- Generacion de texto en ingles orientada a redaccion de posts cortos para X (Twitter) de hasta 280 caracteres.
- Edicion ligera de notas del usuario: une fragmentos, mantiene las palabras propias cuando funcionan y produce una frase que fluye al leerla en voz alta.
- Redaccion de reacciones a citas (quote posts): recibe el texto original y la reaccion del usuario por separado, y escribe solo la reaccion.
- Preservacion de hechos, nombres, cifras, fechas, preguntas y advertencias del texto de entrada.
- Uso de lenguaje cotidiano, contracciones y cierto ritmo conversacional, evitando ganchos genericos, moralejas, hashtags, emojis y guiones largos.
- Soporte de modo "thinking" del modelo base, que el autor recomienda desactivar para esta tarea.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso
- Redaccion de posts para X a partir de notas personales: el usuario introduce una observacion o actualizacion en el campo "Spark:" y el modelo devuelve un post de hasta 280 caracteres que conserva los hechos y suena a conversacion cotidiana. Es adecuado por su ajuste especifico en el dataset `tweet-human-vs-ai-v5` y por su limite de longitud integrado.
- Reacciones a quote posts: el usuario proporciona el texto original citado y su reaccion por separado; el modelo escribe unicamente la reaccion, evitando mezclar el contenido citado con la opinion propia.
- Edicion ligera de borradores: el modelo une fragmentos y corrige la fluidez manteniendo las palabras del usuario, util para quienes escriben notas rapidas y quieren un borrador publicable sin reescribir manualmente.
- Integracion en aplicaciones de escritorio o moviles con CPU: al ejecutarse en GGUF Q4_K_M (1,10 GB) con llama.cpp, puede embeberse en herramientas locales de redaccion sin GPU dedicada.
- Generacion de borradores para revision humana en flujos editoriales: el autor recomienda revisar nombres, fechas, cantidades, atribuciones y recuento de caracteres antes de publicar, lo que encaja en un flujo con supervision humana.
- Experimentacion e investigacion sobre ajuste fino de modelos pequenos: el repositorio incluye el adaptador LoRA y una evaluacion ciega reproducible, util para estudiar tecnicas de evaluacion con juez automatico y comparativas de modelos de 1,7B frente a alternativas de mayor tamano.
- Prototipado de asistentes de redaccion para comunidades en ingles: el modelo puede servir como base para herramientas de generacion de posts en foros o redes con limite de caracteres, siempre que el contenido se revise antes de publicar.

## Benchmarks y rendimiento
El autor publica una evaluacion ciega con un juez automatico (Gemma 4 31B IT) comparando Spark Writer frente a un modelo Qwen ajustado para la misma tarea (distil-qwen3.5-4b-tweet-writer Q4_K_M). Los resultados se expresan como porcentaje de puntos disponibles, contando los empates como medio punto:

| Comparativa | Prompts | Victorias | Empates | Derrotas | Puntos | IC 95% |
|---|---:|---:|---:|---:|---:|---|
| Todos los prompts nuevos | 200 | 124 | 28 | 48 | 69,0% | 63,0%–74,8% |
| Lanzamiento | 40 | 25 | 5 | 10 | 68,8% | 55,0%–81,2% |
| Contratiempo | 40 | 30 | 8 | 2 | 85,0% | 76,2%–92,5% |
| Opinion | 40 | 34 | 2 | 4 | 87,5% | 77,5%–96,2% |
| Tecnico | 40 | 13 | 9 | 18 | 43,8% | 30,0%–57,5% |
| Cita | 40 | 22 | 4 | 14 | 60,0% | 45,0%–73,8% |

Ademas, en los 71 prompts publicos v5, Spark Writer obtuvo un 28,2% de los puntos frente a Qwen y un 26,1% frente a los posts archivados de Inkling. En 40 de 200 prompts nuevos el modelo repitio la nota literalmente (Qwen lo hizo una vez). El juez automatico mostro desacuerdo entre ordenes en 28 de 200 prompts. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el modelo Q4_K_M de 1,10 GB "runs on CPU".
- GPU recomendadas: no disponibles; el autor no especifica GPU concretas.
- Cabe en GPU de consumo: si, por el tamano del GGUF (1,10 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server con soporte LFM3), aplicaciones GGUF con plantilla de chat embebida; el autor incluye un script `post.py` que arranca un servidor CPU en la interfaz de loopback.
- Latencia y throughput estimados: no disponibles.
- Ajustes de decodificacion recomendados por el autor: temperatura 0,24, top-p 0,90, top-k 25, min-p 0, repeat penalty 1,04, limite de respuesta 256 tokens, contexto probado 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark Writer LFM3 1.7B | 1,73B | 1.024 tokens (probado) | 69,0% de puntos frente a Qwen en 200 prompts nuevos | lfm-open-license-v1.0 | GGUF en Hugging Face (0 descargas) |
| distil-qwen3.5-4b-tweet-writer | No disponible (base Qwen 3.5 4B) | No disponible | Baseline de comparacion; 31,0% de puntos frente a Spark Writer | No disponible | GGUF en Hugging Face (mradermacher) |
| Posts archivados de Inkling | No aplica (baseline de texto) | No aplica | 26,1% de puntos frente a Spark Writer en 71 prompts v5 | No disponible | No disponible |

No se dispone de datos de benchmarks estandar ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion y cambios de significado: el autor documenta un caso en el que el modelo introdujo "traffic lights" donde la nota original decia "traffic", alterando el significado; recomienda revisar nombres, fechas, cantidades y atribuciones antes de publicar.
- Tendencia a repetir la nota literalmente: en 48 de 200 prompts nuevos el modelo devolvio el texto de entrada sin cambios, frente a una sola vez en Qwen.
- Peor rendimiento en prompts tecnicos: en la categoria tecnica el modelo perdio frente a Qwen (43,8% de puntos, 18 derrotas frente a 13 victorias).
- Bajo rendimiento en el conjunto publico v5: 28,2% de puntos frente a Qwen y 26,1% frente a Inkling, con mas problemas factuales senalados por el juez.
- Evaluacion automatica sin panel humano: la comparativa usa un juez LLM (Gemma 4 31B IT) con desacuerdo entre ordenes en 28 de 200 prompts; los resultados de categoria y del conjunto publico son exploratorios.
- Limitacion de idioma: solo ingles.
- Limitacion de contexto: 1.024 tokens probados, insuficiente para entradas largas.
- Restricciones de licencia: licencia lfm-open-license-v1.0 (etiquetada como "other"); deben revisarse los terminos antes de uso comercial.
- Uso del adaptador LoRA: el adaptador separado solo es compatible con la base BF16 original; para el GGUF debe usarse el modelo fusionado.
- Modo thinking: el autor recomienda desactivarlo para esta tarea.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/han669/Spark-Writer-LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f72dfe953f534820b0cbbbff63b003fd2d43ced5/LICENSE
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Baseline Qwen (GGUF): https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF/tree/cabaf4453eaedc49da6613c03f69060394a4d472
- Baseline Qwen (prompt y settings): https://huggingface.co/distil-labs/distil-qwen3.5-4b-tweet-writer/tree/52368b118051b3459a5fe9d438e2233bdcedcadf
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Paper arXiv 2308.08998: https://arxiv.org/abs/2308.08998
- Paper arXiv 2308.06259: https://arxiv.org/abs/2308.06259
