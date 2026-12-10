# GrandTensor/Qwen4-35B-A3B-gTLLM-Mixed-BF16-FP8

## Resumen

Qwen4-35B-A3B-gTLLM-Mixed-BF16-FP8 es una versión de precisión mixta (BF16 + FP8) del modelo multimodal Qwen4-35B-A3B, desarrollada por GrandTensor. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje, publicado por Alibaba Qwen, y esta variante aplica una estrategia de cuantización selectiva guiada por sensibilidad para reducir la divergencia respecto al checkpoint BF16 original manteniendo intactas todas las capacidades multimodales.

La innovación principal reside en el mapeo de precisión: las 12 primeras capas MoE enrutadas (las más sensibles a la cuantización) y la tabla de embeddings N-gram por capa (PLE) se promueven a BF16, mientras que las 28 capas restantes permanecen en FP8 (e4m3fn). Según las mediciones del autor, esto reduce la divergencia KL frente a la referencia BF16 de 0,2891 a 0,1449 (-49,9%), a costa de un mayor consumo de VRAM (47,49 GiB en H100 frente a los ~40 GiB de la versión FP8 oficial).

El modelo está pensado para servir en GPUs NVIDIA Hopper y Blackwell de 80 GB o más (H100, H200, RTX PRO 6000, B200), con integración en vLLM y el stack propietario gTLLM del autor. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con Per-Layer N-gram Embedding (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | 35B (denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (ventana evaluada en needle-in-a-haystack) |
| Tipos de cuantizacion | Precisión mixta: BF16 para capas densas, atención, routers, expertos compartidos, visión, MTP y PLE; FP8 (e4m3fn) para capas MoE enrutadas 12..39; KV cache en nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (35 shards, 45.952 tensores), ~85 GB en checkpoint; librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE enrutadas, 256 expertos por capa, atención con indexador FP8 y una tabla de embeddings N-gram por capa (PLE) que aporta contexto léxico adicional. Incluye un codificador visual nativo (`model.visual.*`) que procesa imagen y vídeo, además de cabezas de predicción multi-token (MTP). Los parámetros totales ascienden a 56,8 mil millones, con 35B activos por token.

Esta variante no reentrena el modelo: parte de los checkpoints oficiales BF16 y FP8 de Qwen y aplica un barrido de sensibilidad por capa basado en divergencia KL, ejecutado sobre 4 GPUs H100 con sharding. El proceso leave-one-out identificó que las capas 0..11 concentran el 81,7% de la masa KL total, mientras que las capas 35..39 son entre 60 y 190 veces menos sensibles. La promoción conjunta de PLE y capas 0..11 a BF16 reduce la KL a la mitad (-49,9%), mientras que promover solo las capas sin PLE solo logra -9,0%. No se dispone de información sobre datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 65.536 tokens.
- Comprensión de imágenes y vídeo: OCR de tablas financieras, lectura de gráficos de barras, cuadrículas de color y otras tareas visuales verificadas por el autor.
- Extracción estructurada de documentos: el autor reporta 100% de fiabilidad en extracción de formularios SEC 10-K (87/87 sin fallos, 103/103 reconciliaciones exactas).
- Razonamiento matemático con modo de pensamiento desactivable (parámetro `enable_thinking`); en la suite del autor obtiene 9/9 limpios con `enable_thinking=false`.
- Generación de código (evaluada en el conjunto de calibración del autor junto a matemáticas y finanzas).
- Recuperación en contexto largo (needle-in-the-haystack) verificado a 32.612 y 61.211 tokens.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) con configuraciones MTP=1 y MTP=3.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción estructurada de documentos financieros: el modelo procesa formularios SEC 10-K y tablas contables con reconciliación exacta de rollforwards, según las pruebas del autor (103/103 exactos en 62,6 s). Adecuado por su ventana de 65K tokens y su fiabilidad en OCR de tablas.
- Análisis de informes anuales con visión: al conservar el 100% de los pesos visuales, puede leer gráficos de tendencias, cuadrículas y tablas escaneadas dentro de un mismo prompt multimodal.
- Asistencia en investigación financiera: la ventana de 65K tokens permite introducir varios documentos y hacer preguntas cruzadas con recuperación exacta verificada hasta ~61K tokens.
- Razonamiento matemático en producción: con `enable_thinking=false` ofrece respuestas limpias y formateadas, útil en pipelines que necesitan salida parseable sin cadenas de razonamiento.
- Servicio de chat multimodal de alta concurrencia: con 30,53 GiB de KV cache nvfp4 por GPU en H100 (1,94M tokens, 29,6x concurrencia a 64K), soporta despliegues con muchas sesiones simultáneas.
- Generación de código asistida: el modelo mantiene las capacidades de código del base y puede integrarse en pipelines de CI/CD mediante vLLM con la API compatible OpenAI.
- Procesamiento de vídeo e imagen en lote: el codificador visual nativo permite clasificación y descripción de contenido visual a escala, con latencias de 0,11–0,40 s por tarea en las pruebas del autor.

## Benchmarks y rendimiento

Datos medidos por el autor en 4x NVIDIA H100 80GB HBM3 con vLLM (imagen `vllm/vllm-openai:qwen4`) y gTLLM:

| Modelo | KL calib vs BF16 | KL UTP | KL visión | Suite visión (4 tareas) | Matemáticas (thinking=false) | Needle 32,6K / 61,2K | Extracción SEC Trial-100 |
|---|---:|---:|---:|---|---|---|---|
| Qwen4-35B-A3B-FP8 oficial | 0,2891 | 0,3191 | 0,1997 | 4/4 (0,06–0,37 s) | 8/9 limpios (1 truncado) | 2/2 PASS (0,84 s / 1,56 s) | 85/87 (2 fallos), 96/96 recon, 118,5 s |
| FP8 + BF16 PLE (K=0) | 0,2814 (-2,7%) | 0,3126 | 0,1131 | — | — | — | — |
| Mixto K=8 + BF16 PLE | 0,2097 (-27,5%) | 0,2316 | 0,1078 | ok (0,271 s) | — | — | — |
| Mixto K=10 + BF16 PLE | 0,1847 (-36,1%) | 0,2014 | 0,1411 | — | — | — | — |
| **Mixto K=12 + BF16 PLE (este modelo)** | **0,1449 (-49,9%)** | **0,1567 (-50,9%)** | **0,1272 (-36,3%)** | **4/4 (0,11–0,40 s)** | **9/9 limpios (100%)** | **2/2 PASS (0,93 s / 1,70 s)** | **87/87 (0 fallos), 103/103 recon, 62,6 s (1,89x)** |

Rendimiento de servicio (H100 80GB, PLE con `cpu_offload=true`):

| Configuración | KV libre nvfp4 / GPU | Decode c=1 | Decode c=32 | Decode c=128 (1 GPU) | Decode c=512 (4x H100) |
|---|---:|---:|---:|---:|---:|
| FP8 oficial (MTP=3) | 39,61 GiB (2,58M tok) | 440,7 tok/s | 3.381,5 tok/s | 4.933,0 tok/s | 19.532 tok/s |
| FP8 oficial (MTP=1, batch) | 39,61 GiB (2,58M tok) | 332,6 tok/s | 2.852,9 tok/s | 5.697,9 tok/s | 22.070,7 tok/s |
| Mixto K=12 (MTP=3) | 30,53 GiB (1,94M tok) | 431,0 tok/s (97,8%) | 3.332,5 tok/s (98,6%) | 4.232,6 tok/s (85,8%) | ~16,9k tok/s |
| Mixto K=12 (MTP=1, batch) | 30,53 GiB (1,94M tok) | 328,6 tok/s | — | — | — |

## Requisitos de hardware

- VRAM estimada: 47,49 GiB en H100 80GB con PLE descargado a CPU (UVA) o disco. El checkpoint ocupa ~85 GB en disco.
- GPU recomendadas: NVIDIA H100 80GB, H200, RTX PRO 6000, B200. El autor indica explícitamente "80 GB+ NVIDIA Hopper/Blackwell".
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB): el peso en VRAM supera los 47 GiB incluso con PLE offloaded.
- RAM de host: ~67,8 GiB de RSS por réplica con PLE en CPU; para despliegues de 4 GPUs a c=512 el autor indica >=320 GiB de RAM.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con gTLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 431 tok/s a c=1 (97,8% del FP8 oficial) y 3.332,5 tok/s a c=32 (98,6%) en H100 80GB. KV cache de 1,94M tokens por GPU, 29,6x concurrencia a 64K.
- Ahorro de VRAM: 30,53–30,62 GiB libres para KV cache nvfp4 tras cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B-gTLLM-Mixed-BF16-FP8** | 56,8B totales / 35B activos | 65.536 | Mixto BF16+FP8 | Apache 2.0 | Hugging Face (GrandTensor) | Mejor KL (-49,9%) que FP8 oficial, mayor VRAM (47,49 GiB) |
| Qwen4-35B-A3B (BF16 original) | 56,8B totales / 35B activos | 65.536 | BF16 | Apache 2.0 | Hugging Face (Qwen) | Referencia de calidad; mayor huella de VRAM |
| Qwen4-35B-A3B-FP8 oficial | 56,8B totales / 35B activos | 65.536 | FP8 | Apache 2.0 | Hugging Face (Qwen) | Menor VRAM (~40 GiB), mayor KL (0,2891) |
| Qwen4-35B-A3B-gTLLM-Mixed-BF16-FP8 (K=8) | 56,8B totales / 35B activos | 65.536 | Mixto BF16+FP8 | Apache 2.0 | Hugging Face (GrandTensor) | Punto intermedio: KL 0,2097 (-27,5%) |

## Limitaciones y advertencias

- Divergencia residual respecto a BF16: aunque la KL se reduce a la mitad, sigue siendo 0,1449, no cero. Para aplicaciones que exijan paridad exacta con el modelo original, debe usarse el checkpoint BF16.
- Mayor consumo de VRAM que la versión FP8 oficial: 47,49 GiB frente a ~40 GiB, lo que reduce el KV cache disponible de 39,61 a 30,53 GiB por GPU.
- Requiere hardware específico: solo funciona en GPUs NVIDIA Hopper/Blackwell de 80 GB o más; no es desplegable en GPUs de consumo.
- Dependencia de gTLLM: el rendimiento reportado se midió con el stack propietario gTLLM del autor, no con vLLM estándar; los números pueden no reproducirse sin él.
- PLE requiere offload a CPU o disco: la tabla de embeddings N-gram (41 GB en BF16) no cabe junto al resto del modelo en una sola GPU de 80 GB, lo que añade latencia de host y requiere ~67,8 GiB de RAM por réplica.
- Datos de benchmarks limitados: todas las cifras proceden del autor; no hay evaluaciones independientes ni resultados en MMLU, HumanEval o GSM8K estándar.
- Idiomas soportados no documentados: no se especifica cobertura multilingüe, lo que impide garantizar calidad fuera del inglés.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es un LLM y conserva los riesgos habituales.
- Sesgos: no documentados en la model card.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Compatibilidad de tool calling y agentes: no confirmada en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/GrandTensor/Qwen4-35B-A3B-gTLLM-Mixed-BF16-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio vLLM: https://github.com/vllm-project/vllm
