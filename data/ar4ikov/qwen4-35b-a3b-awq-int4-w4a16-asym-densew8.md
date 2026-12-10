# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 es una cuantizacion del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Ar4ikov. El objetivo es claro y muy concreto: hacer que un modelo MoE de gran tamano (58.258.762.387 parametros reales en safetensors, con 35B nominales y 3B activos por token) quepa entero en una sola GPU de consumo de 24 GB, sin descargar expertos a RAM. Para ello combina expertos enrutados en AWQ INT4 asimetrico (W4A16, grupo 128) con capas densas en INT8 simetrico, todo empaquetado con compressed-tensors y servido con vLLM.

La relevancia practica es alta para quien quiera desplegar un MoE multimodal grande en hardware asequible (RTX 3090 o 4090). Segun la model card, el build ocupa 19,71 GiB de pesos en VRAM y deja espacio para una cache KV de 45.197 tokens con KV cache en FP8, con una perplexity en wikitext-2 de 8,229 frente a 8,220 del cuantizado solo de expertos (una diferencia del 0,1 %). Es, por tanto, la variante recomendada para un solo GPU.

El modelo base es multimodal (pipeline image-text-to-text), con torre de vision, atencion completa y capas Gated DeltaNet, ademas de una tabla n-gram PLE de 20.500 millones de parametros que se mantiene en RAM del host, no en VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + Gated DeltaNet) con torre de vision y capa MTP |
| Parametros totales | 58.258.762.387 (dato real de safetensors; 35B nominales) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue; maxima no disponible |
| Tipos de cuantizacion | AWQ INT4 W4A16 asimetrico grupo 128 (expertos), INT8 simetrico grupo 128 (capas densas), FP8 e4m3 (tabla n-gram PLE), BF16 (embeddings, lm_head, routers, normas, torre de vision) |
| Idiomas soportados | Ingles y ruso (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos por capa, de los cuales se activan 3B parametros por token. La arquitectura combina atencion completa (q/k/v/o) con capas Gated DeltaNet (proyecciones in_proj_qkv, in_proj_z, out_proj), expertos compartidos y una capa MTP (multi-token prediction) para decodificacion especulativa nativa. Incluye ademas una tabla n-gram PLE (probabilistic lookup embedding) de 20.500 millones de parametros y una torre de vision, lo que lo convierte en un modelo image-text-to-text.

Esta ficha no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion no esta disponible en el material proporcionado. Lo que si detalla la model card es el proceso de cuantizacion: los expertos enrutados se cuantizan con AWQ W4A16 asimetrico grupo 128; las capas densas (atencion completa, Gated DeltaNet, expertos compartidos) se cuantizan en INT8 simetrico grupo 128 con round-to-nearest, porque el kernel Marlin solo tiene ruta de zero-point para 4 bits y una capa INT8 asimetrica caeria en un kernel lento sin ganancia medible de calidad. El script `build_dense.py` del repositorio reproduce el proceso desde el checkpoint AWQ-ASYM. La tabla n-gram se guarda en FP8 e4m3 con una escala global y vLLM la mantiene en RAM del host.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la model card menciona el modo thinking; el ejemplo de despliegue incluye el flag `--reaso...` truncado).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision en BF16).
- Generacion de codigo, prosa, matematicas y JSON (los benchmarks de velocidad usan prompts de estos tipos).
- Capacidades multilingues limitadas a ingles y ruso segun los tags del modelo.
- Decodificacion especulativa mediante cabecera MTP nativa (no cabe en una sola GPU de 24 GB con este build; requiere la variante DenseW4 o dos GPUs).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la model card.

## Casos de uso

- Despliegue de un MoE multimodal en una sola RTX 3090 o 4090: el build ocupa 19,71 GiB de pesos y deja cache KV para 45.197 tokens, lo que permite servir un modelo de 58B parametros reales en hardware de consumo sin offload de expertos a RAM.
- Asistencia conversacional multi-turno con contexto largo: con 32.768 tokens de contexto configurados y prefix caching activado, encaja en escenarios de chat con historial extenso o documentos largos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o figuras en un pipeline de ingestion documental.
- Generacion de codigo en produccion: los benchmarks de decode con prompts de codigo muestran 118 tok/s en un solo request y 425 tok/s agregados con 8 concurrentes, suficiente para autocompletado y generacion asistida en equipos pequenos.
- Atencion al cliente automatizada en ingles o ruso: el modelo cubre ambos idiomas y soporta conversaciones concurrentes (hasta 32 requests, aunque con TTFT creciente por limite de cache KV).
- Prototipado e investigacion en entornos con presupuesto de GPU limitado: permite evaluar un MoE de 35B/3B activos con calidad cercana al original (perplexity 8,229 frente a 8,220) sin cluster multi-GPU.
- Servicio de inferencia en contenedor: la imagen `vllm/vllm-openai:qwen4` con el comando documentado levanta un endpoint compatible con OpenAI en el puerto 8000.

## Benchmarks y rendimiento

Calidad (perplexity en wikitext-2 test, 48 chunks de 4.000 caracteres, 45.962 tokens evaluados):

| Build | Perplexity |
|---|---:|
| AWQ-INT4-W4A16-ASYM (capas densas BF16) | 8,220 |
| Este build (DenseW8) | 8,229 (+0,1 %) |

Velocidad en una RTX 3090 (PCIe 4.0 x16), prefill de un request: 1k tokens a 6.400 tok/s (TTFT 0,16 s), 4k a 8.600 tok/s (0,48 s), 16k a 8.200 tok/s (1,99 s).

Decode con prompts reales (codigo, prosa, matematicas, JSON, EN/RU), thinking off, hasta 512 tokens de salida:

| Requests concurrentes | tok/s por request | tok/s total | TTFT p50 |
|---:|---:|---:|---:|
| 1 | 118 | 118 | 0,05 s |
| 4 | 90 | 343 | 0,16 s |
| 8 | 78 | 425 | 0,18 s |
| 16 | 77 | 426 | 7,7 s |
| 32 | 77 | 442 | 27 s |

Los TTFT de 16 y 32 requests reflejan espera en cola por cache KV llena, limite de una tarjeta de 24 GB. Como referencia, el cuantizado solo de expertos en la misma tarjeta necesita 6 GiB de expertos en RAM y rinde 3.000 tok/s de prefill y 58 tok/s de decode; en dos RTX 3090 (TP2) alcanza 6.000 tok/s de prefill y 114 tok/s de decode. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 19,71 GiB de pesos en GPU; 22,3 GiB tras arrancar y 23,4 GiB tras la prueba de carga en una RTX 3090 (23,5 GiB utilizables). Cache KV de 45.197 tokens con KV cache FP8.
- RAM del host: aproximadamente 46 GiB tras la prueba de carga (tabla n-gram FP8 mas page cache). La tabla n-gram FP8 ocupa unos 32 GB de RAM por el redondeo del allocator de memoria pinned; la variante BF16 requiere unos 64 GB.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para un solo GPU; el modelo esta pensado para esa clase. Para MTP o mayor concurrencia, dos GPUs (TP2).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090. No cabe con MTP activado en una sola tarjeta de 24 GB (con `num_speculative_tokens=1` a 16k de contexto quedan 0,21 GiB para KV cache).
- Despliegue: imagen `vllm/vllm-openai:qwen4` con flags `--trust-remote-code --language-model-only --max-model-len 32768 --max-num-seqs 32 --max-num-batched-tokens 2048 --gpu-memory-utilization 1.0 --kv-cache-dtype fp8 --enable-prefix-caching`. Los drafts DFlash2 (por ejemplo `RadixArk/Qwen4-35B-A3B-Dflash2`) son rechazados por esta build de vLLM, que solo soporta la cabecera MTP nativa y proponentes n-gram.
- Latencia y throughput: ver tabla de benchmarks. La especulacion n-gram se midio con un 5 % de tokens aceptados en generacion nueva, sin ganancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (DenseW8) | 58,3B reales, 3B activos | 32k configurado | Perplexity 8,229; 118 tok/s decode a 1 request en RTX 3090 | Apache 2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (solo expertos) | 58,3B reales, 3B activos | 32k configurado | Perplexity 8,220; 58 tok/s decode con 6 GiB de expertos en RAM | Apache 2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4 | 58,3B reales, 3B activos | 32k configurado | No disponible | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base BF16) | 58,3B reales, 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes.

## Limitaciones y advertencias

- Idiomas: solo ingles y ruso segun los tags; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Sin datos de benchmarks academicos: no hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible, por lo que la calidad en tareas especificas no esta verificada mas alla de la perplexity.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Limite de concurrencia: con 32 requests el TTFT sube a 27 s por cola de cache KV; no es adecuado para alta concurrencia en una sola tarjeta de 24 GB.
- MTP no disponible en una sola GPU de 24 GB con este build; requiere la variante DenseW4 o dos GPUs.
- Los drafts DFlash2 no son compatibles con la build de vLLM indicada.
- La tabla n-gram consume mucha RAM del host (unos 32 GB en FP8, unos 64 GB en BF16); las variantes BF16 no se sirvieron en la maquina de prueba por falta de RAM libre.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-09) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8
- Variante bf16-ple: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16
- Cuantizado solo de expertos: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Variante DenseW4 (para MTP en una tarjeta): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft DFlash2 (no compatible con esta build de vLLM): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
