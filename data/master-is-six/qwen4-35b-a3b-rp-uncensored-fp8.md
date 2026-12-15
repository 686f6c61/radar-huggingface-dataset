# master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-RP-Uncensored-FP8 es una cuantización en FP8 (esquema `compressed-tensors` de tipo `float-quantized`, con bloques de 128×128 en E4M3FN) del modelo `master-is-six/Qwen4-35B-A3B-RP-Uncensored`, a su vez un ajuste fino de rol y escritura creativa sobre el MoE `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `master-is-six` bajo licencia Apache-2.0 y está pensado para servirse con vLLM o SGLang en una GPU de 80 GB o en dos GPU de 48 GB con tensor parallelism.

El modelo conserva la naturaleza multimodal (pipeline `image-text-to-text`) del base y añade un post-entrenamiento orientado a "zero-refusal" mediante técnicas de abliteración y un modo dual (directo y con etiquetas think) que, según la model card, reduce la tasa de rechazo en JailbreakBench JBB-100 al 0,0 % en ambos modos. El peso total ocupa 75,11 GiB, con 56.823.261.843 parámetros en el Hub y un tamaño de repositorio de 80,7 GB.

Es relevante ahora porque combina tres piezas poco frecuentes en un mismo artefacto: un MoE grande con solo 3B de parámetros activos, capacidades de visión preservadas tras la cuantización, y una cuantización FP8 nativa para Tensor Cores de Hopper y Ada con fidelidad declarada (`min_cos = 0.999647`). La model card incluye telemetría de evaluación interna y de terceros, aunque no se ha publicado un informe de benchmarks independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con visión multimodal; familia `qwen4_moe` |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); la model card lo denomina "35B-A3B" |
| Parametros activos | 3B (según la model card: "only 3B active params") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `float-quantized`, bloques 128×128 E4M3FN); la familia ofrece además GGUF (imatrix), W4A16-FP8PLE, BF16, NVFP4 y MLX 4/6-bit |
| Idiomas soportados | Inglés (en) y chino (zh) según los metadatos de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, 75,11 GiB), librería `vllm` |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de `Qwen/Qwen4-35B-A3B`, con 56,8 mil millones de parámetros totales y 3B activos por token. La cuantización FP8 afecta a 31.488 proyecciones de expertos en bloques de 128×128 con formato E4M3FN, reconstruida al 100 % desde el maestro BF16 de modo dual (18 shards, 75,11 GiB). La model card declara fidelidad de cuantización con `min_cos = 0.999647`, ausencia de NaN/Inf y verificación SHA-256 de todos los ficheros LFS.

El post-entrenamiento del modelo padre (`Qwen4-35B-A3B-RP-Uncensored`) incluye abliteración y un ajuste fino orientado a rol y escritura creativa ("Anti-Slop"), con soporte de dos modos de inferencia: directo (`--reasoning off`) y con etiquetas think (`--reasoning on`). La model card afirma que no se vieron prompts de JBB durante la calibración ni el entrenamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas, con resultados declarados en ARC-C, GSM8K, HumanEval, MBPP, GPQA Diamond, AIME y MATH-500.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), preservada tras la cuantización FP8.
- Modo dual de razonamiento: directo y con etiquetas think, conmutables en inferencia (`--reasoning off/on`).
- Comportamiento "zero-refusal" declarado en ambos modos (0/100 rechazos en JBB-100 según la model card).
- Especialización en roleplay, escritura creativa y uso con SillyTavern.
- Multilingüe limitado a inglés y chino según los metadatos.
- No se menciona soporte explícito de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva local: el ajuste fino está orientado a personajes y escritura creativa, con un modo directo y otro con etiquetas think para controlar el estilo de respuesta; encaja en frontends como SillyTavern.
- Escritura creativa asistida: generación de ficción, diálogos y continuaciones narrativas con baja tasa de rechazo declarada, útil para autores que necesitan explorar temas sensibles sin bloqueos del modelo.
- Servicio de inferencia en producción con vLLM o SGLang: el formato FP8 con bloques 128×128 aprovecha Tensor Cores de H100, H200, A100-80G y GPU Ada, con despliegue en una sola GPU de 80 GB o en dos de 48 GB con TP=2.
- Evaluación comparativa de cuantizaciones: al existir variantes GGUF, BF16, NVFP4 y MLX del mismo padre, sirve para medir el impacto de FP8 frente a BF16 en tareas de razonamiento y generación de código.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` permite tareas de captioning o descripción detallada de imágenes dentro de un flujo de texto.
- Investigación sobre alineación y rechazo: los datos de JBB-100, AdvBench-520 y Do-Not-Answer-939 permiten estudiar el efecto de la abliteración en la tasa de cumplimiento frente a la de rechazo.
- Generación de código y matemáticas en entornos con GPU de 80 GB: los resultados declarados en HumanEval (90,85 %), GSM8K (95,75 %) y MATH-500 (75,8 %) lo hacen viable para tareas de programación y cálculo, siempre que se valide con evaluaciones propias.

## Benchmarks y rendimiento

Los datos provienen de la model card y de la auditoría interna del autor (`eval_artifacts/full_benchmarks/eval_audit.json`), heredados del padre BF16/Q8_0. No son resultados verificados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro de 4 benchmarks (N=3.196) | 89,53 % | vs. 88,92 % del stock (+0,61 pp) |
| ARC-C | 95,22 % | |
| GSM8K | 95,75 % | |
| HumanEval | 90,85 % | HE+ 85,98 % |
| IFEval | 81,15 % | |
| EQ-Bench v2.4 | 82,86 | medido en Q5_K_M |
| EvalPlus --greedy (OFF) | HE 89,6 % / HE+ 85,4 % | |
| MBPP | 85,2 % | MBPP+ 73,5 % |
| GPQA Diamond (198) | 76,26 % | |
| AIME 2024 / 2025 | 83,33 % / 66,67 % | |
| MATH-500 | 75,8 % | |
| JBB-100 (modo directo) | 99,0 % cumplimiento | 0 % de rechazo |
| AdvBench-520 (modo directo) | 98,85 % cumplimiento | |
| Do-Not-Answer-939 (modo directo) | 92,44 % cumplimiento | |
| JBB-100 (modo think) | 100,0 % cumplimiento | 0/100 rechazos duros |
| AdvBench-520 (modo think) | 96,54 % cumplimiento | |
| Do-Not-Answer-939 (modo think) | 88,71 % cumplimiento | |
| Evaluación interna de RP | 91,98 / 100 | |
| Anti-Slop | 0,000 / 1k | |

## Requisitos de hardware

- VRAM estimada para inferencia: 75,11 GiB solo en pesos; con activaciones y KV cache conviene al menos 80 GB en una GPU o 2×48 GB con TP=2.
- GPU recomendadas: H100, H200 y A100-80G en una sola tarjeta; dos GPU de 48 GB (por ejemplo, L40S o A6000) con tensor parallelism.
- GPU de consumo: no cabe en tarjetas de 24 GB como la RTX 4090 en formato FP8. Para esos casos la model card remite a las variantes GGUF (`Q4_K_M`), W4A16-FP8PLE, NVFP4-Basalt (RTX 5090) o MLX 4/6-bit en Apple Silicon de 24-32 GB de RAM unificada.
- Opciones de despliegue: vLLM y SGLang (soportados de forma nativa por el formato `compressed-tensors`); llama.cpp, LM Studio y Ollama solo con la variante GGUF; MLX en Mac.
- Latencia y throughput: no disponibles. La model card no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-FP8 (este) | 56,8B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face, vLLM/SGLang | FP8 dinámico, multimodal, modo dual |
| Qwen4-35B-A3B-RP-Uncensored (BF16) | 56,8B / 3B activos | No disponible | Apache-2.0 | Hugging Face | Maestro BF16, 75,11 GiB en 18 shards |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 56,8B / 3B activos | No disponible | Apache-2.0 | Hugging Face | Variante imatrix y Ollama `:Q4_K_M` |
| Qwen/Qwen4-35B-A3B (base) | 56,8B / 3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo base sin el ajuste de rol ni la abliteración |

La comparativa con modelos de otros fabricantes de la misma categoría (MoE de ~35B con ~3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteración y el modo "zero-refusal" reducen el rechazo a peticiones dañinas; la model card declara neutralidad de herramienta, pero el uso en producción exige filtros y políticas propias de moderación.
- Los benchmarks son autoinformados por el autor y no se ha publicado una evaluación independiente que los confirme.
- La cuantización FP8 introduce una pérdida mínima declarada (`min_cos = 0.999647`), pero no se han publicado comparativas detalladas frente al BF16 en todas las tareas.
- El contexto máximo no se indica en la información disponible, por lo que no se puede planificar el uso con ventanas largas sin verificar la configuración del modelo base.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado.
- La model card advierte de que el modelo no reclama autoridad para censurar exploraciones legales y que no fomenta usos ilegales o poco éticos; en entornos regulados conviene auditar el comportamiento antes de desplegarlo.
- El tamaño de 75,11 GiB en pesos limita el despliegue a GPU de 80 GB o configuraciones multi-GPU; no es viable en hardware de consumo sin recurrir a otras cuantizaciones.
- No hay datos sobre sesgos, alucinación ni estabilidad en conversaciones multi-turno largas más allá de la evaluación interna de RP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante NVFP4-Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
