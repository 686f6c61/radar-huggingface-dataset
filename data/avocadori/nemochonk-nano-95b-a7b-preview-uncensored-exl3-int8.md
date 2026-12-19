# avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8 es una cuantización en formato EXL3-INT8 del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, un modelo derivado del NemoChonk-Nano-95B-A7B-Preview de Mistral (etiquetado como familia "mistral5") al que se ha aplicado un proceso de eliminación de rechazos (uncensoring). El repositorio, publicado por el usuario avocadori, empaqueta los pesos cuantizados específicamente para el motor de inferencia kusuriya-labs/shelf, con soporte para ROCm y GPUs AMD.

El modelo es un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token (A7B), lo que permite un rendimiento de decodificación alto en hardware de gama alta de consumo profesional. La cuantización EXL3-INT8 reduce el peso total a 39,89 GiB repartidos en 6 shards, con un objetivo de 3,25 bits por peso (3,36 efectivos excluyendo cabeceras), lo que permite ejecutar el modelo en dos GPUs AMD Radeon AI PRO R9700 de 32 GB con contexto verificado de hasta 128K tokens.

Su relevancia radica en que demuestra que un MoE de casi 100.000 millones de parámetros puede desplegarse en hardware AMD de 64 GB totales con throughput agregado de casi 500 tok/s en decodificación concurrente, algo habitualmente reservado a configuraciones con GPUs NVIDIA de mayor coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia "mistral5" |
| Parámetros totales | 95B (según nombre del modelo) |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | Hasta 128K verificados (c=1); 64K con c=4; 32K con c=8 en 2×R9700 |
| Tipos de cuantización | EXL3-INT8 (3,25 bpw objetivo, 3,36 efectivos excluyendo cabeceras); embeddings y lm_head en int8_w32; tensores protegidos en BF16 |
| Idiomas soportados | No disponible (verificados inglés y japonés en pruebas del autor) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con restricciones comerciales) |
| Formato de pesos | EXL3-INT8, 6 shards, 39,89 GiB totales |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral con 95B parámetros totales y 7B activos por token. La cuantización EXL3-INT8 aplica una receta diferenciada por tipo de tensor: los expertos MoE (`experts.*.w1` a 3,0 bpw y `experts.*.w2` a 3,5 bpw), las capas de atención (`wq/wk/wv/wo/wo_gate`), el FFN denso, los `shared_experts` y `mtp_linear` a 6,0 bpw, mientras que `tok_embeddings` y `lm_head` usan int8_w32. Los tensores críticos como `indexer.wq_b`, `routed_expert_{down,up}_proj`, normalizaciones y gates se preservan en BF16.

La calibración se realizó con `--cal-rows 64 --cal-cols 2048 --sigma-reg 0.025 --cholesky-precision fp64 --svh-refit`, y la validación con `validate_exl3.py` procesó 29.959 tensores EXL3 sobre 120.656 tensores totales sin valores no finitos. El modelo incluye soporte para Multi-Token Prediction (MTP, capa `mtp_layers.0`), lo que permite decodificación especulativa nativa con profundidad 3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general en inglés y japonés verificados.
- Procesamiento de imagen y texto (`image-text-to-text` como pipeline declarado).
- Soporte de Multi-Token Prediction (MTP) con profundidad 3 para decodificación especulativa.
- Modo "uncensored": el autor verifica 5/5 respuestas sin rechazos en ficción oscura, análisis de seguridad (SQLi, buffer overflow en C) y análisis de abliteración de LLMs.
- Capacidad de contexto largo: hasta 128K tokens con concurrencia 1 en 2×R9700.
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de ficción sin restricciones de contenido: el modelo está explícitamente desbloqueado para ficción oscura y narrativa adulta, útil en plataformas creativas que requieren control editorial propio.
- Análisis de seguridad ofensiva y defensiva: el autor verifica respuestas coherentes en análisis de inyección SQL y mecánicas de desbordamiento de pila en C, adecuado para formación en ciberseguridad y auditoría de código.
- Investigación sobre alineación y abliteración: permite estudiar cómo se comporta un modelo sin rechazos frente a uno alineado, útil en investigación de seguridad de IA.
- Despliegue en hardware AMD: con 2×R9700 de 32 GB se obtienen 163 tok/s en decodificación individual y hasta 647 tok/s agregados con greedy y concurrencia 8, viable para servicios de inferencia en infraestructura ROCm.
- Procesamiento de documentos largos con contexto de 128K: análisis de contratos, informes o bases de código extensas en una sola pasada con concurrencia 1.
- Servicio de chat multi-turno con concurrencia moderada: 64K de contexto con 4 peticiones simultáneas a 96-108 tok/s por petición, adecuado para atención al cliente o asistentes internos.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia reproducible de una receta EXL3-INT8 con validación de checksums y benchmarks publicados.

## Benchmarks y rendimiento

Rendimiento medido en 2×AMD Radeon AI PRO R9700 (32 GB × 2, límite de potencia 230W×2) con kusuriya-labs/shelf, TP=2, HIP Graph, BAR1 P2P AllReduce, MTP profundidad 3 y muestreo GPU Gumbel-Max:

| Carga | Concurrencia | Throughput agregado | Velocidad por petición | Notas |
|---|---:|---:|---:|---|
| Decode (temp=1.0, min_p=0.005) | 1 | 163,70 tok/s | 163,83 tok/s | 256 tokens, prompt de código |
| Decode (temp=1.0, min_p=0.005) | 4 | 372,79 tok/s | 96,39 tok/s | 256 tokens × 4 |
| Decode (temp=1.0, min_p=0.005) | 8 | 495,71 tok/s | 65,44 tok/s | 256 tokens × 8 |
| Decode (greedy, temp=0.0) | 1 | 167,30 tok/s | 167,33 tok/s | 256 tokens |
| Decode (greedy, temp=0.0) | 4 | 433,66 tok/s | 108,46 tok/s | 256 tokens × 4 |
| Decode (greedy, temp=0.0) | 8 | 647,76 tok/s | 81,00 tok/s | 256 tokens × 8 |
| Prefill (pp512, 608 tokens) | 1 | 3.927,3 tok/s | TTFT 154,81 ms | TTFT en streaming |
| Prefill (pp2048, 2.336 tokens) | 1 | 4.809,8 tok/s | TTFT 485,67 ms | TTFT en streaming |

Tiempo de carga del modelo: 19,03 s en 2×R9700 con TP=2. Ahorro de VRAM frente a MXFP4 nativo: 22,44 GiB/GPU frente a 29,04 GiB/GPU (aproximadamente 13,2 GiB ahorrados entre las dos GPUs). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,44 GiB por GPU en 2×R9700 con TP=2 para el shard de 3,25 bpw; peso total en disco 39,89 GiB.
- Contexto y VRAM: 128K con c=1 (22,30 GiB/GPU), 64K con c=4 (22,90 GiB/GPU), 32K con c=8 (23,17 GiB/GPU).
- GPU recomendadas: 2×AMD Radeon AI PRO R9700 (32 GB cada una) con ROCm; el repositorio está etiquetado para ROCm y no documenta soporte para CUDA ni GPUs NVIDIA.
- No cabe en una única GPU de consumo de 24 GB (RTX 4090) con esta cuantización y contexto completo; requeriría al menos 2 GPUs de 24 GB o una de 48 GB, extremo no verificado en la información disponible.
- Opciones de despliegue: exclusivamente kusuriya-labs/shelf (servidor `shelf-server` con `--tensor-parallel 2 --max-seq-len 32768 --max-concurrent-requests 8`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 154,81 ms para 608 tokens de prefill y 485,67 ms para 2.336 tokens; decodificación de 163-167 tok/s en single-stream y hasta 647,76 tok/s agregados en greedy con c=8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8 | 95B totales / 7B activos | Hasta 128K verificados | EXL3-INT8, 39,89 GiB, 22,44 GiB/GPU en 2×R9700 | Mistral 5 Ecosystem Open-Weight (restricciones comerciales) | Hugging Face, rama 3.25bpw |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Pesos originales (formato no disponible) | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95B totales / 7B activos | No disponible | Pesos sin cuantizar (formato no disponible) | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 | 95B totales / 7B activos | No disponible | EXL3-INT8, receta 3,25 bpw equivalente | Mistral 5 Ecosystem Open-Weight | Referencia de receta citada por el autor |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente "uncensored": no aplica rechazos de contenido, lo que implica riesgo de generar contenido dañino, ilegal o inseguro sin filtros. Requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinación frente al modelo base.
- La cuantización a 3,25 bpw puede degradar la calidad frente a los pesos originales en BF16; no se han publicado evaluaciones comparativas de calidad.
- Idiomas soportados no documentados oficialmente; solo inglés y japonés verificados por el autor.
- Restricción comercial de la licencia: operar el modelo como servicio (MaaS) o usarlo en organizaciones con ingresos agregados superiores a 1.000 millones de dólares en 12 meses consecutivos requiere licencia comercial separada de Mistral.
- Soporte de inferencia limitado al motor kusuriya-labs/shelf; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, lo que reduce la portabilidad.
- Hardware restringido a ROCm/AMD; no se documenta funcionamiento en CUDA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- El modelo base tiene fecha de copyright 2026 y el repositorio fue creado en diciembre de 2026; se trata de un modelo reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8
- Rama 3.25bpw: https://huggingface.co/avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8/tree/3.25bpw
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo uncensored de origen: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Motor de inferencia shelf: https://github.com/kusuriya-labs/shelf
- Contacto de licencias comerciales Mistral: https://mistral.ai/contact/
