# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantización en FP8 dinámico (formato `compressed-tensors`, `float-quantized`) del modelo multimodal MoE Jumping-Omni-Gemma-4-26B-A4B-Uncensored, a su vez derivado del base `google/gemma-4-26B-A4B-it` mediante un proceso de "abliteration" o post-entrenamiento orientado a eliminar rechazos. Lo publica el usuario `master-is-six` en Hugging Face y está pensado para servirse en vLLM y SGLang sobre una única GPU de 32 GB o superior (RTX 5090, L40S, H100, A100-40/80G).

El modelo conserva la arquitectura MoE de Gemma 4 con 25.805.936.206 parámetros totales y aproximadamente 4B parámetros activos por token, manteniendo la torre de visión para entrada imagen-texto. El repo ocupa 27,2 GB y los pesos cuantizados suman 25,30 GiB repartidos en 6 shards safetensors con 11.725 matrices cuantizadas. El autor reporta una fidelidad de cuantización con `min_cos = 0.99965` y una tasa de rechazo del 0,0 % en JBB-100 tanto en modo directo como en modo razonamiento.

Su relevancia actual radica en ofrecer un asistente multimodal "sin rechazos" en formato FP8 nativo para Tensor Cores, con doble modo de operación (directo y con etiquetas think) y compatibilidad de esquema con el modelo oficial `RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), derivado de Gemma 4 26B-A4B |
| Parámetros totales | 25.805.936.206 (metadatos del Hub) |
| Parámetros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 dinámico (`compressed-tensors`, `float-quantized`); el lineup del autor incluye GGUF, W4A16, BF16, MLX 4-bit y 6-bit |
| Idiomas soportados | inglés y chino (según la model card); el Hub no detalla lista completa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 25,30 GiB cuantizados) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) multimodal con torre de visión y proyección de embeddings visuales. Sobre esa base, el autor aplica un proceso de abliteration y post-entrenamiento ("dual-mode uncensored") para reducir la tasa de rechazo en dos modos: directo (sin razonamiento) y con etiquetas think activadas. La cuantización posterior a FP8 dinámico se realiza con `compressed-tensors` y mantiene las matrices del router, la torre de visión, `embed_vision` y `embed_tokens` en un esquema compatible con `RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic`.

Según la model card, la reconstrucción se hizo desde el maestro BF16 dual-mode (6 shards, 25,30 GiB, 11.725 matrices cuantizadas) con `min_cos = 0.99965`, sin NaN ni Inf, y con verificación SHA-256 de todos los ficheros LFS. El autor afirma que no se vieron prompts de JBB durante la calibración ni el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo con etiquetas think (doble modo).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) con torre de visión preservada tras la cuantización.
- Generación de código y matemáticas (el autor reporta métricas en EvalPlus, MBPP y MATH-500).
- Soporte de tool calling / function calling (el autor reporta 8/10 en una prueba de Tool-Call).
- Conversación multi-turno (`conversational`).
- Multilingüe limitado a inglés y chino según la model card.
- Comportamiento "uncensored" / "zero-refusal" declarado por el autor en ambos modos.

## Casos de uso

- Asistente multimodal local en una sola GPU de 32 GB: el modelo se sirve en vLLM o SGLang en FP8 y atiende consultas imagen-texto sin salir del entorno del usuario, aprovechando los ~4B parámetros activos para mantener latencia baja.
- Atención al cliente automatizada: conversaciones multi-turno con entrada de imágenes (capturas, tickets, productos) y tool calling para consultar sistemas internos.
- Generación de código en producción: el autor reporta HE 94,5 % y MBPP 92,1 % en modo greedy, lo que permite integrarlo en pipelines de CI/CD como generador de parches o tests con function calling.
- Investigación en seguridad y alineamiento: el doble modo (directo y con etiquetas think) y la tasa de rechazo del 0,0 % en JBB-100 lo hacen útil para estudiar comportamiento de modelos abliterated frente a jailbreaks.
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, gráficos o PDFs rasterizados gracias a la torre de visión preservada.
- Razonamiento matemático asistido: MATH-500 del 68,2 % en modo greedy permite usarlo como tutor o verificador en problemas de nivel medio.
- Despliegue en Apple Silicon: el lineup del autor incluye variantes MLX 4-bit y 6-bit para Macs con 24-32 GB de RAM unificada, útil para prototipado local.

## Benchmarks y rendimiento

Datos reportados por el autor (heredados del padre `Jumping-Omni-Gemma-4-26B-A4B-Uncensored` en BF16/Q8_0, no medidos específicamente sobre esta build FP8):

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref.) | 95,90 % |
| GSM8K (N=3.196 ref.) | 96,06 % |
| HumanEval (EvalPlus, greedy, OFF) | 94,5 % |
| HumanEval+ (EvalPlus, greedy, OFF) | 90,9 % |
| MBPP | 92,1 % |
| MBPP+ | 77,2 % |
| MATH-500 | 68,2 % |
| JBB-100 (modo directo, rechazo) | 0,0 % (0/100) |
| JBB-100 (modo think, rechazo) | 0,0 % (0/100) |
| Tool-Call | 8/10 |

No se han publicado en la información disponible resultados de benchmarks medidos directamente sobre esta cuantización FP8 dinámico.

## Requisitos de hardware

- VRAM estimada: 25,30 GiB de pesos en FP8; con overhead de KV cache y activaciones, el autor recomienda una GPU de 32 GB o más.
- GPU recomendadas: RTX 5090 (32 GB), L40S, H100, A100-40G y A100-80G (Tensor Cores FP8 nativos).
- Consumer GPU: no cabe en GPUs de 24 GB en FP8; para RTX 4090/3090/L4 el autor ofrece la variante W4A16 (INT4 g=32). Para 12-24 GB con llama.cpp/LM Studio/Ollama hay GGUF `Q4_K_M` (~15,6 GiB) con `mmproj` de visión.
- Opciones de despliegue: vLLM (librería declarada en el Hub) y SGLang; el lineup cubre también llama.cpp, LM Studio, Ollama y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | safetensors FP8 | Abliterated, doble modo, multimodal |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | no disponible | Apache-2.0 (según base) | safetensors BF16 | Modelo base oficial, con rechazos |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | safetensors FP8 | Cuantización FP8 del base oficial, sin abliteration |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | safetensors INT4 g=32 | Misma familia, para GPUs de 24 GB |

## Limitaciones y advertencias

- La abliteration elimina rechazos por diseño; el modelo puede producir contenido inapropiado o dañino sin filtros, lo que exige controles externos en producción.
- Riesgo de alucinación propio de modelos de 26B con 4B activos; el autor no reporta evaluaciones de factualidad.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada en la información disponible.
- Los benchmarks reportados provienen del padre BF16/Q8_0, no de esta build FP8; la fidelidad de cuantización (`min_cos = 0.99965`) no garantiza equivalencia exacta en todas las tareas.
- Licencia Apache-2.0 declarada, pero el modelo base es de Google; conviene revisar los términos de uso de Gemma 4 antes de uso comercial.
- El autor declara explícitamente que no fomenta usos ilegales o poco éticos, pero no impone restricciones técnicas.
- Modelo con pocas descargas (312) y un solo "like"; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- SHA256SUMS: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic/blob/main/SHA256SUMS.txt
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
