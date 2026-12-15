# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantización EXL3 de 4,00 bits por peso (bpw, codebook `mul1`) del modelo oficial Qwen/Qwen4-35B-A3B (commit `849378c8db0d`), publicada por el usuario BobClawblaw. El modelo base es un transformer MoE (mixture of experts) multimodal de tipo image-text-to-text con 40 capas, 256 expertos enrutados por capa y un total de 30.720 matrices de expertos, que combina atención Gated DeltaNet, atención QSA, hyper-connections y una torre de visión de 27 capas. La cuantización está pensada para servir el modelo de forma nativa en TensorFold sobre Apple Silicon (Metal 4 NAX, macOS arm64, 64 GB o más de memoria unificada).

La versión v2 introduce tres cambios sobre la v1: calibración con Hessian reducido mediante Empirical Bayes shrinkage, un proceso de "Sponge Healing" en BF16 sobre las capas tardías (L24..L39) y el mantenimiento en BF16 sin pérdidas de la tabla PLE (N-gram) y del MTP embebido. El resultado son 19,47 GiB de pesos en GPU para el texto (frente a 105,87 GiB en BF16 original), 61,03 GiB en disco y capacidad de contexto de hasta 1.048.576 tokens con KV en BF16, además de visión, tool calling y decodificación especulativa (DFlash2 y MTP).

Es relevante ahora porque demuestra que un MoE multimodal de gran tamaño puede ejecutarse en un Mac con memoria unificada de 64 GB o más, manteniendo una fidelidad frente al BF16 original medida con KL exacta de vocabulario completo (248.320 vías) y sin degradar la aceptación de la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con Gated DeltaNet, atención QSA, hyper-connections y torre de visión de 27 capas |
| Parametros totales | 35B (según el nombre del modelo base; recuento sin verificar según la ficha de Hugging Face) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens con KV en BF16 (según la model card) |
| Tipos de cuantizacion | EXL3 4,00 bpw codebook `mul1` en expertos enrutados; backbone, visión y MTP en BF16/F32; PLE en BF16 sin pérdidas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16/F32 para backbone y PLE) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 256 expertos enrutados por capa (30.720 matrices de expertos en total, 3 matrices por experto). La arquitectura incluye Gated DeltaNet, atención QSA (dense + GQA-8 sparse FlashAttention), hyper-connections y una torre de visión de 27 capas. El checkpoint cuantizado mantiene en BF16/F32 el backbone (7,69 GiB), la visión y el MTP embebido, mientras que los expertos enrutados se comprimen a EXL3 4,00 bpw (15,16 GiB). La tabla PLE N-gram (128 shards, 38,15 GiB) se conserva en BF16 sin pérdidas y se sirve por mmap desde RAM del host, sin ocupar VRAM de GPU.

La cuantización v2 aplica calibración con Hessian reducido mediante Empirical Bayes shrinkage (`lam_mean=0.70`, `lam_eye=0.20` en `H_down`; `lam_gu_eye=0.10` en `H_gu`), lo que eleva el SQNR de `down_proj` en +1,74 dB (20,87 a 22,61 dB) y el de `gate_up_proj` en +0,29 dB (22,18 a 22,47 dB) a igual velocidad de decodificación. Además, el "Sponge Healing" entrena solo los tensores BF16 intactos de L24..L39 (324,32 M de parámetros) contra la distribución Top-64 del profesor BF16 con un anclaje L2 proximal (`2e-2`), dejando congelados L00..L23, los routers y `lm_head` para evitar la amplificación de cambios de router en capas tempranas y preservar la aceptación de DFlash2. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión de 27 capas.
- Salidas estructuradas y tool calling / function calling.
- Decodificación especulativa con DFlash2 y con MTP BF16 embebido (`--drafter mtp`).
- Contexto largo de hasta 1.048.576 tokens con KV en BF16.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Asistente local en Mac con memoria unificada: el modelo cabe en 19,47 GiB de pesos en GPU más el PLE por mmap desde RAM, lo que permite ejecutar un MoE multimodal de 35B en un equipo Apple Silicon de 64 GB o más sin GPU dedicada.
- Análisis de documentos largos con imágenes: la ventana de hasta 1.048.576 tokens con KV en BF16 permite procesar informes extensos, contratos o expedientes completos junto con capturas o diagramas en una sola pasada.
- Atención al cliente automatizada: el soporte de conversación multi-turno, tool calling y salidas estructuradas permite gestionar diálogos con integración a sistemas de ticketing y bases de conocimiento.
- Generación de código en pipelines de CI/CD: el tool calling y las salidas estructuradas facilitan integrar el modelo en flujos de revisión de código, generación de pruebas o resolución de incidencias.
- Extracción de información estructurada de facturas y formularios: la combinación de visión y salidas estructuradas permite convertir documentos escaneados en JSON validado.
- Investigación y evaluación de cuantizaciones: el checkpoint incluye métricas de KL exacta de vocabulario completo y scripts de evaluación en Metal, útil para estudiar el impacto de EXL3 4bpw frente a BF16 en tareas de código, matemáticas y wiki.
- Despliegue con decodificación especulativa: DFlash2 y MTP embebido permiten reducir la latencia en generación interactiva sobre Metal 4 NAX.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al BF16 original (KL exacta de vocabulario completo, 248.320 vías, en FP64) sobre cuatro benchmarks retenidos: `multi_2048`, `wiki_2048`, `code_1024` y `gsm8k_1024` (6.144 tokens en total, sin solapamiento de 16-gramas con los corpus de calibración o healing).

| Checkpoint | Pesos GPU | Tamano disco | AvgKL | AvgTop1 | multi_2048 | wiki_2048 | code_1024 | gsm8k_1024 | dPPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXL3 4bpw v2 healed + BF16 PLE (este repo) | 19,47 GiB | 61,03 GiB | 0,02933 | 95,04% | 0,04579 | 0,03879 | 0,01909 | 0,01367 | -0,0589 |
| EXL3 4bpw v2 shrunk + BF16 PLE (pre-heal) | 19,47 GiB | 61,03 GiB | 0,02956 | 95,07% | 0,04787 | 0,03936 | 0,01909 | 0,01191 | -0,0149 |
| EXL3 4bpw v1 + BF16 PLE | 19,47 GiB | 60,5 GiB | 0,03133 | 95,25% | 0,04798 | 0,04401 | 0,01725 | 0,01607 | +0,0184 |
| EXL3 4bpw v1 + FP8 PLE (repo v1) | 19,47 GiB | 41,91 GiB | 0,03302 | 94,67% | 0,05042 | 0,04755 | 0,01645 | 0,01764 | +0,0037 |
| EXL3 8bpw + FP8 PLE (repo 8bpw) | 34,47 GiB | 56,95 GiB | 0,01772 | 96,13% | 0,02677 | 0,01950 | 0,00897 | 0,01566 | +0,0078 |

Frente a la v1 con FP8 PLE, la v2 reduce el KL medio de los cuatro benchmarks en un 11,2% (0,03302 a 0,02933), el KL de WikiText-2 en un 18,4% (0,04755 a 0,03879) y el de GSM8K en un 22%. No se publican resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K accuracy en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,47 GiB de pesos de texto en GPU; el PLE (38,15 GiB) se sirve por mmap desde RAM del host y no consume VRAM de GPU; el KV en BF16 para contexto largo se suma aparte.
- Memoria unificada recomendada: 64 GB o más en Apple Silicon (macOS arm64), según la model card.
- GPU recomendadas: Apple Silicon con Metal 4 NAX (series M). No se indica compatibilidad con GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 64 GB o más; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`), con soporte de `--vision`, `--drafter mtp` y DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la model card menciona prefill Metal 4 NAX de 2048 filas y decodificación EXL3 `mul1` a igual velocidad que la v1, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw-v2 (este repo) | 35B totales / ~3B activos | Hasta 1.048.576 tokens | apache-2.0 | EXL3 4bpw, PLE BF16 por mmap, 19,47 GiB en GPU |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | 35B totales / ~3B activos | Hasta 1.048.576 tokens | apache-2.0 | EXL3 4bpw, PLE FP8, 41,91 GiB en disco, AvgKL 0,03302 |
| Qwen4-35B-A3B-EXL3-8bpw | 35B totales / ~3B activos | Hasta 1.048.576 tokens | apache-2.0 | EXL3 8bpw, 34,47 GiB en GPU, AvgKL 0,01772 |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales / ~3B activos | No disponible | apache-2.0 | 105,87 GiB en disco, referencia de fidelidad |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, A3B activos) procede del nombre del modelo y está marcado como no verificado en la ficha de Hugging Face.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe.
- El checkpoint está orientado a TensorFold sobre Apple Silicon Metal 4 NAX; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama u otros motores.
- La cuantización EXL3 4bpw introduce pérdida de fidelidad frente al BF16 original (AvgKL 0,02933, AvgTop1 95,04%), mayor que la del checkpoint de 8bpw (AvgKL 0,01772).
- El PLE en BF16 requiere 38,15 GiB de RAM del host accesibles por mmap; en equipos con menos de 64 GB de memoria unificada el despliegue puede no ser viable.
- El proceso de Sponge Healing solo afecta a L24..L39; el resto de capas, routers y `lm_head` permanecen congelados, lo que limita la corrección de errores en capas tempranas.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; aplican las limitaciones habituales del modelo base.
- Uso comercial permitido por la licencia apache-2.0, sin restricciones adicionales documentadas.
- Las métricas publicadas son de fidelidad frente al BF16 (KL y perplejidad), no de rendimiento en tareas estándar; no deben interpretarse como accuracy en MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio v1 (EXL3 4bpw, PLE FP8): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Repositorio 8bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Apple Silicon Metal 4 NAX: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- TensorFold (rama Metal 4 NAX): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Recibos de evaluación (run 20261208-083844-logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Logic Gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-m5/
- Ledger de métricas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
