# catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF es una cuantización GGUF de precisión mixta del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario independiente `catplusplus`. El modelo base es un transformer MoE de gran escala (763.200 millones de parámetros totales según la model card) con atención MLA, expertos enrutados (40 capas × 384 expertos, k=6), tablas N-gram Engram y un codificador de visión nativo. La cuantización AxiomQuant emplea una asignación de precisión por capa certificada formalmente con un solver MCKP en Lean 4, orientada a ejecutar el modelo en 256 GB de memoria unificada (MacBook Pro M4 Max de 128 GB más Jetson AGX Thor de 128 GB conectados por Thunderbolt 5).

El paquete resultante ocupa 186,53 GiB de pesos activos, mantiene la tabla Engram BF16 de 366,22 GiB en streaming desde NVMe sin VRAM fijada y añade un drafter especulativo MTP DSpark de 3 capas (7,4 GiB) y un LoRA opcional de mitigación de rechazos de 5,3 MiB. Es relevante porque demuestra inferencia de un MoE fronterizo de más de 700B en hardware doméstico, con decodificación especulativa sin pérdida y contexto unificado de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, `mHC×4`, expertos compartidos, routers, tablas N-gram Engram y codificador de visión nativo |
| Parametros totales | 763,2B (según la model card) |
| Parametros activos | No disponible (k=6 expertos enrutados sobre 384 por capa, 40 capas) |
| Longitud de contexto | 256K (contexto unificado, según la model card) |
| Tipos de cuantizacion | GGUF mixto: Q8_0/Q5_K en el spine, MXFP4/IQ3_S/Q2_K/IQ2_S en expertos enrutados, BF16 en Engram y visión, Q8_0 + MXFP4 en el drafter MTP, LoRA F16 opcional |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), más `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763,2B parámetros totales con atención multi-cabeza latente (MLA), 40 capas con 384 expertos enrutados cada una y k=6 expertos activos por token. El spine (atención, routers, expertos compartidos, embeddings y lm_head) suma 8,30B parámetros; los expertos enrutados suman 543,58B; las tablas N-gram Engram (capas 1 y 14, 768M × 256) aportan 196,61B; el codificador de visión nativo suma 0,485B. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La cuantización AxiomQuant aplica una asignación de precisión mixta por capa resuelta mediante programación dinámica MCKP con pruebas formales en Lean 4 y 140 sondas empíricas. Los expertos enrutados conservan todos los 384/384: 6 en MXFP4 sin pérdida, 7 en IQ3_S, 3 en Q2_K y 24 en IQ2_S. La tabla Engram se mantiene en BF16 íntegro (366,22 GiB en disco) con streaming perezoso desde NVMe (`--lazy-mode on`) y 0 GiB fijados en VRAM. El drafter especulativo DSpark MTP de 3 capas (14,23B parámetros, 128 expertos, k=3) usa spine Q8_0 y expertos MXFP4 sin pérdida, con 17,34 tok/s y +3,52% de mejora frente a IQ3_S según el autor. El LoRA DERISKED (r=8, `attn.wo_b` capas 14-39, 5,3 MiB) está desactivado por defecto.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código y tareas de programación.
- Entrada multimodal imagen-texto mediante el proyector de visión nativo (`--mmproj`, 928 MiB, BF16 sin pérdida), con OCR y razonamiento visual.
- Decodificación especulativa nativa sin pérdida mediante el drafter DSpark MTP.
- Contexto largo de 256K tokens en modo unificado.
- Modo de razonamiento con ajustes de muestreo anti-sobrepensamiento incluidos por el autor.
- Capacidad de mitigación opcional de rechazos mediante el LoRA DERISKED (activación por petición).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programación local con contexto de 256K: el modelo puede cargar repositorios completos o grandes volúmenes de código en una sola ventana y generar parches o refactorizaciones sin fragmentar el contexto.
- Análisis de documentos extensos con OCR: el proyector de visión BF16 permite extraer texto de capturas, PDF escaneados o diagramas y razonar sobre ellos en la misma conversación.
- Investigación y razonamiento de larga duración: el modo de razonamiento con ajustes anti-sobrepensamiento y el contexto de 256K lo hacen adecuado para tareas de análisis que requieren múltiples pasos encadenados.
- Despliegue en hardware doméstico de gama alta: con 186,53 GiB de pesos activos y streaming NVMe de Engram, cabe en un clúster de 256 GB de memoria unificada (M4 Max 128 GB + Jetson Thor 128 GB) sin racks de datacenter.
- Generación de código en pipelines locales de CI: la decodificación especulativa DSpark (17,34 tok/s) y el prefill a 162,7 tok/s con `-b 2048 -ub 2048` permiten integrarlo en flujos de verificación de código en máquina local.
- Evaluación de cuantizaciones y reproducibilidad científica: el repositorio incluye pruebas Lean 4, scripts de calibración, sondas empíricas y recetas, útil para investigadores que estudian asignación de precisión por capa en MoE.
- Chat multimodal conversacional con privacidad: al ejecutarse íntegramente en local, permite conversaciones con imágenes sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento aportados por el autor son:

| Metrica | Valor |
|---|---|
| Teacher KLD (held-out estricto) | 0,08100 (frente a 0,08952 de la build 1017) |
| Pesos activos | 186,53 GiB (5,79 GiB menos que la build anterior) |
| Prefill (`-b 2048 -ub 2048`, contexto 256K) | 162,7 tok/s |
| Decodificación especulativa DSpark MTP | 17,34 tok/s (+3,52% frente a IQ3_S, 1,66 ms menos de latencia por paso en Blackwell) |
| Sondas empíricas | 140 |

## Requisitos de hardware

- VRAM/RAM estimada: 186,53 GiB de pesos activos más ~8,7 GiB de spine, 7,4 GiB del drafter MTP y 0,9 GiB del proyector de visión; la tabla Engram BF16 (366,22 GiB) se sirve en streaming desde NVMe con 0 GiB fijados.
- Hardware de referencia del autor: MacBook Pro M4 Max de 128 GB (546 GB/s) más Jetson AGX Thor de 128 GB (273 GB/s), unidos por Thunderbolt 5 (Sonnet Echo 21 SuperDock) con enlace 10Gbase-T (MTU 9000, 0,18 ms RTT) y NVMe M.2 de 2 TB para caché de shards RPC.
- GPU recomendadas: no disponible; el autor menciona mejoras de latencia en Blackwell para el drafter DSpark.
- Cabe en GPU consumer: no en una sola; requiere 256 GB de memoria unificada distribuida o GPUs de datacenter con esa capacidad agregada.
- Opciones de despliegue: llama.cpp (librería declarada), con soporte de clúster RPC (`rpc-cluster`), `--lazy-mode on` para Engram y `--mmproj` para visión.
- Latencia y throughput: prefill de 162,7 tok/s y decodificación de 17,34 tok/s en el clúster de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB (este) | 763,2B totales | 256K | KLD 0,08100; 17,34 tok/s decodificación | MIT | GGUF en HF |
| DeepSeek-V4.1-Flash-BestQuant-256GB (build 1017, mismo autor) | 763,2B totales | 256K | KLD 0,08952; pesos activos 192,32 GiB | MIT | GGUF en HF |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B totales | No disponible | No disponible | No disponible | Checkpoint base en HF |
| GLM-5.3-Flash-AxiomQuant-128GB (mismo autor) | No disponible | No disponible | No disponible | No disponible | GGUF en HF |

## Limitaciones y advertencias

- La cuantización mixta agresiva (IQ2_S en 24 expertos por capa, Q2_K en 3) introduce pérdida de calidad frente al BF16 original; el autor reporta KLD de 0,08100, pero no hay evaluación en benchmarks estándar.
- El recuento de parámetros está marcado como no verificado en la información de Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La tabla Engram requiere streaming desde NVMe; sin almacenamiento rápido suficiente, el rendimiento caerá drásticamente.
- El LoRA DERISKED está desactivado por defecto y su efecto sobre la calidad no está cuantificado en benchmarks públicos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe fuera de los idiomas de entrenamiento del base.
- Licencia MIT en el repositorio de cuantización; deben verificarse las condiciones del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El modelo está orientado a hardware poco común (256 GB de memoria unificada distribuida); el despliegue en producción convencional no está documentado.
- La fecha de creación (diciembre de 2026) y el ecosistema de referencias (Jetson Thor, M4 Max, GLM-5.3) corresponden a la información proporcionada; verificar disponibilidad real de cada componente antes de planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build anterior (1017): https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF
- GLM-5.3-Flash-AxiomQuant-128GB: https://huggingface.co/catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF
- Qwen3.8-Flash-Next NVFP4: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- Drafter DSpark QAT: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-DSpark-V2-QAT-MXFP8-MLP
- Inkling-2-Nano-160K-v2: https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2
- GLM-5.3-Flash-UniqueREAP-128: https://huggingface.co/catplusplus/GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8
