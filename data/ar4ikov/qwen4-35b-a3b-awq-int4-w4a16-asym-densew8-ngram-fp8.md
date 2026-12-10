# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8 es una cuantizacion de Qwen/Qwen4-35B-A3B realizada por el usuario Ar4ikov, pensada para ejecutar el modelo completo (incluidos sus 256x40 expertos enrutados) en una unica GPU de 24 GB, como una RTX 3090 o 4090. El modelo base es un Mixture-of-Experts de Qwen con 58.258.762.387 parametros totales y aproximadamente 3B activos por token, y pipeline image-text-to-text, por lo que conserva la torre de vision del original.

La receta mezcla precisiones: los expertos enrutados se almacenan en AWQ W4A16 asimetrico con grupo 128, las capas densas de atencion (q/k/v/o), las proyecciones Gated DeltaNet, los expertos compartidos y la capa MTP se guardan en INT8 simetrico con grupo 128, y las partes sensibles (routers, normas, indexer de atencion dispersa, torre de vision, embeddings y lm_head) se mantienen en BF16. La tabla n-gram PLE de 20.5B parametros se almacena en FP8 e4m3 y vLLM la mantiene en RAM del host, no en VRAM.

La relevancia de esta ficha es practica: demuestra que un MoE de 58B con vision puede servirse en hardware de consumo con una perdida de calidad de perplexity de solo el 0.1 por ciento respecto a la variante con capas densas en BF16, y documenta con medidas reales el equilibrio entre VRAM, cache KV y velocidad de decodificacion en una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa, Gated DeltaNet, atencion dispersa con indexer, capa MTP y tabla n-gram PLE (qwen4_moe) |
| Parametros totales | 58.258.762.387 |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue; cache KV medida de 45.197 tokens en una RTX 3090 |
| Tipos de cuantizacion | AWQ INT4 W4A16 asimetrico g128 (expertos), INT8 simetrico g128 (capas densas), BF16 (embeddings, lm_head, routers, normas, vision), FP8 e4m3 (tabla n-gram PLE) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors, para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos enrutados por capa, que combina atencion completa con capas Gated DeltaNet (proyecciones in_proj_qkv, in_proj_z, out_proj), un indexer de atencion dispersa, expertos compartidos y una capa MTP (multi-token prediction) para decodificacion especulativa nativa. Incluye ademas una tabla n-gram PLE de 20.5B parametros y una torre de vision, lo que explica su pipeline image-text-to-text.

Esta version no reentrena nada: es una cuantizacion post-entrenamiento. El autor aplica AWQ W4A16 asimetrico a los expertos y INT8 simetrico round-to-nearest a las capas densas, justificando la simetria en INT8 porque el kernel Marlin solo tiene ruta de zero-point para 4 bits y la asimetria a 8 bits no aporta calidad medible. La tabla n-gram se convierte a FP8 e4m3 con una escala global. El repositorio incluye build_dense.py, el script exacto que genero el checkpoint a partir de la variante AWQ-ASYM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles y ruso.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision en BF16).
- Generacion de codigo, prosa, matematicas y JSON, segun los prompts usados en las pruebas de velocidad del autor.
- Modo thinking, que el autor desactiva explicitamente en sus benchmarks de decodificacion.
- Decodificacion especulativa mediante la capa MTP nativa y proponentes n-gram (aunque en esta build MTP no cabe en una sola GPU de 24 GB).
- Soporte de atencion con cache KV en FP8 y prefix caching en vLLM.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Despliegue local en una sola RTX 3090 o 4090: el modelo completo, con todos los expertos, ocupa 19.71 GiB de pesos en VRAM, lo que permite servir un MoE de 58B en hardware de consumo sin offload de expertos a RAM.
- Asistente de codigo en estacion de trabajo: con 118 tok/s en decodificacion a un request y 6.400 tok/s de prefill a 1k tokens, es viable para autocompletado y generacion de fragmentos de codigo en local.
- Procesamiento de documentos con imagen: al conservar la torre de vision, sirve para tareas image-text-to-text como descripcion de capturas o extraccion de informacion de figuras.
- Servicio multiusuario ligero: con 8 peticiones concurrentes mantiene 425 tok/s agregados y TTFT p50 de 0.18 s, adecuado para un equipo pequeno o un prototipo interno.
- Analisis de textos largos en ingles o ruso: la cache KV medida de 45.197 tokens permite procesar documentos extensos, aunque con 1.38 peticiones simultaneas de 32k.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye el script de construccion y datos de perplexity, util para reproducir y comparar recetas de cuantizacion en MoE.
- No recomendado para cargas de alta concurrencia: a partir de 16 peticiones el TTFT se dispara a 7.7 s por saturacion de la cache KV.

## Benchmarks y rendimiento

Calidad medida por el autor en wikitext-2 (test), 48 fragmentos de 4.000 caracteres, 45.962 tokens evaluados:

| Build | Perplexity |
|---|---:|
| AWQ-INT4-W4A16-ASYM (capas densas en BF16) | 8.220 |
| Esta build (DenseW8 + n-gram FP8) | 8.229 (+0.1%) |

Rendimiento medido en una RTX 3090 (PCIe 4.0 x16), imagen vllm/vllm-openai:qwen4, cache KV en FP8:

| Metrica | Valor |
|---|---|
| Prefill 1k tokens | 6.400 tok/s (TTFT 0.16 s) |
| Prefill 4k tokens | 8.600 tok/s (TTFT 0.48 s) |
| Prefill 16k tokens | 8.200 tok/s (TTFT 1.99 s) |
| Decodificacion, 1 request | 118 tok/s (TTFT p50 0.05 s) |
| Decodificacion, 4 requests | 90 tok/s por request, 343 tok/s totales |
| Decodificacion, 8 requests | 78 tok/s por request, 425 tok/s totales |
| Decodificacion, 16 requests | 77 tok/s por request, 426 tok/s totales (TTFT 7.7 s) |
| Decodificacion, 32 requests | 77 tok/s por request, 442 tok/s totales (TTFT 27 s) |

Comparativa del autor con la variante solo-expertos en la misma tarjeta: 6 GiB de expertos en RAM, 3.000 tok/s de prefill y 58 tok/s de decodificacion; en dos RTX 3090 con TP2, 6.000 tok/s de prefill y 114 tok/s de decodificacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 19.71 GiB de pesos en GPU; 22.3 GiB tras el arranque y 23.4 GiB tras la prueba de carga en una RTX 3090 de 23.5 GiB utiles.
- RAM del host: aproximadamente 46 GiB tras la prueba de carga, dominada por la tabla n-gram FP8 (unos 32 GiB por el redondeo del allocator de memoria pinned de PyTorch) y la page cache.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para una sola tarjeta; dos GPU para habilitar MTP o mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 3090 y 4090 con 24 GB. La variante BF16 de la tabla n-gram requiere unos 64 GB de RAM del host.
- Despliegue: vLLM con la imagen vllm/vllm-openai:qwen4, con --trust-remote-code, --language-model-only, --max-model-len 32768, --kv-cache-dtype fp8 y --enable-prefix-caching.
- MTP: no cabe en una sola tarjeta de 24 GB con esta build (con num_speculative_tokens=1 y contexto de 16k quedan 0.21 GiB para cache KV); usar la variante DenseW4 o dos GPU.
- Decodificacion especulativa n-gram: medida con un 5 por ciento de tokens aceptados en generacion nueva, sin ganancia.
- DFlash2: los drafts como RadixArk/Qwen4-35B-A3B-Dflash2 son rechazados por esta build de vLLM, que solo soporta la cabeza MTP nativa y proponentes n-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (AWQ INT4 + DenseW8 + n-gram FP8) | 58.258.762.387 totales, ~3B activos | 32.768 configurado | Perplexity 8.229 en wikitext-2 | apache-2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (solo expertos) | mismos totales y activos | no disponible | Perplexity 8.220 | apache-2.0 | Hugging Face, requiere 6 GiB de expertos en RAM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4 | mismos totales y activos | no disponible | no disponible | apache-2.0 | Hugging Face, permite MTP en una tarjeta |
| Qwen/Qwen4-35B-A3B (base) | 58.258.762.387 totales, ~3B activos | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran en y ru; el rendimiento en castellano no esta documentado.
- Alucinacion: no hay evaluacion publicada de tasas de alucinacion en la informacion disponible.
- Concurrencia limitada: a partir de 16 peticiones la cache KV se llena y el TTFT sube a 7.7 s; a 32 peticiones alcanza 27 s.
- MTP no disponible en una sola GPU de 24 GB con esta build, lo que impide aprovechar la decodificacion especulativa nativa.
- La decodificacion especulativa n-gram no aporta ganancia (5 por ciento de aceptacion).
- DFlash2 y otros drafts externos no son compatibles con esta build de vLLM.
- Requiere aproximadamente 32 GB de RAM del host para la tabla n-gram FP8 (64 GB en la variante BF16), un requisito facil de pasar por alto.
- La variante BF16 de la tabla n-gram no fue servida en la maquina de pruebas del autor, solo verificada estructuralmente.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B, ya que esta ficha no los detalla.
- El autor no documenta sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo expertos: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Variante DenseW8 (tabla n-gram FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/main
- Variante DenseW8 (tabla n-gram BF16): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/bf16-ple
- Variante DenseW8 n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16/tree/main
- Variante DenseW4: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4
- Draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
