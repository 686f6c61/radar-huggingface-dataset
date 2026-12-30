# BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw

## Resumen

Hy4.1-flash-EXL3-2.5bpw-dense4bpw es un checkpoint cuantizado del modelo multimodal `tencent/Hy4.1-flash` publicado por BobClawblaw. El modelo base es una arquitectura híbrida de mezcla de expertos (MoE) de 220,26B parámetros totales y 42 capas, que combina atención MLA deslizante/dispersa con LatentMoE de 512 expertos (top-16), tablas Engram en cuatro capas, un borrador especulativo DFly2.1 integrado de cinco capas y una torre de visión SigLIP2 ViT de 27 capas.

La cuantización emplea EXL3 a 2,5 bits por parámetro (bpw) con el factor `mul1` para los 41 capas MoE, mientras que el backbone denso, la atención MLA, los expertos compartidos, `embed_tokens`, `lm_head` y el borrador DFly2.1 se almacenan en 4 bits con cuantización afín de MLX (`group_size=64`). Las cuatro tablas Engram usan 4 bits afín (`group_size=32`, 36,88 GiB en total) y la torre de visión SigLIP2 permanece en BF16 sin pérdida.

Su relevancia radica en que comprime el modelo completo a una descarga única de 86,75 GiB que cabe en un solo Apple M5 Ultra de 256 GB, en un único NVIDIA DGX Spark de 128 GB o repartido en dos DGX Spark con TP=2 sobre RoCE, manteniendo una ventana de contexto de 131.072 tokens. Incluye recetas de despliegue verificadas y mediciones de decodificación especulativa (hasta 77,3 tok/s en M5 Ultra), lo que facilita evaluar modelos MoE grandes en hardware de consumo o de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: MLA deslizante/dispersa con LatentMoE (512 expertos, top-16) y tablas Engram; torre de visión SigLIP2 ViT |
| Parametros totales | 220,26B (modelo base); el checkpoint cuantizado pesa 86,75 GiB |
| Parametros activos | no disponible (MoE top-16 sobre 512 expertos; no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | EXL3 2,5 bpw (`mul1`) en expertos MoE; MLX affine 4 bits (`group_size=64`) en backbone denso; MLX affine 4 bits (`group_size=32`) en tablas Engram; BF16 sin pérdida en torre de visión |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (tags: `safetensors`, `exl3`, `mul1`) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` emplea 42 capas con un diseño híbrido de atención: MLA (multi-head latent attention) deslizante y dispersa, complementada con 41 capas de MoE de 512 expertos y selección top-16 (LatentMoE). Adicionalmente integra cuatro capas de tablas Engram, un borrador especulativo DFly2.1 de cinco capas para decodificación especulativa y una torre de visión SigLIP2 ViT de 27 capas para entrada image-text-to-text.

La cuantización se aplica de forma diferenciada: los expertos MoE usan EXL3 a 2,5 bpw con cuantización trellis `mul1`; las capas densas (capa 0, atención MLA/dispersa, expertos compartidos, embeddings y cabeza LM) usan 4 bits afín de MLX con `group_size=64`; las tablas Engram usan 4 bits afín con `group_size=32`. La torre de visión queda en BF16. El borrador DFly2.1 (DFly2.1 es un mecanismo de decodificación especulativa propio) permite alcanzar ratios de decodificación especulativa de entre 1,53x y 1,56x respecto a decodificación plano, con 2,25-2,37 tokens por ronda y 4/4 EXACT. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante la torre de visión SigLIP2 ViT de 27 capas.
- Razonamiento y lógica (se incluye un "10-Question Logic Gate" de validación).
- Decodificación especulativa integrada con borrador DFly2.1.
- Contexto largo de 131.072 tokens para conversaciones y documentos extensos.
- Tool calling / function calling: no confirmado explícitamente, aunque se referencia una gramática "Hy4 Tool Grammar" (PR #12519).
- Soporte multilingüe: no disponible.
- Etiquetas think: no se menciona su existencia en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la información disponible.

## Casos de uso

- Servicio de inferencia local en un solo DGX Spark de 128 GB: el checkpoint completo (82,15 GiB incluyendo Engram residente y KV de 131K) cabe sin swap, permitiendo desplegar un modelo MoE de 220B en un nodo único con 31,1 tok/s en decodificación especulativa.
- Despliegue en Apple Silicon de gama alta (M5 Ultra de 256 GB): con 54,9 GiB cableados y 61,4 GiB de caché de prompts, ofrece 77,3 tok/s y 96,2 tok/s en tareas estructuradas, adecuado para trabajo interactivo con contexto largo.
- Clúster de borde con dos DGX Spark en RoCE (TP=2): 34,51 GiB de modelo y 18,44 GiB de Engram por rango, alcanzando 48,8 tok/s para servir aplicaciones con requisitos de privacidad y no depender de la nube.
- Análisis de documentos e imagen-texto con 131K de contexto: la ventana admite documentos extensos o varias imágenes en una misma conversación con coherencia a largo alcance.
- Evaluación de cuantizaciones en investigación: las recetas verificadas (dossiers en vivo, logic gate) permiten replicar y comparar EXL3 2,5 bpw frente a BF16 sin pérdida en el mismo harness.
- Generación de código (medida en el perfil: 82,8 tok/s en M5 Ultra y 36,2 tok/s en DGX Spark), útil en asistentes de programación locales con tool calling vía la gramática Hy4.
- Validación de razonamiento en entornos restringidos: el "10-Question Logic Gate" sirve como prueba rápida de calidad tras el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (tipo MMLU, HumanEval o GSM8K). Los datos disponibles son de rendimiento de inferencia:

| Metric | 1x Apple M5 Ultra 256 GB | 1x NVIDIA DGX Spark 128 GB | 2x NVIDIA DGX Spark TP=2 RoCE | BF16 lossless (M5 Ultra 512 GB) |
|---|---|---|---|---|
| Memoria | 54,9 GiB wired, 61,4 GiB caché, 49,9 s de carga | 62,15 GiB modelo + 36,88 GiB Engram (14 GiB libres, 0 swap) | 34,51 GiB modelo + 18,44 GiB Engram por rango | ~246 GiB wired |
| Contexto | 131.072 | 131.072 | 131.072 | 131.072 |
| Decode | 77,3 tok/s (1,56x vs 49,4 plano) | 31,1 tok/s (1,55x vs 20,1 plano) | 48,8 tok/s (1,53x vs 31,9) | no disponible |
| Especulativo | 4/4 EXACT, 2,25 tok/ronda | 4/4 EXACT, 2,37 tok/ronda | no disponible | no disponible |
| Por tarea | 82,8 tok/s código, 96,2 tok/s estructurado | 36,2 tok/s código, 33,4 tok/s estructurado | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: descarga única de 86,75 GiB; en carga residen 54,9 GiB cableados en Apple Silicon y 62,15 GiB de modelo más 36,88 GiB de Engram en DGX Spark (con 14 GiB libres y cero swap); en TP=2, 34,51 GiB + 18,44 GiB por rango.
- GPU/nodo recomendados: 1x Apple M5 Ultra 256 GB, 1x NVIDIA DGX Spark 128 GB (CUDA SM12.1), 2x DGX Spark 128 GB con RoCE; el modelo base sin cuantizar BF16 requiere ~246 GiB (referencia 1x M5 Ultra 512 GB o 4x DGX Spark TP=4).
- Cabe en GPU de consumo: no en tarjetas convencionales de consumo (p. ej. RTX 4090 o similares) según la información disponible; el objetivo declarado son Apple Silicon y DGX Spark.
- Opciones de despliegue: motor TensorFold (commit `6da6599eee`) con Metal 4 NAX + DFly2.1 en Apple Silicon; CUDA SM12.1 con DFly2.1 en DGX Spark; recetas listas en GitHub y API de dossiers en recipes.c21r.com.
- Latencia y throughput: 77,3 tok/s (M5 Ultra), 31,1 tok/s (1x DGX Spark), 48,8 tok/s (2x DGX Spark TP=2), con ratios especulativos de 1,53x-1,56x; carga en 49,9 s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash EXL3 2.5bpw dense4bpw (este) | 220,26B totales (base) | 131.072 | 77,3 tok/s M5 Ultra; 31,1 tok/s DGX Spark; 48,8 tok/s 2x DGX Spark | tencent-hy-1.0 | HF: `BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw` |
| Hy4.1-flash FITQ2 2.5bpw dense4bpw (hermano) | 220,26B totales (base) | no disponible | no disponible | tencent-hy-1.0 | HF: `BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw` |
| tencent/Hy4.1-flash BF16 (oficial) | 220,26B totales | 131.072 | no disponible | tencent-hy-1.0 | HF: `tencent/Hy4.1-flash` |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni calidad de cuantización medida con benchmarks de precisión; la cuantización a 2,5 bpw en expertos MoE puede degradar tareas sensibles a la precisión numérica.
- Riesgo de alucinación: no evaluado; no se han publicado resultados de benchmarks de exactitud (MMLU, GSM8K, HumanEval).
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia `tencent-hy-1.0` etiquetada como `other`: es necesario revisar los términos de `LICENSE` antes de uso comercial en producción.
- El recuento de parámetros base (220,26B) está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; el tamaño real del checkpoint es 86,75 GiB.
- El modelo requiere motores específicos (TensorFold) y revisiones fijadas de pesos (`e3833e41a665b1927ceb7faa0ec89b44a706b865`); no es directamente compatible con vLLM, llama.cpp, Ollama o TGI según la información disponible.
- En 1x DGX Spark de 128 GB solo quedan 14 GiB libres de RAM sin swap, lo que limita cargas concurrentes o buffers adicionales.
- Las 0 descargas y 0 likes del repositorio indican que es un artefacto reciente (creado el 2026-12-30), sin validación amplia por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw
- Modelo base oficial: https://huggingface.co/tencent/Hy4.1-flash
- Modelo hermano FITQ2 2.5bpw dense4bpw: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw
- Receta GitHub (M5 Ultra): https://github.com/cantkow/hy41-flash-exl3-2p5bpw-m5-ultra
- Receta GitHub (DGX Spark): https://github.com/cantkow/hy41-flash-exl3-2p5bpw-dgx-spark
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- PR #12519 (Hy4 Tool Grammar): https://github.com/ashhart/TensorFold/pull/12519
- PR #12520 (Lossless BF16 Metal): https://github.com/ashhart/TensorFold/pull/12520
- PR #12521 (Lossless BF16 CUDA): https://github.com/ashhart/TensorFold/pull/12521
- Dossier en vivo M5 Ultra 256: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256/20261230-020515-logic/
- Dossier en vivo 1x DGX Spark: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark/20261229-224853-logic/
- Dossier en vivo 2x DGX Spark: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce/20261229-232046-logic/
- Dossier M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-512/20261229-223202-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/hy41-flash-exl3-2p5bpw-dense4bpw-m5-ultra-256/
- Logic Gate 1x DGX Spark: https://recipes.c21r.com/logic/hy41-flash-exl3-2p5bpw-dense4bpw-1x-dgx-spark/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/hy41-flash-exl3-2p5bpw-dense4bpw-2x-dgx-spark-roce/
- Informe oficial BF16 en M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Informe oficial BF16 en 4x DGX Spark TP=4: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/
