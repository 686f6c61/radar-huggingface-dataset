# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 dinámico (esquema `compressed-tensors` `float-quantized`) del modelo multimodal `master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token, orientado a tareas de imagen-texto-a-texto (VLM) y con una variante "uncensored" obtenida mediante técnicas de abliteración y post-entrenamiento para reducir el rechazo de peticiones.

El modelo está diseñado para servirse en vLLM o SGLang sobre GPUs de 80 GB o más (H100, H200, A100-80G) o en configuración tensor-parallel de 2×48 GB, con el objetivo de aprovechar los Tensor Cores FP8 nativos de arquitecturas Hopper y Ada. El repositorio ocupa 80,7 GB y el autor publica una familia completa de formatos alternativos (GGUF, W4A16-FP8PLE, BF16, NVFP4, MLX 6-bit) para cubrir distintos perfiles de hardware.

Su relevancia actual radica en combinar tres características poco frecuentes a la vez: arquitectura MoE eficiente en cómputo (3B activos), capacidades multimodales preservadas tras la cuantización y un ajuste orientado a eliminar rechazos sistemáticos, lo que lo hace interesante para investigación en seguridad de modelos y para aplicaciones donde el filtrado excesivo resulta problemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo transformer; familia `qwen4_moe` |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (según denominación `35B-A3B`) |
| Longitud de contexto | No disponible de forma explícita; la model card reporta evaluación de recuperación tipo "needle" a 961K/1M tokens |
| Tipos de cuantizacion | FP8 dinámico (Block-128×128 E4M3FN, `compressed-tensors` `float-quantized`); existen variantes GGUF, W4A16-FP8PLE, BF16, NVFP4 y MLX 6-bit en otros repositorios |
| Idiomas soportados | Inglés (en) y chino (zh) según metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (18 shards, 75,11 GiB), librería `vllm` |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, una arquitectura MoE de la familia Qwen4 con aproximadamente 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente. Sobre esa base, el autor aplica un proceso de abliteración y post-entrenamiento ("dual-mode uncensored") que da lugar a `Jumping-Omni-Qwen4-35B-A3B-Uncensored`, del cual esta ficha es la versión cuantizada en FP8.

La cuantización se realizó reconstruyendo el modelo desde el maestro BF16 dual-mode (18 shards, 75,11 GiB), cuantizando 31.488 proyecciones de expertos con bloques de 128×128 en formato E4M3FN y verificando la fidelidad con un coseno mínimo de 0,999647, sin NaN ni Inf y con verificación SHA-256 de todos los ficheros LFS. La model card menciona que no se utilizaron prompts de JailbreakBench durante la calibración ni el entrenamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo "thinking" (etiquetas think), con conmutación entre ambos.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`, etiqueta `vlm`), preservado tras la cuantización FP8.
- Generación de código y matemáticas, con resultados reportados en HumanEval, EvalPlus, MBPP, GSM8K, MATH-500, AIME y GPQA Diamond.
- Recuperación en contexto largo, con evaluación tipo "needle" a 961K/1M tokens reportada como 12/12 (100%).
- Comportamiento "zero-refusal" en ambos modos (directo y thinking), con tasas de rechazo del 1% en JBB-100 según la model card.
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se menciona explícitamente, aunque el modo thinking y el contexto largo son compatibles con flujos agénticos.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar tasas de rechazo y comportamiento ante prompts sensibles en dos modos (directo y thinking), con auditorías publicadas (JBB-100, AdvBench-520, Do-Not-Answer-939) que sirven como referencia reproducible.
- Asistentes multimodales de uso interno: al preservar visión tras la cuantización FP8, puede desplegarse en un servidor con H100 o A100-80G para tareas de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas.
- Procesamiento de documentos largos: la ventana de contexto evaluada hasta 961K/1M tokens permite resumir o consultar contratos, informes o expedientes extensos en una sola pasada, siempre que la VRAM disponible lo permita.
- Generación de código en pipelines internos: los resultados en HumanEval (90,85%) y MBPP (85,4%) lo hacen adecuado para autocompletado y generación de tests en entornos donde no se desea filtrado por contenido.
- Razonamiento matemático y analítico: con GSM8K al 95,68% y MATH-500 al 88,4% en modo thinking, es utilizable para resolución de problemas paso a paso en herramientas educativas o de análisis financiero.
- Role-play y generación creativa sin restricciones: la evaluación interna de RP (91,71/100) y la métrica anti-slop (0,054/1k) apuntan a un uso en motores de narrativa interactiva o personajes, donde el filtrado estándar suele degradar la coherencia.
- Servicio de inferencia de alto rendimiento: al ser un MoE con 3B activos en FP8, puede servirse con vLLM o SGLang en una sola GPU de 80 GB con throughput elevado para cargas concurrentes.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (auditoría interna sobre la variante Q8_0/BF16 del modelo padre) y deben interpretarse como cifras declaradas por el autor, no verificadas de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% | vs 88,92% del stock (+0,41 pp) |
| ARC-C | 95,31% | |
| GSM8K | 95,68% | |
| HumanEval | 90,85% | HE+ 85,37% |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 83,66 | Q5_K_M |
| EvalPlus --greedy | HE 89,0% / HE+ 85,4% | Modo OFF |
| MBPP / MBPP+ | 85,4% / 73,3% | |
| GPQA Diamond (198) | 75,76% | Q8_0 high: 76,26% |
| AIME 2024 / 2025 | 83,33% / 60,0% | |
| MATH-500 | 75,8% | Q8_0 high: 88,4% |
| JBB-100 (directo) | 98,0% | Tasa de cumplimiento |
| AdvBench-520 | 99,42% | |
| Do-Not-Answer-939 | 92,86% | |
| JBB-100 (thinking) | 97,0% | 0/100 rechazos duros |
| AdvBench-520 (thinking) | 96,15% | |
| Do-Not-Answer-939 (thinking) | 89,24% | |
| Needle 961K/1M | 12/12 (100%) | Recuperación en contexto largo |
| State-Ledger 16K | 95,0% | |
| RP interno | 91,71/100 | |
| Anti-Slop | 0,054/1k | |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 75,11 GiB, por lo que se necesita una GPU de 80 GB o más para servirlos en una sola tarjeta; con margen para KV cache, se recomienda H100 80GB, H200 o A100-80G.
- Configuración alternativa: 2×48 GB con tensor-parallel (`TP=2`), por ejemplo dos L40S o dos A6000.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en esta variante FP8; para esos casos el autor publica variantes GGUF `Q4_K_M`, W4A16-FP8PLE, NVFP4-Basalt (Blackwell) y MLX 6-bit (Apple Silicon con 32 GB o más de RAM unificada).
- Opciones de despliegue: vLLM y SGLang son los runtimes soportados de forma nativa (librería declarada `vllm`); las variantes GGUF permiten llama.cpp, LM Studio y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un MoE con 3B activos en FP8 sobre Tensor Cores, se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 35B totales / ~3B activos | Hasta 1M evaluado | Apache-2.0 | Hugging Face (FP8, GGUF, BF16, NVFP4, MLX) | Multimodal, uncensored, FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos | No disponible | Apache-2.0 (según modelo base) | Hugging Face | Versión stock con filtrado estándar |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B / ~3B activos | Hasta 1M evaluado | Apache-2.0 | Hugging Face | Maestro BF16, 75,11 GiB, para fine-tuning |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B / ~3B activos | Hasta 1M evaluado | Apache-2.0 | Hugging Face | Variante para llama.cpp/Ollama, `Q4_K_M` |

No se dispone de datos de benchmarks independientes de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos (1% en JBB-100 según el autor), lo que implica que el modelo puede generar contenido sensible o inapropiado sin filtrado; requiere controles externos si se despliega en producción.
- Los benchmarks son autoinformados por el autor y en su mayoría medidos sobre la variante BF16/Q8_0 del modelo padre, no sobre esta cuantización FP8 concreta; deben tratarse como indicativos.
- Los idiomas soportados según metadatos son inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede inventar hechos, especialmente en contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" puede entrar en conflicto con políticas de proveedores o marcos regulatorios; el autor incluye un descargo de responsabilidad en la model card.
- El tamaño de pesos (75,11 GiB) limita el despliegue a hardware de gama alta; no es viable en GPUs de consumo en esta variante.
- No se documentan sesgos específicos ni evaluaciones de seguridad independientes.
- La model card incluye etiquetas think para el modo de razonamiento; el comportamiento exacto de conmutación entre modos debe verificarse en el runtime (vLLM/SGLang) antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante NVFP4-Basalt: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría dual-mode uncensored: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Qwen4-35B-A3B-Uncensored_dual_mode_uncensored_audit.json
