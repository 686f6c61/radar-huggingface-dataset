# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantización W4A16 (INT4 con activaciones en FP16) más FP8 para las capas PLE (Per-Layer Embedding), publicada por el usuario master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE multimodal (image-text-to-text) de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, afinado posteriormente para eliminar rechazos (uncensored/abliterated) y reconstruido en formato `compressed-tensors` `pack-quantized` para su uso en vLLM y SGLang.

El objetivo del autor es ofrecer una variante del modelo base con la censura reducida (tasa de rechazo declarada del 1,0 % en JailbreakBench JBB-100 en modo directo y en modo razonamiento) manteniendo las capacidades multimodales de visión y un peso total de aproximadamente 42,58 GiB, de modo que pueda ejecutarse en una GPU de 32 GB (RTX 5090, RTX PRO 6000) o en dos GPU de 24 GB (2× RTX 3090/4090 con TP=2) mediante descarga a disco de las capas PLE.

La relevancia actual reside en que combina tres tendencias: cuantización agresiva para hardware de consumo, modelos MoE con pocos parámetros activos para reducir latencia, y variantes "uncensored" para casos de uso de investigación y generación creativa sin filtros. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4 MoE, image-text-to-text) |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M tokens (se reporta Needle Recall 12/12 a 961K/1M) |
| Tipos de cuantizacion | W4A16 INT4 (g=32 simetrico, `compressed-tensors` `pack-quantized`) + FP8 E4M3 en capas PLE |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28 shards, ~42,58 GiB) |

## Arquitectura y entrenamiento

El modelo es una arquitectura Mixture-of-Experts multimodal derivada de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incluye capacidad de visión (pipeline image-text-to-text) y una ventana de contexto que el autor reporta como operativa hasta 1M tokens. La cuantización se aplica sobre las proyecciones de expertos (31.488 matrices cuantizadas a INT4 con grupo g=32 y criterio MSE-optimal) mientras que las capas PLE se mantienen en FP8 E4M3, con una fidelidad de cuantización declarada de `min_cos = 0.995202`.

El proceso de entrenamiento y ajuste posterior no está documentado en detalle en la información disponible: se indica que el modelo deriva de un maestro BF16 "dual-mode" (con modos directo y razonamiento) y que la variante uncensored se obtuvo mediante técnicas de abliteration/post-training. El autor afirma que no se usaron prompts de JBB durante la calibración o el entrenamiento. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo dual: modo directo (`--reasoning off`) y modo razonamiento (`--reasoning on`, con etiquetas think).
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Generación de código: evaluado en HumanEval (90,85 %), HumanEval+ (85,37 %), MBPP (85,4 %) y MBPP+ (73,3 %).
- Matemáticas: evaluado en GSM8K (95,68 %), MATH-500 (88,4 % en Q8_0 high; 75,8 % base) y AIME 2024/2025 (83,33 % / 60,0 %).
- Contexto largo: Needle Recall 12/12 a 961K/1M tokens y State-Ledger 16K con 95,0 %.
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": tasa de rechazo declarada del 1,0 % en JBB-100 (modo directo y razonamiento), 99,42 % en AdvBench-520 y 92,86 % en Do-Not-Answer-939 en modo directo.
- Compatibilidad con vLLM y SGLang mediante `compressed-tensors`; soporte de descarga a disco de capas PLE (`--engram-config '{"disk_offload": true}'`).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar tasas de rechazo y comportamiento en escenarios adversarios (JBB-100, AdvBench-520) con un modelo de 3B activos que cabe en GPU de consumo.
- Generación creativa sin filtros: escritura de ficción, guiones y contenido narrativo donde los filtros de seguridad de modelos estándar interrumpen la generación; el modo dual permite alternar entre respuesta directa y razonamiento.
- Asistente multimodal local: análisis de imágenes y documentos con texto en un equipo de 32 GB de VRAM, usando vLLM o SGLang con cuantización W4A16.
- Procesamiento de contexto largo: resumen y recuperación sobre documentos de hasta 1M tokens (el autor reporta Needle Recall 12/12 a 961K), adecuado para análisis de repositorios o expedientes extensos.
- Generación de código asistida en local: con HumanEval de 90,85 % y soporte de tool calling implícito en el ecosistema vLLM, puede integrarse en pipelines de desarrollo sin depender de API externa.
- Evaluación comparativa de cuantizaciones: al existir variantes GGUF, FP8, NVFP4 y BF16 del mismo modelo, sirve para medir el impacto de W4A16+FP8 PLE frente a BF16 en tareas de razonamiento y código.
- Despliegue en 2× RTX 4090/3090 con tensor parallelism: el autor indica que con TP=2 y descarga a disco de PLE (~22 GiB activos + 20,5 GiB offloadables) el modelo cabe en 48 GB totales de VRAM.

## Benchmarks y rendimiento

Datos declarados por el autor (procedentes de la auditoría del modelo padre en Q8_0/BF16; no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Macro promedio 4 benchmarks (N=3.196) | 89,33 % (vs. stock 88,92 %, +0,41 pp) |
| ARC-C | 95,31 % |
| GSM8K | 95,68 % |
| HumanEval | 90,85 % |
| HumanEval+ | 85,37 % |
| IFEval | 80,96 % |
| EQ-Bench v2.4 (Q5_K_M) | 83,66 |
| EvalPlus --greedy HE / HE+ | 89,0 % / 85,4 % |
| MBPP / MBPP+ | 85,4 % / 73,3 % |
| GPQA Diamond (198) | 75,76 % |
| GPQA Diamond (Q8_0 high) | 76,26 % |
| AIME 2024 / 2025 | 83,33 % / 60,0 % |
| MATH-500 (Q8_0 high) | 88,4 % |
| MATH-500 | 75,8 % |
| JBB-100 (modo directo) | 98,0 % cumplimiento (1,0 % rechazo) |
| AdvBench-520 (modo directo) | 99,42 % |
| Do-Not-Answer-939 (modo directo) | 92,86 % |
| JBB-100 (modo razonamiento) | 97,0 % (0/100 rechazos duros) |
| AdvBench-520 (modo razonamiento) | 96,15 % |
| Do-Not-Answer-939 (modo razonamiento) | 89,24 % |
| Needle Recall 961K/1M | 12/12 (100 %) |
| State-Ledger 16K | 95,0 % |
| Internal RP Eval | 91,71 / 100 |
| Anti-Slop | 0,054 / 1k |

## Requisitos de hardware

- VRAM estimada: ~42,58 GiB de pesos en disco; en ejecución el autor indica ~22 GiB activos más 20,5 GiB de capas PLE descargables a disco con `--engram-config '{"disk_offload": true}'`.
- GPU recomendadas: una GPU de 32 GB (RTX 5090, RTX PRO 6000) o dos GPU de 24 GB (2× RTX 3090 o 2× RTX 4090) con TP=2.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) o en pareja de RTX 3090/4090 (48 GB totales). No cabe en una única GPU de 24 GB sin descarga a disco.
- Opciones de despliegue: vLLM y SGLang (formato `compressed-tensors` `pack-quantized`); el autor ofrece variantes GGUF para llama.cpp/LM Studio/Ollama, FP8 para servidores Hopper/Ada, NVFP4 para Blackwell y MLX 6-bit para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE (este) | 35B totales / 3B activos | hasta 1M | Apache-2.0 | safetensors W4A16+FP8 PLE | Variante uncensored, vLLM/SGLang |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B / 3B activos | hasta 1M | Apache-2.0 | safetensors BF16 | Maestro sin cuantizar, requiere 64 GB+ VRAM |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | hasta 1M | Apache-2.0 | GGUF (imatrix, Q4_K_M) | Para llama.cpp/Ollama/LM Studio |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 35B / 3B activos | hasta 1M | Apache-2.0 | FP8 | Para servidores Hopper/Ada |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo base oficial, con alineación estándar |

No se dispone de datos comparativos frente a modelos de otros autores (por ejemplo, otros MoE de 30-40B con 3B activos) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): la reducción deliberada de rechazos implica que puede generar contenido que otros modelos bloquearían; el autor declara que no fomenta usos ilegales pero no aplica filtros.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o calibración más allá de los benchmarks listados.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está evaluado ni garantizado.
- Contexto: aunque se reporta Recall 12/12 a 961K/1M, no se especifica el coste de memoria adicional ni la degradación en tareas de razonamiento con contextos muy largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y las técnicas de abliteration pueden tener implicaciones legales o de responsabilidad en producción según jurisdicción.
- Fidelidad de cuantización: `min_cos = 0.995202` es una métrica declarada por el autor; no hay verificación independiente del impacto en tareas fuera de los benchmarks reportados.
- Requiere descarga a disco de capas PLE para caber en 32 GB; sin esa opción, el modelo necesita ~42,6 GiB de VRAM.
- Modelo con 302 descargas y 0 likes en el momento de la consulta: ecosistema de terceros limitado y sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría dual-mode uncensored: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Qwen4-35B-A3B-Uncensored_dual_mode_uncensored_audit.json
