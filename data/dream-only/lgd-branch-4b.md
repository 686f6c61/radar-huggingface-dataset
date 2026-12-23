# dream-only/lgd-branch-4B

## Resumen

lgd-branch-4B es un ajuste fino de parametros completos del modelo Qwen/Qwen3.5-4B, publicado por el usuario dream-only, orientado a tareas de decision: clasificacion, eleccion multiple, reranking de recuperacion y seleccion de herramientas. A diferencia de un modelo generativo convencional, no produce texto libre: para cada peticion recibe un estado (texto o JSON) y una o varias preguntas tipadas con nombre, y devuelve probabilidades sobre opciones, respuestas si/no y escalas ordenadas.

El modelo se sirve mediante el servidor incluido `simple-jev` (basado en transformers), que expone el endpoint `/v1/systemone` utilizado por el kit Decision Index. Con 4.205.751.296 parametros en bf16 y una capacidad de 65.536 tokens por rama de pregunta, esta pensado para evaluar decisiones de forma determinista leyendo los logits del siguiente token de las etiquetas de opcion, sin generar nada.

Su relevancia practica radica en que convierte un LLM de 4B en un clasificador y evaluador estructurado con salidas calibradas (probabilidad por opcion, confianza y nivel esperado), lo que facilita integrarlo en pipelines de enrutamiento, filtrado y puntuacion sin necesidad de parsear texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), solo texto; 32 capas, hidden size 2.560, vocabulario 248.320 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens por rama (las peticiones mayores se rechazan con HTTP 422) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards, 8.411.502.592 bytes de tensores, bf16) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-classification |
| Politica de prompt | `di_v1` fija (`PROMPT_POLICY=di_v1`) |
| Modalidades | texto y JSON |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForCausalLM` del checkpoint Qwen/Qwen3.5-4B: 32 capas, dimension oculta de 2.560 y un vocabulario de 248.320 tokens. La model card menciona dependencias de atencion lineal (`flash-linear-attention` 0.4.0 y `causal-conv1d` 1.7.0), lo que indica que el modelo base incorpora capas de atencion lineal o hibridas; sin esas dos librerias, transformers recurre a una implementacion PyTorch mas lenta.

El ajuste es de parametros completos sobre el modelo base, especializado en tareas de decision. El mecanismo de inferencia es distintivo: cada pregunta se puntua como una rama que comparte toda la peticion como prefijo, y la respuesta se lee directamente de los logits del siguiente token de las etiquetas de opcion, sin generacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion con opciones nombradas: devuelve probabilidad para cada opcion, la opcion mas probable (`choice`) y su confianza.
- Preguntas si/no (`noul`): devuelve la probabilidad de que la respuesta sea afirmativa.
- Escalas ordenadas (`score`): devuelve probabilidad por nivel, el nivel esperado y la probabilidad del nivel mas probable.
- Reranking de recuperacion y seleccion de herramientas.
- Procesamiento de estado en texto plano o JSON.
- Evaluacion multi-pregunta por peticion, con prefijo compartido entre ramas.
- Sin generacion de texto libre: la salida es siempre probabilistica y estructurada.
- Soporte de tool calling: no como generacion de llamadas, sino como seleccion de herramienta entre opciones nombradas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de solicitudes en atencion al cliente: dada una descripcion del caso y un conjunto de acciones nombradas (reembolso, reemplazo, escalado), el modelo devuelve la probabilidad de cada accion y la confianza, lo que permite aplicar umbrales y derivar a revision humana cuando la confianza es baja.
- Reranking en pipelines de recuperacion (RAG): con la consulta y los candidatos como estado, el modelo puntua cada documento como opcion, sustituyendo a un cross-encoder dedicado con un unico modelo de 4B.
- Seleccion de herramientas en agentes: ante una peticion del usuario y un catalogo de herramientas con nombre, el modelo elige la herramienta mas probable; su area de Tools & Automation obtiene 0.8637 de skill en el Decision Index 0.3, la mas alta del modelo.
- Moderacion y filtrado de contenido: preguntas si/no tipadas (`noul`) sobre politicas concretas permiten obtener una probabilidad calibrada en lugar de una respuesta binaria generada.
- Puntuacion de calidad o satisfaccion en escalas ordenadas: el modo `score` devuelve el nivel esperado sobre una escala definida por el usuario, util para evaluar respuestas de otros modelos o tickets de soporte.
- Clasificacion de tickets y correos: con el asunto y el cuerpo como estado JSON, se pueden lanzar varias preguntas de eleccion en una sola peticion (categoria, prioridad, departamento) aprovechando el prefijo compartido.
- Evaluacion automatizada de sistemas de IA: el kit Decision Index lo usa para puntuar decisiones sobre suites publicas, con 140.620 peticiones procesadas en el run publicado.

## Benchmarks y rendimiento

Resultados propios del autor sobre la suite publica Decision Index 0.3 (no es un resultado de leaderboard):

| Metrica | Valor |
|---|---:|
| Public index | 66.12 |
| Balanced raw | 74.39 |
| Breadth | 64.58 |
| Peticiones | 140.620 (140.332 ok, 288 error) |
| Filas puntuadas | 140.178 (`complete: true`) |

| Area | Skill | Raw | Coverage | Benchmarks |
|---|---:|---:|---:|---:|
| Knowledge & Reasoning | 0.4386 | 0.5492 | 1.0000 | 11 |
| Language Understanding | 0.7035 | 0.7928 | 1.0000 | 9 |
| Retrieval & Classification | 0.7319 | 0.7973 | 1.0000 | 6 |
| Tools & Automation | 0.8637 | 0.8811 | 0.9997 | 5 |
| Arts & Human Taste | 0.6150 | 0.7628 | 1.0000 | 6 |

Los 288 errores son respuestas HTTP 422 del servidor (ToolRet 284, BRIGHT 4) cuando una rama supera los 65.536 tokens; el servidor no trunca.

JevBench (231 items publicos, una pregunta por peticion):

| Tier | choice | noul | score | All |
|---|---:|---:|---:|---:|
| Easy | 36 / 36 | 12 / 12 | – | 48 / 48 |
| Original | 36 / 36 | 24 / 24 | 12 / 12 | 72 / 72 |
| Hard | 45 / 67 | 21 / 38 | 2 / 6 | 68 / 111 |
| All | 117 / 139 | 57 / 74 | 14 / 18 | 188 / 231 |

Latencia en 1x NVIDIA H200 (suite publica completa, una peticion a la vez, servidor caliente):

| Ponderacion | Mediana | Media | p80 |
|---|---:|---:|---:|
| Por peticion (140.620 peticiones) | 109,2 ms | 242,6 ms | 177,3 ms |
| Peso igual por benchmark (43 benchmarks) | 111,6 ms | 482,7 ms | 405,0 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB solo de tensores mas overhead de activaciones y cache; con `MAX_MODEL_LEN=65536` y `MAX_BATCH_TOKENS=65536` el consumo de cache KV puede ser elevado.
- Entorno probado: 1x NVIDIA H200, Python 3.12.13, PyTorch 2.10.0+cu129, transformers 5.20.2, flash-linear-attention 0.4.0, causal-conv1d 1.7.0.
- GPU recomendadas: H200 (entorno de referencia); por tamano, cabria en A100 40/80 GB y H100. En GPUs de consumo (RTX 4090 de 24 GB) el peso en bf16 cabe, pero la cache KV a 65.536 tokens por rama y el lote de 16 pueden exceder la memoria; no hay datos publicados de despliegue en consumer GPU.
- Opciones de despliegue: servidor `simple-jev` incluido en el repositorio (transformers + FastAPI/uvicorn) con endpoint `/v1/systemone`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: mediana de 109,2 ms por peticion en H200 con una peticion a la vez; media de 242,6 ms y p80 de 177,3 ms.
- Configuracion de servidor requerida: `ENV_SERVER_PORT=30000 MAX_MODEL_LEN=65536 MAX_BATCH_SIZE=16 MAX_BATCH_TOKENS=65536 PROMPT_POLICY=di_v1 SERVED_MODEL_NAME=lgd-branch-4B`. Los valores por defecto de `start_server.sh` no corresponden a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lgd-branch-4B | 4,21B | 65.536 tokens por rama | Clasificacion y decision tipada sin generacion | apache-2.0 | Hugging Face, servidor `simple-jev` incluido |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Cross-encoders de reranking (p. ej. familia BGE-reranker) | no disponible | no disponible | Reranking de recuperacion | no disponible | Hugging Face |

No se dispone de datos publicados que comparen lgd-branch-4B con alternativas de la misma categoria en las mismas suites; la unica referencia cuantitativa son los resultados propios del autor en Decision Index 0.3 y JevBench.

## Limitaciones y advertencias

- No genera texto: solo devuelve probabilidades sobre opciones, si/no y escalas; no sirve para tareas generativas.
- Solo admite texto y JSON como estado; no hay soporte de imagenes, audio ni otras modalidades.
- Las peticiones cuya rama supera los 65.536 tokens se rechazan con HTTP 422 en lugar de truncarse; en la suite publica esto genero 288 errores, concentrados en ToolRet (284) y BRIGHT (4).
- El area de Knowledge & Reasoning obtiene el skill mas bajo (0.4386), por lo que no es adecuado para tareas de conocimiento o razonamiento complejo.
- En JevBench, el rendimiento cae notablemente en el tier Hard (68/111), especialmente en `score` (2/6).
- `PROMPT_POLICY=di_v1` es obligatorio: con la politica `baseline` (por defecto en el script) las preguntas si/no se leen de forma distinta y las respuestas cambian.
- Las versiones de dependencias son criticas: transformers 5.20.2, accelerate 1.15.0, flash-linear-attention 0.4.0 y causal-conv1d 1.7.0; sin las dos ultimas se usa una implementacion PyTorch mas lenta de las capas de atencion lineal.
- Los resultados de Decision Index 0.3 y JevBench son ejecuciones propias del autor, no resultados de leaderboard.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento, dato no disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia, no disponible en la informacion proporcionada, que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dream-only/lgd-branch-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset con resultados por peticion y ficheros de puntuacion: https://huggingface.co/datasets/dream-only/lgd-branch-4B-decision-index
- Kit Decision Index: https://github.com/apolinario/decision-index
