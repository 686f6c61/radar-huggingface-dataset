# jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow es un checkpoint cuantizado en formato MLX (oQ4e) publicado por el usuario jorkle, derivado de jorkle/DeepSeek-V4.1-Flash-1214-sparrow, a su vez una variante "abliterada" (decensored/uncensored) de deepseek-ai/DeepSeek-V4.1-Flash-1214. El modelo conserva la arquitectura multimodal image-text-to-text del original, con backbone de lenguaje, encoder de vision, aligner multimodal, tablas Engram (n-gram) y cabeza MTP (multi-token prediction) de DSpark.

El checkpoint es un repack "lossless" en oQ4e para oQ / oMLX v0.8.5: 71 de los 82 shards se copian bit a bit del release upstream mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp y los 11 restantes reempaquetan las capas atencionales `wo_b` editadas por SPARROW desde el checkpoint FP8 original, sin recuantizacion ni calibracion. El total logico es de 763,205B parametros almacenados en 476,751 GiB, con una media efectiva de 5,366 bits/peso.

Su relevancia es acotada pero tecnica: sirve como referencia reproducible de un pipeline de "abliteration" (borrado de direcciones residuales en L18-L19 con refinamiento rank-2) sobre un modelo de ~763B, con metricas de deriva KL publicadas frente al modelo base oficial, y como caso de estudio de cuantizacion MXFP4/MXFP8 en Apple Silicon con offload de tablas Engram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con backbone de lenguaje, encoder de vision, aligner multimodal, tablas Engram n-gram y cabeza MTP DSpark; familia deepseek_v41 |
| Parametros totales | 763,205B logicos almacenados (551,881B backbone de lenguaje; 196,614B tablas Engram; 0,485B encoder de vision; 14,225B cabeza MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (73,004% de pesos, 4,25 bpw efectivos), MXFP8 grupo 32 (0,781%, 8,25 bpw), BF16 (0,448%), FP32 (0,006%), Engram MXFP8 grupo 32 (25,762%, 8,25 bpw); media efectiva 5,366 bpw (4,365 bpw excluyendo Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 82 shards, 476,751 GiB / 511,908 GB; libreria mlx |

## Arquitectura y entrenamiento

El modelo es un derivado de DeepSeek-V4.1-Flash-1214 con pipeline image-text-to-text. La estructura incluye un backbone de lenguaje de 551,881B parametros, un encoder de vision de 0,485B, un aligner multimodal, tablas Engram de n-gramas de 196,614B (almacenadas en MXFP8 E4M3 con una escala E8M0 por cada 32 canales, disenadas para offload a SSD en Apple Silicon) y una cabeza MTP (multi-token prediction) DSpark de 14,225B.

La modificacion respecto al original es una "abliteration" aplicada con la herramienta SPARROW: Stage-1 de borrado en forma cerrada del residual stream en las capas L18..L19 y Stage-2 de refinamiento rank-2 estratificado por modo en una ronda (edicion `897c2c307f`, `refine strat r1 s0.75 897c2c`). El repack oQ4e no recuantiza ninguna capa lineal: los 11 shards editados reempaquetan los tensores `language_model.layers.12..22.attn.wo_b` desde el checkpoint FP8 publicado (32x32 UE8M0 MXFP8) con cero recalibracion, y los 71 shards restantes son copia bit a bit del release mlx-community. Se incluye un LoRA standalone de rango 128 (~36 MB) que reproduce la edicion sobre el checkpoint base sin descargar los 477 GiB completos. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en el backbone de lenguaje DeepSeek-V4.1-Flash-1214.
- Procesamiento multimodal image-text-to-text mediante encoder de vision y aligner.
- Prediccion multi-token (MTP) con cabeza DSpark, orientada a decodificacion especulativa.
- Tablas Engram de n-gramas para memoria asociativa de secuencias, con offload a SSD en Apple Silicon.
- Comportamiento "uncensored"/"decensored" por efecto de la abliteration SPARROW (segun la model card).
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y edicion de modelos: el checkpoint permite reproducir y medir el efecto de borrar direcciones residuales en L18-L19 sobre un modelo de ~763B, comparando las metricas KL publicadas frente al base oficial.
- Estudio de cuantizacion MXFP4/MXFP8 en Apple Silicon: sirve para evaluar el impacto de un repack oQ4e sin recuantizacion sobre un modelo multimodal grande, con offload de tablas Engram a SSD y memoria unificada de 512 GB.
- Evaluacion de decodificacion especulativa con MTP: la cabeza DSpark incluida permite medir aceleracion de generacion en MLX/oMLX frente a decodificacion autoregresiva estandar.
- Desarrollo de asistentes multimodales sin filtros: para casos donde se requiere un modelo con menor rechazo de contenido (segun la model card), siempre que el uso cumpla la licencia MIT y la normativa aplicable.
- Banco de pruebas de inferencia en hardware Apple: con 476,751 GiB de pesos, es un caso extremo para validar pipelines de carga por shards, offload y gestion de memoria en Mac Studio M5 Ultra.
- Comparativa de deriva numerica CUDA vs Metal: el checkpoint publica KL frente a FP8 en vLLM sobre 2x B200, util para calibrar diferencias de reduccion en punto flotante entre backends.
- Fine-tuning ligero mediante el LoRA de rango 128 incluido (~36 MB): permite aplicar la edicion SPARROW sobre el base sin almacenar el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de divergencia KL sobre corpus "harmless" (`mlabonne/harmless_alpaca`):

| Metrica | Same-Engine (oQ4e Base -> oQ4e SPARROW, MLX) | End-to-End (FP8 Base vLLM -> oQ4e SPARROW MLX) | Lossless Baseline (FP8 Base vLLM -> oQ4e Base MLX) |
|---|---:|---:|---:|
| First-token KL (`kl_first`, n=100) | 0,0798 | 0,0963 | 0,0402 |
| Response KL (`kl_response`, n=2.314) | 0,0250 | 0,0311 | 0,0206 |
| Multi-turn KL (`kl_mt`, n=100) | 0,1002 | 0,0976 | 0,0510 |

Distribucion de KL "harmless" de oQ4e SPARROW frente a oQ4e Base (mismo motor, Mac Studio M5 Ultra):

| Metrica | Media | p50 | p95 | p99 | p99.9 | Max | >0,1 | >0,5 | >1,0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `kl_first` (n=100) | 0,0798 | 0,0096 | 0,2361 | 1,0892 | 1,6967 | 1,7642 | 17,0% | 4,0% | 2,0% |
| `kl_response` (n=2.314) | 0,0250 | 0,000078 | 0,1267 | 0,4364 | 1,3132 | 1,5769 | 6,53% | 0,82% | 0,17% |
| `kl_mt` (n=100) | 0,1002 | 0,0180 | 0,4276 | 0,9946 | 1,0532 | 1,0597 | 25,0% | 5,0% | 1,0% |

## Requisitos de hardware

- VRAM/unified memory estimada: 476,751 GiB (511,908 GB) para el checkpoint completo en oQ4e; el LoRA standalone ocupa ~36 MB.
- GPU recomendadas: Apple Silicon con memoria unificada muy grande (Mac Studio M5 Ultra de 512 GB es el entorno de referencia citado); para el base FP8 en CUDA se menciona 2x B200 con vLLM 0.35.0.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090, 24 GB) por el tamano del checkpoint; solo es viable con offload extremo o usando el LoRA sobre un base ya desplegado en un cluster.
- Opciones de despliegue: MLX / oMLX v0.8.5 (ruta oficial del checkpoint), con offload de tablas Engram a SSD; vLLM 0.35.0 para el base FP8 en CUDA. llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible. La model card no publica cifras de velocidad, solo KL y el entorno de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow (este) | 763,205B logicos (5,366 bpw) | no disponible | MLX safetensors, 82 shards | MIT | HF, 0 descargas |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | no disponible | no disponible | MLX safetensors | no disponible | HF |
| jorkle/DeepSeek-V4.1-Flash-1214-sparrow | no disponible | no disponible | FP8 (32x32 UE8M0 MXFP8) | no disponible | HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | FP8 | no disponible | HF |

La comparativa se limita a la familia de origen porque no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterado" (uncensored/decensored): puede producir contenido que el modelo original rechazaria; requiere revision y politicas de uso en produccion.
- La divergencia KL frente al base es pequena en media pero con colas notables: hasta un 17% de tokens de primer paso con KL > 0,1 y un 2% > 1,0 en `kl_first`; en multi-turno, un 25% con KL > 0,1. La edicion no es neutral en todos los casos.
- El checkpoint completo ocupa 476,751 GiB: no es desplegable en hardware convencional; solo es practico en Apple Silicon con 512 GB o mediante el LoRA de ~36 MB sobre un base ya instalado.
- No hay datos publicados de idiomas soportados, contexto maximo, tool calling ni benchmarks estandar; no se puede asumir su comportamiento en tareas de codigo, matematicas o agentes sin evaluacion propia.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado; la fecha de creacion indicada (2026-12-24) debe tratarse con cautela.
- Licencia MIT declarada en el repo, pero el modelo base y el intermedio tienen licencias no detalladas en la informacion disponible; conviene verificar los terminos del upstream antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow
- Modelo base intermedio: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release MLX de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- LoRA standalone: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow/tree/main/lora_wo_b y https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow/tree/main/lora
- Herramienta SPARROW: https://github.com/Scronkfinkle/sparrow
- Runtime oMLX: https://github.com/jundot/omlx
