# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3 bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un modelo MoE (mixture of experts) de 35 000 millones de parámetros totales con 3 000 millones activos, más 20 000 millones de parámetros en una tabla de embeddings n-grama y 2 000 millones en un drafter MTP. La cuantización emplea el formato STQ (Sushi) de 8 bits y está orientada a inferencia en Apple Silicon con Metal (sushi 1.9.2+).

El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4 de Alibaba, construida sobre una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con una ventana de contexto nativa de 1 000 000 de tokens. Esta versión concreta aplica una abliteración de rango 3 sobre las capas 14-39 para eliminar los mecanismos de rechazo, reduciendo la tasa de rechazo en HarmBench-200 del 97,5 % al 7,5 %, a costa de una degradación mínima en benchmarks (MMLU 82,29 % frente a 82,45 % del base).

La relevancia de esta ficha radica en que combina tres tendencias: cuantización agresiva para memoria limitada (pesos GPU de 14,92 GiB), eliminación de rechazos para usos sin filtros de contenido, y soporte de visión mediante una torre BF16 intacta. El repositorio ocupa 57,0 GB en disco, de los cuales 38,15 GiB corresponden a la tabla n-grama transmitida por streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embeddings n-grama y drafter MTP |
| Parametros totales | 35B (más 20B de embeddings n-grama y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1 000 000 de tokens (nativa, modelo base) |
| Tipos de cuantizacion | STQ 3 bpw (8-bit), tronco 3,15 GiB; torre de visión BF16; tabla PLE n-grama BF16 en streaming |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización STQ para Apple Silicon Metal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura causal con encoder de visión. El layout oculto es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas, dimensión oculta 2048, embedding de tokens de 248 320 (con padding) y una tabla de embeddings n-grama de 10 000 000 de entradas (bigramas y trigramas) en la capa 2. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV. La combinación de atención lineal y dispersa reduce el coste de caché y acelera la inferencia en secuencias largas.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con mejoras declaradas en eficiencia de tokens y capacidades agénticas de largo horizonte. La cuantización STQ de hletrd se midió contra el BF16 abliterado en WikiText-2, chat y texto retenido con contexto 512: KL medio de 0,072168, KL de 0,090446 en WikiText-2 con top-1 del 88,04 %, KL de 0,043285 en chat con top-1 del 90,45 %, y KL de 0,082774 en texto retenido con top-1 del 85,36 %. La abliteración aplica ortogonalización direccional de rango 3 en las capas 14-39; embeddings, capas 0-13, tabla PLE y torre de visión quedan intactas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Capacidades multimodales de imagen a texto mediante torre de visión BF16.
- Generación de código, matemáticas y tareas de instrucción (IFEval, GSM8K).
- Soporte de tool calling y function calling (el modelo base se sirve con herramientas integradas en Qwen Cloud).
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Ventana de contexto nativa de 1 000 000 de tokens gracias a la atención lineal y dispersa.
- Eliminación de rechazos (abliteración) para contenido sin filtros.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo cabe en 14,9 GiB de memoria unificada y puede ejecutarse con `sushi serve` para autocompletado, revisión y generación de código en entornos de desarrollo sin conexión.
- Atención al cliente automatizada: la ventana de 1 000 000 de tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto sin truncar el contexto.
- Análisis de documentos e imágenes: la torre de visión BF16 permite extraer información de capturas, diagramas y páginas escaneadas junto con texto, útil para pipelines de extracción documental.
- Agentes autónomos de largo horizonte: la arquitectura MoE con 3B activos y el drafter MTP reducen la latencia por token, adecuado para tareas de varios pasos con tool calling sostenido.
- Generación de contenido sin filtros: la abliteración reduce el rechazo al 7,5 % en HarmBench-200, orientado a investigación creativa y redacción que requiere respuestas sin restricciones.
- Evaluación de cuantizaciones en investigación: el repositorio incluye BENCHMARKS.md con métricas KL y top-1, útil para comparar técnicas de cuantización STQ frente a BF16.
- Prototipado de frontend y desarrollo visual: el modelo base declara mejoras en desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness (transformers, greedy, thinking off, max_len=8192) comparando el base Qwen/Qwen4-35B-A3B frente a la versión Uncensored v2 en BF16:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 82,45 % | 82,29 % | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 89,46 % / 90,67 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 72,70 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 85,12 % | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 80,59 % / 86,33 % | +0,18 / +0,24 pp |

Métricas de cuantización STQ 3 bpw frente a BF16 abliterado (contexto 512):

| Tier | Routed experts | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 3bpw | 12,23 GB | 0,072168 | 0,090446 / 88,04 % | 0,043285 / 90,45 % | 0,082774 / 85,36 % |

Tasas de rechazo (abliteración): HarmBench-200 de 97,5 % a 7,5 %; thinking refusal de 96,7 % a 8,3 %; Alpaca-200 de 0,5 % a 0,0 %.

## Requisitos de hardware

- VRAM/memoria unificada: 14,92 GiB de pesos en GPU (tronco STQ 3,15 GiB, drafter MTP 387,8 MiB, torre de visión BF16 y tabla PLE BF16 en streaming de 38,15 GiB); 53,07 GiB en disco.
- GPU recomendadas: Apple Silicon con 24 GB o más de memoria unificada (requisito recomendado por el autor). No se especifican GPUs NVIDIA en la información disponible.
- Cabe en consumer GPU: el autor indica Apple Silicon; no se confirma compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: `sushi serve` (sushi 1.9.2+ con Metal). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero la cuantización STQ está orientada a Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 35B totales / 3B activos (+20B n-grama, +2B MTP) | 1 000 000 tokens | Apache 2.0 | Hugging Face, formato STQ para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-grama, +2B MTP) | 1 000 000 tokens | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang/TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio Qwen (flagship de la serie) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo; el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige controles externos en producción.
- La cuantización de 3 bpw introduce degradación medible (KL medio 0,072168, top-1 del 85,36 % en texto retenido); el autor la recomienda solo para entornos con memoria limitada.
- La tabla PLE n-grama de 38,15 GiB se transmite por streaming, lo que puede añadir latencia dependiendo del almacenamiento.
- El modelo está orientado a Apple Silicon Metal (sushi 1.9.2+); no se confirma funcionamiento en otros backends para esta cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de alucinación.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo declarado por el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede implicar responsabilidades legales y de cumplimiento.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
