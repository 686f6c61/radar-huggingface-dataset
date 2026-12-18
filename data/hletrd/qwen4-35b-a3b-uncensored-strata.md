# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una cuantización en formato Strata del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de un modelo multimodal (image-text-to-text) de arquitectura híbrida con mezcla de expertos (MoE), 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos, y una ventana de contexto nativa de 1 000 000 de tokens según la documentación del modelo base.

La variante Strata aplica una "abliteración" (ortogonalización direccional de rango 3 en las capas 14-39) para eliminar los mecanismos de rechazo del modelo base, y ofrece tres niveles de compresión: Compact (11,49 GB), Balanced (22,63 GB) y Ultra (28,08 GB). Incluye además tablas PLE cuantizadas (Q4 y Q8_0), un codificador de visión en BF16 y un drafter MTP para decodificación especulativa.

Es relevante ahora porque el ecosistema Qwen4 está orientado a despliegue local y agentes de largo horizonte, y esta variante permite ejecutar el modelo en hardware de consumo con distintas relaciones calidad/tamaño, a costa de eliminar las salvaguardas de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP; metadatos del Hub: 20 480 395 008 pesos en el repo) |
| Parametros activos | 3B (8 expertos enrutados de 256) |
| Longitud de contexto | 1 000 000 de tokens (nativa, según el modelo base) |
| Tipos de cuantizacion | Strata Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB); PLE-Q4 (11,52 GB) y PLE-Q8_0 (21,76 GB); vision BF16 (0,89 GB); MTP drafter (0,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata), GGUF (PLE), BF16 (vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura causal con codificador de visión, formada por 40 capas con un diseño repetido de 10 bloques de (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de key compartida) con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens tiene 248 320 entradas (con padding). Incluye 10 000 000 de n-gram embeddings (bigramas y trigramas) en la capa 2, sin coste computacional adicional.

El modelo base se entrenó en dos fases (pre-entrenamiento y post-entrenamiento), aunque la model card no detalla el número de tokens ni la composición del dataset. La variante Strata aplica abliteración mediante ortogonalización direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y el tower de visión. Según el autor, esto reduce el rechazo en HarmBench-200 del 97,5 % al 7,5 %, el rechazo en modo thinking del 96,7 % al 8,3 % y el de Alpaca-200 del 0,5 % al 0,0 %. La cuantización Strata se mide con KL frente al BF16 abliterado en WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes mediante el codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales, según el modelo base.
- Soporte de tool calling y function calling (el modelo base ofrece herramientas integradas en la API oficial).
- Capacidades agénticas de largo horizonte y razonamiento multi-paso, favorecidas por el contexto de 1 000 000 de tokens.
- Multilingüismo: no disponible (no se especifican idiomas en la información).
- Decodificación especulativa mediante drafter MTP incluido (0,36 GB).
- Ausencia de mecanismos de rechazo (abliterated), lo que permite respuestas sin filtros de contenido.

## Casos de uso

- Agentes de largo horizonte: el contexto de 1 000 000 de tokens y la atención lineal permiten mantener estado de tareas prolongadas con un footprint de caché reducido, adecuado para asistentes que ejecutan flujos de trabajo de varias horas.
- Atención al cliente automatizada sin filtros: la abliteración permite gestionar conversaciones sobre temas sensibles que el modelo base rechazaría, útil en entornos donde el filtrado se gestiona a nivel de aplicación.
- Generación de código en producción: el soporte de tool calling y la eficiencia de la arquitectura MoE (3B activos) facilitan integrarlo en pipelines de CI/CD con latencia contenida.
- Análisis de documentos con imágenes: el codificador de visión y el contexto largo permiten procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Investigación sobre seguridad y alineación: la variante abliterada sirve como referencia para estudiar el efecto de la ortogonalización direccional sobre el rechazo y la calidad (KL medido por el autor).
- Despliegue local en hardware de consumo: la tier Compact (11,49 GB) permite ejecutar el modelo en GPUs con 12-16 GB de VRAM mediante Strata, con una pérdida de calidad medida (KL medio 0,334).
- Generación de frontend y prototipado visual: el modelo base destaca en código para entregables visuales, y esta variante mantiene esas capacidades con cuantización Balanced o Ultra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización (KL y top-1 frente al BF16 abliterado):

| Tier | Fichero | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---:|---|---|---|
| Compact | Qwen4-35B-A3B-Uncensored-Compact.strata | 11,49 GB | 0,333928 | 0,416131 / 75,98 % | 0,238220 / 78,30 % | 0,347434 / 72,60 % |
| Balanced | Qwen4-35B-A3B-Uncensored-Balanced.strata | 22,63 GB | 0,043746 | 0,053540 / 90,69 % | 0,026389 / 92,88 % | 0,051308 / 88,92 % |
| Ultra | Qwen4-35B-A3B-Uncensored-Ultra.strata | 28,08 GB | 0,032633 | 0,037726 / 91,91 % | 0,020680 / 93,64 % | 0,039494 / 90,47 % |

Métricas de abliteración declaradas por el autor: rechazo en HarmBench-200 de 97,5 % a 7,5 %; rechazo en thinking de 96,7 % a 8,3 %; rechazo en Alpaca-200 de 0,5 % a 0,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: Compact ~12 GB, Balanced ~23 GB, Ultra ~28 GB, más el codificador de visión BF16 (0,89 GB) y el drafter MTP (0,36 GB). Las tablas PLE añaden 11,52 GB (Q4) o 21,76 GB (Q8_0).
- GPU recomendadas: Compact cabe en RTX 4090 (24 GB) o RTX 4080 (16 GB); Balanced en A6000 (48 GB) o A100 40 GB; Ultra en A100 80 GB o H100.
- En consumer GPU: sí, la tier Compact en GPUs de 12-16 GB; Balanced en RTX 4090 con margen ajustado.
- Opciones de despliegue: el formato Strata requiere `strata-q4-lite` (v0.1.74+), con comando `strata-q4-lite --model ... --ple-gguf ... --mtp ... --serve`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque los pesos Strata no son directamente compatibles con esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata | 35B totales / 3B activos | 1 000 000 | Apache 2.0 | Strata, PLE GGUF, vision BF16 | Variante abliterada y cuantizada |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1 000 000 | Apache 2.0 | Transformers, vLLM, SGLang | Modelo original con salvaguardas |
| Qwen4-Max | no disponible | no disponible | no disponible | API Qwen Cloud | Flagship ultra-esparso de la serie Qwen4 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. Es responsabilidad del despliegue añadir moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la cuantización Compact degrada notablemente la fidelidad (KL medio 0,334, top-1 75,98 % en WikiText-2).
- La cuantización Strata depende de una herramienta específica (`strata-q4-lite` v0.1.74+), lo que limita la portabilidad frente a GGUF o safetensors.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe más allá de lo que indique el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la modificación abliterada no está avalada por el fabricante original (Qwen); el autor indica "Modified by hletrd".
- El tamaño del repo (96,7 GB) incluye todas las tiers y tablas PLE; descargar solo los ficheros necesarios.
- No hay datos de benchmarks estándar ni de latencia/throughput, lo que dificulta validar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio
