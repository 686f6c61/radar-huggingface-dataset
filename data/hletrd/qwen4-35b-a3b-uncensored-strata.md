# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una versión cuantizada y "abliterated" (con los mecanismos de rechazo suprimidos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. El modelo base emplea una arquitectura híbrida de atención lineal y atención dispersa con mezcla de expertos (MoE), con 35.000 millones de parámetros totales de los que solo 3.000 millones se activan por token, además de 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de un drafter MTP (multi-token prediction).

La contribución principal de esta ficha es la eliminación de la capa de rechazo mediante ortogonalización direccional de rango 3 en las capas 14 a 39, lo que reduce la tasa de rechazo en HarmBench-200 del 97,5% al 7,5% y en Alpaca-200 del 0,5% al 0,0%, con una degradación mínima en benchmarks estándar (MMLU: -0,16 puntos porcentuales; GSM8K: -0,53 pp; HellaSwag: -0,13 pp). Se distribuye en tres niveles de cuantización propietaria `strata` (Compact, Balanced y Ultra) junto con tablas PLE en cuantizaciones Q4 y Q8_0, pensadas para el runtime `strata-q4-lite`.

El interés actual radica en que ofrece un modelo multimodal de 35B con ventana de contexto nativa de 1.000.000 de tokens, orientado a despliegue local y flujos agénticos de largo horizonte, sin las restricciones de rechazo del modelo original, a costa de un ecosistema de ejecución menos estándar que GGUF o safetensors convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal + atención dispersa) con MoE, encoder de visión y embeddings n-gram |
| Parámetros totales | 35B (3B activados) + 20B de embeddings n-gram + 2B de MTP; pesos en Hub: 20.480.395.008 |
| Parámetros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativa, según model card del base) |
| Tipos de cuantización | `strata` (Compact, Balanced, Ultra), PLE-Q4, PLE-Q8_0, BF16 para visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario de `strata-q4-lite`), GGUF para tablas PLE; repo de 96,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal con atención dispersa para reducir el coste de caché KV en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. La capa MoE tiene 40 capas, dimensión oculta de 2048, vocabulario de 248.320 tokens (con padding) y una disposición oculta de tipo `10 × (3 × (Gate...` (el detalle completo no está disponible en la información proporcionada). Además incorpora 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, que mejoran la calidad sin coste adicional de cómputo o memoria. El modelo incluye un encoder de visión y un drafter MTP de 0,36 GB para decodificación especulativa.

El proceso de "abliteration" aplicado por hletrd consiste en una ortogonalización direccional de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE y la torre de visión. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización `strata` se midió contra el BF16 abliterated en WikiText-2, chat y texto reservado, con pérdidas KL medias de 0,334 (Compact), 0,044 (Balanced) y 0,033 (Ultra).

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (MMLU 82,29%, GSM8K 89,46% strict).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Seguimiento de instrucciones (IFEval: 80,59% prompt strict, 86,33% inst strict).
- Modo de razonamiento con etiquetas think, desactivado en las evaluaciones reportadas.
- Capacidades agénticas de largo horizonte y multi-paso, según la model card del base.
- Decodificación especulativa mediante drafter MTP incluido (0,36 GB).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Sin mecanismos de rechazo en HarmBench-200 (7,5%) y Alpaca-200 (0,0%).

## Casos de uso

- Asistencia agéntica de largo horizonte: la ventana nativa de 1.000.000 de tokens y la arquitectura de atención lineal permiten mantener el estado de tareas prolongadas con múltiples herramientas sin truncar el historial.
- Desarrollo frontend y de videojuegos con entrada visual: el pipeline image-text-to-text y la torre de visión BF16 permiten analizar capturas de interfaz o assets y generar código asociado.
- Análisis de documentos extensos con imágenes: informes, planos o capturas combinados con texto largo caben en una sola ventana de contexto.
- Despliegue local en estaciones de trabajo: la variante Compact (11,49 GB) permite ejecutar el modelo en GPUs de consumo con cuantización agresiva y pérdida KL media de 0,334.
- Evaluación de seguridad y red-teaming: la supresión de rechazo (7,5% en HarmBench-200) lo hace útil para estudiar comportamientos de modelos sin filtros, siempre con las cautelas legales correspondientes.
- Generación de código y matemáticas en pipelines internos: GSM8K 89,46% y MMLU 82,29% lo sitúan cerca del base, adecuado para tareas de razonamiento estructurado.
- Investigación sobre cuantización: las tres variantes `strata` con métricas KL publicadas permiten comparar trade-offs de tamaño y fidelidad.

## Benchmarks y rendimiento

Evaluación con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192) frente al base Qwen4-35B-A3B:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Fidelidad de cuantización `strata` frente a BF16 abliterated:

| Tier | Fichero | Tamaño | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---:|---|---|---|
| Compact | `...-Compact.strata` | 11,49 GB | 0,333928 | 0,416131 / 75,98% | 0,238220 / 78,30% | 0,347434 / 72,60% |
| Balanced | `...-Balanced.strata` | 22,63 GB | 0,043746 | 0,053540 / 90,69% | 0,026389 / 92,88% | 0,051308 / 88,92% |
| Ultra | `...-Ultra.strata` | 28,08 GB | 0,032633 | 0,037726 / 91,91% | 0,020680 / 93,64% | 0,039494 / 90,47% |

Tasas de rechazo tras abliteration: HarmBench-200 de 97,5% a 7,5%; thinking refusal de 96,7% a 8,3%; Alpaca-200 de 0,5% a 0,0%.

## Requisitos de hardware

- VRAM estimada: Compact ~11,5 GB de pesos; Balanced ~22,6 GB; Ultra ~28,1 GB; añadir tablas PLE (11,52 GB en Q4 o 21,76 GB en Q8_0), visión BF16 (0,89 GB) y MTP (0,36 GB).
- GPU recomendadas: A100 40/80 GB o H100 para Ultra con PLE-Q8_0; RTX 4090 (24 GB) viable con Balanced + PLE-Q4; GPUs de 16 GB con Compact + PLE-Q4.
- Cabe en GPU de consumo: sí, con Compact (11,5 GB) y PLE-Q4 en tarjetas de 16 GB o superiores.
- Opciones de despliegue: `strata-q4-lite` (v0.1.74+, con `--serve`); el base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero los pesos `.strata` no son GGUF estándar.
- Latencia y throughput: no disponibles; el drafter MTP incluido está pensado para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata | 35B (3B activos) | 1.000.000 | MMLU 82,29%, GSM8K 89,46% | Apache 2.0 | `.strata`, GGUF (PLE) |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.000.000 | MMLU 82,45%, GSM8K 89,99% | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos abliterated de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo: el modelo puede generar contenido dañino o inapropiado; el uso en producción exige filtros externos y revisión legal.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- El formato `.strata` requiere el runtime `strata-q4-lite` (v0.1.74+), lo que limita la portabilidad frente a GGUF o safetensors estándar.
- La variante Compact presenta una pérdida KL media de 0,334 y top-1 de 75,98% en WikiText-2, con degradación notable respecto a Balanced y Ultra.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la abliteration.
- No se publican datos de entrenamiento del base ni cifras de latencia o throughput.
- El repo ocupa 96,7 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks del autor: `BENCHMARKS.md` en el repositorio del modelo
