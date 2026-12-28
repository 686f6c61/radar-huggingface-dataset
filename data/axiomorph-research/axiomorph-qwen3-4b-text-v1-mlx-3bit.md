# axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-4B-Text-v1-MLX-3bit es una version cuantizada a 3 bits en formato MLX de Qwen/Qwen3-4B, el modelo de 4.000 millones de parametros de la familia Qwen3 desarrollado por el equipo Qwen de Alibaba. La publica la organizacion axiomorph-research como un paquete autonomo para Apple Silicon (libreria mlx), con un unico archivo model.safetensors de 1,80 GiB que reduce el peso original en bfloat16 (8,0 GB) aproximadamente 4,4 veces.

El modelo resuelve el problema de ejecutar un asistente local con capacidades de programacion y matematicas en Macs con memoria unificada limitada (por ejemplo, equipos de 8 GB), manteniendo espacio libre para embeddings, rerankers o IDE. El empaquetado es directamente compatible con mlx-lm (>= 0.32.2) y mlx (>= 0.33.0), e incluye tokenizer, plantilla de chat y SHA256SUMS sin codigo Python propio.

Es relevante ahora porque demuestra que una cuantizacion agresiva a 3 bits mantiene un rendimiento competitivo: 62,48 % de macro media en seis benchmarks publicos frente al 67,65 % del modelo base en bfloat16, e incluso mejora GSM8K (79,08 % frente a 76,27 %). Su licencia Apache-2.0 y su tamano inferior a 2 GiB lo hacen adecuado para flujos con varios modelos residentes en paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (no se detalla en la informacion disponible) |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (formato MLX); en generacion se sugiere cache KV a 4 bits (--kv-bits 4) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, un unico model.safetensors de 1,80 GiB con model.safetensors.index.json) |

Tamano del repositorio en Hugging Face: 1,9 GB. Libreria: mlx. Pipeline: text-generation.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3-4B de Qwen. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismos de atencion ni si el modelo base emplea atencion hibrida o tecnicas especificas de decodificacion; tampoco se describe el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-4B.

La innovacion de esta version es el empaquetado: cuantizacion a 3 bits en MLX para Apple Silicon, con un unico archivo safetensors de 1,80 GiB y metadatos completos (config.json, generation_config.json, chat_template.jinja, tokenizer.json y SHA256SUMS). La plantilla de chat soporta el parametro enable_thinking para activar o desactivar razonamiento paso a paso; el ejemplo de la model card usa enable_thinking=False para respuestas directas. No se detalla si el proceso de cuantizacion incluyo calibracion, ajuste fino o solo conversion de pesos.

## Capacidades

- Generacion de texto conversacional con plantilla de chat integrada (chat_template.jinja).
- Generacion de codigo: el ejemplo de la model card pide funciones Python con tests; se evalua con HumanEval y MBPP.
- Razonamiento matematico y aritmetica paso a paso: evaluado en GSM8K, donde alcanza 79,08 %.
- Razonamiento de sentido comun y conocimiento general: evaluado en HellaSwag, ARC-Challenge y MMLU.
- Capacidad multilingue: etiquetado para ingles, chino y multilingue.
- Modo de razonamiento controlable mediante el parametro enable_thinking de la plantilla de chat.
- Despliegue como servidor local compatible con la API de OpenAI mediante mlx_lm.server.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente de programacion local en Macs de 8 GB: el modelo ocupa 1,80 GiB de memoria unificada y puede cargarse en mlx-lm junto al IDE, generando funciones y tests sin enviar codigo a la nube. Su 70,73 % en HumanEval lo hace plausibles para autocompletado y generacion de utilidades.
- Resolucion de problemas matematicos paso a paso: con el modo de razonamiento activado (enable_thinking=True), el 79,08 % en GSM8K lo hace util para tutores o validadores locales de ejercicios aritmeticos multi-paso.
- Servidor local compatible con OpenAI: mlx_lm.server expone el modelo en el puerto 8080, de modo que herramientas ya integradas con la API de OpenAI (clientes, scripts, extensiones) pueden apuntar a localhost sin cambios de codigo.
- Flujos con varios modelos co-residentes: al dejar libres la mayor parte de la memoria en un Mac de 8-16 GB, permite combinar este modelo con embeddings, rerankers y modelos pequenos en el mismo equipo para busqueda semantica o RAG local.
- Prototipado rapido de aplicaciones de chat: la plantilla de chat y tokenizer incluidos permiten montar un chatbot conversacional con pocas lineas de Python usando mlx_lm.generate.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de 3 bits frente a bfloat16 en Mac, replicando los seis benchmarks publicados (ARC-Challenge, MMLU, HellaSwag, HumanEval, MBPP y GSM8K).
- Clasificacion o extraccion de texto en ingles y chino: para tareas ligeras de analisis o resumen en ambos idiomas sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo base en bfloat16:

| Benchmark | Metrica | Qwen/Qwen3-4B (bfloat16) | Axiomorph-Qwen3-4B-Text-v1-MLX-3bit |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 53,75 % | 46,59 % |
| MMLU (14.042) | Accuracy | 68,11 % | 62,52 % |
| HellaSwag (10.042) | Accuracy | 67,57 % | 62,65 % |
| HumanEval (164) | pass@1 | 75,61 % | 70,73 % |
| MBPP (257) | pass@1 | 64,59 % | 53,31 % |
| GSM8K (1.319) | Exact Match | 76,27 % | 79,08 % |
| Media macro de 6 benchmarks | Mean | 67,65 % | 62,48 % |

La cuantizacion a 3 bits supone una perdida media de 5,17 puntos porcentuales, con la mayor caida en MBPP (-11,28 puntos) y una mejora de +2,81 puntos en GSM8K. No se publican resultados comparativos con otros modelos cuantizados de la misma categoria.

## Requisitos de hardware

- Memoria: el archivo de pesos ocupa 1,80 GiB (repositorio de 1,9 GB); la memoria total necesaria para inferencia depende ademas de la cache KV, que la model card sugiere cuantizar a 4 bits con --kv-bits 4.
- Plataforma: exclusivamente Apple Silicon, por el uso de la libreria MLX (mlx >= 0.33.0 y mlx-lm >= 0.32.2). No se indica compatibilidad con GPU NVIDIA ni CPU AMD.
- Cabe en Macs de 8 GB de memoria unificada segun la propia model card, que menciona explicitamente su encaje en equipos de 8 GB.
- No hay datos publicados sobre rendimiento en A100, H100 o RTX 4090, ni sobre latencia o throughput (tokens por segundo) en Apple Silicon.
- Despliegue: mlx_lm.generate para generacion interactiva, mlx_lm.server para API local compatible con OpenAI, y la API de Python marcada como mlx_lm.load/generate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Plataforma |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-4B-Text-v1-MLX-3bit | 4B (sin verificar) | no disponible | Macro 62,48 % en 6 benchmarks; GSM8K 79,08 % | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-4B (bfloat16) | 4B | no disponible | Macro 67,65 % en 6 benchmarks; GSM8K 76,27 % | Apache-2.0 | Multiplataforma |
| Otras cuantizaciones de Qwen3-4B (GGUF, etc.) | 4B | no disponible | no disponible | depende del autor | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos cuantizados equivalentes (por ejemplo, versiones GGUF o AWQ de Qwen3-4B) ni de contextos maximos, por lo que la comparativa con alternativas queda limitada al modelo base de Qwen.

## Limitaciones y advertencias

- Perdida de precision: la cuantizacion a 3 bits reduce la exactitud en 5,17 puntos de media frente al modelo en bfloat16, con caidas notables en MBPP (-11,28), ARC-Challenge (-7,16) y MMLU (-5,59). Para tareas code-critical conviene validar contra el modelo base.
- Restriccion de plataforma: solo funciona con MLX en Apple Silicon; no es portable a servidores con GPU NVIDIA ni a despliegues estandar de vLLM o TGI.
- Aritmetica directa: la model card advierte de que las operaciones aritmeticas directas requieren activar el razonamiento paso a paso para tareas matematicas multi-paso.
- Idiomas: aunque se etiqueta como multilingue, solo se declaran en y zh; el rendimiento en castellano no esta documentado.
- Sesgos y alucinaciones: hereda los sesgos y riesgos de alucinacion del modelo base Qwen/Qwen3-4B; la model card remite a las limitaciones estandar del modelo original.
- Contexto maximo y parametros exactos no disponibles en la informacion proporcionada; no deben inferirse del tamano del repositorio.
- Adopcion muy baja en el momento de la ficha: 49 descargas y 0 likes en Hugging Face, creado el 25 de diciembre de 2026; no hay evidencia comunitaria publicada sobre su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Benchmark Hub de Axiomorph Research: https://github.com/axiomorph-research/benchmarks
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- X de Axiomorph Research: https://x.com/Axiomorph_AI
- Bluesky de Axiomorph Research: https://bsky.app/profile/axiomorph-research.bsky.social
- Contacto de evaluacion: evals@axiomorph-research.org
