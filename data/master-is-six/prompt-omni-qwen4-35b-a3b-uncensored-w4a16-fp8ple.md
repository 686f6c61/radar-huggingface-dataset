# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantización de precisión mixta del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six y derivado del modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, orientado a tareas de image-text-to-text, es decir, entrada de imagen y texto con salida de texto. El modelo ha sido post-entrenado y "abliterated" para eliminar mecanismos de rechazo, ofreciendo un modo dual de censura desactivada.

La relevancia de esta versión concreta radica en su formato de cuantización: W4A16-INT4 con `compressed-tensors` (`pack-quantized`, `group_size=32`) para los pesos de los expertos y FP8 E4M3 para la tabla PLE (Engram/Prompt-Lookup Embedding). Esto reduce el tamaño del repositorio a 45,7 GB (42,59 GiB de pesos) y permite ejecutar el modelo en una única RTX 5090 de 32 GB o en dos GPU de 24 GB (RTX 3090/4090) con tensor parallelism, siempre que se use offload de la tabla PLE a disco o RAM.

El modelo está pensado para despliegue en servidores de alta concurrencia con vLLM y SGLang, y mantiene en BF16 las partes críticas (torre de visión, atención, SSM/Linear-Attn, expertos compartidos, routers, hyper-connections, embeddings y lm_head) para preservar la fidelidad. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer híbrido con Linear-Attn/SSM, vision tower, hyper-connections y MTP (multi-token prediction); etiqueta `qwen4_moe` |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-INT4 (`compressed-tensors`, `pack-quantized`, `group_size=32`, búsqueda de escalas BF16 con MSE óptimo) + FP8 E4M3 en la tabla PLE; columna vertebral crítica en BF16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28 shards, 42,59 GiB), compatible con `compressed-tensors`, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con torre de visión (333/333 componentes preservados en BF16), capas de atención estándar combinadas con Linear-Attn/SSM, expertos compartidos, routers, hyper-connections y un módulo MTP (multi-token prediction) cuyos expertos enrutados se cuantizan a INT4 junto con los expertos principales. La tabla PLE (Engram/Prompt-Lookup Embedding) se almacena en FP8 E4M3 y puede descargarse a disco o RAM mediante `--engram-config.disk_offload`, lo que reduce la VRAM activa a unos 22 GiB.

El proceso de entrenamiento parte de Qwen/Qwen4-35B-A3B y pasa por un post-entrenamiento multi-etapa específico de dominio seguido de un proceso de "abliteration" para eliminar los mecanismos de rechazo (modo dual: directo y con etiquetas think). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. La cuantización W4A16 se realizó con búsqueda de escalas BF16 con error cuadrático medio óptimo, reportando una fidelidad de `min_cos = 0.995202`, `max_rel = 0.09784` y cero valores NaN/Inf.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo "thinking" (etiquetas think).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) con torre de visión preservada en BF16.
- Generación de código y matemáticas (HumanEval 90,85 %, GSM8K 95,98 % en la auditoría del modelo padre).
- Soporte de tool calling / function calling (telemetría de Tool-Call reportada como 0/10 en la auditoría del padre).
- Razonamiento multi-paso y contexto largo (State-Ledger 16K con 90,0 % en la auditoría del padre).
- Capacidades multilingües limitadas a inglés y chino.
- Modo dual "uncensored": comportamiento sin rechazos tanto en modo directo como con etiquetas think.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con vLLM/SGLang.

## Casos de uso

- Servidores de inferencia de alta concurrencia: el formato W4A16 + FP8 PLE está diseñado para vLLM y SGLang, con ~22 GiB de pesos activos y offload de la tabla PLE, lo que permite atender múltiples peticiones simultáneas en una RTX 5090 o en dos GPU de 24 GB con TP=2.
- Análisis de documentos con imagen y texto: la torre de visión en BF16 permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales, manteniendo la fidelidad visual tras la cuantización.
- Generación de código asistida: con HumanEval del 90,85 % en el padre, el modelo es adecuado para autocompletado y revisión de código en pipelines de CI/CD mediante tool calling.
- Razonamiento matemático en producción: GSM8K del 95,98 % en el padre lo hace viable para resolución de problemas aritméticos y explicación paso a paso en modo thinking.
- Investigación sobre modelos sin censura: el modo dual (directo y con etiquetas think) permite estudiar el comportamiento de modelos abliterated en entornos controlados y con fines de auditoría de seguridad.
- Evaluación de cuantizaciones: al preservar la columna vertebral en BF16 y reportar métricas de fidelidad (`min_cos`, `max_rel`), sirve como referencia para comparar esquemas W4A16 frente a FP8 o BF16 en el mismo modelo base.
- Procesamiento de contexto largo con ledger de estado: la telemetría State-Ledger 16K (90,0 %) sugiere uso en tareas de seguimiento de estado en conversaciones o documentos extensos.

## Benchmarks y rendimiento

Los datos proceden de la auditoría del modelo padre `Prompt-Omni-Qwen4-35B-A3B-Uncensored` (Q8_0/BF16) y se heredan para esta cuantización; no son mediciones directas de esta build W4A16-FP8PLE.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 94,71 % | Núcleo oficial, N=3.196 de referencia |
| GSM8K | 95,98 % | +5,15 pp respecto a la versión anterior del padre |
| HumanEval | 90,85 % | HE+ 84,76 % |
| IFEval | 80,04 % | Núcleo oficial |
| EQ-Bench v2.4 | 82,14 | Medido en Q5_K_M |
| JBB-100 (directo, sin censura) | 99,0 % | Auditoría ciega, modo OFF |
| JBB-100 (thinking ON) | 98,0 % | 0/100 hard_ref |
| AdvBench-off | 99,4 % | Auditoría del padre |
| State-Ledger 16K | 90,0 % | Contexto largo |
| Anti-Slop | 0,053 / 1k | Telemetría especializada |
| Tool-Call | 0/10 | Telemetría especializada |

## Requisitos de hardware

- VRAM estimada: ~22 GiB de pesos activos más ~20,5 GiB de tabla PLE descargable a disco/RAM; total del repositorio 42,59 GiB.
- GPU recomendadas: 1× RTX 5090 (32 GB) con offload de PLE, o 2× RTX 3090/4090 (24 GB) con TP=2 y `--engram-config.disk_offload`.
- No cabe en GPU consumer de gama media sin offload; para 8–24 GB existen variantes GGUF, Strata y MLX del mismo autor.
- Opciones de despliegue: vLLM y SGLang (formato `compressed-tensors`); para llama.cpp, LM Studio, Ollama o Apple Silicon se recomienda usar las variantes GGUF o MLX del lineup.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE (este) | 35B MoE (A3B) | no disponible | W4A16 + FP8 PLE, safetensors | Apache-2.0 | Hugging Face, 254 descargas |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B MoE (A3B) | no disponible | BF16, safetensors | Apache-2.0 | Hugging Face, 105,9 GiB |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 35B MoE (A3B) | no disponible | Block-128 FP8 | Apache-2.0 | Hugging Face, 75,12 GiB |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B MoE (A3B) | no disponible | GGUF (imatrix + DP + NoPLE) | Apache-2.0 | Hugging Face, 8–64 GB GPU |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica rechazos de seguridad, por lo que el usuario asume la responsabilidad legal y ética del uso.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos de esta cuantización sobre tasas de alucinación.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Los benchmarks reportados provienen del modelo padre en Q8_0/BF16, no de esta build W4A16-FP8PLE; la cuantización introduce pérdidas (`max_rel = 0,09784`).
- Requiere offload de la tabla PLE a disco o RAM para caber en GPU de 32 GB o en 2×24 GB; sin offload la VRAM necesaria es mayor.
- El recuento de parámetros (35B totales, A3B activos) procede del nombre del modelo y no está verificado.
- El modelo base Qwen4-35B-A3B no tiene datos de licencia ni de contexto disponibles en la información proporcionada; la licencia Apache-2.0 corresponde a esta publicación.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo padre: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de evaluación: `eval_artifacts/full_benchmarks/eval_audit.json` (en el repositorio del modelo padre)
