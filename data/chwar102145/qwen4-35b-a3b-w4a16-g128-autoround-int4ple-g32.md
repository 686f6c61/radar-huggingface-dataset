# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32

## Resumen

Este repositorio contiene una cuantización INT4 calibrada del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario chwar102145 (no por el equipo oficial de Qwen). Se trata de una variante W4A16 con `group_size=128` generada mediante Intel AutoRound, que además repaqueta la tabla de Per-Layer N-gram Embedding (PLE) de 20,48B parámetros en un formato asimétrico INT4 con `group_size=32`. El resultado ocupa 35,21 GiB en disco, frente a los 105,84 GiB del modelo base en BF16, lo que supone una compresión de 3,01x.

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal (texto e imagen) con aproximadamente 35B parámetros totales y 3B activos por token, que incorpora innovaciones arquitectónicas como Gated DeltaNet, atención QSA con indexador, Multi-Token Prediction (MTP) y Hyper-Connections de cuatro ramas. Esta cuantización preserva bit a bit (SHA-256 idéntico a BF16) los tensores de MTP, visión, Gated DeltaNet, QSA, routers MoE, expertos compartidos y Hyper-Connections, cuantizando únicamente las capas lineales y la tabla PLE.

La relevancia de esta ficha radica en que es un ejemplo de cuantización agresiva con evaluación rigurosa publicada: el autor reporta una auditoría de 28.876 filas con tres jueces LLM independientes y un acuerdo inter-juez (kappa de Cohen) de 0,931-0,947, mostrando una degradación media de solo 0,05 puntos porcentuales frente al modelo BF16 en un conjunto de 6.020 tareas. No obstante, requiere un loader personalizado y parches de SGLang, por lo que no es un checkpoint plug-and-play.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con Gated DeltaNet, atención QSA + indexador, MTP y Hyper-Connections de 4 ramas |
| Parametros totales | 56,82B lógicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B visión); 28,92B según safetensors empaquetados |
| Parametros activos | Aproximadamente 3B por token (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 simétrico INT4 `group_size=128` (AutoRound/GPTQ) para pesos lineales; INT4 asimétrico `group_size=32` (5,00 bits efectivos, 80 B/fila) para la tabla PLE; MTP, visión y componentes estructurales en BF16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards para PLE + shards principales), con loader personalizado `qwen4_exp_int4_ple.py` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos híbridos: capas Gated DeltaNet (270 tensores), atención QSA con indexador (90 tensores), routers MoE (40 tensores), expertos compartidos (160 tensores) y Hyper-Connections de cuatro ramas (323 tensores). Incluye además un módulo de visión (333 tensores) y Multi-Token Prediction (797 tensores). Esta cuantización no reentrena el modelo: parte de los pesos BF16 publicados por Qwen y aplica calibración AutoRound sobre las capas lineales, manteniendo intactos y verificados por SHA-256 los componentes estructurales y multimodales.

La innovación técnica principal es el repaqueteado de la tabla PLE de 20,48B parámetros en un formato `int4_asym_g32` de 80 bytes por fila (dos nibbles INT4 más escala FP16 y mínimo por cada 128 elementos), distribuido en 128 shards lógicos de 1.250.028 filas. Para poder cargarlo se incluye un kernel Triton fusionado de dequantización y gather (`num_warps=1`, 23,6 µs en prefill con L2 caliente, sin LUT, compatible con XPUGraph/CUDAGraph). El autor no detalla la composición del dataset de calibración ni si hubo etapas de RLHF o DPO adicionales; esos datos corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto multilingüe con razonamiento y matemáticas (el autor reporta 98,00% en MATH-500 con esta cuantización).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), gracias a los tensores de visión preservados en BF16.
- Razonamiento multi-paso con modo thinking activable (evaluado en GPQA Diamond con Thinking ON).
- Generación de código (evaluado en MBPP+ sin errores de parser reportados).
- Recuperación de entidades de cola larga (evaluado en PopQA estratificado en 5 niveles).
- Capacidades multilingües evaluadas en Global-MMLU DE e IFEval en 31 tareas no inglesas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es esperable por herencia del modelo base.
- Soporte de agentes y multi-step reasoning: no confirmado explícitamente en la información disponible.

## Casos de uso

- Despliegue de inferencia multimodal en clústeres con GPUs Intel XPU: el checkpoint incluye parches para el stack Golden Stack v6 y un kernel Triton específico, lo que permite servir el modelo con SGLang sobre hardware Intel con PLE en VRAM (2,98 GiB por GPU en TP=4) o en RAM del host (11,92 GiB DDR5).
- Servicio de razonamiento matemático y científico en producción: con una degradación reportada de solo 0,05 pp frente a BF16 en 6.020 tareas y 98,00% en MATH-500, es adecuado para asistentes de resolución de problemas donde el ahorro de memoria (3,01x) compensa el coste de integración del loader.
- Análisis de documentos con imágenes: al conservar los 333 tensores de visión en BF16, puede emplearse en pipelines de extracción de información de capturas, formularios o gráficos sin pérdida de calidad visual atribuible a la cuantización.
- Recuperación de conocimiento de entidades poco frecuentes: los resultados de PopQA (48,20% global, 24,50% en entidades ultra-raras) lo hacen viable para tareas de entity linking o respuesta a preguntas sobre dominios de nicho, con la advertencia de que el rendimiento absoluto es moderado.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica un informe de evaluación (`./eval/EVAL_REPORT.md`) con auditoría multi-juez, útil como referencia metodológica para investigadores que estudien INT4 frente a BF16 en modelos MoE multimodales.
- Despliegue con memoria limitada en inferencia multi-GPU: la compresión a 35,21 GiB permite distribuir el modelo en configuraciones TP=2 o TP=4 en GPUs de menor VRAM que las necesarias para el BF16 de 105,84 GiB, con topologías DP=2xTP=2 documentadas por el autor.
- Fine-tuning o experimentación con PLE de bajo coste: el formato `int4_asym_g32` con dequantización on-the-fly reduce la huella de la tabla de embeddings, lo que facilita prototipos en entornos con RAM limitada, siempre que se acepte la dependencia del loader personalizado.

## Benchmarks y rendimiento

| Benchmark | INT4-PLE-G32 | BF16 base | Diferencia | Notas |
|---|---|---|---|---|
| Agregado 6.020 tareas | 78,02% | 78,07% | -0,05 pp (p = 0,9314) | Auditoría multi-juez, kappa 0,931-0,947 |
| MATH-500 | 98,00% | 97,60% | +0,40 pp | Tras resolver rechazos de unidades/LaTeX |
| GPQA Diamond (N=198, Thinking ON) | 71,21% | 72,73% | -1,52 pp (p = 0,6636) | Estricto `\boxed{}`, C=16, tope 12.288 |
| GPQA Diamond (post-juez) | 73,23% | 75,25% | -2,02 pp (p = 0,5034) | Tras adjudicación |
| PopQA (N=1.000 x 4) | 48,20% | 48,30% | -0,10 pp (p = 1,0000) | Estratificado en 5 niveles, C=32 |
| PopQA Tier-1 (entidades ultra-raras, N=200) | 24,50% | 24,00% | +0,50 pp (p = 1,00) | `s_pop < 100` |
| Global-MMLU DE | 0 errores de parser | 0 errores de parser | — | — |
| MBPP+ | 0 errores de parser | 0 errores de parser | — | — |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU global, HumanEval, GSM8K) más allá de los recogidos en la tabla.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 35,21 GiB (37,81 GB) en disco; en TP=4 con PLE en VRAM, el autor reporta 2,98 GiB por GPU solo para la tabla PLE, más el peso de las capas lineales cuantizadas.
- Alternativa de memoria: PLE en RAM del host con backend pinned requiere 11,92 GiB de DDR5.
- GPUs recomendadas: el autor documenta benchmarks en hardware Intel XPU (stack Golden Stack v6, con parches de BAR2 P2P de 512 KiB); no se especifican modelos concretos de GPU NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 35,21 GiB excede la VRAM de la mayoría de GPUs consumer, aunque podría fragmentarse en configuraciones multi-GPU no documentadas.
- Opciones de despliegue: SGLang (con parche `patch_sglang_qwen4_xpu.py` y loader `qwen4_exp_int4_ple.py`); vLLM y transformers estándar no soportan `int4_asym_g32` sin overlays. Para esos runtimes existen los hermanos BF16-PLE (61,44 GiB) y FP8-PLE (42,37 GiB).
- Latencia y throughput: el kernel Triton de dequantize-and-gather reporta 23,6 µs en prefill con L2 caliente; no se publican cifras agregadas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32 | 56,82B lógicos (3B activos) | No disponible | W4A16 + INT4 asimétrico PLE | Apache 2.0 | Requiere loader y parches SGLang |
| chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound (BF16-PLE) | 56,82B lógicos (3B activos) | No disponible | W4A16 con PLE en BF16 (61,44 GiB) | Apache 2.0 | Compatible con vLLM/transformers estándar |
| chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE | 56,82B lógicos (3B activos) | No disponible | W4A16 con PLE en FP8 (42,37 GiB) | Apache 2.0 | Compatible con vLLM/transformers estándar |
| Qwen/Qwen4-35B-A3B (base) | 56,82B lógicos (3B activos) | No disponible | BF16 (105,84 GiB) | Apache 2.0 | Estándar |

No se dispone de datos de benchmarks de los modelos hermanos ni del base en la información proporcionada, por lo que la comparación de rendimiento se limita a la tabla de la sección anterior.

## Limitaciones y advertencias

- Requiere un loader personalizado (`qwen4_exp_int4_ple.py`) y un parche de SGLang (`patch_sglang_qwen4_xpu.py`); stock vLLM, stock SGLang y transformers fallan al cargar los shards PLE con `int4_asym_g32`.
- El soporte está orientado a Intel XPU; no se documenta compatibilidad con GPUs NVIDIA más allá de la mención a CUDAGraph en el kernel.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo elimina y los benchmarks de PopQA muestran un rendimiento absoluto moderado (48,20%), especialmente en entidades ultra-raras (24,50%).
- Fugas de tokens en otros idiomas: el autor reporta entre 0,23% y 0,30% de bleeds concentrados en las 31 tareas IFEval no inglesas con Thinking OFF, presentes también en BF16 (13/31 frente a 16/31, p = 0,549 no significativo).
- GPQA Diamond muestra una caída de 1,52-2,02 pp frente a BF16, aunque no estadísticamente significativa con las muestras evaluadas (N=198); el rendimiento en razonamiento científico de nicho puede degradarse en casos límite.
- La licencia Apache 2.0 permite uso comercial, pero la integración del loader personalizado y los parches añade coste de mantenimiento y riesgo de incompatibilidad con futuras versiones de SGLang.
- El recuento de parámetros del badge de Hugging Face (28,92B) difiere del lógico (56,82B) por el empaquetado de pesos; no debe interpretarse como un modelo más pequeño.
- No se especifican la longitud de contexto, el dataset de calibración ni los detalles de entrenamiento del modelo base en la información disponible, lo que limita la evaluación de riesgos de sesgo y de rendimiento en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano BF16-PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Hermano FP8-PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Estudio y benchmarks del autor: https://xencorenexus.com/guides/qwen4-35b-a3b-int4-ple-g32-study-b70
- Benchmarks del autor: https://xencorenexus.com/benchmarks
