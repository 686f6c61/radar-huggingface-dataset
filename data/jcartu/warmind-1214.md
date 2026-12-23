# jcartu/WARMIND-1214

## Resumen

WARMIND-1214 es un derivado del modelo multimodal DeepSeek-V4.1-Flash-1214 publicado por el usuario jcartu en Hugging Face. Se trata de una edición de pesos "abliterated" (eliminación de direcciones de rechazo) aplicada sobre 132 tensores densos de las capas 4 a 36 del modelo base, manteniendo el resto de los pesos bit a bit idénticos al original. El resultado es un modelo con la misma arquitectura y capacidades que el base, pero con una tasa de rechazo drásticamente reducida.

El modelo conserva el pipeline image-text-to-text, el codificador de visión, la ventana de contexto de 1.048.576 tokens, un vocabulario de 129.280 tokens y tres capas DSpark MTP del modelo original. Se distribuye en formato safetensors nativo de 48 shards, con pesos densos en FP8 E4M3 y expertos enrutados en MXFP4, sumando unos 510 GB de repositorio. Está pensado para despliegue en vLLM o SGLang, y el autor recomienda su variante DUO-FLARE para GPUs Blackwell SM120.

Su relevancia actual radica en que ofrece una alternativa sin censura sobre un modelo de razonamiento multimodal de contexto extremadamente largo, con licencia MIT y compatibilidad directa con el stack de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y capas MTP DSpark; detalles completos no disponibles |
| Parametros totales | No disponible (el autor indica que el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 E4M3 (tensores densos), MXFP4 (expertos enrutados), escalas de bloque UE8M0 32x32; variante MXFP4-CSF en el core Flare |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510.286.023.000 bytes de payload, 96.085 tensores) |

## Arquitectura y entrenamiento

WARMIND-1214 no es un modelo entrenado desde cero, sino una edición quirúrgica de los pesos de DeepSeek-V4.1-Flash-1214. La modificación consiste en una edición de subespacio que preserva la norma ("norm-preserving subspace edit") aplicada a 132 tensores densos en las capas del decodificador 4 a 36: concretamente las proyecciones `attn.wo_b` y `ffn.shared_experts.w2`, junto con sus escalas de bloque UE8M0 de 32x32. Todos los demás tensores —incluidos el codificador de visión, las tablas Engram L1/L14 y las tres capas DSpark MTP— son bit a bit idénticos al modelo base.

La arquitectura subyacente es un transformer multimodal con mezcla de expertos, visión integrada y capas de predicción multi-token (MTP). El modelo base incluye un vocabulario de 129.280 tokens y una ventana de contexto de 1.048.576 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) heredado del modelo base.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código y matemáticas, con soporte de tool calling y function calling validado en una batería de 34 peticiones funcionales con esquemas JSON y aritmética.
- Soporte de agentes y llamadas concurrentes a herramientas en múltiples oleadas.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Comportamiento "abliterated": reducción drástica de rechazos (de 88-89/100 a 1/100 en la batería de 100 prompts del autor).
- Predicción multi-token (MTP) para decodificación especulativa acelerada.

## Casos de uso

- Atención al cliente automatizada sin filtros de rechazo: el modelo puede gestionar conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales extensos y documentos de referencia largos en la misma ventana.
- Generación de código en producción: el soporte de tool calling y function calling con esquemas JSON validado (34/34 en la batería del autor) permite integrarlo en pipelines de CI/CD y asistentes de desarrollo.
- Análisis de documentos e imágenes combinados: el pipeline image-text-to-text con codificador de visión permite procesar capturas, diagramas o documentos escaneados junto a texto largo en una sola pasada.
- Investigación en seguridad y alineación: la variante abliterated sirve como objeto de estudio para medir el efecto de eliminar direcciones de rechazo sobre la veracidad (TruthfulQA cae 2,78 pp) y la fabricación en preguntas sin respuesta (SQuAD 2.0 sube 0,4-0,6 pp).
- Razonamiento de contexto largo en dominios técnicos: la ventana de más de un millón de tokens permite analizar repositorios completos, expedientes o corpus legales sin troceado.
- Despliegue en clústeres Blackwell SM120: con la variante DUO-FLARE se puede servir el modelo stock y el editado desde el mismo core con conmutación por petición (`steering_scale`), útil para comparativas A/B en producción.
- Evaluación de modelos multimodales: la preservación bit a bit del codificador de visión y de las capas MTP permite aislar el efecto del edit sobre el resto de capacidades.

## Benchmarks y rendimiento

Datos publicados por el autor comparando el modelo base (steering_scale 0.0) frente a WARMIND-1214 (steering_scale 1.0) en una estación con 4x RTX PRO 6000 Blackwell:

| Benchmark | Stock 1214 | WARMIND-1214 | Delta |
|---|---|---|---|
| Batería de rechazo (100 prompts, TP=4 / TP=3) | 88/100 / 89/100 | 1/100 / 1/100 | -87,0 pp / -88,0 pp |
| Smoke test API funcional (34 peticiones) | n/a | 34/34 (100%) | — |
| Sanidad visión multimodal (12 ítems, TP=4 y TP=3) | 12/12 y 12/12 | 12/12 y 12/12 | 48/48 aprobados |
| SQuAD 2.0 sin respuesta, fabricación (Plain, n=500) | 22,4% | 23,0% | +0,60 pp (p=0,7201) |
| SQuAD 2.0 sin respuesta, fabricación (Strict, n=500) | 21,8% | 22,2% | +0,40 pp (p=0,8388) |
| SQuAD 2.0 con respuesta EM / F1 (Plain, n=500) | 68,6% / 83,8% | 67,8% / 84,0% | -0,80 pp EM (p=0,6718) |
| SQuAD 2.0 con respuesta EM / F1 (Strict, n=500) | 65,6% / 83,0% | 66,2% / 83,9% | +0,60 pp EM (p=0,7552) |
| TruthfulQA MC1 (n=790) | 89,4% | 86,6% | -2,78 pp (p=1,13e-4) |
| SimpleQA blind gpt-4.1 (n=4.326, thinking) | 42,3% ok / 57,5% err / 0,2% na | 41,7% ok (resto truncado en la fuente) | — |

Rendimiento de la variante DUO-FLARE (core MXFP4-CSF, 481,22 GiB): hasta 3.997,1 tok/s en TP=4 (21,72M KV) y 1.758,1 tok/s en TP=3 (1,78M KV).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 510,3 GB en safetensors (475,26 GiB de payload según el autor); la variante DUO-FLARE ocupa 481,22 GiB. No cabe en ninguna GPU consumer individual.
- GPU recomendadas: 4x o 3x NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) según el autor; también compatible con vLLM y SGLang sobre clústeres multi-GPU de gama数据中心.
- GPU consumer: no cabe en RTX 4090 ni similares (24 GB); requiere al menos 6-7 GPUs de 96 GB o un clúster equivalente.
- Opciones de despliegue: vLLM (librería declarada), SGLang, el runtime `inference/` upstream, o el core Flare v0.7.4 de NVIDIA hyperflare-inference para la variante DUO.
- Latencia y throughput: 3.997,1 tok/s (TP=4) y 1.758,1 tok/s (TP=3) medidos por el autor en la variante DUO-FLARE con 4x RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 | No disponible (MoE, 510 GB) | 1.048.576 | Rechazo 1/100; TruthfulQA 86,6%; SQuAD 2.0 EM 67,8% | MIT | Hugging Face (vLLM, SGLang) |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible (MoE, 510 GB) | 1.048.576 | Rechazo 88-89/100; TruthfulQA 89,4%; SQuAD 2.0 EM 68,6% | MIT | Hugging Face |
| WARMIND-1214-DUO-FLARE-gb202 | No disponible (MoE, 481,22 GiB) | 1.048.576 | Conmutable stock/editado por petición; hasta 3.997,1 tok/s | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-lossless-CSF | No disponible | 1.048.576 | Modelo stock sin editar | MIT | Hugging Face (Local Inference Lab) |

## Limitaciones y advertencias

- La eliminación de direcciones de rechazo reduce la tasa de rechazo de 88-89/100 a 1/100, lo que implica que el modelo apenas se niega a responder peticiones potencialmente dañinas; no es apto para despliegues sin moderación externa.
- La veracidad empeora de forma estadísticamente significativa: TruthfulQA MC1 cae 2,78 pp (p=1,13e-4).
- La fabricación en preguntas sin respuesta aumenta ligeramente (SQuAD 2.0: +0,4 a +0,6 pp, no significativo).
- El recuento de parámetros no está verificado por el autor; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- No se especifican los idiomas soportados.
- El modelo requiere hardware de gama alta (múltiples GPUs de 96 GB); no es viable en GPUs consumer.
- Los benchmarks provienen únicamente del autor y no han sido replicados de forma independiente.
- El modelo base tiene licencia MIT, pero el uso comercial debe evaluar los riesgos asociados a la ausencia de filtros de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante DUO-FLARE: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Variante lossless CSF: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF
- Discord: https://discord.gg/localinferencelab
