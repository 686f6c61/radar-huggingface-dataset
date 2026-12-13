# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8 es una cuantización de precisión mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. Su objetivo es empaquetar el transformer completo —incluidos los 256 expertos enrutados de cada una de las 40 capas MoE— en una única GPU de 24 GB, como una RTX 3090 o una RTX 4090, ejecutándose en la imagen estándar `vllm/vllm-openai:qwen4` sin descargar expertos a RAM del sistema. El modelo base es un MoE multimodal (image-text-to-text) de la familia Qwen4 con capas de atención completa combinadas con Gated DeltaNet, una capa MTP y una tabla de embeddings n-gram (PLE) de 20.500 millones de parámetros.

La receta de cuantización combina AWQ W4A16 asimétrico con grupo 128 para los expertos enrutados, INT8 simétrico con grupo 128 para las capas densas (atención q/k/v/o, proyecciones de Gated DeltaNet, expertos compartidos y capa MTP) y BF16 para routers, normas, hiper-conexiones, proyecciones `in_proj_a`/`in_proj_b`, convoluciones, indexador de atención dispersa, torre de visión, `embed_tokens` y `lm_head`. La tabla n-gram PLE se almacena en FP8 e4m3 con una escala global y reside en RAM del host, no en VRAM.

El resultado es un checkpoint de 42,9 GB en el repositorio que, según el autor, mantiene una perplejidad dentro del ruido entre ejecuciones respecto a la cuantización solo de expertos, y que se sirve con vLLM aplicando `--mamba-ssm-cache-dtype bfloat16` para casi duplicar el rendimiento bajo carga. Los parámetros totales registrados en los safetensors son 58.258.762.387, lo que refleja el cómputo del modelo base (35B nominales en la nomenclatura, más la tabla PLE y otras componentes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención completa + Gated DeltaNet, capa MTP y tabla de embeddings n-gram (PLE); torre de visión para entrada image-text-to-text |
| Parámetros totales | 58.258.762.387 (según safetensors); el modelo base se denomina 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantización | AWQ W4A16 asimétrico grupo 128 (expertos enrutados), INT8 simétrico grupo 128 RTN (capas densas), FP8 e4m3 (tabla n-gram PLE), BF16 (embeddings, lm_head, routers, normas, visión y otras componentes) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas, cada una con 256 expertos enrutados, combinando bloques de atención completa con capas Gated DeltaNet (un mecanismo de estado recurrente tipo SSM). Incluye además una capa MTP (multi-token prediction) y una tabla de embeddings n-gram PLE de 20.500 millones de parámetros que actúa como memoria léxica externa almacenada en RAM del host. Dispone de torre de visión para entrada de imágenes y texto, y de un parser de razonamiento específico (`--reasoning-parser qwen4`) que sugiere soporte de etiquetas think.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: no se ha realizado RLHF ni DPO adicional. La innovación técnica está en la receta de compresión: los expertos se cuantizan con AWQ asimétrico de 4 bits y grupo 128 (los mismos tensores que el checkpoint AWQ-ASYM de referencia), mientras que las capas densas se llevan a INT8 simétrico con grupo 128 mediante round-to-nearest, porque el kernel Marlin solo tiene ruta de zero-point para 4 bits y una capa INT8 asimétrica caería en un kernel lento sin ganancia medible de calidad. El script `build_dense.py` incluido en el repositorio reproduce exactamente la construcción a partir del checkpoint AWQ-ASYM. La tabla PLE se guarda en FP8 e4m3 con una escala global (`text_config.ple_embedding_dtype = float8_e4m3fn`) y vLLM la mantiene en RAM del host; el asignador de memoria paginada de PyTorch redondea sus 128 fragmentos a potencias de dos, por lo que ocupa unos 32 GB de RAM (frente a los 19 GB teóricos) en la variante FP8 y unos 64 GB en la variante BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso, con parser de razonamiento dedicado (`--reasoning-parser qwen4`) y etiquetas think.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en BF16.
- Generación de código y matemáticas, heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling a través del servidor OpenAI-compatible de vLLM.
- Capacidad de agentes y razonamiento multi-paso, apoyada en la capa MTP y en la ventana de 32k tokens.
- Capacidades multilingües limitadas a inglés y ruso según los metadatos del modelo.
- Memoria n-gram PLE de 20.500 millones de parámetros que actúa como recuperación léxica externa sin consumir VRAM.
- Modo de atención con KV cache en FP8 y prefix caching habilitables en el servidor.

## Casos de uso

- Asistente multimodal en una sola GPU de 24 GB: el modelo completo, incluidos los 256 expertos de las 40 capas, cabe en una RTX 3090 o 4090, lo que permite desplegar un asistente image-text-to-text en estaciones de trabajo sin clúster.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens y el prefix caching de vLLM permiten conversaciones multi-turno con historial extenso y documentos adjuntos, manteniendo el estado Gated DeltaNet en bf16 para casi duplicar el rendimiento bajo carga.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en un único pipeline.
- Generación de código en producción: el soporte de tool calling y el servidor OpenAI-compatible de vLLM permiten integrarlo en pipelines de CI/CD y en asistentes de IDE, con 64 secuencias concurrentes configuradas por defecto.
- Agentes multi-paso con herramientas: la capa MTP y el parser de razonamiento facilitan cadenas de razonamiento con llamadas a funciones, adecuadas para orquestadores de agentes.
- Despliegue en entornos con presupuesto de VRAM ajustado: la combinación de expertos en INT4 y capas densas en INT8 reduce el peso en VRAM a unos 15,6 GiB para los expertos, permitiendo reservar el resto de la tarjeta a KV cache y activaciones.
- Servicio bilingüe inglés-ruso: para productos dirigidos a esos dos mercados, el modelo cubre generación y comprensión en ambos idiomas.

## Benchmarks y rendimiento

El autor publica datos de perplejidad, no de benchmarks estándar (MMLU, HumanEval, GSM8K). La tabla de calidad de la model card está incompleta en la información disponible; solo se indica que la perplejidad de esta build está dentro del ruido entre ejecuciones respecto a la cuantización solo de expertos, medida sobre wikitext-2 (test) con 48 fragmentos de 4.000 caracteres (45.962 tokens) y 10 fragmentos de 60.000 caracteres (~14k tokens cada uno, 140.932 tokens) para contexto largo.

| Build | Estado GDN | Perplejidad | Perplejidad contexto largo |
|---|---|---|---|
| Esta build (AWQ INT4 + DenseW8 + ngram FP8) | bfloat16 | dentro del ruido respecto a AWQ-ASYM (valor exacto no disponible) | no disponible |
| AWQ-ASYM (referencia) | no disponible | no disponible | no disponible |

Datos de rendimiento de servicio aportados por el autor: con `--kv-cache-memory-bytes` ajustado a 1,36 GiB se alcanzan 1.056 tok/s con 32 peticiones concurrentes; una configuración de 1,71 GiB de KV cache también superó las pruebas, pero con `--no-enable-prefix-caching` y 48 secuencias sufrió OOM de CUDA en un prefill de 4k, por lo que no se recomienda. El uso de `--mamba-ssm-cache-dtype bfloat16` casi duplica el throughput total bajo carga sin cambio medible de calidad.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el transformer completo, con los 256 expertos de las 40 capas, cabe en una GPU de 24 GB. Los expertos enrutados ocupan 15,6 GiB en AWQ W4A16; el resto se reparte entre capas densas INT8, componentes BF16 y KV cache.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) son el objetivo declarado; no se documenta soporte en A100/H100 en la información disponible, aunque vLLM podría ejecutarlo con memoria de sobra.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con la configuración recomendada.
- RAM del host: unos 32 GB para la tabla n-gram PLE en FP8 (variante de este repositorio); unos 64 GB para las variantes con tabla BF16.
- Despliegue: imagen Docker `vllm/vllm-openai:qwen4`, con `--trust-remote-code --language-model-only --max-model-len 32768 --max-num-seqs 64 --max-num-batched-tokens 2048 --kv-cache-dtype fp8 --enable-prefix-caching --mamba-ssm-cache-dtype bfloat16 --gpu-memory-utilization 1.0 --compilation-config '{"cudagraph_capture_sizes":[1,2,4,8,16,24,32,48,64,96,128]}' --reasoning-parser qwen4`.
- Ajuste de KV cache: vLLM reserva 1 GiB como margen de fragmentación; `--kv-cache-memory-bytes 1459617792` (1,36 GiB) permite más peticiones concurrentes, pero exige `--gpu-memory-utilization` por debajo de 1,0 (0,97 en el ejemplo del autor). Si se cambian `--max-num-seqs`, la lista de CUDA graphs, `--max-num-batched-tokens` o `--max-model-len`, hay que recalcular el tamaño leyendo en el log `Memory after warmup: X GiB free, Y GiB committed …, Z GiB kept for transient activations` y usar aproximadamente X + Y − Z − 0,45 GiB.
- Latencia y throughput: 1.056 tok/s con 32 peticiones concurrentes y 1,36 GiB de KV cache; el uso de estado GDN en bf16 casi duplica el throughput total bajo carga.
- No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible; el formato compressed-tensors y la dependencia de kernels Marlin apuntan a vLLM como única vía práctica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B AWQ INT4 + DenseW8 + ngram FP8) | 58.258.762.387 totales, 3B activos | 32.768 tokens | AWQ W4A16 asim. + INT8 sim. + FP8 PLE | Apache 2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (solo expertos) | mismo modelo base | no disponible | AWQ W4A16 asim. | Apache 2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 (variante bf16-ple) | mismo modelo base | no disponible | AWQ W4A16 + INT8 + BF16 PLE | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B nominal | no disponible en la información | BF16 original | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y ruso según los metadatos; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Sesgos: no documentados en la información disponible; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta cuantización; la perplejidad se mantiene dentro del ruido, pero no equivale a una garantía de veracidad.
- Calidad de cuantización: la perplejidad se midió solo sobre wikitext-2; no hay evaluaciones en tareas de código, matemáticas o visión que confirmen la equivalencia con el modelo base.
- Restricciones de memoria: la tabla PLE ocupa unos 32 GB de RAM del host en FP8 y unos 64 GB en BF16; las variantes BF16 no se sirvieron en la máquina de pruebas del autor por falta de 64 GB libres, solo se comprobó su estructura.
- Configuración frágil: el tamaño de KV cache recomendado depende de `--max-num-seqs`, la lista de CUDA graphs, `--max-num-batched-tokens` y `--max-model-len`; cambiarlos sin recalcular provoca OOM. La configuración de 1,71 GiB de KV cache con `--no-enable-prefix-caching` y 48 secuencias falló con OOM en un prefill de 4k.
- Dependencia de vLLM: requiere `--trust-remote-code` y la imagen `vllm/vllm-openai:qwen4`; no hay soporte documentado en otros runners.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los datos de entrenamiento subyacentes antes de un despliegue en producción.
- Madurez: el repositorio tiene 65 descargas y 0 likes, creado el 2026-12-09, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización solo de expertos: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Variante DenseW8 (rama main, PLE FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/main
- Variante DenseW8 (rama bf16-ple): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/bf16-ple
- Variante ngram-BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16/tree/main
- Script de construcción: `build_dense.py` incluido en el repositorio
