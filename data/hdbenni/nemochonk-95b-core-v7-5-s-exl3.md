# hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3

## Resumen

NemoChonk-95B-Core-v7.5-S-EXL3 es una cuantización mixta en formato EXL3-v5 (con "curación" de routers en fase 1) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hdbenni. Se trata de un modelo de lenguaje de arquitectura híbrida MoE de 95.000 millones de parámetros totales con unos 7.000 millones activos (95B-A7B), diseñado para caber íntegramente en una única GPU de 24 GB de VRAM mediante cuantización agresiva a ~1,81 bits por peso en las capas MoE enrutadas.

El modelo combina 40 bloques de atención/SSM híbridos (32 capas recurrentes GDP-H3 y 8 bloques NoPE-DSA con índice fp8) con 28 capas MoE de 512 expertos top-10 más una capa MTP de decodificación especulativa con profundidad 3. El tronco completo ocupa 22,94 GiB de tensores (120.812 tensores en 6 shards), y el repositorio completo pesa 25,01 GB, con sidecars opcionales para el lm_head y un draft head reducido.

La relevancia de esta publicación radica en su enfoque de despliegue: inferencia de un MoE de 95B con contexto de hasta 1M tokens (verificado en la práctica hasta 501K-670K) en hardware ROCm de consumo (AMD RX 7900 XTX con 24 GB), usando el motor C++20 MegaSlot. No obstante, el modelo cuenta con 0 descargas y 0 likes en el momento de la ficha, no dispone de benchmarks estándar publicados (solo métricas internas de divergencia KL del proceso de cuantización) y su licencia es la del modelo base (mistral-5-ecosystem-open-weight).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE latente con bloques GDP-H3 (recurrentes) y NoPE-DSA; 72 subcapas (40 bloques de atención/SSM + 32 FFN) |
| Parametros totales | ~95B (clase 95B-A7B, sin poda; dim=3072, hidden_dim=12288) |
| Parametros activos | ~7B (MoE top-10 sobre 512 expertos, 28 capas MoE) |
| Longitud de contexto | 1.048.576 tokens en configuración; verificado hasta 501K-670K en 1× RX 7900 XTX con KV en host-pinned |
| Tipos de cuantizacion | EXL3 v5 mixta: routed MoE ~1,81 bpw (w1=2.0, w2=2.0/1.5 bits), backbone entre 4 y 16 bits según módulo (dsa=5, dsa_kv=8, dsa_indexer=16, gdp=4, shared_experts=5, dense_ffn=5, latent_bridge=8, lm_head=6) |
| Idiomas soportados | Inglés y alemán (en, de) |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | safetensors (EXL3), 6 shards; librería megaslot |

## Arquitectura y entrenamiento

El modelo es una cuantización y ajuste de routers (fase 1 denominada QAD) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La arquitectura es híbrida: 32 capas recurrentes GDP-H3 (24 cabezas QK × 128, 24 cabezas V × 64, kernel de convolución 4, 3 transformaciones Householder, puerta de salida mamba2 y decaimiento softplus) alternadas con 8 bloques NoPE-DSA (índices 0-based [3, 7, 12, 17, 22, 27, 32, 36]; 16 cabezas, 1 cabeza KV, head_dim 256, topk 2048, indexer de 4 × 128 con fp8_indexer y fp8_kv_cache activados). Incluye 3 flujos residuales (write_init_scale=0,01, retention init 0,999, max_forget=0,1).

Las 28 capas MoE tienen 512 expertos enrutados con top-10, expert_hidden_dim=4096, expert_latent_dim=768 con RMSNorm, routed_scale=3,16, activación NORMALIZED_SIGMOID, 1 experto compartido y squared_relu con clamp a 16,0. Se añade una capa MTP con profundidad 3 (512 expertos enrutados, w1/w2 a 2 bits, shortcut_moe activado). El tokenizador es LingoTrim Tekken v15 BPE-cerrado, reducido de 262.144 a 147.456 entradas, con embeddings no atados y logits de unembedding en FP32.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. Esta publicación concreta se centra en el proceso de cuantización: re-cuantización del tronco en EXL3 v5 con mul1 y H=128, y ajuste secuencial de los routers mediante regresión ridge en FP64 ponderada por margen sobre 28 capas (con métricas internas de KLD y solapamiento top-10 de expertos). Tampoco se especifican datos de decodificación especulativa más allá de la capa MTP y la tag "speculative-decoding".

## Capacidades

- Generación de texto en inglés y alemán (idiomas declarados).
- Razonamiento de múltiples pasos y contexto largo, con ventana configurada de 1.048.576 tokens.
- Decodificación especulativa mediante la capa MTP integrada (profundidad 3).
- Arquitectura híbrida que combina estado recurrente (GDP-H3) y atención dispersa (NoPE-DSA), orientada a eficiencia en contextos largos.
- Capacidades de tool calling, function calling y uso como agente: no se documentan en la información disponible.
- Capacidades multimodales (visión, audio) o modo "thinking": no disponibles.
- Capacidades de código y matemáticas: el modelo hereda las del base, pero no hay benchmarks publicados que las confirmen.

## Casos de uso

- Investigación en cuantización de MoE masivos: el repositorio documenta exhaustivamente el pipeline EXL3 v5, los niveles de bits por módulo y las métricas de KLD internas, lo que permite reproducir y auditar metodologías de cuantización agresiva en modelos de 95B.
- Despliegue de un MoE de 95B en una única GPU de consumo de 24 GB: el tronco (22,94 GiB) está diseñado para residir íntegro en una RX 7900 XTX con ROCm/HIP o en GPUs CUDA compatibles con el motor MegaSlot, lo que permite experimentar con modelos de escala 95B en hardware asequible.
- Procesamiento de documentos largos (hasta 1M de tokens de configuración, verificado en 501K-670K): útil para resúmenes o análisis de corpus extensos en inglés o alemán, siempre que el contexto se gestione con KV en host-pinned.
- Evaluación de decodificación especulativa: la capa MTP de profundidad 3 y los sidecars de draft head (16K filas a 4 bpw) permiten medir aceleraciones en series de tokens generados.
- Fine-tuning o destilación sobre logits del modelo base: la publicación describe procesos de curación de routers con caches held-out de top-k del profesor, aplicable como base técnica en proyectos de QAD (quantization-aware distillation).
- Experimentación académica con arquitecturas híbridas SSM/atención dispersa: comparar el comportamiento de GDP-H3 y NoPE-DSA en tareas de contexto largo.
- Inferencia bilingüe en inglés/alemán en entornos sin acceso a clústeres: atención al cliente o generación de contenido en esos dos idiomas con un solo equipo.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas declaradas por el autor (no verificadas, `verified: false`):

| Tarea / metrica | Valor | Notas |
|---|---|---|
| Phase-1 Stufe-A QAD Disjoint Held-Out KLD | 0,324262 (kl_divergence) | Punto óptimo en paso 150; -8,83 % frente a 0,355652 en paso 20 |
| 28L Sequential Margin-Weighted FP64 Ridge Router Refit — Held-Out KLD | 0,456021 | Después del ajuste; antes 0,457679 |
| Mean Top-10 Expert Overlap (router refit) | 0,816457 | Después; antes 0,808849 |
| lm_head tiered 6/5/4-bit — SNR / coseno | 18,93 dB / 0,993587 | Sidecar opcional; 6b: 24,37 dB, 5b: 19,57 dB, 4b: 15,49 dB |
| Draft head 16K EXL3 4 bpw | 25,9 MB (24,71 MiB) | 9× menor que el lm_head completo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el tronco ocupa 22,94 GiB de tensores (24,6 GB de archivos) y está diseñado para caber en 24 GB de VRAM.
- GPU recomendada por el autor: 1× AMD Radeon RX 7900 XTX (24 GB) con ROCm/HIP; el motor MegaSlot también soporta CUDA.
- Caben en GPU de consumo: sí, en el rango de 24 GB (RX 7900 XTX documentada; otras GPUs de 24 GB como RTX 4090/3090 no están verificadas en la documentación).
- Contexto largo: más allá de la VRAM disponible, se usa KV en host-pinned (verificado 501K-670K tokens).
- Opciones de despliegue: motor C++20 MegaSlot (`megaslot-serve` / `nefon-serve`) con ROCm/HIP y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (marcados "PENDING — Session 2 Overnight Run" en la model card).
- Espacio en disco: 25,01 GB (repositorio completo con sidecars).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-95B-Core-v7.5-S-EXL3 | 95B totales / ~7B activos (MoE) | 1M tokens (config); verificado 501K-670K | mistral-5-ecosystem-open-weight | Repo HF público, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | 1M tokens (heredado) | mistral-5-ecosystem-open-weight | Repo HF oficial de Mistral |
| Otros modelos comparables de 95B MoE | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base del que deriva; la ficha no proporciona alternativas externas verificables.

## Limitaciones y advertencias

- Sin benchmarks estándar publicados: no hay evidencia verificada de calidad en MMLU, HumanEval, GSM8K ni tareas de razonamiento. Las métricas existentes son internas de cuantización (KLD frente al profesor) y están marcadas como no verificadas.
- Las métricas pendientes (latencia, throughput y resultados de la sesión 2) no se han medido en la versión Core v7.5-S.
- Riesgo de degradación por cuantización: las capas MoE enrutadas operan a ~1,81 bpw, lo que puede introducir pérdida de precisión acumulada en tareas sensibles.
- Idiomas limitados a inglés y alemán; no hay soporte declarado para español ni otros idiomas.
- Licencia "mistral-5-ecosystem-open-weight" (other): las restricciones comerciales exactas dependen de los términos de Mistral y deben revisarse en el enlace de licencia antes de uso en producción.
- Modelo muy reciente y sin tracción: 0 descargas y 0 likes en el momento de publicación, sin validación comunitaria independiente.
- Arquitectura y motor propietarios del autor (MegaSlot): no hay integración con ecosistemas estándar como vLLM o llama.cpp, lo que puede complicar el despliegue.
- El contexto verificado (501K-670K) queda por debajo del máximo configurado (1M), y depende de KV en host-pinned, lo que puede penalizar la latencia.
- Los sidecars opcionales (lm_head tiered 6/5/4 y draft head 16K) tienen métricas propias de fidelidad; usar la configuración por defecto puede cambiar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor MegaSlot: https://github.com/BenjaminHornung/MegaSlot
- Suite de la versión: https://huggingface.co/hdbenni/NemoChonk-95B-v7.5-S-Suite
- Laboratorio interactivo (Space): https://huggingface.co/spaces/hdbenni/NemoChonk-95B-v7.5-S-Lab
- Enlace de licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
