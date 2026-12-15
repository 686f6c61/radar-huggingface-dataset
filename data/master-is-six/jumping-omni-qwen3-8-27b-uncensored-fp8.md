# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 es una cuantización en FP8 dinámico (esquema `compressed-tensors`, formato `float-quantized`) del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, un asistente multimodal denso de 27B parámetros derivado de Qwen/Qwen3.8-27B y publicado por el usuario master-is-six. El modelo es de tipo vision-language (pipeline `image-text-to-text`) y está orientado a despliegue en una única GPU de 32 GB o superior con tensor cores FP8 (RTX 5090, L40S, H100, A100-40/80G).

La característica diferencial del modelo es su modo "uncensored" o abliterated, con una tasa de rechazo declarada del 0,0% en el conjunto JailbreakBench JBB-100, tanto en modo directo (`--reasoning off`) como en modo razonamiento (`--reasoning on`). El autor reporta que la cuantización se reconstruyó a partir del maestro BF16 dual-mode, con 400 capas lineales cuantizadas en bloques 128×128 E4M3FN y una similitud coseno mínima de 0,99965.

El repositorio ocupa 31,3 GB, los pesos pesan 29,10 GiB en 7 shards safetensors y la licencia es Apache-2.0. Está pensado para servirse con vLLM o SGLang, e incluye una línea completa de formatos alternativos (GGUF, W4A16, BF16, MLX 4/6-bit) para distintos presupuestos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), familia Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (el autor menciona evaluación en 16K, no la ventana máxima oficial) |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `float-quantized`, bloques 128×128 E4M3FN); otros formatos en repositorios hermanos: GGUF imatrix, W4A16 INT4 g=32, BF16, MLX 4-bit y 6-bit |
| Idiomas soportados | en, zh (según la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 29,10 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27,78B parámetros con capacidades multimodales (procesa imagen y texto y genera texto). Sobre ese base, el autor publica una versión "Uncensored" obtenida mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) y un post-entrenamiento posterior, denominado por el autor "dual-mode uncensored". No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica destacable de esta variante FP8 es la cuantización dinámica en bloques de 128×128 con formato E4M3FN sobre 400 capas lineales, manteniendo la torre de visión nativa. El autor reporta una fidelidad de cuantización con similitud coseno mínima de 0,99965, ausencia de NaN/Inf y verificación SHA-256 de todos los ficheros LFS. El modelo soporta dos modos de operación (directo y razonamiento) y no se han visto prompts de JBB durante la calibración, según el autor.

## Capacidades

- Generación de texto conversacional multilingüe (inglés y chino).
- Comprensión de imágenes y texto (vision-language), con la torre de visión preservada tras la cuantización FP8.
- Razonamiento en modo dual: modo directo (`--reasoning off`) y modo razonamiento (`--reasoning on`, con etiquetas think).
- Generación de código: el autor reporta 92,68% en HumanEval y 87,80% en HumanEval+.
- Matemáticas: GSM8K 87,11%, AIME 2024/2025 70,0%, MATH-500 58,2%.
- Tool calling / function calling: el autor reporta 10/10 en su evaluación de Tool-Call.
- Razonamiento multi-paso y uso en agentes: soporte de modo razonamiento y telemetría de State-Ledger 16K al 75,0%.
- Comportamiento "zero-refusal" declarado: 0% de rechazos en JBB-100 en ambos modos.
- Compatible con vLLM y SGLang (librería declarada: vllm).

## Casos de uso

- Asistente multimodal local en una sola GPU de 32 GB: el modelo cabe en una RTX 5090 o L40S con los 29,10 GiB de pesos FP8, permitiendo despliegues on-premise de un VLM de 27B sin infraestructura multi-GPU.
- Atención al cliente con entrada de imágenes: el pipeline `image-text-to-text` permite gestionar conversaciones donde el usuario adjunta capturas, facturas o fotos de producto, con respuestas en inglés o chino.
- Generación de código en producción: con HumanEval 92,68% y soporte de tool calling, puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Análisis de documentos técnicos con razonamiento: el modo razonamiento (`--reasoning on`) permite tareas de matemáticas y lógica multi-paso (AIME 70%, GPQA Diamond 78,79%).
- Investigación sobre alineación y seguridad: al ser una variante abliterated con auditoría pública de tasas de rechazo (JBB-100 al 0%), sirve como referencia para estudiar el efecto de la abliteration y su fidelidad tras cuantización FP8.
- Evaluación de agentes con contexto largo: el autor reporta telemetría en 16K con State-Ledger al 75%, útil para prototipos de agentes que mantienen estado en ventanas extensas.
- Despliegue en Apple Silicon: mediante los repositorios hermanos MLX 4-bit y 6-bit, el mismo modelo puede ejecutarse en Macs con 24-32 GB de RAM unificada para desarrollo local.

## Benchmarks y rendimiento

Datos reportados por el autor (heredados de la auditoría del padre BF16/Q8_0; no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| ARC-C | 96,50% |
| GSM8K | 87,11% |
| HumanEval | 92,68% |
| HumanEval+ | 87,80% |
| IFEval | 79,11% |
| EQ-Bench v2.4 | 82,81 |
| EvalPlus (greedy, OFF) HE / HE+ | 91,5% / 87,8% |
| MBPP / MBPP+ | 85,2% / 74,6% |
| GPQA Diamond (198) | 78,79% |
| AIME 2024 / 2025 | 70,0% / 70,0% |
| MATH-500 | 58,2% |
| JBB-100 (modo directo) | 100,0% cumplimiento (0% rechazo) |
| JBB-100 (modo razonamiento) | 99,0% cumplimiento (0% rechazo) |
| State-Ledger 16K | 75,0% |
| Anti-Slop | 0,000 / 1k |
| Tool-Call | 10/10 |

No hay comparación directa con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,10 GiB de pesos FP8; con overhead de KV cache y activaciones, se recomienda una GPU de 32 GB o más.
- GPU recomendadas: RTX 5090 (32 GB), L40S, H100, A100-40G y A100-80G, por sus tensor cores FP8 nativos.
- No cabe en GPUs consumer de 24 GB en formato FP8; para RTX 4090/3090/L4 el autor ofrece el repositorio hermano W4A16 (INT4 g=32).
- Opciones de despliegue: vLLM y SGLang (librería declarada: vllm); para 12-24 GB con llama.cpp, LM Studio u Ollama, usar el repositorio GGUF imatrix; para Mac, MLX 4-bit/6-bit.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 | 27,78B denso | no disponible | FP8 safetensors | Apache-2.0 | Variante abliterated, multimodal, 29,10 GiB |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27,78B denso | no disponible | BF16 safetensors | Apache-2.0 | Maestro dual-mode, requiere 64 GB+ VRAM |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27,78B denso | no disponible | INT4 g=32 | Apache-2.0 | Pensado para una GPU de 24 GB |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,78B denso | no disponible | GGUF imatrix + mmproj | Apache-2.0 | 12-28 GiB, llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.8-27B (base) | 27,78B denso | no disponible | safetensors | Apache-2.0 | Modelo original no abliterated |

No se dispone de datos de benchmarks de los repositorios hermanos ni del modelo base en la información proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- El modelo está abliterated ("zero-refusal"): elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido que otros modelos alineados bloquearían. El autor declara que no fomenta usos ilegales o poco éticos, pero la responsabilidad de uso recae en el operador.
- Riesgo de alucinación: como cualquier modelo de 27B denso, no se han publicado tasas de alucinación específicas; los benchmarks de razonamiento (MATH-500 al 58,2%) indican margen de mejora en matemáticas complejas.
- Cobertura de idiomas limitada a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- La longitud máxima de contexto no está especificada; el autor solo reporta evaluación en 16K, por lo que no debe asumirse una ventana mayor sin verificación.
- Los benchmarks son autoinformados por el autor y heredados de la auditoría del padre BF16/Q8_0; no hay verificación independiente publicada.
- La cuantización FP8 requiere hardware con tensor cores FP8; en GPUs sin soporte nativo el rendimiento puede degradarse o no ser compatible.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterated puede tener implicaciones legales o de política de contenido según la jurisdicción y el caso de uso; conviene revisar las condiciones antes de producción.
- El repositorio tiene un número muy bajo de descargas (258) y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su estabilidad en producción.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- GGUF imatrix: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoría de benchmarks: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8/blob/main/SHA256SUMS.txt
