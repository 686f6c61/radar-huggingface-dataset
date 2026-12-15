# Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw

## Resumen

`Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw` es una cuantización EXL3 de 5,97 bits por peso (bpw) del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de arquitectura MoE (mixture of experts) con atención híbrida que combina módulos `GatedDeltaNet` y `QSA`. El checkpoint está empaquetado para la librería ExLlamaV3 (versión 1.7.4 o superior) y se ha optimizado específicamente para ejecutarse en una única NVIDIA DGX Spark (GB10, SM121, memoria unificada de 128 GB) con una ventana de contexto híbrida de 1.048.576 tokens (1M).

El trabajo lo firma el usuario Avifenesh y utiliza la herramienta propia `drinkme` para la cuantización. El objetivo declarado es ofrecer una pérdida de calidad mínima frente al modelo en BF16 (perplejidad de asistente 1,2763 idéntica a cuatro decimales) mientras se mantiene el peso total en unos 28 GiB de VRAM más una tabla PLE de 20,80 GB residente en CPU. Incluye un borrador especulativo MTP de 6 bits (`mtp6.safetensors`) para acelerar la decodificación.

La relevancia actual radica en que demuestra que un modelo MoE de ~35B parámetros totales puede servirse con contexto de 1M tokens en hardware de escritorio o en un nodo DGX Spark, con velocidades de 45-53 tok/s en decodificación plana y 57-67 tok/s con decodificación especulativa, superando a `vLLM FP8` en el mismo nodo GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida `GatedDeltaNet` + `QSA` (40 capas, 256 expertos enrutados por capa) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (A3B, según el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) en configuración híbrida KV; 64K-256K en configuraciones con menos VRAM |
| Tipos de cuantizacion | EXL3 2D Staircase a 5,9667 bpw en expertos enrutados; `K=8.0` en atención `GatedDeltaNet`/`QSA`, `shared_experts` y `lm_head`; PLE a 20,80 GB `ng8`; MTP drafter a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 40 capas y 256 expertos enrutados por capa, con 3B parámetros activos sobre 35B totales. La atención es híbrida: combina módulos `GatedDeltaNet` (atención lineal con estado recurrente) y `QSA` en la capa final (`L39`). Incluye además módulos `shared_expert` en las 40 capas y una tabla PLE (probablemente "Per-Layer Embeddings") de 20,80 GB en cuantización `ng8`.

La cuantización se realizó con la herramienta `drinkme` (repositorio `github.com/avifenesh/drinkme`) usando 294.912 tokens de calibración limpios, combinando texto multi-dominio no aleatorio con conversaciones `Qwen4` disjuntas. La asignación de bits es escalonada por capas: `(6.0, 7.0)` (6,333 bpw) en `L00-L09`, `(6.0, 6.0)` (6,000 bpw) en `L10-L31` y `L39`, y `(5.0, 6.0)` (5,333 bpw) en las capas de cola `L32-L38`, manteniendo `K_down >= 6.0` en todas las capas. Se aplicó `Schur-Kronecker Two-Sided ldlq_2hess`, `SwiGLU-GPTAQ` y refit de escala `w2` con Hessiana cruzada a los 10.240 expertos SwiGLU enrutados y a los 40 módulos `shared_expert`.

La decisión de asignar `(6.0, 7.0)` a las primeras capas se basó en mediciones de MSE de SwiGLU en la capa 12: `(6.0, 7.0)` reduce el MSE un 41,8% frente a `(6.0, 6.0)` (0,000316 vs 0,000543) por solo +0,333 bpw adicionales. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés y multilingüe (evaluado en el dominio `multilingual` del panel de evaluación, aunque los idiomas exactos no están listados).
- Razonamiento de múltiples pasos y modo agéntico (evaluado en el dominio `agentic`).
- Generación de código (evaluado en el dominio `software`).
- Salida estructurada (evaluado en el dominio `structured`, típico de JSON/XML/tool calling).
- Contexto largo de hasta 1M tokens en configuración híbrida KV, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante borrador MTP de 6 bits incluido (`mtp6.safetensors`).
- Arquitectura MoE con 3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Capacidades de visión, audio o tool calling nativo: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente con contexto largo**: el modelo puede gestionar conversaciones multi-turno de hasta 1M tokens, lo que permite mantener el historial completo de un cliente con múltiples interacciones previas sin truncar. Adecuado por su ventana de contexto y su evaluación en el dominio `structured` (97,60% top-1).
- **Generación de código en producción**: con 97,67% de top-1 en el dominio `software`, el modelo es apto para asistencia de código en IDE, revisión de pull requests y generación de tests. Su bajo KLD (0,00871 en `software`) indica fidelidad alta frente al BF16.
- **Agentes autónomos y razonamiento multi-paso**: el dominio `agentic` obtiene 97,23% top-1 y KLD 0,01434, lo que lo hace viable para pipelines de agentes que requieren planificación, uso de herramientas y ejecución de tareas encadenadas.
- **Procesamiento de documentos extensos**: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, sin necesidad de chunking agresivo.
- **Despliegue en hardware de escritorio o nodo único**: con 28 GiB de VRAM más 20,80 GB de PLE en RAM, cabe en una RTX 5090 de 32 GB (con la variante `EXL3-32GB`) o en una DGX Spark de 128 GB UMA, lo que facilita entornos de desarrollo locales sin clúster.
- **Servicio de inferencia de baja latencia con decodificación especulativa**: el borrador MTP-6 permite alcanzar 66,79 tok/s en prosa en un GB10, adecuado para aplicaciones interactivas donde la latencia percibida es crítica.
- **Evaluación comparativa de cuantizaciones**: el checkpoint sirve como referencia para investigadores que comparan métodos de cuantización EXL3 frente a FP8 o BF16 en modelos MoE.

## Benchmarks y rendimiento

Los datos disponibles provienen del panel de evaluación del autor sobre 49.749 posiciones de asistente no vistas (120 conversaciones en 5 dominios), con caché KV de 64K, comparando frente a logprobs de referencia del modelo BF16 (PPL 1,2763).

| Checkpoint | VRAM GPU (+64K KV) | KLD medio ↓ | p99 KLD ↓ | Top-1 ↑ | PPL asistente ↓ | software KLD / Top-1 | agentic KLD / Top-1 | prose KLD / Top-1 | structured KLD / Top-1 | multilingual KLD / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw (5,97 bpw)** | **28,013 GiB** | **0,01668** | **0,2773** | **96,87%** | **1,2763** | **0,00871 / 97,67%** | **0,01434 / 97,23%** | **0,01983 / 96,14%** | **0,01629 / 97,60%** | **0,02867 / 95,35%** |
| turboderp/Qwen4-35B-A3B-exl3 (6,08bpw_h6_ng8) | 28,019 GiB | 0,01730 | 0,2847 | 96,85% | 1,2757 | 0,00888 / 97,56% | 0,01552 / 97,05% | 0,02048 / 96,28% | 0,01720 / 97,73% | 0,02894 / 95,39% |
| Avifenesh/Qwen4-35B-A3B-EXL3-32GB (5,45 bpw) | 26,013 GiB | 0,01835 | 0,3001 | 96,81% | 1,2775 | 0,01034 / 97,54% | 0,01481 / 97,18% | 0,02236 / 95,90% | 0,01674 / 97,53% | 0,03221 / 95,61% |
| turboderp/Qwen4-35B-A3B-exl3 (5,13bpw_h6_ng8) | 24,265 GiB | 0,02193 | 0,3602 | 96,41% | 1,2798 | 0,01199 / 97,30% | 0,01855 / 96,57% | 0,02734 / 95,47% | 0,01912 / 97,27% | 0,03792 / 95,17% |

Rendimiento en vivo en 1× DGX Spark (GB10, SM121, ExLlamaV3 1.7.4):

| Configuración | Carga en frío | CUDA Alloc | MemAvailable libre | code | prose | structured |
|---|---:|---:|---:|---:|---:|---:|
| Decodificación plana (KV 1M + PLE 20,8 GB) | 5,81 s | 49,56 GiB | 63,89 GiB | 45,82 tok/s | 52,77 tok/s | 52,93 tok/s |
| Con MTP-6 especulativo (KV 256K) | — | — | 78,28 GiB | 66,16 tok/s | 66,79 tok/s | 57,39 tok/s |
| Referencia: vLLM Qwen4-35B-A3B-FP8 plano / MTP-3 | — | — | — | 30,39 / 44,68 | 30,43 / 34,17 | 30,36 / 43,21 |

## Requisitos de hardware

- **VRAM para inferencia**: 28,013 GiB en GPU con caché KV de 64K, más 20,80 GB de tabla PLE residente en RAM de host (o UMA en DGX Spark). Con caché KV de 1M en DGX Spark, la asignación CUDA total es de 49,56 GiB.
- **GPU recomendadas**: NVIDIA DGX Spark (GB10, 128 GB UMA) como objetivo principal; GPUs de estación de trabajo con 32-48 GB+ (RTX 5090, A6000, RTX PRO) junto con 48+ GB de RAM de host.
- **¿Cabe en consumer GPU?**: en RTX 5090 de 32 GB, solo con la variante `Avifenesh/Qwen4-35B-A3B-EXL3-32GB` (26,013 GiB, 5,45 bpw). En RTX 4090 de 24 GB, solo con `Avifenesh/Qwen4-35B-A3B-EXL3-24GB`. La variante de 6,0 bpw no cabe holgadamente en 24 GB.
- **Opciones de despliegue**: ExLlamaV3 (>= 1.7.4) es la librería nativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto. La comparativa con vLLM FP8 se ofrece como referencia de rendimiento, no como opción de despliegue del checkpoint EXL3.
- **Latencia y throughput**: en DGX Spark, 45,8-52,9 tok/s en decodificación plana y 57,4-66,8 tok/s con MTP-6 especulativo. Carga en frío de 5,81 s con KV de 1M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | VRAM (+64K KV) | KLD medio | Top-1 | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw** | 35B totales / 3B activos | 1M | apache-2.0 | 28,013 GiB | 0,01668 | 96,87% | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 (6,08bpw_h6_ng8) | 35B / 3B | 1M | apache-2.0 (heredada) | 28,019 GiB | 0,01730 | 96,85% | Hugging Face |
| Avifenesh/Qwen4-35B-A3B-EXL3-32GB | 35B / 3B | 1M | apache-2.0 | 26,013 GiB | 0,01835 | 96,81% | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 (5,13bpw_h6_ng8) | 35B / 3B | 1M | apache-2.0 (heredada) | 24,265 GiB | 0,02193 | 96,41% | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | 1M | apache-2.0 | no disponible | referencia (PPL 1,2763) | referencia | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se proporcionan datos de modelos de otros fabricantes con arquitectura o tamaño equivalentes.

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: la información de Hugging Face advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- **Dependencia de ExLlamaV3**: el checkpoint requiere ExLlamaV3 >= 1.7.4; no es compatible con llama.cpp, Ollama ni vLLM en su formato actual.
- **PLE en RAM de host**: en GPUs discretas sin memoria unificada, la tabla PLE de 20,80 GB debe residir en RAM de host, lo que exige 48+ GB de RAM y añade latencia por transferencias PCIe.
- **Contexto reducido en GPUs de 24-32 GB**: para caber en RTX 4090 o RTX 5090 hay que usar variantes específicas (`EXL3-24GB`, `EXL3-32GB`) con menor bpw y, en el caso de 32 GB con compositor de escritorio, limitar el KV a 128K.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación ni de seguridad en la información disponible.
- **Idiomas no especificados**: la model card no lista los idiomas soportados; el dominio `multilingual` del panel de evaluación obtiene el KLD más alto (0,02867) y el top-1 más bajo (95,35%), lo que sugiere mayor degradación en lenguas distintas del inglés.
- **Licencia**: apache-2.0, permisiva para uso comercial, pero heredada del modelo base; conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B`.
- **Sesgos**: no se ha publicado información sobre sesgos del modelo base ni de la cuantización.
- **Calibración específica**: la cuantización se calibró con 294.912 tokens y un panel de evaluación propio del autor; los resultados pueden no generalizar a dominios distintos de los cinco evaluados.
- **Repositorio con 0 descargas y 0 likes**: el checkpoint es reciente (creado el 15 de diciembre de 2026) y no tiene validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para 32 GB: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-32GB
- Variante para 24 GB: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Checkpoint de referencia turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Herramienta de cuantización drinkme: https://github.com/avifenesh/drinkme
- Librería ExLlamaV3: https://github.com/turboderp-org/exllamav3
