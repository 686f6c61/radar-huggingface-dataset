# LUOXIAO92/Muse-Glimmer-1.5-30B-NoPE-Indexer

## Resumen

Muse-Glimmer-1.5-30B-NoPE-Indexer es un conjunto de pesos complementarios de atención dispersa (*sparse attention*) publicados por el usuario LUOXIAO92 para el modelo base Muse-Glimmer-1.5-30B de Meta. No se trata de un modelo independiente, sino de un *indexer* NoPE de 13 capas que se acopla al modelo base para habilitar inferencia con ventana de contexto de hasta 256k tokens en una única GPU de 32 GB, sin necesidad de reentrenar el modelo ni de cargar LoRA.

El problema que resuelve es el coste cuadrático de la atención completa en contextos largos: el indexer selecciona qué tokens atender mediante atención dispersa, reduciendo el tiempo hasta el primer token (TTFT) a 256k de 67,9 s a 26,6 s en vLLM con NVFP4 (2,55× más rápido) y de 88,7 s a 67,0 s en llama.cpp con CUDA nativo.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con contexto extremo en hardware de consumo (RTX 5090 de 32 GB) mediante pesos que apenas añaden entre el 0,4 % y el 0,7 % al tamaño de un modelo cuantizado a 4 bits, y que se pueden fusionar en cualquier GGUF de la comunidad con un único comando. El repositorio ocupa 0,7 GB y los metadatos del Hub indican 69.043.520 parámetros en los pesos almacenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Indexer NoPE de 13 capas para atención dispersa, acoplado a un transformer multimodal (image-text-to-text) de 30B |
| Parámetros totales | 69.043.520 parámetros en los pesos del indexer (metadatos del Hub); el modelo base Muse-Glimmer-1.5-30B tiene 30B según su denominación |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 256k tokens (262.144) con atención dispersa activada |
| Tipos de cuantización | BF16 (maestro sin pérdida, RMSNorms en FP32), FP8 empaquetado, F16 GGUF (normas F32), Q8_0 GGUF (normas F32); el modelo base admite NVFP4, Q4_K_M, IQ3_S, UD-Q4_K_XL, IQ4_XS, MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mitnc-1.0 (licencia personalizada, etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (BF16 y FP8) y GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El componente principal es un indexer NoPE (*No Positional Encoding*) de 13 capas que implementa atención dispersa sobre el modelo base. Los pesos se distribuyen en cuatro ficheros: `nope_indexer_bf16.safetensors` (131,72 MiB, maestro sin compresión con RMSNorms en FP32), `nope_indexer_fp8.safetensors` (68,38 MiB, FP8 empaquetado), `nope_indexer_f16.gguf` (131,71 MiB) y `nope_indexer_q8_0.gguf` (69,99 MiB), además de un manifiesto JSON con metadatos de arquitectura y sumas SHA-256.

El mecanismo presupuesta un número fijo de tokens a atender por consulta (por defecto 4.096, configurable entre 1.024 y 4.096 y superior) y mantiene una caché de índices en INT4 de solo 58,5 MiB a 128k y 117,0 MiB a 256k, frente a los 1,70 y 3,33 GiB de la KV principal en BF16 (aproximadamente un 3,4 % adicional; cerca de un 6,8 % si la KV principal está en FP8/Q8_0). Existe además un modo experimental de resumen de fondo (*Background Summary*) que reserva un 12,5 % adicional de slots.

No se dispone de información sobre el proceso de entrenamiento del indexer (número de tokens, composición del dataset, RLHF/DPO). El único dato relacionado con el entrenamiento es la afirmación de que el indexer se acopla sin *fine-tuning* del modelo base, lo que implica que sus pesos fueron entrenados por separado y no alteran los tensores originales del modelo base.

## Capacidades

- Inferencia con contexto largo de hasta 256k tokens mediante atención dispersa.
- Modalidad imagen-texto a texto: el pipeline del Hub es `image-text-to-text` y el despliegue en vLLM habilita visión y texto.
- Fusión en GGUF pre-cuantizados sin recuantización: copia bit a bit de los tensores base con menos de 128 MiB de RAM.
- Compatibilidad con los cuantizados GSQ-RCO-IQ3_S, UD-Q4_K_XL, IQ4_XS, Q4_K_M y MXFP4 de la comunidad, incluidos ficheros multi-shard.
- Despliegue en vLLM con API compatible con OpenAI y checkpoint NVFP4 de Meta mediante Docker.
- Despliegue en llama.cpp con parche CUDA propio y carga de contexto de 262.144 tokens.
- Presupuesto de atención configurable (por defecto 4k, extremo de 1k) y modo experimental de resumen de fondo.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: informes, expedientes o código fuente de más de 200k tokens procesados en una sola pasada; el presupuesto de 4.096 tokens atendidos por consulta evita el coste cuadrático de la atención completa y mantiene el TTFT en torno a 26,6 s a 256k en una RTX 5090.
- Asistentes sobre bases de código grandes: el indexer se fusiona en un GGUF Q4_K_M o IQ3_S ya cuantizado y se sirve con `llama-server` en una GPU de 32 GB (22,07 GiB de VRAM máxima con presupuesto de 4.096), lo que permite consultas sobre repositorios completos sin servidor de clase centro de datos.
- Procesamiento multimodal de imágenes con texto largo: al tratarse de un pipeline image-text-to-text, los documentos escaneados o capturas acompañados de transcripciones extensas pueden evaluarse en una única ventana de 256k con visión habilitada en el contenedor Docker de vLLM.
- Servicio de chat multi-turno de larga duración: el aumento del 15,8 % en throughput con 4 peticiones concurrentes a 64k (de 225,0 a 260,6 tok/s en vLLM) lo hace adecuado para sesiones concurrentes sobre historiales extensos.
- Despliegue en frontend con protocolo OpenAI: el contenedor de vLLM expone la API compatible con OpenAI y el script `verify_openai_api.py` comprueba la aguja (*needle test*) a contexto largo y la multimodalidad, lo que permite integrarlo como backend de aplicaciones existentes.
- Evaluación comparativa de cuantizados: la posibilidad de inyectar el indexer en diferentes cuantizados y verificar el histograma con `verify-gguf` permite medir la degradación de calidad de cada cuantización bajo el mismo mecanismo de atención dispersa.
- Inferencia de bajo presupuesto con el modo extremo de 1k: reduce el TTFT a 256k hasta 25,7 s (2,64×) en vLLM y 63,1 s (1,41×) en llama.cpp, útil cuando prima la latencia sobre la cobertura completa del contexto.

## Benchmarks y rendimiento

Los datos publicados por el autor miden velocidad, no calidad. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor afirma que con el presupuesto por defecto de 4.096 se mantiene la calidad sin truncar del modelo base con atención completa en BF16, pero no se aportan cifras que lo respalden.

| Métrica (1× RTX 5090 de 32 GB, ±1σ) | Sin indexer | Con NoPE-Indexer | Mejora |
|---|---|---|---|
| TTFT a 256k, vLLM NVFP4, presupuesto 4k | 67,9 s | 26,6 s | 2,55× |
| TTFT a 256k, vLLM NVFP4, presupuesto 1k | 67,9 s | 25,7 s | 2,64× |
| TTFT a 256k, llama.cpp GGUF Q4_K_M, presupuesto 4k | 88,7 s | 67,0 s | 1,32× |
| TTFT a 256k, llama.cpp GGUF Q4_K_M, presupuesto 1k | 88,7 s | 63,1 s | 1,41× |
| Decode a 256k, 1 flujo, vLLM | 56,6 tok/s | 64,5 tok/s | +13,9 % |
| Decode a 256k, 1 flujo, vLLM, presupuesto 1k | 56,6 tok/s | 64,5-65,3 tok/s | +15,3 % |
| Throughput a 64k, 4 concurrentes, vLLM | 225,0 tok/s | 260,6 tok/s | +15,8 % |
| Decode a 256k, llama.cpp | 61,9 tok/s | 64,5-65,3 tok/s | +4,3 % a +5,6 % |
| VRAM máxima, llama.cpp Q4_K_M a 256k | No disponible | 22,07 GiB | No disponible |

| Sobrecarga de recursos | Valor |
|---|---|
| Caché de índices INT4 a 128k | 58,5 MiB (frente a 1,70 GiB de KV principal BF16) |
| Caché de índices INT4 a 256k | 117,0 MiB (frente a 3,33 GiB de KV principal BF16) |
| Sobrecarga relativa sobre KV BF16 | 3,4 % (aproximadamente 6,8 % frente a KV FP8/Q8_0) |
| Peso añadido al modelo de 30B en 4 bits | 0,4 %-0,7 % |

## Requisitos de hardware

- VRAM: el caso de referencia es una única GPU de 32 GB (RTX 5090). Con GGUF Q4_K_M y contexto de 256k en llama.cpp, el pico medido es de 22,07 GiB, lo que deja margen pero encaja con dificultad en GPUs de 24 GB.
- Pesos del indexer en aislamiento: entre 68,38 MiB (FP8) y 131,72 MiB (BF16), con independencia del modelo base.
- Caché KV: 1,70 GiB a 128k y 3,33 GiB a 256k en BF16 para la KV principal, más 58,5 y 117,0 MiB respectivamente de caché de índices INT4.
- GPU recomendadas: RTX 5090 de 32 GB para el caso de referencia; H100, A100 o GPUs profesionales de 40-80 GB para contextos de 256k con cuantizaciones menos agresivas o mayor concurrencia. El soporte NVFP4 requiere GPUs con ese formato disponible. No se indica compatibilidad con GPUs de consumo de 16-24 GB.
- Opciones de despliegue: vLLM con checkpoint NVFP4 del modelo base mediante Docker Compose (visión y texto habilitados, variables `MUSE_SPARSE_BUDGET`, `MUSE_SPARSE_BACKGROUND_SUMMARY`, `MUSE_SPARSE_BG_BUDGET_RATIO`); llama.cpp con parche CUDA propio (`llama_cpp/apply_and_build_cuda.sh`, variable `LLAMA_NOPE_INDEXER_TOPK`); scripts propios `inject-gguf`, `merge-bf16`, `export-gguf` y `verify-gguf` del repositorio de GitHub.
- Latencia y throughput: ver la tabla de benchmarks. A 256k, TTFT de 26,6 s en vLLM y 67,0 s en llama.cpp con presupuesto de 4.096; decode de 64,5 tok/s en vLLM a 256k y 260,6 tok/s con 4 concurrentes a 64k.

## Comparativa con modelos similares

No hay información disponible sobre modelos comparables en la documentación proporcionada. Los datos permitidos para comparar serían, en todo caso, el coste de la atención completa en BF16 del mismo modelo base: 67,9 s de TTFT a 256k (vLLM NVFP4) y 88,7 s (llama.cpp Q4_K_M), frente a 26,6 s y 67,0 s con el indexer. La licencia del modelo base Muse-Glimmer-1.5-30B no está indicada en la información disponible, mientras que el indexer se publica bajo mitnc-1.0.

## Limitaciones y advertencias

- No es un modelo completo: requiere el modelo base Muse-Glimmer-1.5-30B y los scripts de fusión o parcheo del repositorio de GitHub; no hay pesos autónomos.
- La licencia mitnc-1.0 es personalizada y el Hub la etiqueta como `other`. No se han detallado sus condiciones en la información disponible, por lo que hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- El modelo base es de Meta y su licencia tampoco aparece en la información disponible; el uso comercial del conjunto fusionado depende de ambas licencias.
- El indexer reduce la atención a un presupuesto fijo de tokens (por defecto 4.096, 1.024 en modo extremo). No se aportan mediciones de calidad que cuantifiquen la pérdida por truncar la atención a esos presupuestos.
- El modo de resumen de fondo (*Background Summary*) está marcado como experimental.
- El soporte en llama.cpp requiere aplicar un parche CUDA y compilar; no funciona con un paquete estándar sin modificar.
- NVFP4 solo está disponible para el despliegue en vLLM con el checkpoint del modelo base; el GGUF fusionado usa las cuantizaciones indicadas (Q8_0, F16, etc.).
- Riesgo de alucinación, sesgos y cobertura de idiomas: no disponible en la información proporcionada.
- Repositorio poco validado: 346 descargas y 1 like en el momento de la consulta, creado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; conviene verificar la integridad con el manifiesto SHA-256 antes de usarlo en producción.
- El tamaño del repo (0,7 GB) no corresponde a un modelo de 30B completo: solo contiene los pesos del indexer y las herramientas auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/LUOXIAO92/Muse-Glimmer-1.5-30B-NoPE-Indexer
- Repositorio de GitHub (runtime, Docker, parche de llama.cpp y herramientas GGUF): https://github.com/LUOXIAO92/Muse-Glimmer-1.5-30B-sparse-attention
- Ficheros de pesos: `nope_indexer_bf16.safetensors`, `nope_indexer_fp8.safetensors`, `nope_indexer_f16.gguf`, `nope_indexer_q8_0.gguf`, `nope_indexer_manifest.json`
- Licencia: fichero LICENSE del repositorio de Hugging Face (licencia mitnc-1.0)
- Artículos, papers y demos adicionales: no disponibles
