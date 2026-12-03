# MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy

## Resumen

Phi-3-song-lyrics-1.0-SOMPOA-heresy es un modelo de generacion de texto derivado de aifeifei798/Phi-3-song-lyrics-1.0, una especializacion de Microsoft Phi-3 Mini (3.800 millones de parametros) orientada a la escritura de letras de canciones. El autor, MuXodious, ha aplicado sobre el modelo base una tecnica de "decensoring" o "abliteration" mediante la herramienta Heretic v2.2.0.dev0, con el objetivo de reducir la tasa de rechazos (refusals) ante peticiones que el modelo original declinaba. El resultado es un modelo con licencia MIT que conserva la arquitectura transformer densa de Phi-3 y su ventana de contexto de 4.096 tokens, pero con una alineacion de seguridad sustancialmente relajada.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modificacion de pesos via intervencion en direcciones de activacion (SOMPOA), una tecnica que esta ganando traccion en la comunidad open source para eliminar comportamientos de rechazo; por otro, advierte de las implicaciones practicas y eticas de desplegar modelos "abliterated" en produccion. El modelo base hereda las capacidades linguisticas de Phi-3 Mini, un modelo entrenado con un dataset sintetico curado de aproximadamente 3,3 billones de tokens, pero su fine-tuning esta acotado a la generacion de letras.

El modelo tiene 3.821.079.552 parametros en formato safetensors, un repositorio de 7,6 GB (lo que sugiere pesos en fp16 o bf16) y 361 descargas en el momento de la consulta. No se dispone de informacion sobre idiomas soportados ni de una model card extendida mas alla de los datos de la intervencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3, decoder-only) |
| Parametros totales | 3.821.079.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Phi-3 Mini emplea 4.096 tokens) |
| Tipos de cuantizacion | safetensors fp16/bf16 en el repo; versiones GGUF disponibles en repos de terceros (IQ-Imatrix, i1, Q4_K, Q6_K, Q8_0, f16 en salida/embeddings) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal); GGUF en repos derivados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Phi-3, con 3.800 millones de parametros y la arquitectura estandar de Phi-3 Mini (atencion multi-cabeza con RoPE, capas MLP con activacion SwiGLU, normalizacion RMSNorm). No emplea mezcla de expertos ni mecanismos de atencion lineal o SSM. El modelo base aifeifei798/Phi-3-song-lyrics-1.0 fue afinado especificamente para la generacion de letras de canciones, aunque no se detalla en la informacion disponible el volumen de datos de fine-tuning, la composicion del corpus ni si se empleo RLHF o DPO.

La intervencion SOMPOA (aplicada con Heretic v2.2.0.dev0) modifica los pesos de las proyecciones `attn.o_proj` y `mlp.down_proj` en funcion de una direccion de rechazo calculada a partir de activaciones. La model card documenta los hiperparametros concretos: `direction_index` de 17,80, `max_weight_position` de 27,33 para atencion y 26,07 para MLP, y `min_weight_distance` de 17,29 y 17,65 respectivamente. El proceso se selecciono mediante busqueda de 400 ensayos, eligiendo la configuracion que minimizaba la divergencia KL respecto al modelo original manteniendo una tasa de rechazos baja. El ensayo seleccionado (T320) reporta 6 rechazos de 101 frente a 99 de 101 del original, con una divergencia KL de 0,0167.

## Capacidades

- Generacion de texto especializada en letras de canciones, con estructura verso-estribillo y rima.
- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Reduccion drastica de rechazos: 6/101 frente a 99/101 del modelo original, segun la model card.
- Capacidades heredadas de Phi-3 Mini: razonamiento basico, respuesta a instrucciones y comprension lectora de nivel medio.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de letras para produccion musical: el modelo puede redactar letras completas a partir de una tematica, genero o referencia estilistica, aprovechando su fine-tuning especifico y su contexto de 4.096 tokens para mantener coherencia a lo largo de varias estrofas.
- Prototipado rapido de canciones en estudios de grabacion: util para generar borradores de letras que el compositor refine, reduciendo el tiempo de bloqueo creativo inicial.
- Generacion de variaciones liricas: a partir de una letra existente, el modelo puede producir versiones alternativas con distinto tono o metrica, util en sesiones de co-writing.
- Localizacion creativa de letras: adaptacion de letras a otros idiomas o registros, siempre que se valide la calidad linguistica del resultado por la ausencia de datos de idiomas.
- Contenido para videojuegos o narrativa interactiva: generacion de canciones diegeticas para personajes o escenas, integrable en pipelines de generacion de contenido.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para analizar el efecto de tecnicas de abliteration sobre las tasas de rechazo y la divergencia KL, con datos reproducibles en la model card.
- Generacion de texto creativo general sin restricciones de contenido: util en entornos controlados de investigacion donde se requiere estudiar el comportamiento de modelos sin alineacion de seguridad.

## Benchmarks y rendimiento

La model card solo publica resultados de PIQA para cuatro ensayos de la busqueda SOMPOA. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

| Benchmark | Metrica | T320 (seleccionado) | T065 | T036 | T149 | Modelo original |
|---|---|---|---|---|---|---|
| PIQA | acc | 0,8036 | 0,8047 | 0,8041 | 0,8009 | 0,8036 |
| PIQA | acc_norm | 0,8145 | 0,8128 | 0,8101 | 0,8107 | 0,8101 |
| Rechazos (101 prompts) | recuento | 6 | 3 | 4 | 5 | 99 |
| Divergencia KL | valor | 0,0167 | 0,0441 | 0,0406 | 0,0195 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion Q4_K_M (GGUF): aproximadamente 2,5-3 GB, apta para GPUs consumer de gama media.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para fp16; A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPUs consumer: si, tanto en fp16 (RTX 3090/4090 con 24 GB) como en cuantizaciones GGUF (GTX 1660 6 GB en Q4).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM, TGI y transformers con safetensors.
- Latencia y throughput: la model card reporta 3-6 tokens por segundo en CPU con llama.cpp; en GPU se espera un throughput notablemente superior, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (101 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SOMPOA-heresy | 3,8 B | no disponible (base: 4.096) | 6/101 | MIT | Hugging Face |
| aifeifei798/Phi-3-song-lyrics-1.0 | 3,8 B | no disponible (base: 4.096) | 99/101 | MIT | Hugging Face |
| Microsoft Phi-3 Mini | 3,8 B | 4.096 | no disponible | MIT | Hugging Face, Azure |
| Mistral 7B Instruct | 7,2 B | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparativa con Mistral 7B es orientativa por tamano y licencia permisiva; no se dispone de datos de rendimiento comparables en tareas de generacion de letras para ninguno de los modelos listados.

## Limitaciones y advertencias

- La abliteration elimina parcialmente la alineacion de seguridad: el modelo puede generar contenido que el original rechazaria, incluyendo material potencialmente ofensivo, explicito o danino. No debe desplegarse en aplicaciones de cara al publico sin filtros adicionales.
- La divergencia KL de 0,0167 respecto al original indica un cambio medible en la distribucion de salida; puede degradar capacidades generales no evaluadas en la model card (solo se reporta PIQA).
- Riesgo de alucinacion: como todo modelo de 3,8 B, tiende a inventar hechos y a producir texto plausible pero incorrecto, especialmente fuera del dominio de letras de canciones.
- La model card advierte de que las letras generadas pueden ser excesivamente largas y requerir edicion manual.
- No hay informacion sobre idiomas soportados; el rendimiento fuera del ingles es incierto.
- El fine-tuning esta acotado a letras de canciones; el rendimiento en tareas generales de razonamiento o codigo sera inferior al de Phi-3 Mini sin fine-tuning.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones con restricciones sobre contenido generado por IA.
- El modelo base tiene un mecanismo interno de reduccion de rechazos segun la model card original; combinado con la abliteration, el comportamiento ante prompts sensibles es dificil de predecir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy
- Modelo base: https://huggingface.co/aifeifei798/Phi-3-song-lyrics-1.0
- Heretic (herramienta de decensoring): https://heretic-project.org
- GGUF de Lewdiculous: https://huggingface.co/LWDCLS/Phi-3-song-lyrics-1.0-GGUF-IQ-Imatrix-Request
- GGUF de mradermacher (i1): https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-i1-GGUF
- GGUF de mradermacher (estandar): https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-GGUF
- GGUF de ZeroWw: https://huggingface.co/ZeroWw/Phi-3-song-lyrics-1.0-GGUF
