# axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2

## Resumen

Axiomorph-RM-Qwen3-1.7B-v2 es un modelo de recompensa (reward model) de tipo sequence-classification con un unico logit de salida, desarrollado por axiomorph-research como fine-tuning de Skywork/Skywork-Reward-V2-Qwen3-1.7B. Mantiene exactamente la arquitectura, el tokenizador, el recuento de parametros y el layout de pesos bfloat16 safetensors del modelo base, sin parametros adicionales y con `trust_remote_code=False`, por lo que funciona como sustituto directo (drop-in) en pipelines existentes.

Resuelve la tarea de puntuar y ordenar respuestas candidatas generadas por modelos de lenguaje, asignando una puntuacion escalar relativa a cada conversacion formateada con la plantilla de chat de Qwen3. Es relevante porque mejora al modelo base y a su version anterior v1 en RewardBench 2, alcanzando 70,38 de exactitud global (frente a 68,18 del upstream y 69,39 de v1), con resultados especialmente altos en las categorias Focus (92,73) y Safety (93,78).

Con 1.720.577.024 parametros y un repositorio de 3,5 GB, esta pensado para entornos donde se necesita un reward model ligero que quepa en una GPU de consumo y pueda ejecutarse con transformers o con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con cabeza de clasificacion de secuencia de un logit (`num_labels=1`) |
| Parametros totales | 1.720.577.024 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Evaluado hasta 4096 tokens (verificado a 2048 y 4096 en contexto de recarga en frio) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Skywork/Skywork-Reward-V2-Qwen3-1.7B) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Skywork/Skywork-Reward-V2-Qwen3-1.7B, que a su vez se basa en la arquitectura Qwen3 de 1,7B parametros. La modificacion consiste en convertir el modelo en un clasificador de secuencia con una unica salida escalar: se carga con `AutoModelForSequenceClassification` usando `num_labels=1` y la puntuacion se obtiene del logit de la secuencia. No se anaden parametros ni se requiere codigo remoto, y el tokenizador y la plantilla de chat son los de Qwen3.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO durante el ajuste. La informacion disponible indica unicamente que v2 prioriza una mayor exactitud en RewardBench 2 (70,38 frente a 69,39 de v1) y en Precise IF (46,25), a costa de un ligero descenso en RM-Bench global (79,28 frente a 81,43 de v1). El modelo base es de tipo reward model dentro de la familia Skywork-Reward-V2, orientada a modelado de recompensas para alineamiento.

## Capacidades

- Puntuacion de recompensa escalar de conversaciones completas en formato de chat Qwen3.
- Ranking de respuestas candidatas por comparacion de logits dentro de un mismo prompt.
- Evaluacion de calidad en instrucciones (Precise IF), matemáticas, factualidad y seguridad.
- Soporte de RLHF y DPO como fuente de senal de recompensa.
- Evaluacion de codigo (RM-Bench Code 73,49) y matematicas (RM-Bench Math 70,22).
- Compatibilidad con pipelines de text-classification de transformers (`transformers>=4.51`) y con Text Embeddings Inference.
- Compatibilidad con Inference Endpoints del Hub (tags `endpoints_compatible`).
- No dispone de generacion de texto, vision, audio ni tool calling: su salida es un unico logit.

## Casos de uso

- Puntuacion de respuestas en RLHF: el modelo asigna una recompensa escalar a cada respuesta de un asistente, util para entrenar politicas con PPO o GRPO dentro de un bucle de RLHF ligero.
- Optimizacion por preferencias (DPO y variantes): puede actuar como reward model de referencia para filtrar pares de respuesta antes de construir datasets de preferencias.
- Ranking de candidatos en tiempo de inferencia: dado un prompt, generar N respuestas con el modelo de lenguaje y ordenarlas con el logit del reward model para seleccionar la mejor.
- Filtrado de datos sinteticos: puntuar miles de conversaciones generadas por un modelo mayor para descartar las de baja calidad antes de mezclarlas en un SFT.
- Evaluacion automatizada de instrucciones: usar el bloque Precise IF (46,25 en RewardBench 2) para detectar respuestas que incumplen restricciones del prompt en tareas de seguimiento de instrucciones.
- Control de seguridad en pipelines de datos: emplear la categoria Safety (93,78 en RewardBench 2, 93,55 en RM-Bench) como filtro previo de respuestas potencialmente daninas.
- Despliegue como servicio via Text Embeddings Inference: exponer el modelo como endpoint HTTP de clasificacion para integrarlo en un sistema de moderacion o de scoring en produccion.

## Benchmarks y rendimiento

RewardBench 2 (puntuacion exacta n-way, bfloat16, contexto 4096):

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-1.7B (upstream) | 68,18 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1 | 69,39 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Axiomorph-RM-Qwen3-1.7B-v2 | 70,38 | 71,79 | 92,73 | 69,95 | 46,25 | 93,78 | 47,75 |

Otros benchmarks publicos (contexto 4096):

| Benchmark | Axiomorph-RM-Qwen3-1.7B-v2 | Notas |
|---|---|---|
| RM-Bench (Mean / Hard / Normal / Easy / Macro) | 79,28 / 63,18 / 82,64 / 92,04 / 78,80 | Chat 77,95, Code 73,49, Math 70,22, Safety 93,55 |
| JudgeBench (Overall / GPT / Claude) | 66,45 / 69,43 / 62,59 | Igual que v1 en Overall (66,45) |

La model card indica que v1 obtuvo 81,43 en RM-Bench global, superior a los 79,28 de v2, ya que v2 prioriza RewardBench 2 y Precise IF.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,4 GB solo para pesos (1,72B parametros a 2 bytes), mas overhead de activaciones y KV cache que depende de la longitud de contexto; se recomienda reservar 6-8 GB para contexto 4096.
- En float32: aproximadamente 6,9 GB para pesos, no recomendado en consumer GPU de gama media.
- GPU recomendadas para servidor: A100 40/80 GB, H100, L40S, H200, siempre sobredimensionadas para el tamano del modelo; su uso se justifica por concurrencia y throughput.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). En 4 GB solo es viable con cuantizacion no publicada o reduciendo el contexto.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`, `transformers>=4.51`), Text Embeddings Inference (tag del Hub `text-embeddings-inference`), Inference Endpoints y cualquier runtime de clasificacion que consuma safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 1,7B, la inferencia por secuencia suele ser de decenas de milisegundos en GPU consumer y menor en GPU de datacenter, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-RM-Qwen3-1.7B-v2 | 1,72B | 4096 (evaluado) | RewardBench 2: 70,38; RM-Bench: 79,28 | Apache 2.0 | Hugging Face |
| Skywork/Skywork-Reward-V2-Qwen3-1.7B | 1,72B | no disponible | RewardBench 2: 68,18 | Apache 2.0 | Hugging Face |
| Axiomorph-RM-Qwen3-1.7B-v1 | 1,72B | 4096 (evaluado) | RewardBench 2: 69,39; RM-Bench: 81,43 | Apache 2.0 | Hugging Face |

La comparativa con reward models de otros proveedores o tamanos superiores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; no hay evaluacion en otros idiomas.
- Las puntuaciones son senales relativas dentro de un mismo prompt; la model card advierte de que deben calibrarse antes de aplicar umbrales fijos entre dominios en produccion.
- La evaluacion se limita a un maximo de 4096 tokens; el comportamiento con contextos mas largos no esta documentado.
- Riesgo de alucinacion inherente a los modelos de recompensa: puede premiar respuestas plausibles pero incorrectas en Factuality (71,79) y Math (69,95) frente a Focus (92,73), lo que refleja una brecha clara entre categorias.
- Precise IF es la categoria mas debil (46,25), por lo que el modelo no debe usarse como unico filtro en tareas de cumplimiento estricto de instrucciones.
- El rendimiento en RM-Bench global es inferior al de v1 (79,28 frente a 81,43); si el caso de uso se centra en chat, codigo o matematicas genericos, conviene evaluar v1.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se hereda del modelo base Skywork; conviene revisar los terminos del upstream.
- El numero de descargas (29) y los likes (0) indican un modelo muy reciente y con poca validacion de la comunidad; la fecha de creacion es 2026-12-15.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Contacto de feedback: feedback@axiomorph-research.org
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
