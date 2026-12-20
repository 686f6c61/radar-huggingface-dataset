# eidonix/DeepSeek-V4.1-Flash-1214-VLCE8-2.42bpw-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-VLCE8-2.42bpw-TP2-FLARE es una conversión cuantizada de tipo research preview del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario eidonix. El objetivo es reducir el peso de las capas MoE enrutadas del modelo base a una media de 2,42 bits por peso mediante codificación de red E8 de longitud variable (VLC-E8), de modo que el checkpoint completo quepa en dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una con margen suficiente para un pool de KV de 5,56 millones de tokens.

El paquete es autocontenido: incluye pesos preparados, kernels fusionados para sm_120, grafos de ejecución TP2 + DCP2 y firmas criptográficas para ejecutarse con el CLI Stock Flare sin modificaciones. La columna vertebral no experta (atención latente multi-cabeza, capas densas, expertos compartidos, codificador de visión y lm_head) se mantiene en BF16 sin pérdida, y las tablas de embeddings Engram residen en RAM del host (188,8 GiB). Es relevante porque demuestra que un modelo MoE de gran escala con visión y decodificación especulativa nativa puede servirse en hardware de estación de trabajo Blackwell con una fidelidad declarada de 0,0506 de KL macro frente al profesor FP8 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención latente multi-cabeza, capas densas, expertos compartidos, codificador de visión y MTP (multi-token prediction); 40 capas MoE enrutadas con 10.240 expertos enrutados |
| Parametros totales | no disponible (el repo ocupa 391,6 GB; pesos en dispositivo 175,8 GiB en TP2) |
| Parametros activos | no disponible |
| Longitud de contexto | Pool de KV utilizable de 5.563.264 tokens (9,3 GiB, con MTP-7); longitud de contexto nominal del modelo base no disponible |
| Tipos de cuantizacion | VLC-E8 de precisión mixta a 2,42 bpw en expertos MoE enrutados; BF16 sin pérdida en el resto de la columna vertebral; cabeza de borrador NVFP4 para MTP-7 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos preparados para Stock Flare (repo de 391,6 GB, rama `gb202`); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con atención latente multi-cabeza, capas densas, expertos compartidos y un codificador de visión nativo, además de decodificación especulativa mediante predicción multi-token (MTP). Esta conversión no reentrena el modelo: aplica compresión post-entrenamiento con codificación de red E8 de longitud variable (VLC-E8) sobre las 40 capas MoE enrutadas y sus 10.240 expertos, logrando una media de 2,42 bits por peso. El resto de componentes (atención, capas densas, expertos compartidos, visión y lm_head) permanece en BF16 sin pérdida, y las tablas de embeddings Engram se mantienen en RAM del host.

La innovación técnica principal es el empaquetado VLC-E8 combinado con un núcleo Flare firmado que incluye kernels fusionados para Blackwell (sm_120), grafos capturados TP2 + DCP2 con `max_concurrency = 16` y `prefill_chunk_size = 4.096`, y un cabezal de borrador NVFP4 para MTP-7 con grafos de respaldo MTP-0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`) con codificador de visión nativo.
- Decodificación especulativa nativa MTP-7 con cabeza de borrador NVFP4, desactivable mediante `--mtp-draft-tokens 0`.
- Servicio compatible con la API de OpenAI en `/v1` a través de Stock Flare.
- Concurrencia de hasta 16 peticiones según los grafos capturados.
- Capacidades de código, matemáticas, tool use, RAG y salida estructurada inferidas de los dominios evaluados en la tabla de fidelidad.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de investigación de cuantización extrema: el paquete permite medir en vivo la fidelidad de VLC-E8 a 2,42 bpw frente al profesor FP8 nativo con métricas KL y acuerdo Top-1 por dominio, sin necesidad de reproducir el pipeline de compresión.
- Servicio de chat multimodal en estación de trabajo: con 5,56 millones de tokens de pool KV y concurrencia de 16, se pueden mantener sesiones largas con imágenes y texto en dos RTX PRO 6000 Blackwell.
- Generación de código asistida: el dominio de código muestra 87,5 % de acuerdo Top-1 y 136,4 tok/s en decodificación C=1, adecuado para autocompletado interactivo en entornos de desarrollo internos.
- RAG y grounding documental: el dominio de grounding y RAG obtiene 96,9 % de acuerdo Top-1, lo que permite integrar el modelo en pipelines de pregunta-respuesta sobre documentación extensa aprovechando el contexto efectivo.
- Salida estructurada y tool calling: los dominios de salida estructurada (89,1 %) y tool use (90,6 %) permiten usar el modelo como planificador de agentes que emite JSON y llamadas a funciones.
- Investigación sobre decodificación especulativa: la inclusión de MTP-7 y grafos MTP-0 permite comparar throughput y latencia con y sin especulación en el mismo checkpoint.
- Procesamiento por lotes de alta concurrencia: con `--max-concurrency 16` y política de scheduler orientada a throughput, es viable para tareas batch de resumen o clasificación multimodal.

## Benchmarks y rendimiento

Fidelidad frente al profesor FP8 nativo (32 conversaciones multiturno retenidas, 512 posiciones puntuadas en 8 dominios):

| Dominio | KL media (nats) | Acuerdo Top-1 |
|---|---:|---:|
| Math | 0,0165 | 93,8 % |
| Legal | 0,0233 | 96,9 % |
| Grounding & RAG | 0,0345 | 96,9 % |
| Structured Output | 0,0352 | 89,1 % |
| Code | 0,0539 | 87,5 % |
| Tool Use | 0,0611 | 90,6 % |
| Prose | 0,0786 | 93,8 % |
| Chat | 0,1014 | 87,5 % |
| Global (8 dominios, 512 pos.) | 0,0506 | 92,0 % |

KL mediana global: 0,0021 nats (p95 = 0,2094 nats).

Rendimiento medido en 2× RTX PRO 6000 Blackwell Server Edition (600 W, driver 595.112.07), con MTP-7 y prompts sin caché:

| Carga de trabajo | Throughput (tok/s) | Pasos GPU (steps/s) | Longitud MTP media (tok/step) | Notas |
|---|---:|---:|---:|---|
| Prefill en frío (8K, C=1) | 12.913 pico (12.898 media) | — | — | TTFT de 0,64 s |
| Decode 2K aleatorio (C=1, 128 tok) | 111,4 | 82,0 | 1,36 | Palabras aleatorias sin caché |
| Decode 2K aleatorio (C=4, 128 tok) | 120,4 common-span (154,9 suma) | 39,5 | 3,63 batch (0,91/stream) | 4 streams concurrentes |
| Decode de código (C=1, 256 tok) | 136,4 | 76,5 | 1,78 | Generación de código realista |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (gb202 / sm_120, Server o Workstation Edition), con TP2 + DCP2.
- Memoria de dispositivo: 89,69 GiB por GPU (175,8 GiB en total) más 9,3 GiB de pool KV, lo que deja 5.563.264 tokens de KV utilizables con MTP-7 activo.
- RAM del host: al menos 256 GiB recomendados; 188,8 GiB obligatorios para las tablas de embeddings Engram en RAM.
- Almacenamiento: aproximadamente 370 GiB en SSD NVMe local (el repo ocupa 391,6 GB).
- Driver: NVIDIA 595+ con CUDA 13.2.
- Despliegue: exclusivamente mediante Stock Flare CLI sin modificar, con endpoint compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque en frío verificado: verificación SHA-256 completa de 364,7 GiB, carga de pesos y grafos CUDA en 75,0 s sobre NVMe local.
- No cabe en GPU de consumo convencional: requiere dos GPU de 96 GB Blackwell.
- Latencia: TTFT de 0,64 s para 8K en frío; 136,4 tok/s en decodificación de código a C=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (FP8 nativo) | no disponible | no disponible | Profesor de referencia; KL 0 frente a sí mismo | MIT | Hugging Face |
| Este checkpoint VLC-E8 2,42 bpw | no disponible (175,8 GiB en dispositivo) | 5,56M tokens de pool KV | KL macro 0,0506, 92,0 % Top-1 frente al profesor | MIT | Hugging Face (rama `gb202`) |
| Alternativas de cuantización del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el profesor FP8 nativo del que deriva; no hay datos de otras cuantizaciones ni de modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Es una conversión de research preview para evaluación comunitaria; el autor no garantiza idoneidad para producción.
- La cuantización a 2,42 bpw introduce degradación medible: KL media de 0,1014 en chat y 0,0786 en prosa, con acuerdo Top-1 del 87,5 % en chat y código.
- El despliegue está atado a Stock Flare sin modificar y a la rama `gb202`; no hay soporte documentado para otros runtimes.
- Requiere hardware muy específico (2× RTX PRO 6000 Blackwell de 96 GB y 256 GiB de RAM de host); no es portable a GPU de consumo.
- La longitud de contexto nominal del modelo base y los idiomas soportados no están disponibles, lo que dificulta planificar usos multilingües.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- La licencia MIT permite uso comercial, pero el estado de research preview y la ausencia de benchmarks estándar aconsejan validación propia antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-VLCE8-2.42bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE
