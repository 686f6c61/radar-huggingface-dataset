# kapitoshkina-ai/Hy4-flash-WHT128-HLUT4

## Resumen

Hy4-flash-WHT128-HLUT4 es una cuantización de precisión mixta del modelo multimodal tencent/Hy4-flash, publicada por el usuario kapitoshkina-ai. Se trata de un modelo de arquitectura MoE con 224.000 millones de parámetros totales y 12.000 millones activos, orientado a tareas de imagen-texto a texto, conversación y razonamiento multimodal. La cuantización emplea una técnica propietaria denominada WHT128-HLUT4 con retroalimentación de error RAREBAL-LDLQ en FP64, que comprime los expertos enrutados a 4,125 bits por peso (bpw).

El repositorio ocupa 93,3 GB e incluye 205 shards nativos en formato safetensors para los 41 capas LatentMoE (512 expertos cada una, 20.992 expertos totales), junto con un "packed spine" sin pérdida que contiene el drafter especulativo DFly2, el ViT SigLIP2 de 27 capas y la columna vertebral de router, indexer y normalización. El modelo base es tencent/Hy4-flash y mantiene la licencia Tencent Hy License v1.0 con aviso de modificación por cuantización.

La relevancia de esta ficha radica en que la model card indica que WHT128-HLUT se encuentra retirado y congelado como línea base histórica, sustituido en la "Wave 12" por la cuantización E8-RANS4. El autor reporta métricas de fidelidad muy bajas (KL de 6,47e-6 nats) y un rendimiento de decodificación de hasta 82,74 tok/s con contexto de 394K tokens sobre hardware heterogéneo (gfx906 y Tenstorrent Blackhole).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (41 capas LatentMoE, 512 expertos por capa) con ViT SigLIP2 de 27 capas y drafter especulativo DFly2 |
| Parametros totales | 224B |
| Parametros activos | 12B |
| Longitud de contexto | 2,2M tokens (según la model card, soportado en 192 GiB de VRAM) |
| Tipos de cuantizacion | WHT128-HLUT4 (4,125 bpw), RAREBAL-LDLQ en FP64; spine sin pérdida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License v1.0 (other) |
| Formato de pesos | safetensors nativos sin dividir, 205 shards en quant_hlut4/ y 45 archivos en packed_spine/ |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un MoE multimodal con 224B de parámetros totales y 12B activos, compuesto por 41 capas LatentMoE con 512 expertos cada una (20.992 expertos), un codificador visual SigLIP2 de 27 capas y un drafter especulativo DFly2 de 5 tokens. Esta versión cuantizada mantiene el esqueleto (router, indexer, normalizaciones, ViT y drafter) en precisión sin pérdida (BF16) y aplica cuantización WHT128-HLUT4 únicamente a los expertos enrutados.

La cuantización emplea Transformada de Hadamard de 128 dimensiones (WHT128) seguida de una tabla de búsqueda de 4 bits (HLUT4) con retroalimentación de error causal reverse-Cholesky en FP64 (RAREBAL-LDLQ). La model card reporta un SQNR medio de pesos de 17,934 dB sobre 3.936 matrices, con una ganancia media de activación de salida de +1,98 dB respecto a cuantizaciones GGUF públicas. No se proporcionan datos sobre el dataset de entrenamiento del modelo base, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante ViT SigLIP2 de 27 capas.
- Conversación multi-turno con ventana de contexto de hasta 2,2M tokens.
- Decodificación especulativa con drafter DFly2 (aceptación del 98,0%, 5,88 tokens por paso).
- Razonamiento de múltiples pasos y modo conversacional (tags: conversational).
- Capacidades de agente y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 2,2M tokens de contexto combinando texto e imágenes, adecuado para revisión de contratos, informes o expedientes con figuras y tablas.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos, gracias a la ventana de contexto larga y al codificador visual SigLIP2.
- Generación de descripciones técnicas de imágenes: etiquetado y descripción de material visual en catálogos o bases de datos, usando el pipeline image-text-to-text.
- Investigación con razonamiento de múltiples pasos: análisis de problemas complejos que requieren encadenar inferencias sobre texto e imagen, con el modo conversacional del modelo.
- Evaluación comparativa de cuantizaciones: la línea base congelada permite reproducir mediciones de fidelidad (KL, SQNR) frente a otros esquemas como GGUF o E8-RANS4.
- Despliegue en hardware heterogéneo: la model card reporta ejecución nativa en gfx906 (MI50) y Tenstorrent Blackhole P150A con 403 kernels gfx906 y 11 kernels Tensix, útil para entornos con aceleradores no NVIDIA.
- Prototipado de decodificación especulativa: el drafter DFly2 incluido permite estudiar el rendimiento de decodificación especulativa con 82,74 tok/s a 394K tokens de contexto.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad y rendimiento de la cuantización:

| Métrica | WHT128-HLUT4 (4,125 bpw) | GGUF públicos / Referencia |
|---|---|---|
| Top-10 KL en held-out | 6,47e-6 nats | 0,08 – 0,44 nats |
| KLD vocabulario completo (120.832) | 7,76e-6 nats | no disponible |
| EAR@10 Top-10 Coupling | 100,0% | no disponible |
| Greedy 96 tokens (M=1 vs M=6) | 96/96 exactos, 0,0000e+00 diff máx. | verificación DFly2 bit-exacta |
| Deming SPC ±3σ (3.936 matrices) | SQNR medio 17,934 dB (sd 0,193) | FP64 RAREBAL-LDLQ +1,98 dB de ganancia |
| Compresión de pesos | 1,74× VRAM total (157,4/90,37 GiB) | no disponible |
| Prefill en frío 4K (M=4096) | 1.600,0 tok/s (2.496,9 ms) | 1,73× frente a Wave 10 (923,4 tok/s) |
| Decode DFly2 en vivo | 82,74 tok/s @ 394K ctx (98,0% aceptación) | 1,56× frente a Wave 10 |
| Restauración NVMe .kvblk | 1.070.446 tok/s @ 262K | 2,42× frente a Wave 10 |

## Requisitos de hardware

- VRAM estimada: 90,37 GiB en total para el modelo cuantizado (71,4 GiB de expertos enrutados + 19,0 GiB de spine desempaquetado); la model card reporta un ajuste exacto en 192 GiB de VRAM con 61,47 GiB adicionales de DDR4 para Engram y una ventana de 2,2M tokens.
- GPUs recomendadas: configuraciones heterogéneas de 5× MI50 (gfx906) más 2× Tenstorrent Blackhole P150A, según la model card.
- GPU de consumo: no disponible; el tamaño de 90 GiB de VRAM no cabe en una RTX 4090 (24 GiB).
- Opciones de despliegue: motor propietario en C++17/20 del repositorio bespokeontology/hy4-flash-wht128-hlut4; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: prefill 4K de 1.600,0 tok/s, decode DFly2 de 82,74 tok/s a 394K de contexto, restauración de 1.070.446 tok/s; hit rate de L1 en vivo del 75,0%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-WHT128-HLUT4 | 224B totales / 12B activos | 2,2M tokens | KL 6,47e-6 nats; decode 82,74 tok/s | Tencent Hy License v1.0 | Repo de 93,3 GB, retirado |
| tencent/Hy4-flash (base) | 224B totales / 12B activos | no disponible | no disponible | Tencent Hy License v1.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | no disponible | no disponible | ~4,0 bpw con E8-RANS4 | no disponible | Hugging Face |
| GGUFs públicos de Hy4-flash | 224B totales / 12B activos | no disponible | KL 0,08 – 0,44 nats | Tencent Hy License v1.0 | Repos públicos |

## Limitaciones y advertencias

- La model card declara el repositorio WHT128-HLUT como retirado y congelado; se recomienda usar la versión E8-RANS4 de la Wave 12 para nuevos desarrollos.
- La cuantización a 4,125 bpw introduce pérdida frente al modelo original, aunque el autor reporta una divergencia extremadamente baja.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base.
- La licencia Tencent Hy License v1.0 incluye restricciones comerciales y un aviso de modificación en la Sección 4(b); es necesario revisar el archivo LICENSE antes de usarlo en producción.
- El despliegue depende de un motor propietario en C++ y de hardware heterogéneo (gfx906 y Tenstorrent), lo que complica la portabilidad.
- No se indica compatibilidad con ecosistemas estándar de inferencia (llama.cpp, vLLM, Ollama).
- El tamaño del repo (93,3 GB) exige almacenamiento considerable y verificación SHA-256 de 205 shards.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/Hy4-flash-WHT128-HLUT4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio GitHub del motor: https://github.com/bespokeontology/hy4-flash-wht128-hlut4
- Release v1.0.0-hlut4-192g: https://github.com/bespokeontology/hy4-flash-wht128-hlut4/releases/tag/v1.0.0-hlut4-192g
- Sucesor E8-RANS4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Hub clínico E8-RANS4: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Hub clínico E8-RANS4: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
