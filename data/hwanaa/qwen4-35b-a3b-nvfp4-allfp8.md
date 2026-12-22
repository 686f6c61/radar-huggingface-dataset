# Hwanaa/Qwen4-35B-A3B-NVFP4-AllFP8

## Resumen

Qwen4-35B-A3B-NVFP4-AllFP8 es una cuantizacion derivada del modelo MoE Qwen4-35B-A3B de Qwen (Alibaba Cloud), publicada por el usuario Hwanaa. Parte del checkpoint ya cuantizado por NVIDIA (nvidia/Qwen4-35B-A3B-NVFP4) y re-cuantiza 240 capas lineales densas a FP8 (W8A8, per-channel en pesos y per-token en activaciones), manteniendo bit a bit los expertos MoE en NVFP4, el embedding PLE de n-gramas en FP8 y el resto de ficheros del upstream.

El objetivo es reducir la huella de memoria del checkpoint para servir el modelo en vLLM con tensor parallelism, sin degradar la calidad. Segun la model card, el checkpoint ocupa 11,21 GiB por GPU con TP=2 frente a 12,02 GiB del NVFP4 original, y la evaluacion comparativa muestra un macro average de 84,80 frente a 84,47 del upstream (delta +0,33 pp, sin significancia estadistica).

Es relevante para equipos que despliegan modelos MoE de gran tamano en infraestructura limitada y necesitan una mezcla de precisiones (NVFP4 en expertos, FP8 en capas densas y vision) compatible con el build de vLLM para Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida: GDN (linear attention) + QSA (sparse attention), vision tower y PLE n-gram embedding |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo de la model card (`--max-model-len 65536`) |
| Tipos de cuantizacion | NVFP4 W4A4 estatico (expertos MoE), FP8 W8A8 per-channel/per-token (240 capas densas), FP8 (PLE n-gram embedding), BF16/FP32 en capas ignoradas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, ~42 GiB) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida: 40 capas con GDN (linear attention) y 10 capas con QSA (sparse attention), mas un vision tower de 27 bloques y un modulo PLE de embedding de n-gramas. Los expertos enrutados se almacenan en NVFP4 con `group_size=16` y cuantizacion estatica; las 240 capas densas restantes (90 de GDN, 40 de QSA y 110 del vision tower) se cuantizan en este repositorio a FP8 per-channel (eje 0) con activaciones FP8 per-token dinamicas, usando calibracion ModelOpt Layerwise QDQ (`method: max`, 512 muestras mixtas de texto y multimodal).

Se mantienen en BF16/FP32 309 entradas declaradas en `quantization_config.ignore`: `hyper_connection*`, `shared_expert*`, routers `mlp.gate`, `conv1d`, `in_proj_a`/`in_proj_b` de GDN, `indexer.index_qk_proj` de QSA, claves/valores de PLE, `lm_head`, `embed_tokens`, `patch_embed`/`pos_embed` del ViT, `mtp` y todas las normas. La model card no detalla el dataset de preentrenamiento ni si hubo RLHF o DPO; solo describe el proceso de cuantizacion. Incluye metadatos estaticos de escala FP8 para la KV cache (`kv_cache_scheme: FP8`), aunque FP8 KV esta desactivado por defecto.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la model card menciona `--reasoning-parser qwen4`, lo que implica etiquetas think en la salida).
- Capacidades multimodales: vision tower con 27 bloques y evaluacion en MMMU-Pro y MathVista.
- Razonamiento matematico y cientifico (MATH-500, GPQA-Diamond).
- Instrucciones y seguimiento de formato (IFEval).
- Conocimiento general y profesional (MMLU-Pro).
- Atencion hibrida con ventana de 65.536 tokens y prefix caching.
- Compatible con decodificacion especulativa via el modulo `mtp` (multi-token prediction) presente en el checkpoint.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo obtiene 77,68 en GPQA-Diamond, por lo que es adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia con justificacion paso a paso.
- Analisis de documentos tecnicos largos: con 65.536 tokens de contexto y prefix caching habilitado, se puede usar para resumir o extraer informacion de manuales, patentes o papers extensos en una sola pasada.
- Procesamiento multimodal de informes: el vision tower permite extraer datos de graficos, tablas e imagenes dentro de flujos de analisis documental (MMMU-Pro 77,40).
- Tutoria matematica: MATH-500 en 98,30 lo hace apto para resolver y explicar problemas de nivel competitivo en entornos educativos.
- Servicio de inferencia con tensor parallelism en 2 GPU: con 11,21 GiB de pesos por GPU en TP=2 y hasta 1,9M tokens de KV pool en modo capacidad, encaja en despliegues multi-GPU con vLLM para atencion a usuarios concurrentes.
- Evaluacion de calidad de cuantizacion: util como referencia para comparar el impacto de FP8 frente a NVFP4 en capas densas manteniendo expertos en NVFP4.
- Generacion de codigo: no disponible en la informacion proporcionada (no hay benchmarks de codigo en la model card).

## Benchmarks y rendimiento

| Benchmark | Upstream NVFP4 | Este repo | Delta | IC 95% | Repeticiones |
|---|---:|---:|---:|---|---:|
| GPQA-Diamond (198) | 77,58 | 77,68 | +0,10 | [-1,62, +1,72] | 5 |
| MATH-500 (500) | 98,30 | 98,30 | +0,00 | [-0,90, +0,90] | 2 |
| IFEval (541) | 83,55 | 83,73 | +0,18 | [-2,96, +3,33] | 1 |
| MMLU-Pro (1400) | 83,43 | 84,07 | +0,64 | [-0,57, +1,93] | 1 |
| MMMU-Pro std10 (1730) | 75,95 | 77,40 | +1,45 | [+0,06, +2,83] | 1 |
| MathVista testmini (1000) | 88,00 | 87,60 | -0,40 | [-1,60, +0,80] | 1 |
| Macro average | 84,47 | 84,80 | +0,33 | [-0,41, +1,04] | — |

IFEval con 5 rondas de muestreo (`T=0,6`, semillas 42-46, 2.705 peticiones por brazo):

| Brazo | prompt_strict (media +/- DE) | Delta vs upstream | IC 95% |
|---|---:|---:|---|
| upstream NVFP4 | 82,66 +/- 1,13 | — | — |
| este repo (BF16 KV + FP32 Mamba) | 83,40 +/- 1,52 | +0,74 | [-0,70, +2,14] |

Ninguna diferencia es estadisticamente significativa; la model card advierte que una sola ejecucion de IFEval tiene +/-2 pp de ruido de muestreo.

## Requisitos de hardware

- VRAM de pesos: 11,21 GiB por GPU con TP=2 (frente a 12,02 GiB del upstream NVFP4).
- GPU recomendadas: la model card usa `--gpus '"device=0,1"'` con TP=2; no especifica modelos concretos, pero la mezcla NVFP4 y FP8 requiere GPUs con soporte de FP8 (familia Hopper o superior, como H100 o H200; Blackwell para NVFP4 nativo).
- Consumer GPU: no disponible; NVFP4 y FP8 no estan soportados en GPUs consumer habituales (RTX 4090 no soporta FP8 de forma nativa).
- Opciones de despliegue: vLLM con el build especifico `vllm/vllm-openai:qwen4` (`0.1.dev26393+gf247de72b`); las versiones estandar de vLLM pueden no cargar esta arquitectura y mezcla de cuantizaciones.
- KV cache: pool de 1.009.608 tokens a 64k con BF16 KV en TP=2; 1.101.211 tokens con Mamba BF16; 1.906.743 tokens en modo capacidad con FP8 KV.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-AllFP8 (este repo) | 35B MoE (3B activos, no verificado) | 65.536 | 84,80 | Apache-2.0 | safetensors (NVFP4 + FP8) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B MoE (3B activos, no verificado) | 65.536 | 84,47 | Apache-2.0 | safetensors (NVFP4) |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos, no verificado) | no disponible | no disponible | Apache-2.0 | BF16 safetensors |

El checkpoint original en BF16 no tiene datos de rendimiento ni contexto en la informacion disponible; la comparativa directa solo es posible frente al NVFP4 de NVIDIA, del que este repositorio es derivado.

## Limitaciones y advertencias

- Requiere el build especifico de vLLM para Qwen4; las versiones estandar pueden fallar al cargar la mezcla de cuantizaciones.
- El uso de FP8 y NVFP4 exige GPUs con soporte nativo de estos formatos; no es desplegable en GPUs consumer convencionales.
- La cuantizacion FP8 de las capas densas puede introducir degradaciones no detectadas por los benchmarks publicados (solo se evaluaron seis tareas, sin codigo ni tareas de agentes).
- El ruido de muestreo en IFEval (+/-2 pp por ejecucion) impide concluir mejoras reales a partir de deltas pequenos.
- Los benchmarks se evaluaron con el parser de razonamiento `qwen4`; otros parsers pueden alterar los resultados.
- El modelo es una modificacion no afiliada a NVIDIA, Qwen ni RadixArk; la model card recomienda revisar `NOTICE` para la lista completa de cambios y atribuciones.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion siempre que se mantengan los avisos de licencia y atribucion y se declaren los cambios (seccion 4 de la licencia).
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hwanaa/Qwen4-35B-A3B-NVFP4-AllFP8
- Modelo base cuantizado por NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen vLLM para Qwen4: `vllm/vllm-openai:qwen4`
