# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16 es una cuantización de Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura MoE (mixture of experts) desarrollado originalmente por el equipo Qwen de Alibaba. La versión que nos ocupa la publica el usuario Ar4ikov en Hugging Face y su objetivo es muy concreto: conseguir que el transformer completo, incluidos los 256 expertos enrutados de cada una de las 40 capas, quepa en una única GPU de 24 GB (RTX 3090 o RTX 4090) sin necesidad de descargar expertos a la RAM del sistema.

El modelo base es un MoE con 58.258.762.387 parámetros totales según los safetensors del repo (el nombre comercial "35B-A3B" hace referencia a los parámetros activos por token, aunque este dato no se confirma en la información disponible). Incorpora atención completa, capas Gated DeltaNet, expertos compartidos, una capa MTP (multi-token prediction) y una tabla n-gram PLE de 20.500 millones de parámetros que se mantiene en RAM del host. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades de visión.

La relevancia de esta ficha está en que demuestra un patrón de cuantización mixta poco habitual: expertos en AWQ W4A16 asimétrico (grupo 128) e INT8 simétrico en las capas densas, con embeddings y lm_head en BF16, todo empaquetado con compressed-tensors y servido con la imagen oficial vllm/vllm-openai:qwen4. El coste en calidad medido es de un 0,1 % de perplejidad sobre la variante con capas densas en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa, Gated DeltaNet, expertos compartidos, capa MTP y tabla n-gram PLE |
| Parametros totales | 58.258.762.387 (safetensors del repo) |
| Parametros activos | 35B-A3B según el nombre del modelo base (dato no confirmado en la información disponible) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo; KV cache medido de 45.197 tokens en una RTX 3090 |
| Tipos de cuantizacion | AWQ W4A16 asimétrico grupo 128 (expertos), INT8 simétrico grupo 128 (capas densas), BF16 (embeddings, lm_head, routers, normas, visión, tabla n-gram) |
| Idiomas soportados | en, ru (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, servido mediante vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos enrutados por capa, combinados con expertos compartidos. La arquitectura mezcla atención completa con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), incluye proyecciones in_proj_qkv, in_proj_z, out_proj, in_proj_a e in_proj_b, un indexador de atención dispersa y una torre de visión. Además incorpora una capa MTP para decodificación especulativa nativa y una tabla n-gram PLE de 20.500 millones de parámetros que actúa como memoria de n-gramas en RAM del host.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización de esta versión: los expertos se cuantizan con AWQ W4A16 asimétrico grupo 128, las capas densas (atención q/k/v/o, Gated DeltaNet, expertos compartidos) con INT8 simétrico grupo 128 con redondeo al más cercano, y la capa MTP con la misma receta que los expertos. La elección de INT8 simétrico en las capas densas es deliberada: el kernel Marlin solo tiene ruta de zero-point para 4 bits, y una capa INT8 asimétrica caería en un kernel lento sin ganancia medible de calidad a 8 bits. El script build_dense.py del repo reproduce exactamente el proceso desde el checkpoint AWQ-ASYM.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 32.768 tokens en la configuración recomendada.
- Procesamiento image-text-to-text: conserva la torre de visión del modelo base en BF16.
- Generación de código, matemáticas y JSON, validada en las pruebas de velocidad con prompts reales en inglés y ruso.
- Soporte de modo thinking (razonamiento extendido) con parser de razonamiento en vLLM mediante la etiqueta think.
- Tool calling y function calling a través del servidor OpenAI-compatible de vLLM.
- Capacidades multilingües limitadas a inglés y ruso según la model card.
- Decodificación especulativa nativa mediante la capa MTP (aunque no cabe en una sola GPU de 24 GB con esta variante).
- Soporte de prefix caching y KV cache en FP8 para reducir el consumo de VRAM.

## Casos de uso

- Despliegue en estación de trabajo con una sola RTX 3090 o 4090: el modelo completo, con sus 256 expertos por capa, reside en VRAM (19,71 GiB de pesos), lo que permite servir un MoE de 58B parámetros en hardware de consumo sin offload a RAM.
- Asistente de código en local: con 118 tok/s en decodificación a un solo request y soporte de tool calling, es viable integrarlo en editores o pipelines de CI/CD para revisión de código, generación de tests y explicación de diffs.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, diagramas y PDFs escaneados en flujos de enriquecimiento documental.
- Atención al cliente bilingüe inglés-ruso: la ventana de 32k tokens y el KV cache de 45.197 tokens permiten conversaciones multi-turno con historial largo en esos dos idiomas.
- Generación aumentada por recuperación (RAG) sobre corpus medianos: el prefix caching de vLLM acelera la reutilización de contextos largos y el prefill de 8.200-8.600 tok/s a 4k-16k tokens hace viable inyectar varios documentos por consulta.
- Prototipado de agentes multi-paso: la combinación de tool calling, modo thinking y contexto de 32k permite construir agentes que planifican y ejecutan acciones, con la advertencia de que el throughput agregado se satura a partir de 8-16 peticiones concurrentes.
- Evaluación comparativa de cuantizaciones: el repo incluye la variante expertos-only y la DenseW4, lo que permite medir el impacto de cada receta sobre perplejidad y velocidad en el mismo hardware.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 (test), 48 fragmentos de 4.000 caracteres, 45.962 tokens puntuados, mismas condiciones de servidor:

| Build | Perplejidad |
|---|---:|
| AWQ-INT4-W4A16-ASYM (capas densas BF16) | 8,220 |
| Esta build (capas densas INT8) | 8,229 (+0,1 %) |

Rendimiento medido en una RTX 3090 (PCIe 4.0 x16), imagen vllm/vllm-openai:qwen4, KV cache FP8:

| Metrica | Valor |
|---|---|
| Pesos en GPU | 19,71 GiB |
| KV cache | 45.197 tokens (1,38 peticiones de 32k simultáneas) |
| VRAM tras arranque | 22,3 GiB |
| VRAM tras prueba de carga | 23,4 GiB |
| RAM del host tras prueba de carga | ~46 GiB |
| Prefill 1k tokens | 6.400 tok/s (TTFT 0,16 s) |
| Prefill 4k tokens | 8.600 tok/s (TTFT 0,48 s) |
| Prefill 16k tokens | 8.200 tok/s (TTFT 1,99 s) |

Decodificación con prompts reales (código, prosa, matemáticas, JSON, EN/RU), thinking desactivado, hasta 512 tokens de salida:

| Peticiones concurrentes | tok/s por petición | tok/s total | TTFT p50 |
|---:|---:|---:|---:|
| 1 | 118 | 118 | 0,05 s |
| 4 | 90 | 343 | 0,16 s |
| 8 | 78 | 425 | 0,18 s |
| 16 | 77 | 426 | 7,7 s |
| 32 | 77 | 442 | 27 s |

Las latencias a 16 y 32 peticiones reflejan espera en cola por KV cache lleno. Como referencia, la variante expertos-only en la misma tarjeta necesita 6 GiB de expertos en RAM y rinde 3.000 tok/s de prefill y 58 tok/s de decodificación; en dos RTX 3090 con TP2 alcanza 6.000 tok/s de prefill y 114 tok/s de decodificación.

## Requisitos de hardware

- VRAM: 19,71 GiB para pesos, 22,3 GiB tras arranque y 23,4 GiB bajo carga; encaja en una RTX 3090 o RTX 4090 de 24 GB con `--gpu-memory-utilization 1.0`.
- RAM del host: ~46 GiB tras la prueba de carga; la tabla n-gram BF16 reserva ~64 GiB por el redondeo a potencias de dos del allocator de memoria pinned de PyTorch (la variante FP8 de la tabla requiere ~32 GiB).
- GPU recomendadas: RTX 3090 o RTX 4090 para un solo dispositivo; A100 o H100 si se quiere margen para MTP, mayor concurrencia o contextos más largos.
- Cabe en GPU de consumo: sí, en 3090 y 4090 de 24 GB. No cabe en tarjetas de 16 GB ni de 12 GB.
- Despliegue: exclusivamente vLLM con la imagen vllm/vllm-openai:qwen4 (compressed-tensors y el camino Qwen4 de vLLM). No se documenta soporte en llama.cpp, Ollama ni TGI.
- MTP: no cabe en una sola tarjeta de 24 GB con esta build; incluso con `num_speculative_tokens=1` y contexto de 16k quedan 0,21 GiB para KV cache. Para MTP en una tarjeta hay que usar la variante DenseW4 o dos GPU.
- Decodificación especulativa: los drafts DFlash2 (por ejemplo RadixArk/Qwen4-35B-A3B-Dflash2) son rechazados por esta build de vLLM; solo admite la cabeza MTP nativa y proponentes n-gram. La especulación n-gram se midió con un 5 % de tokens aceptados, sin ganancia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B AWQ INT4 DenseW8 n-gram BF16) | 58,26B totales | 32k configurado | Apache 2.0 | Hugging Face, vLLM | MoE multimodal, cabe en 24 GB, 118 tok/s decode en RTX 3090 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (expertos-only) | 58,26B totales | 32k configurado | Apache 2.0 | Hugging Face, vLLM | Necesita 6 GiB de expertos en RAM; 58 tok/s decode en una 3090, 114 tok/s en TP2 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4 | 58,26B totales | 32k configurado | Apache 2.0 | Hugging Face, vLLM | Permite MTP en una sola tarjeta; menor calidad que DenseW8 |
| Qwen/Qwen4-35B-A3B (modelo base) | 58,26B totales | No disponible | Apache 2.0 | Hugging Face | Pesos sin cuantizar; requiere hardware de gama alta |

## Limitaciones y advertencias

- La model card solo declara inglés y ruso; el rendimiento en castellano no está validado y podría degradarse notablemente.
- La cuantización introduce una pérdida medible de calidad: +0,1 % de perplejidad frente a la variante con capas densas en BF16. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados para esta build.
- El throughput agregado se satura a partir de 8 peticiones concurrentes (425-442 tok/s totales) y la latencia de cola crece hasta 27 s a 32 peticiones por límite de KV cache.
- MTP no es viable en una sola GPU de 24 GB con esta variante; hay que recurrir a DenseW4 o a dos GPU.
- Los drafts DFlash2 no son compatibles con la build de vLLM indicada; solo funcionan la cabeza MTP nativa y los proponentes n-gram, y estos últimos rinden sin ganancia (5 % de aceptación).
- La tabla n-gram PLE en BF16 reserva ~64 GiB de RAM del host por el redondeo del allocator; en máquinas con menos memoria hay que usar la variante FP8 de la tabla.
- El despliegue está atado a vLLM y a la imagen qwen4; no hay soporte documentado en otros motores de inferencia.
- Riesgo de alucinación y sesgos del modelo base: no se documentan evaluaciones de sesgo ni de robustez en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante expertos-only: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Variante DenseW8 con tabla FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8
- Variante DenseW8 n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8
- Variante DenseW4 (compatible con MTP en una tarjeta): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4
- Draft DFlash2 (no compatible con esta build): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
