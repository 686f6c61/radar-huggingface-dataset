# BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw

## Resumen

Hy4.1-flash-FITQ2-2.5bpw-dense4bpw es una cuantización de segundo orden (FITQ 2.0) del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario BobClawblaw. El checkpoint cuantizado reduce el modelo original de 220,26B parámetros totales a un repositorio de 86,76 GiB mediante una combinación de expertos MoE en 2,5 bits por peso (formato `fq2p5` con tablas trellis) y un backbone denso en 4 bits (MLX affine). El trabajo se orienta a desplegar un modelo de 220B en hardware local de una sola máquina: Apple M5 Ultra de 256 GB o una DGX Spark de 128 GB.

La relevancia del checkpoint radica en su empaquetado: incluye tablas Engram de 4 bits residentes, un drafter especulativo DFly2.1 de 5 capas y una torre de visión SigLIP2 en BF16 sin pérdida, todo en un único descargable que cabe en memoria unificada de 128 GB. El autor publica recetas reproducibles por plataforma (Metal y CUDA, TP=1 y TP=2 con RoCE) con informes de decodificación especulativa, y lo contrasta con el baseline BF16 del modelo oficial.

Al tratarse de un artefacto de cuantización, las capacidades, la longitud de contexto (131.072 tokens) y la licencia depended del modelo base tencent/Hy4.1-flash, no del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (MLA con atención deslizante/dispersa + LatentMoE 512 expertos top-16) + torre de visión SigLIP2 ViT de 27 capas |
| Parametros totales | 220,26B (modelo base); no disponible el reparto de la cuantización |
| Parametros activos | no disponible (top-16 sobre 512 expertos por capa en 41 capas MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | FITQ 2.0 `fq2p5` 2,5 bpw trellis con `fitq_manifest.json` firmado; backbone denso 4 bits MLX affine (group_size=64); Engram 4 bits MLX affine (group_size=32); torre de visión BF16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (license: other) |
| Formato de pesos | safetensors (tamaño del repo: 93,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 42 capas que combina atención MLA con patrones deslizantes y dispersos con una capa MoE denominada LatentMoE de 512 expertos y enrutado top-16, presente en 41 de las 42 capas. Sobre eso se añaden cuatro tablas Engram (memoria de n-gramas estructural) y una torre de visión SigLIP2 ViT de 27 capas para tareas de imagen y texto. El checkpoint también incorpora un drafter especulativo DFly2.1 de 5 capas que habilita decodificación especulativa sin modelo auxiliar externo.

El autor no informa del volumen ni de la composición de los datos de entrenamiento, ni si hubo RLHF o DPO; esos detalles pertenecen a la model card oficial de tencent/Hy4.1-flash y no están disponibles en la información proporcionada. La innovación del checkpoint es la cuantización: los expertos MoE van en 2,5 bpw trellis, mientras que la capa densa 0, la atención MLA/dispersa, los expertos compartidos, `embed_tokens`, `lm_head` y el drafter DFly2.1 usan 4 bits MLX affine. Las tablas Engram suman 36,88 GiB a 4 bits y la visión se mantiene en BF16. El checkpoint está fijado a la revisión de pesos `76dcb64604b2f0fcf7919ae0c0bf37593dfb931d`.

## Capacidades

- Generación de texto y conversación multiturno (`conversational`).
- Comprensión imagen-texto (`image-text-to-text`) mediante la torre SigLIP2 ViT.
- Razonamiento y matemáticas: el autor publica lógica gate de 10 preguntas por plataforma, con 4/4 EXACT en decodificación especulativa (resultados por plataforma en la sección de benchmarks).
- Generación de código: las recetas reportan un modo `code` con mayor rendimiento (109,7 tok/s en M5 Ultra).
- Decodificación especulativa integrada con DFly2.1 (5 capas, ≈2,3-2,35 tokens por ronda).
- Soporte de contexto largo de 131.072 tokens con caché KV estimada de 1,78 GiB.
- Funcionamiento híbrido con tablas Engram residentes (4 bits) para memoria de n-gramas.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de 220B en una sola máquina: con 86,76 GiB de pesos y 128K de contexto cabe en una M5 Ultra de 256 GB (54,8 GiB residenciales, 82,5 GiB de caché de prompt) y en una DGX Spark de 128 GB (59,52 GiB de modelo + 36,88 GiB de Engram residente y 15 GiB libres sin swap).
- Asistente multimodal con imagen y texto: la torre SigLIP2 se conserva en BF16, por lo que el modelo mantiene la calidad de percepción del original mientras el resto se reduce.
- Generación de código asistida con decodificación especulativa: la receta reporta 109,7 tok/s en M5 Ultra y 62,9 tok/s en 2x DGX Spark TP=2 para el modo código, útil para autocompletado o revisión en entornos de desarrollo.
- Procesamiento de documentos largos: 131.072 tokens de contexto permiten análisis de contratos, informes o repositorios extensos sin troceado, con caché KV de 1,78 GiB.
- Razonamiento lógico y evaluación reproducible: el autor publica un banco de 10 preguntas de lógica con informes por plataforma para comparar cuantizaciones y configuraciones de hardware.
- Inferencia en clúster pequeño de dos nodos: con TP=2 sobre RoCE, cada rango usa 33,13 GiB de modelo + 18,44 GiB de Engram, permitiendo 50,0 tok/s (62,9 en código) con dos DGX Spark.
- Investigación en cuantización agresiva (2,5 bpw) con MoE: el checkpoint es una referencia reproducible para medir el degradado de calidad frente al baseline BF16 del modelo oficial.

## Benchmarks y rendimiento

El autor publica resultados de cualificación (`recipe-harness`) con throughput y decodificación especulativa. Son métricas de infraestructura, no de calidad tipo MMLU o HumanEval; no hay en la información proporcionada resultados de benchmarks de calidad del modelo base.

| Métrica | 1x M5 Ultra 256 GB | 1x DGX Spark 128 GB | 2x DGX Spark TP=2 | Official BF16 (M5 Ultra 512 GB) |
|---|---|---|---|---|
| Decode | 85,9 tok/s (1,58x vs 54,3 sin spec) | 31,7 tok/s (1,48x vs 21,4) | 50,0 tok/s (1,54x vs 32,4) | no disponible |
| Código | 109,7 tok/s | 39,4 tok/s | 62,9 tok/s | no disponible |
| Estructurado | 95,3 tok/s | 32,5 tok/s | 52,5 tok/s | no disponible |
| Tokens/ronda spec | 2,35 | 2,30 | no disponible | no disponible |
| Exactitud spec | 4/4 EXACT | 4/4 EXACT | 4/4 EXACT (parcial) | no disponible |
| Carga | 27,9 s | no disponible | no disponible | no disponible |
| Memoria | 54,8 GiB wired | 59,52 GiB modelo + 36,88 GiB Engram | 33,13 GiB + 18,44 GiB/rango | ~246 GiB wired |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM:** el repositorio ocupa 86,76 GiB; el peso del modelo en memoria es ~54,8 GiB en Apple Silicon y ~59,52 GiB en DGX Spark, más 36,88 GiB de Engram residentes en el caso CUDA.
- **GPU recomendadas:** Apple M5 Ultra de 256 GB (Metal 4 NAX), NVIDIA DGX Spark de 128 GB (CUDA SM12.1, TP=1) y 2x DGX Spark con RoCE (TP=2).
- **GPU de consumo:** no disponible. No cabe en tarjetas de 24-48 GB por el tamaño del checkpoint.
- **Despliegue:** motor TensorFold (commit de trabajo `6da6599eeeeee`), con recetas por plataforma en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** 85,9 tok/s en M5 Ultra (109,7 en código), 31,7 tok/s en una DGX Spark (39,4 en código) y 50,0 tok/s en dos DGX Spark (62,9 en código). Carga de 27,9 s en M5 Ultra.
- **Memoria libre:** 15 GiB disponibles sin swap en una DGX Spark de 128 GB con contexto de 131K (KV de 1,78 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-2.5bpw-dense4bpw (este) | 220,26B (base) | 131.072 | safetensors; FITQ 2,5 bpw + dense 4 bpw | tencent-hy-1.0 | 85,9 / 31,7 / 50,0 tok/s según hardware |
| Hy4.1-flash-EXL3-2.5bpw-dense4bpw | no disponible | no disponible | EXL3 2,5 bpw `dense4bpw` | tencent-hy-1.0 | no disponible |
| tencent/Hy4.1-flash (BF16 lossless) | 220,26B | 131.072 | BF16 safetensors | tencent-hy-1.0 | ~246 GiB wired en M5 Ultra 512 GB |

No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización de terceros: no hay garantía de equivalencia de calidad frente al BF16 oficial, especialmente en los expertos MoE a 2,5 bpw.
- Licencia tencent-hy-1.0 (license: other): las condiciones para uso comercial dependen de la licencia del modelo base y deben revisarse antes de producción.
- El manifest de cuantización se describe como firmado criptográficamente (`fitq_manifest.json`), pero no se publica la clave ni el procedimiento de verificación.
- El checkpoint fija una revisión concreta (`76dcb646...`) y depende de un motor no estándar (TensorFold en una rama de trabajo); el soporte en ecosistemas estándar (vLLM, llama.cpp, Ollama) no está documentado.
- Riesgo de alucinación y sesgos: no disponible; hay que remitirse a la model card de tencent/Hy4.1-flash.
- Idiomas soportados no declarados en el repo: no se puede asumir cobertura multilingüe.
- Requisitos de hardware elevados: 128-256 GB de memoria unificada; no apto para GPU de consumo.
- Los resultados de cualificación son de rendimiento y de un test de lógica de 10 preguntas, no de calidad general; no hay benchmarks estándar publicados.
- Tras el corte de la model card, el resultado del modo estructurado del caso 2x DGX Spark aparece truncado ("4/4 E..."); debe considerarse no verificado.

## Enlaces

- Repositorio: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-2.5bpw-dense4bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Modelo hermano EXL3 2,5 bpw dense4bpw: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-2.5bpw-dense4bpw
- Dossier M5 Ultra: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256/20261230-015315-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-m5-ultra-256/
- Receta M5 Ultra: https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-m5-ultra
- Dossier DGX Spark: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark/20261230-004150-logic/
- Logic Gate DGX Spark: https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-1x-dgx-spark/
- Receta DGX Spark: https://github.com/cantkow/hy41-flash-fitq2-2p5bpw-dgx-spark
- Dossier 2x DGX Spark RoCE: https://recipes.c21r.com/target/hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce/20261230-012547-logic/
- Logic Gate 2x DGX Spark RoCE: https://recipes.c21r.com/logic/hy41-flash-fitq2-2p5bpw-dense4bpw-2x-dgx-spark-roce/
- Baseline BF16 M5 Ultra 512 GB: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Baseline BF16 4x DGX Spark: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- PR #12519 (Hy4 Tool Grammar): https://github.com/ashhart/TensorFold/pull/12519
- PR #12520 (Lossless BF16 Metal): https://github.com/ashhart/TensorFold/pull/12520
- PR #12521 (Lossless BF16 CUDA): https://github.com/ashhart/TensorFold/pull/12521
