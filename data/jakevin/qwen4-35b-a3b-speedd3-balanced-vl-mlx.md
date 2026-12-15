# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX es una cuantizacion mixta en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B de Qwen, publicada por el usuario Jakevin. Se trata de una variante vision-lenguaje (image-text-to-text) que combina los pesos de lenguaje cuantizados con una receta de precision mixta bautizada como Speed-D3 con un codificador visual BF16 sin cuantizar (333 tensores, unos 0,89 GB adicionales).

El modelo esta pensado para ejecucion local en Apple Silicon mediante la libreria mlx-lm, con un payload de safetensors de 30,5 GB repartido en 8 shards. La receta Speed-D3 reduce el ancho de banda por token en decodificacion de texto a unos 2555,7 MB, aplicando 4 bits a los expertos enrutados, 6 bits a determinadas proyecciones de atencion y al lm_head, 8 bits a las conexiones hiperbolicas y embeddings, y 3 bits a la tabla PLE de n-gramas de 20B (8,96 GB frente a 11,52 GB en 4 bits).

Es relevante ahora porque demuestra que es posible servir un MoE de 35B con vision en un equipo de consumo Apple (M4 Pro) con una perdida de calidad medida y acotada (PPL 7,4288 frente a 7,2608 de referencia, KL medio 0,0978, mismo Top-1 en el 87,71% de los tokens), e incluye utilidades adicionales como un solver adaptativo de tres marchas para preguntas tipo test y un bloqueo de chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con atencion Gated DeltaNet, QSA y Hyper-Connections; codificador visual BF16 |
| Parametros totales | 35B nominales segun el nombre del modelo base (no verificado en la informacion disponible) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados y compartidos, gs64 affine), 6-bit (Gated DeltaNet, QSA, lm_head), 8-bit (hc_*, in_proj_a/b, embed_tokens), 3-bit (tabla PLE de 20B n-gramas), BF16/F32 (routers, norms, conv1d, indexer QSA y vision tower) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 30,50 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35B parametros totales y unos 3B activos. La arquitectura incorpora innovaciones propias de la familia Qwen4: capas Gated DeltaNet (una forma de atencion lineal/SSM hibrida) con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, atencion QSA con indexer, y Hyper-Connections (`hc_*`) para el flujo residual. El modelo incluye ademas una tabla PLE (probablemente "Positional Language Embedding" o similar) de n-gramas de 20B entradas, que en esta cuantizacion ocupa 8,96 GB a 3 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante publicada por Jakevin no realiza entrenamiento adicional: es una cuantizacion post-entrenamiento de los pesos BF16 oficiales, con el codificador visual mantenido en BF16 sin cuantizar. La innovacion tecnica destacable es la receta Speed-D3 de precision mixta, que asigna bits de forma diferenciada por tipo de tensor para minimizar el ancho de banda por token en decodificacion (2555,7 MB/token) manteniendo la fidelidad respecto a la referencia. El repo incluye tambien scripts auxiliares (`tw_filter/smart_mc_mlx_lm.py`) para un solver adaptativo de tres marchas y un bloqueo de chino tradicional mediante procesador de logits.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, verificacion de formas y lectura de texto en imagenes (se verifico la lectura de "QWEN4 VL OK").
- Razonamiento y matematicas: el solver adaptativo de tres marchas eleva el rendimiento en MMLU-570 mediante permutacion ciclica de opciones, CoT corto y etiquetas think en items contestados.
- Soporte de modo de razonamiento extendido mediante etiquetas think (gestionado por el script auxiliar, no nativo del modelo).
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con mlx-lm estandar (ignora el vision tower) y con el PR ml-explore/mlx-lm#2141 para entrada multimodal.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de agentes ni multi-step reasoning en la informacion disponible.
- Bloqueo de chino simplificado (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados para forzar salida en chino tradicional.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo permite describir imagenes y responder preguntas sobre ellas en un Mac con M4 Pro, con un pico de memoria MLX de 31,4 GB y velocidad de decodificacion de 53,12 tok/s en verificacion VL, lo que lo hace adecuado para prototipos y uso personal sin GPU dedicada.
- Clasificacion y resolucion de preguntas tipo test: el script `smart_mc_mlx_lm.py` con `--auto-gear` enruta preguntas A/B/C/D por tres marchas (permutacion de opciones, CoT corto y razonamiento profundo) alcanzando hasta 88,95% en MMLU-570, util para evaluacion academica automatizada o generacion de bancos de preguntas.
- Procesamiento de documentos con imagenes en chino: la combinacion de vision BF16 y bloqueo de chino tradicional permite extraer y resumir texto de capturas o escaneos manteniendo la variante tradicional, relevante para mercados de Taiwan y Hong Kong.
- Inferencia de bajo ancho de banda en portatiles: con 2555,7 MB/token activos en decodificacion de texto y 43,67 tok/s en M4 Pro, es viable para chatbots locales con contexto moderado donde la memoria unificada es el cuello de botella.
- Investigacion en cuantizacion mixta: la receta Speed-D3 y las metricas publicadas (PPL, KL, mismo Top-1) sirven como referencia reproducible para estudiar el impacto de asignar bits por tipo de tensor en MoE con atencion hibrida.
- Despliegue en pipelines de vision-lenguaje con mlx-lm#2141: el modelo se integra en el flujo `mlx_lm.generate --image` para tareas de captioning o VQA en entornos macOS sin necesidad de `trust_remote_code`.
- Evaluacion comparativa de variantes de la familia Speed-D3: el repo enlaza variantes GGUF (original y sin censura, con y sin MTP) que permiten contrastar calidad y velocidad frente a esta version MLX.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Pro (identicos pesos de lenguaje en WikiText-2, chunks 0-19, c=512, 5.100 tokens puntuados, frente a `orig-logits.bin` con `ppl_ref=7,2608`):

| Metrica | Valor |
|---|---|
| Payload safetensors | 30,503 GB (30.502.821.110 bytes, 8 shards) |
| Bytes activos por token (decodificacion texto) | 2555,7 MB |
| PPL | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Mismo Top-1 | 87,71% |
| Prefill (512 tokens texto) | 656,37 tok/s |
| Decodificacion (128 tokens texto) | 43,67 tok/s |
| Carga estricta VL (`mlx-lm#2141`) | 8,81 s |
| Prompt tokens VL | 232 a 240,98 tok/s |
| Decodificacion VL | 53,12 tok/s |
| Pico de memoria MLX | 31,431 GB |

Resultados del solver adaptativo (MMLU-570, datos del autor):

| Configuracion | Precision |
|---|---|
| GGUF v2 <16 GB, base | 75,09% |
| GGUF v2 <16 GB, permutacion 4-way | 81,23% |
| GGUF v2 <16 GB, `--auto-gear` | 88,95% (+13,86 pp, McNemar p < 1e-6) |
| MLX v2, base | 78,60% |
| MLX v2, `--auto-gear` | 87,02% (+8,42 pp) |
| Hard-8 STEM (GGUF v2) | 57,5% → 93,8% |
| Hard-8 STEM (MLX v2) | 62,5% → 92,5% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el payload ocupa 30,50 GB; el pico medido en MLX durante verificacion VL fue de 31,431 GB, por lo que se recomienda al menos 32 GB de memoria unificada (Mac con M-series Pro/Max/Ultra).
- GPU recomendadas: Apple M4 Pro (medido), M3/M4 Max o Ultra con 36 GB o mas para margen adicional. No aplica a GPU NVIDIA en esta variante MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con 32 GB o mas. No es ejecutable directamente en GPUs NVIDIA consumer sin conversion a otro formato (las variantes GGUF de la familia ocupan 15,74-19,52 GB y si caben en GPUs de 16-24 GB).
- Opciones de despliegue: mlx-lm estandar (modo solo texto, ignorando el vision tower) y ml-explore/mlx-lm#2141 para multimodal. Para GPUs NVIDIA o CPU, usar las variantes GGUF con llama.cpp enlazadas en la guia de la familia.
- Latencia y throughput medidos (M4 Pro): prefill 656,37 tok/s, decodificacion 43,67 tok/s en texto; 240,98 tok/s de prompt y 53,12 tok/s de decodificacion en VL; carga 8,81 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX (este) | 35B MoE (A3B) | no disponible | PPL 7,43; MMLU-570 hasta 88,95% con solver; 53,12 tok/s VL en M4 Pro | Apache-2.0 | MLX safetensors, 30,50 GB |
| Qwen4-35B-A3B-SpeedD3-Balanced-MLX (hermano texto) | 35B MoE (A3B) | no disponible | Mismos pesos de lenguaje (sin vision) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-SpeedD3-GGUF | 35B MoE (A3B) | no disponible | PPL 7,81; 55,8 tok/s con MTP | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB mmproj |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 35B MoE (A3B) | no disponible | PPL 8,45; 62,0 tok/s; MMLU-570 88,95% con `--auto-gear` | Apache-2.0 | GGUF, 15,74 GB + 0,90 GB mmproj |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (A3B) | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | BF16 safetensors |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se garantiza calidad en otros idiomas.
- La cuantizacion mixta introduce degradacion medible: PPL 7,4288 frente a 7,2608 de referencia y mismo Top-1 del 87,71%, lo que implica divergencias en aproximadamente el 12% de los tokens.
- El solver adaptativo y el bloqueo de chino tradicional son scripts externos que modifican el comportamiento de generacion; los resultados de MMLU-570 reportados dependen de su uso y no del modelo en bruto.
- El pico de memoria de 31,4 GB deja poco margen en equipos de 32 GB; contextos largos o imagenes de alta resolucion pueden provocar fallos de memoria.
- No se dispone de datos sobre longitud de contexto maxima, sesgos conocidos ni tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las dependencias (mlx-lm, PR #2141 en estado de revision).
- El modelo se distribuye para MLX; no es directamente usable en vLLM, TGI ni llama.cpp sin conversion.
- No se incluyen pesos MTP en esta variante MLX, por lo que no se beneficia de la decodificacion especulativa que si ofrecen las variantes GGUF.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF <16 GB sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- PR de mlx-lm para soporte multimodal: https://github.com/ml-explore/mlx-lm/pull/2141
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
