# kunal0011/omni-7b-instruct-mlx-4bit

## Resumen

Omni-7B Instruct MLX 4-bit es una exportación nativa para Apple Silicon del modelo Omni-7B Instruct (`7.243B` parámetros totales), desarrollado por el usuario kunal0011. Combina un backbone de transformer con bucle (looped transformer) y mezcla de expertos dispersa (MoE) con un módulo de memoria "Engram" basado en tablas de n-gramas, todo cuantizado a 4 bits en el backbone e INT8 en las tablas Engram para ocupar `5.9 GB` en disco.

El modelo está pensado para ejecutarse de forma nativa con MLX en Macs con memoria unificada de 16–24 GB (verificado en Apple M4 Pro con `mlx 0.33.0`). Los runtimes GGUF estándar no pueden ejecutarlo con fidelidad arquitectónica porque carecen de soporte para las tablas Engram descargadas a host, el enrutado sigmoide emparejado Grupo A/B con sesgo por bucle, `loop_embed[k]`, `tanh(loop_gate[k, i])` y la atención híbrida de ventana deslizante por capa.

Es relevante ahora porque demuestra un flujo completo de entrenamiento y posentrenamiento (CPT, SFT con QLoRA, DPO y GRPO verificable) ejecutado íntegramente en hardware de consumo Apple Silicon, sin GPUs CUDA, y publica el paquete cuantizado con fidelidad de arquitectura para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer híbrido con atención SWA + global GQA, MoE dispersa y memoria Engram de n-gramas |
| Parametros totales | 7.243.401.537 (7.243B) |
| Parametros activos | 537,73M en 1× bucle; 915,67M efectivos en 3× bucles (backbone); 9,45M activos por capa en la MoE |
| Longitud de contexto | No disponible explícitamente; ventana deslizante de atención de 1024 tokens en capas SWA y atención global cada 4 capas |
| Tipos de cuantizacion | Backbone 4-bit afín MLX (`group_size=64`); tablas Engram INT8 simétrico por fila con escalas `float16`; tensores sensibles en precisión completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX): `backbone_q4.safetensors` (1,1 GB), `engram_int8.safetensors` (4,8 GB), `mlx_manifest.json`, `config.json` y tokenizer |

## Arquitectura y entrenamiento

El backbone consta de 6 capas de preludio, un núcleo bucleado de 12 capas repetidas `k` veces y 6 capas de coda, lo que da 24 capas físicas y 24/36/48 pasos lógicos con 1×/2×/3× bucles. La atención es híbrida: ventana deslizante de 1024 tokens en la mayoría de capas y atención global cuando `layer_idx % 4 == 3`, con GQA de 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, QK-Norm y RoPE con `theta=1e6` (151,05M de parámetros). La MoE tiene 16 expertos SwiGLU (`d_exp=1536`) con enrutado sigmoide emparejado `top-(1+1)` Grupo A/B, sesgo auxiliar libre de pérdida por bucle (`gamma=1e-3`) y z-loss (`coef=1e-4`), con 1.812B de parámetros totales y 9,45M activos por capa.

El módulo Engram ocupa las capas `[1, 5]` con órdenes `[2, 3]` y 4 cabezas por orden, 16 tablas primas (de 2.500.009 a 2.500.213, `d_mem=128`) y fusión con Conv1d causal `k=4` con puerta; suma 5.120B de parámetros en tablas más 4,21M de fusión. Los embeddings están atados (`151.936 × 1.024`, 155,58M). El control de bucle y salida (`loop_embed[k]`, `tanh(loop_gate[k, i])`, `exit_gate`) aporta solo 6.183 parámetros.

El entrenamiento se hizo en tres fases. La fase 1 (CPT) partió de una semilla densa GQA de 28 capas y 0,6B con QK-Norm, con upcycling disperso emparejado, durante 2.951 pasos (773,6M tokens, `seq_len=2048`, pérdida de 4,2005 a 2,1895, `lr` de 1,5e-4 a 1,79e-5) en A100-80GB y A100-40GB. La fase 2 aplicó QLoRA SFT en Apple M4 Pro (200 pasos, 1,64M de tokens enmascarados de asistente, mezcla de `tulu-3`, `ultrachat`, `hermes`, `ToolACE`, `glaive` y un 25% de aumentos MCP/Skill, `rank=16`, `alpha=32`, 4.459.582 parámetros entrenables, pérdida de 2,2541 a 1,7115). La fase 3 combinó DPO con QLoRA (60 pasos, 240 pares de `ultrafeedback_binarized`, `beta=0.1`, `lr=2e-5`, pérdida de 0,6914 a 0,4461, margen de +0,0125 a +0,7647) y GRPO verificable (40 pasos, `G=4`, 2× bucles, `max_new_tokens=96`, `kl_coef=0,02`, verificadores deterministas de `sympy` y esquemas de herramienta/MCP sobre `gsm8k`, `NuminaMath-CoT`, `ToolACE` y `hermes`, recompensa 1,0 en 4/40 prompts). Los adaptadores se fusionaron en el checkpoint bf16 y se reexportaron al paquete 4-bit + INT8.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo instruct.
- Razonamiento aritmético básico verificado en ejemplos (cálculo exacto de `$50 - 7 × $3`).
- Llamada a herramientas (tool calling) con salida JSON de nombre y argumentos (ejemplo verificado con `get_weather`).
- Soporte de MCP (Model Context Protocol) y esquemas de herramienta, con aumentos de entrenamiento específicos.
- Ejecución con múltiples bucles (1×, 2×, 3×) que permite intercambiar latencia por profundidad efectiva.
- Capacidad multilingüe: no disponible.
- Modo de visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 16–24 GB de memoria unificada y se ejecuta con MLX a ~1.284 tok/s en 1× bucle, adecuado para prototipos de chat privado sin nube.
- Automatización de tool calling en agentes locales: el entrenamiento incluye `ToolACE`, `hermes` y aumentos MCP, y los ejemplos muestran salida JSON válida para invocar funciones como `get_weather`.
- Enrutado de herramientas en pipelines MCP: puede generar esquemas de llamada compatibles con servidores MCP, útil para orquestadores locales en Apple Silicon.
- Resolución de problemas aritméticos de nivel escolar: el GRPO verificable con `sympy` sobre `gsm8k` y `NuminaMath-CoT` lo hace apto para asistentes educativos con problemas de una o varias operaciones.
- Experimentación en investigación sobre transformers bucleados y MoE: la arquitectura expone `loop_embed`, `loop_gate`, `exit_gate` y enrutado Grupo A/B, útil para estudiar escalado por bucles en hardware de consumo.
- Evaluación de cuantización híbrida 4-bit + INT8: el paquete permite medir el impacto de cuantizar el backbone a 4 bits manteniendo tablas Engram en INT8 con descompresión por fila bajo demanda.
- Despliegue en portátiles sin GPU dedicada: verificado en Apple M4 Pro con `mlx 0.33.0`, sirve para demos offline y entornos sin conectividad.

## Benchmarks y rendimiento

Evaluación de perplejidad sobre `HuggingFaceFW/fineweb-edu` (`sample-10BT`, 8 secuencias) en Apple M4 Pro:

| Modelo | 1× bucles PPL (tok/s) | 2× bucles PPL (tok/s) | 3× bucles PPL (tok/s) |
|---|---|---|---|
| omni-7b-base (MLX 4-bit + INT8) | 19,5867 (1.285,3) | 19,5800 (885,8) | 19,5892 (674,9) |
| omni-7b-instruct (MLX 4-bit + INT8) | 20,3210 (1.284,1) | 20,3218 (885,6) | 20,3044 (674,7) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K test, MATH, IFEval) en la información disponible; la model card indica que las suites completas (holdout de 1.500 filas de Tool/MCP, GSM8K test, MATH, IFEval) están pendientes.

## Requisitos de hardware

- VRAM/memoria: el paquete ocupa 5,9 GB en disco (`backbone_q4.safetensors` 1,1 GB + `engram_int8.safetensors` 4,8 GB); se recomienda Mac con 16–24 GB de memoria unificada, verificado en Apple M4 Pro.
- GPU recomendadas: Apple Silicon con MLX (M4 Pro verificado); no se soporta en GPUs CUDA con este paquete, ya que los runtimes GGUF no reproducen la arquitectura Engram ni el enrutado por bucle.
- Cabe en GPU de consumo: sí, en Macs de 16–24 GB de memoria unificada; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (`mlx 0.33.0`) con el runtime del repositorio `github.com/kunal0011/omni-llm`; vLLM, llama.cpp, Ollama y TGI no están soportados para esta arquitectura según la model card.
- Latencia y throughput: ~1.284 tok/s en 1× bucle, ~886 tok/s en 2× y ~675 tok/s en 3× en Apple M4 Pro según la tabla de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omni-7b-instruct-mlx-4bit | 7,243B totales; 537,73M activos (1×) | No disponible (SWA 1024 + global) | PPL 20,30–20,32 en fineweb-edu (MLX 4-bit + INT8) | Apache 2.0 | Hugging Face, MLX |
| omni-7b-instruct (bf16) | 7,243B totales | No disponible | Checkpoint de referencia completo | Apache 2.0 | Hugging Face |
| omni-7b-base (bf16) | 7,243B totales | No disponible | PPL 19,58–19,59 en fineweb-edu | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría (looped transformer o MoE con memoria de n-gramas) en la información proporcionada.

## Limitaciones y advertencias

- Presupuesto de posentrenamiento compacto: 200 pasos de SFT, 60 de DPO y 40 de GRPO, lo que limita la cobertura de instrucciones y la robustez en dominios amplios.
- Con decodificación codiciosa (`temperature=0.0`) puede repetir tras responder o emitir llamadas JSON sin envoltorio `<tool_call>...</tool_call>` y sin parada inmediata `<|im_end|>`.
- Las suites de evaluación completas (holdout de 1.500 filas Tool/MCP, GSM8K test, MATH, IFEval) no están publicadas, por lo que el rendimiento fuera de los ejemplos mostrados es desconocido.
- Los runtimes GGUF, vLLM, llama.cpp, Ollama y TGI no ejecutan la arquitectura con fidelidad; el uso queda restringido a MLX en Apple Silicon.
- Los idiomas soportados no están documentados; no hay garantía de calidad multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de fiabilidad no están publicados.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento mezclan `ODC-By-1.0`, `Apache-2.0` y `MIT`, lo que conviene revisar para redistribución derivada.
- El modelo base es una semilla densa de 0,6B con upcycling disperso; la calidad del backbone depende de una fase CPT de solo 773,6M tokens.

## Enlaces

- Hugging Face: https://huggingface.co/kunal0011/omni-7b-instruct-mlx-4bit
- Checkpoint bf16 Instruct: https://huggingface.co/kunal0011/omni-7b-instruct
- Checkpoint bf16 Base: https://huggingface.co/kunal0011/omni-7b-base
- Código fuente y runtime MLX: https://github.com/kunal0011/omni-llm
