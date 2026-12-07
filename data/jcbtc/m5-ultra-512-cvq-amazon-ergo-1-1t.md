# jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5 Ultra 512 / 2×256 - CVQ-v2.3 - Amazon Ergo 1.1T es una cuantización del modelo Amazon Ergo 1.1T-A55B (publicado originalmente en bf16 por Amazon-FMR) realizada por el autor jcbtc/ciruai. El resultado es un checkpoint de tipo mixture-of-experts (MoE) con 1,1 billones de parámetros nominales, 64 capas y 256 expertos por capa (8 activos por token), empaquetado en el formato propietario CVQ-v2.3 (Ciru Vector Quantization, variante Slab-128 con trellis de 1MAD y LUT Bennet-Gaussiana de 256 bytes). El objetivo declarado es comprimir los pesos para que quepan en un único Apple M5 Ultra de 512 GiB o en dos M5 Ultra de 256 GiB conectados por Thunderbolt 5 RDMA, manteniendo una divergencia KL baja frente al modelo original en bf16.

La relevancia de esta ficha es doble. Por un lado, demuestra una técnica de cuantización agresiva (3,120 bits por peso de experto, W8 denso en disco) aplicada a un MoE de escala frontera, con métricas de fidelidad publicadas sobre un conjunto de evaluación de 65.472 tokens en cuatro dominios (código, matemáticas, chat y prosa). Por otro, evidencia una limitación práctica importante: los pesos solo cargan en el motor Ciru RCS sobre Apple Silicon (Metal 4.1), y no son compatibles con Transformers, MLX ni llama.cpp, lo que restringe enormemente su portabilidad.

El repositorio ocupa 1.421,6 GB en total (incluyendo historial y artefactos), con un conjunto de pesos de 417,76 GiB distribuido en 65 shards `.safetensors`. La licencia es la Amazon Ergo Open Weight License, que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 64 capas, 256 expertos por capa, 8 activos por token |
| Parámetros totales | 445.466.402.816 (según safetensors); 1,1 billones nominales según model card |
| Parámetros activos | 8 de 256 expertos por token (A55B según nomenclatura del autor) |
| Longitud de contexto | 262.144 tokens de vocabulario en evaluación; ventana de contexto nativa no disponible |
| Tipos de cuantización | CVQ-v2.3 (`ciru_cvq_v23_slab128_sout_w8dense`): 3,120 bits por peso de experto, W8 denso en disco, KV INT8 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (65 shards, 1.659 tensores), formato CVQ-v2.3 propietario |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo 1.1T-A55B es un transformer de tipo mixture-of-experts con 64 capas y 256 expertos por capa, de los que se activan 8 por token (arquitectura A55B). Sobre ese modelo base, el autor aplica una cuantización vectorial por slabs de 128 neuronas con un trellis de 1MAD (`V=2, L=15`), una tabla de consulta Bennet-Gaussiana de 256 bytes y un presupuesto de bits adaptativo por capa (`R ∈ {4,5,6,7,8}` bits por slab, con mínimos `min_r_up = 5` y `min_r_dn = 4`). Los pesos densos (atención y FFN) se mantienen en W8 en disco, y la salida (`s_out`) queda libre de cuantización. El resultado son 3,120 bits por peso de experto de media.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada. La model card del checkpoint cuantizado no documenta el proceso de entrenamiento original, solo el de cuantización. La evaluación de fidelidad se realizó sobre `eval_tokens.u32` (SHA-256 `3756fdf1...`), con 64 × 1.023 = 65.472 posiciones predichas en cuatro dominios (código, matemáticas, chat y prosa), sin solapamiento con el conjunto de calibración, comparando contra el modelo bf16 de referencia (Gold Oracle) con KV en BF16 y KL en FP64 sobre el vocabulario completo de 262.144 tokens.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento y matemáticas: la evaluación por dominios incluye Math KL de 0,01506, lo que sugiere preservación razonable de capacidades matemáticas tras la cuantización.
- Generación de código: Code KL de 0,00575, el dominio mejor preservado del checkpoint.
- Modo híbrido DSpark: la model card menciona "DSpark hybrid" para decodificación en código y matemáticas, con mayor throughput (28,16 / 25,08 tok/s) que el modo plano.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Capacidades especiales: cuantización CVQ-v2.3 con KV INT8, FlashDecoding-NAX y prefill INT8-NAX en el motor Ciru RCS.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint está diseñado para ejecutarse en un único M5 Ultra de 512 GiB (~94 GiB de margen) o en dos M5 Ultra de 256 GiB por Thunderbolt 5 RDMA, lo que permite desplegar un MoE de escala frontera en hardware de escritorio profesional sin depender de clústeres de GPU.
- Evaluación de técnicas de cuantización vectorial: investigadores que estudien CVQ, trellis quantization o asignación adaptativa de bits por slab pueden usar este checkpoint como referencia reproducible con métricas KL por dominio publicadas.
- Generación de código en local: con Code KL de 0,00575 y decodificación híbrida DSpark a 28,16 tok/s en un solo stream, es adecuado para asistentes de programación en entornos con requisitos de privacidad y sin acceso a la nube.
- Procesamiento de documentos largos: el soporte de KV INT8 y el prefill a 1.135,7 tok/s para 4K y 1.111,3 tok/s para 16K permiten ingerir prompts extensos con TTFT de 3,61 s y 14,74 s respectivamente.
- Servicio multiusuario ligero: con 8 streams concurrentes alcanza 62,74 tok/s en modo plano y 76,83 tok/s en modo híbrido, suficiente para un pequeño equipo de desarrollo o investigación.
- Reproducción de benchmarks de fidelidad de cuantización: el conjunto `eval_tokens.u32` y las métricas KL por dominio permiten validar implementaciones alternativas de CVQ o comparar con Ergo-SiOQ y CVQ-v1/v2.1.
- Investigación sobre MoE con expertos de baja precisión: los 3,120 bits por peso de experto con mínimos por slab constituyen un caso de estudio para analizar el impacto de la precisión variable en distintas capas y dominios.

## Benchmarks y rendimiento

Evaluación de fidelidad frente al modelo bf16 de referencia (Gold Oracle), 65.472 tokens en cuatro dominios:

| Checkpoint | En disco | KL global | Top-1 | Code KL | Math KL | Chat KL | Prose KL | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CVQ-v1 (3,252 bpw · H32 VQ) | 453,74 GiB | 0,04053 | 94,90% | 0,00981 | 0,04947 | 0,01774 | 0,08509 | +3,12% |
| CVQ-v2.1 (2,972 bpw · H1024 Trellis) | 422,47 GiB | 0,02662 | 95,93% | 0,00697 | 0,01973 | 0,01259 | 0,06721 | +1,72% |
| Ergo-SiOQ (2,970 bpw · referencia externa) | 422,60 GiB | 0,02062 | 96,76% | 0,00493 | 0,01546 | — | — | — |
| CVQ-v2.3 (3,120 bpw · Slab-128 + s_out) | 417,76 GiB | 0,01743 | 96,44% | 0,00575 | 0,01506 | 0,01071 | 0,03820 | +0,80% |

Rendimiento medido en dos M5 Ultra con TP=2 sobre Thunderbolt 5 RDMA de doble carril (INT8-KV, 6 de diciembre de 2026):

| Carga de trabajo | Medición |
|---|---|
| Carga en frío por RDMA TB5 de doble carril | 49,8–52,0 s (65 shards, 1.659 tensores) |
| Decodificación, un stream, híbrido DSpark (código / matemáticas) | 28,16 / 25,08 tok/s |
| Decodificación, un stream, plano (corto / 4K / 16K ctx) | 21,55–22,20 / 21,45 / 21,01 tok/s |
| Decodificación, 8 streams concurrentes (plano / híbrido) | 62,74 / 76,83 tok/s |
| Prefill, prompt de 4K / 16K (INT8-NAX) | 1.135,7 / 1.111,3 tok/s (3,61 s / 14,74 s TTFT) |
| Auto-Fit 2× 256 GiB (SIM_WIRED=224 GiB, DSpark ON) | 217,33 / 211,30 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización y de rendimiento del motor, no de calidad absoluta del modelo.

## Requisitos de hardware

- VRAM / memoria unificada: 417,76 GiB de pesos en disco; en residente, 217,33 GiB en Rank 0 y 211,30 GiB en Rank 1 con W8 denso sin pérdida, DSpark completo y KV INT8 de 65K.
- GPU recomendadas: Apple M5 Ultra de 512 GiB (única) o dos M5 Ultra de 256 GiB unidas por Thunderbolt 5 RDMA de doble carril.
- Compatibilidad con GPU de consumo: no. El formato CVQ-v2.3 solo carga en el motor Ciru RCS sobre Apple Silicon (Metal 4.1, macOS 27.2+); no es compatible con Transformers, MLX ni llama.cpp.
- Opciones de despliegue: exclusivamente Ciru RCS (guía de configuración y descargas enlazadas en la model card). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 21–28 tok/s en un stream y 62–77 tok/s con 8 streams; TTFT de 3,61 s para 4K y 14,74 s para 16K; carga en frío de 49,8–52,0 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5 Ultra 512 - CVQ-v2.3 - Amazon Ergo 1.1T | 1,1 B nominales (445,5 B en safetensors) | no disponible | CVQ-v2.3 / Ciru RCS | Amazon Ergo Open Weight | Hugging Face (1029 descargas) |
| Ergo-SiOQ (referencia externa) | mismo modelo base | no disponible | SiOQ | no disponible | no disponible |
| CVQ-v2.1 (mismo autor) | mismo modelo base | no disponible | CVQ-v2.1 / Ciru RCS | Amazon Ergo Open Weight | Hugging Face |
| CVQ-v1 (mismo autor) | mismo modelo base | no disponible | CVQ-v1 / Ciru RCS | Amazon Ergo Open Weight | Hugging Face (en historial git) |

No se dispone de información sobre modelos alternativos de otros autores con los que comparar parámetros, contexto o rendimiento. Las alternativas documentadas son versiones previas de la misma cuantización.

## Limitaciones y advertencias

- Portabilidad muy restringida: los pesos solo cargan en Ciru RCS sobre Apple M5/M6 Silicon con Metal 4.1; no funcionan en Transformers, MLX ni llama.cpp, lo que impide su uso en infraestructura GPU convencional.
- Licencia restrictiva: la Amazon Ergo Open Weight License condiciona el uso comercial; es necesario revisar `LICENSE.md` antes de cualquier despliegue en producción.
- Idiomas no documentados: no se especifica qué lenguas cubre el modelo, lo que dificulta evaluar su idoneidad para aplicaciones multilingües.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- Sesgos: no documentados en la model card; se desconoce la composición del dataset de entrenamiento del modelo base.
- Divergencia respecto al bf16: aunque la KL global es baja (0,01743), el dominio de prosa presenta la mayor divergencia (Prose KL 0,03820) y una degradación de perplejidad de +0,80%, relevante para generación literaria o de texto largo.
- Dependencia de hardware propietario: requiere Apple M5 Ultra (o dos en RDMA) y el motor Ciru RCS, lo que limita la reproducibilidad y la migración a otros entornos.
- Tamaño del repositorio: 1.421,6 GB incluyendo historial; la descarga del conjunto de pesos es de 417,76 GiB, lo que exige almacenamiento considerable.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K publicados, por lo que la calidad absoluta del modelo no está documentada en esta ficha.
- Fecha de creación futura (2026-12-03) y actualización (2026-12-07): los metadatos del repositorio indican fechas posteriores a la redacción habitual, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Página de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guía de configuración y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
