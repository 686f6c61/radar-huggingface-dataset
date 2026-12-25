# Aitherium/AitherGale-95B-PTQ1_0

## Resumen

AitherGale-95B-PTQ1_0 es una cuantización experimental en formato GGUF del modelo Mistral 5 Nano (mistralai/NemoChonk-Nano-95B-A7B-Preview), publicada por Aitherium. Se trata de una arquitectura MoE con 94,7B parámetros totales y 7,3B activos, 512 expertos enrutados repartidos en 29 capas MoE, ventana de contexto de 1M tokens y capacidad nativa de visión (pipeline image-text-to-text). El repositorio ocupa 27,8 GB y el cuerpo principal del GGUF pesa 23,844 GiB en un único fichero.

La particularidad de esta build es que aplica una cuantización ternaria RTN a 1,75 bits por peso (tipo PTQ1_0) sobre los 512 expertos enrutados, sin rotación Hadamard, sin calibración Hessian/imatrix y sin QAT. El tronco de atención, proyecciones compartidas, embeddings, normas, gates del router, Hyper-Connections y parámetros SSM se conservan en Q8_0, Q6_K y F32. El propio autor advierte de que esta build no es recomendable para uso diario: la auditoría directa frente a la versión MXFP4 mide un RMSE relativo del 44,0–47,5% (coseno ~0,88–0,90) por capa MoE enrutada, lo que degrada el razonamiento y la generación de código hacia bucles.

Su relevancia ahora es fundamentalmente como artefacto de investigación sobre compresión extrema de MoE: demuestra que es posible reducir un modelo de ~60 GB (MXFP4) a ~24 GiB para que quepa en una única RTX 5090 de 32 GB con margen para caché KV de 1M, a costa de una pérdida de calidad severa en los expertos enrutados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con componentes SSM y Hyper-Connections (familia Mistral 5 / NemoChonk); 29 capas MoE con 512 expertos enrutados |
| Parámetros totales | 98.492.739.727 (metadatos del Hub); el autor indica 94,7B totales y 7,3B activos |
| Parámetros activos | 7,3B (A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Expertos enrutados en PTQ1_0 ternario 1,75 bpw (143 tensores); tronco en Q8_0, Q6_K y F32; proyector de visión en Q8_0; proyector de audio en Whisper-Small a 12,5 Hz |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (fichero único de 23,844 GiB / 25.602.632.512 bytes; SHA-256 8578787b...98e72c) |

Artefactos auxiliares: AitherGale-95B-mmproj-Q8_0.gguf (1,702 GiB) para visión, AitherGale-95B-v3-WhisperSmall-AudioProj.audioproj.gguf (72,06 MiB) más whisper-small-q8_0.gguf (255,40 MiB) para audio.

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 29 capas con 512 expertos enrutados de tamaño pequeño (d_ff=768), tronco de atención estándar, proyecciones latentes compartidas, Hyper-Connections (hc_*) y parámetros SSM. La build PTQ1_0 no añade entrenamiento: es una cuantización post-entrenamiento (PTQ) mediante cuantizador propio de Aitherium (AitherOS/lib/training/deepseek_v4_quantizer.py, modo ptq1_0 con trunk_quant=q8_0), ejecutada en una RTX 5070 Laptop en 182,51 s sobre el GGUF MXFP4 de ggml-org (59,90 GB).

La innovación técnica es el esquema mixto de precisión: 512 expertos enrutados cuantizados a ternario uniforme de 1,75 bpw (143 tensores) y 373 tensores del tronco más 644 tensores preservados en Q8_0/Q6_K/F32 (normas, gates del router, Hyper-Connections y SSM en F32 verbatim). Al no emplear rotación Hadamard ni calibración imatrix, el error de cuantización en los expertos es alto; el tronco en Q8_0 mantiene fluidez en inglés mientras los expertos enrutados degradan el razonamiento y el código. No hay datos disponibles sobre tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline conversational) con tronco en inglés fluido.
- Razonamiento y generación de código mediante expertos enrutados, aunque con degradación severa en esta build PTQ1_0 (bucles en tareas de código y razonamiento).
- Capacidad nativa de visión (image-text-to-text) vía proyector mmproj Q8_0 de 1,702 GiB.
- Capacidad de audio en etapa 1 mediante proyector Whisper-Small (12,5 Hz, d_llm=3072) y librería libawzeal_whisper.so con paridad CUDA 1.0000.
- Ventana de contexto de 1M tokens.
- Arquitectura MoE con 512 expertos enrutados y 7,3B parámetros activos por token.
- Compatibilidad declarada con endpoints.
- No se especifican capacidades de tool calling ni de agentes; no están documentadas en la información disponible.
- Idiomas soportados no disponibles (el autor menciona inglés fluido en el tronco).

## Casos de uso

- Investigación en cuantización extrema de MoE: sirve para estudiar el impacto de PTQ ternario a 1,75 bpw sin Hadamard ni imatrix sobre modelos de 94,7B/7,3B activos, comparando la pérdida de calidad frente a MXFP4 o IQ2_M.
- Evaluación de despliegue en una única RTX 5090 de 32 GB: permite probar el ajuste de un MoE de ~95B con contexto de 1M y proyector de visión en una GPU de consumo de gama alta, con ~8 GiB de margen para caché KV.
- Experimentación multimodal ligera: combinando el GGUF principal con el proyector `mmproj` Q8_0 y el proyector de audio Whisper-Small se puede prototipar un pipeline de visión y audio en un solo equipo, aunque la calidad de salida de los expertos sea limitada.
- Validación de infraestructura de runtime: útil para verificar el soporte de la arquitectura nemochonk en llama.cpp (requiere aplicar el PR ggml-org/llama.cpp#35028) y las rutas LB2_BIN/PTQ1_0, junto con las comprobaciones SHA-256 de integridad.
- Reproducción de benchmarks de compresión: permite medir KLD y tok/s en batch=1 cuando esté disponible el runtime, aunque estas métricas aún no se han publicado.
- Prototipado de agentes solo si se sustituye por una build superior: el propio autor recomienda AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE (8,81 GiB, 148–179 tok/s, 73,8% en 345 tareas) o AitherZeal-35B-Engineer-v1-Mixed (75,42%) para tareas de código y agentes en 12–32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento aportados por el autor son:

| Métrica | Valor |
|---|---|
| RMSE relativo por capa MoE enrutada (vs MXFP4) | 44,0–47,5% |
| Similitud coseno por capa enrutada | ~0,88–0,90 |
| Tamaño del cuerpo GGUF | 23,844 GiB (25.602.632.512 bytes) frente a 59,90 GB MXFP4 y 37,04 GB IQ2_M |
| Tiempo de cuantización | 182,51 s en RTX 5070 Laptop (CUDA) |
| KLD en vivo y tok/s batch=1 | Pendientes de recibos; no publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en una GPU de 32 GB; el autor indica una RTX 5090 de 32 GB con más de 8 GiB de margen para caché KV de 1M tokens. El cuerpo GGUF ocupa 23,844 GiB; con mmproj Q8_0 (1,702 GiB) y proyectores de audio (~0,33 GiB) el total ronda 26 GiB.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo declarado; por tamaño bruto, también cabe en A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB, aunque no se documentan pruebas en ellas.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) sin offload a RAM o caché KV reducida.
- Opciones de despliegue: llama.cpp (requiere cherry-picking de ggml-org/llama.cpp#35028 para el grafo nemochonk) y runtime ocak; la build no es compatible con llama.cpp estándar ni ocak sin ese parche. Se recomienda la versión oficial ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF (MXFP4/IQ2_M) si se necesita llama.cpp estándar hoy.
- Latencia y throughput estimados: no disponible; los recibos de KLD y tok/s batch=1 están pendientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| AitherGale-95B-PTQ1_0 | 94,7B total / 7,3B activos (MoE, 512E) | 1M | PTQ1_0 ternario + Q8_0, 23,844 GiB | mistral-5-ecosystem-open-weight-license | RMSE relativo 44,0–47,5%; calidad de código degradada (bucles) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (ggml-org) | 94,7B total / 7,3B activos | 1M | MXFP4 59,90 GB / IQ2_M 37,04 GB | misma licencia base | No disponible en la información; recomendado por el autor para llama.cpp estándar |
| AitherGale-95B-MixedV3-Hadamard | 94,7B total / 7,3B activos | 1M | Hadamard H_128 + PTQ2_0/PTQ2_A32/MXFP4, 0 expertos ternarios | Mistral 5 (familia) | No disponible; requiere awzeal-core LB2_BIN |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B (MoE) | 1M | 8,81 GiB | Aitherium/Mistral (familia) | 148–179 tok/s en RTX 5090, 73,8% en 345 tareas |

## Limitaciones y advertencias

- El propio autor la clasifica como "Experimental Research Artifact — Not Recommended for Daily Coding": los expertos enrutados en ternario sin calibración presentan un RMSE relativo del 44,0–47,5% frente a MXFP4, causando bucles en código y razonamiento.
- El tronco en Q8_0 mantiene inglés fluido, pero el razonamiento a través de expertos enrutados está comprometido; no debe usarse para tareas de código en producción.
- Requiere un runtime modificado: llama.cpp con el PR #35028 (grafo nemochonk) o awzeal-core con soporte PTQ1_0/LB2_BIN; no funciona con llama.cpp o ocak estándar.
- Riesgo de alucinación y de degeneración en bucles elevado por la cuantización ternaria agresiva de los expertos.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Libre para pesos locales, benchmarks y productos embebidos; el alojamiento como API Model-as-a-Service independiente exige licencia comercial de Mistral. Debe incluir la atribución "2026 - Mistral".
- No hay validación de KLD ni de tok/s en vivo publicada; el estado de verificación se limita a SHA-256 y comprobaciones de bit de los artefactos.
- La etapa 2 de fine-tuning multimodal (AudioVision LoRA) está pendiente y se gestiona por separado.
- Idiomas soportados no documentados más allá del inglés en el tronco; no se garantiza comportamiento multilingüe.
- Tamaño de repo 27,8 GB; requires al menos 24 GiB de VRAM para pesos, lo que excluye GPUs de 24 GB sin offload.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF oficial del base: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Build superior recomendada (Orchestrator): https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Build superior recomendada (Engineer): https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Build Hadamard (mayor precisión): https://huggingface.co/Aitherium/AitherGale-95B-MixedV3-Hadamard
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Proyector de audio: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- PR de llama.cpp para nemochonk: https://github.com/ggml-org/llama.cpp/pull/35028
- Recibos Omni (Anima): https://omni.a30.run/
- Blog técnico: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
