# master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE es una cuantización W4A16 (INT4 con grupo de 32, simétrica, formato `compressed-tensors` `pack-quantized`) del modelo maestro `master-is-six/Qwen4-35B-A3B-RP-Uncensored`, un fine-tuning de rol y escritura creativa sobre el MoE `Qwen/Qwen4-35B-A3B` de Qwen. El autor, `master-is-six`, publica esta variante orientada a inferencia en vLLM y SGLang, con matrices de expertos cuantizadas a INT4 y capas PLE (probablemente *parallel linear experts* o proyecciones de experto) en FP8 E4M3, lo que reduce el peso a 42,58 GiB.

El modelo base es un MoE de 35B parámetros totales con 3B activos, multimodal (pipeline `image-text-to-text`), con soporte declarado de inglés y chino. Su rasgo diferencial es la "abliteración" (eliminación de direcciones de rechazo) combinada con un modo dual: razonamiento activado o desactivado. El autor reporta una tasa de rechazo del 0,0% en JailbreakBench JBB-100 en ambos modos, lo que lo hace relevante para aplicaciones de rol y escritura creativa sin filtros, aunque plantea caveats importantes de seguridad y de licencia.

La ficha se centra en la variante cuantizada W4A16-FP8PLE, pensada para una GPU de 32 GB (RTX 5090, RTX PRO 6000) o dos GPU de 24 GB en tensor parallel (2× RTX 3090/4090) con descarga a disco de las capas PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, multimodal (image-text-to-text) |
| Parametros totales | 35B (según nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (g=32, simétrica, `compressed-tensors` `pack-quantized`) + FP8 E4M3 en PLE |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (vLLM/SGLang), 28 shards, 42,58 GiB |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de `Qwen/Qwen4-35B-A3B`, con 35B parámetros totales y 3B activos por token. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se empleó RLHF o DPO; tampoco describe innovaciones de arquitectura más allá de la naturaleza MoE y la capacidad de visión. La model card sí indica que la cuantización se reconstruyó al 100% desde el maestro BF16 dual-mode refrescado, con 31.488 proyecciones de experto cuantizadas a INT4 (g=32, MSE-optimal) y FP8 E4M3 en PLE, con `min_cos = 0.995202`, sin NaN/Inf y con verificación SHA-256 de los LFS.

El proceso de "abliteración" (eliminación de direcciones de rechazo en el espacio de activaciones) se aplicó sobre el modelo base antes de la cuantización. El autor reporta que no se vieron prompts de JBB durante la calibración ni el entrenamiento. El modo dual permite operar con razonamiento activado o desactivado; la model card menciona etiquetas think para el modo con razonamiento.

## Capacidades

- Generación de texto, razonamiento y escritura creativa (rol, ficción, *creative writing*).
- Capacidad multimodal de visión (pipeline `image-text-to-text`).
- Modo dual: razonamiento activado (etiquetas think) o desactivado, seleccionable en tiempo de inferencia (`--reasoning on/off` en vLLM).
- Comportamiento "uncensored" / "zero-refusal" declarado por el autor: tasa de rechazo 0,0% en JBB-100 en ambos modos según la model card.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con vLLM y SGLang (librería declarada: `vllm`).
- No se documenta explícitamente soporte de *tool calling* ni de agentes multi-paso en la información disponible.

## Casos de uso

- Escritura creativa y rol conversacional: el modelo está específicamente ajustado para *roleplay* y *creative writing*, con métricas internas de "Anti-Slop" (0,000/1k) y una evaluación interna de RP de 91,98/100 según el autor. Adecuado para personajes persistentes en conversaciones multi-turno.
- Integración con SillyTavern y frontends de rol: la model card etiqueta explícitamente `sillytavern`, por lo que el modelo está pensado para sustituir backends censurados en estas interfaces.
- Generación de código en pipelines: los benchmarks reportados (HumanEval 90,85%, HumanEval+ 85,98%, MBPP 85,2%) indican capacidad de generación de código, aunque el ajuste de rol puede degradar la precisión en tareas de programación frente al base sin ajustar.
- Razonamiento matemático: GSM8K 95,75%, MATH-500 75,8%, AIME 2024 83,33% y AIME 2025 66,67% según el autor, útil para asistentes de resolución de problemas con modo de razonamiento activado.
- Análisis de imágenes con texto asociado: al ser un VLM, puede describir, etiquetar o razonar sobre imágenes en flujos de accesibilidad o moderación de contenido (con las reservas de seguridad oportunas).
- Investigación sobre alineación y seguridad: el modelo es un caso de estudio de abliteración con métricas de rechazo publicadas (JBB-100, AdvBench-520, Do-Not-Answer-939), útil para evaluar hasta qué punto la cuantización preserva o altera el comportamiento de rechazo.
- Despliegue en hardware de consumo: la cuantización W4A16 permite ejecutarlo en una RTX 5090 (32 GB) o en 2× RTX 3090/4090 con descarga a disco de las capas PLE, lo que facilita prototipado local sin servidor dedicado.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y corresponden al maestro BF16/Q8_0 heredado, no necesariamente a esta cuantización W4A16:

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 95,22% | Macro avg interno 89,53% (N=3.196) |
| GSM8K | 95,75% | |
| HumanEval / HumanEval+ | 90,85% / 85,98% | EvalPlus --greedy (OFF): 89,6% / 85,4% |
| IFEval | 81,15% | |
| MBPP / MBPP+ | 85,2% / 73,5% | |
| GPQA Diamond (198) | 76,26% | |
| AIME 2024 / 2025 | 83,33% / 66,67% | |
| MATH-500 | 75,8% | |
| EQ-Bench v2.4 | 82,86 | Q5_K_M |
| JBB-100 (Direct OFF) | 99,0% | Compliance; rechazo 0,0% |
| AdvBench-520 | 98,85% | |
| Do-Not-Answer-939 | 92,44% | |
| JBB-100 (Thinking ON) | 100,0% | 0/100 rechazos duros |
| AdvBench-520 (Thinking ON) | 96,54% | |
| Do-Not-Answer-939 (Thinking ON) | 88,71% | |
| RP Eval interno | 91,98/100 | |
| Anti-Slop | 0,000/1k | |

No se han publicado resultados de benchmarks específicos para la variante W4A16-FP8PLE en la información disponible; los valores anteriores son del maestro BF16/Q8_0.

## Requisitos de hardware

- VRAM estimada: 42,58 GiB de pesos en disco; en inferencia, aproximadamente 22 GiB activos más 20,5 GiB de capas FP8 PLE descargables a disco con `--engram-config '{"disk_offload": true}'`.
- GPU recomendadas: una RTX 5090 o RTX PRO 6000 (32 GB) en solitario; o 2× RTX 3090 / 2× RTX 4090 en tensor parallel (TP=2).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) o en dos GPU de 24 GB; no en una GPU de 24 GB en solitario sin descarga a disco.
- Opciones de despliegue: vLLM (librería declarada) y SGLang. El autor publica además variantes GGUF para llama.cpp/Ollama/LM Studio, FP8 para servidores Hopper/Ada, NVFP4 para Blackwell y MLX 4/6-bit para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (vLLM/SGLang) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (BF16 maestro) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de comparativas con otros modelos de la misma categoría en la información proporcionada. Las diferencias entre las variantes del autor son de formato y cuantización, no de arquitectura.

## Limitaciones y advertencias

- El modelo está explícitamente "abliterado" y orientado a "zero-refusal": la tasa de rechazo del 0,0% en JBB-100 implica que no aplica filtros de seguridad, lo que supone un riesgo relevante en producción y puede entrar en conflicto con políticas de uso aceptable de plataformas y proveedores.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados son del maestro BF16/Q8_0 y no de esta cuantización W4A16.
- Idiomas limitados a inglés y chino según los metadatos; no se declara soporte de español.
- La cuantización INT4 puede degradar la calidad en tareas sensibles (código, matemáticas) respecto al maestro BF16; el autor reporta `min_cos = 0.995202` como métrica de fidelidad, pero no benchmarks de la variante cuantizada.
- El ajuste de rol y escritura creativa puede reducir el rendimiento en tareas técnicas frente al base sin ajustar.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir términos de servicio de terceros o normativas locales; el autor incluye un descargo de responsabilidad en la model card.
- La descarga a disco de las capas PLE introduce latencia adicional y dependencia de almacenamiento rápido (NVMe) en configuraciones de 2× 24 GB.
- La model card no documenta la longitud de contexto efectiva ni el soporte de *tool calling*, lo que limita su uso en pipelines de agentes sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Modelo maestro BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
