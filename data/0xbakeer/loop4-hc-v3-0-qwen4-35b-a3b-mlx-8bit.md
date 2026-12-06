# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-8bit

## Resumen

Loop4-HC v3.0 es un bundle para Apple Silicon que combina los pesos del modelo Qwen4-35B-A3B (en su variante MLX de 8 bits) con un sidecar de adaptación denominado Depth-AttnRes, que introduce recurrencia de profundidad (looped transformer) sobre el modelo base sin modificar los pesos originales. Lo desarrolla el usuario 0xBakeer y se publica bajo licencia Apache-2.0. El problema que aborda es el de mejorar el razonamiento de un MoE de gran tamano mediante pasadas recurrentes sobre un subconjunto de capas, manteniendo compatibilidad total con las herramientas estándar de MLX.

El bundle preserva bit a bit los shards del checkpoint `mlx-community/Qwen4-35B-A3B-8bit` (55,79 GiB, cuantización afín uniforme de 8 bits con `group_size=64`) y anade un sidecar BF16/FP32 de apenas 34,82 MB (BF16) o 69,64 MB (FP32) con 76 tensores puente que se ejecutan en FP32 sobre Metal. Incluye un runner propio (`loop4hc-mlx`) que permite ejecutar el modelo con 1, 2 o 3 pasadas (T=1, T=2, T=3) y con dos modos: Uniform T=3 y Prompt-Split T=3.

Es relevante ahora porque demuestra una via practica para aumentar capacidad de razonamiento en hardware de consumo Apple sin reentrenar el modelo base, con compatibilidad drop-in con `mlx-lm` y verificación de paridad numérica con el checkpoint original. El modelo total declarado en safetensors es de 55.964.637.075 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con recurrencia de profundidad opcional (Depth-AttnRes, looped transformer) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (el nombre del modelo sugiere 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín uniforme (`group_size=64`) en los pesos base; sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 (`model_type: qwen4_moe`, `architectures: Qwen4MoeForConditionalGeneration`) con atención QSA (con KV e indexer) y capas Gated DeltaNet, segun se deduce de la descripcion de las cachés aisladas por pasada. Sobre ese esqueleto, el sidecar Loop4-HC v3.0 introduce un mecanismo de recurrencia de profundidad denominado Depth-AttnRes, compuesto por 76 tensores puente que incluyen `WorkspaceEntry`, `CrossPassMixer` en las capas L15, L19, L23 y L27, y `LoopCD-Hidden`. Estos tensores se ejecutan internamente en FP32 sobre Metal y se castean de vuelta al dtype del stream residual del modelo.

El entrenamiento del sidecar no se detalla en la informacion proporcionada (no se especifican tokens, composicion del dataset ni si hubo RLHF/DPO). Si se documenta la verificacion numerica: diferencia maxima de logits de `0.000000` frente a `mlx-lm` estándar a T=1 y T=3 con puertas inicializadas a cero, y `1.19e-06` de diferencia maxima en FP32 frente a la referencia PyTorch en los 76 tensores del sidecar. La innovacion tecnica principal es la recurrencia de profundidad con cachés QSA KV+indexer y Gated DeltaNet aisladas por pasada, sobre `40 + (T - 1) * 16` capas virtuales (72 slots de caché a T=3), con soporte de fork copy-on-write para el modo Prompt-Split.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, aunque la informacion no detalla capacidades de vision mas alla del tag).
- Razonamiento matematico y resolucion de ecuaciones (los ejemplos de la model card incluyen aritmetica y algebra).
- Razonamiento con modo "thinking" (la model card menciona gráficas de "Less Thinking, Higher Accuracy" y "Thinking Budget Frontier", lo que implica soporte de presupuesto de razonamiento, aunque no se detalla el mecanismo).
- Recurrencia de profundidad configurable (T=1, 2 o 3 pasadas) para aumentar el computo por token.
- Compatibilidad drop-in con `mlx_lm.generate` y con el runner `loop4hc-mlx`.
- Soporte de dos modos de ejecucion: Uniform T=3 y Prompt-Split T=3 (prefill a T=1 con fork de caché y decodificacion a T=3).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas aritmeticos y algebraicos con T=3 pasadas recurrentes, adecuado para entornos Apple Silicon sin GPU dedicada.
- Experimentacion en investigacion sobre looped transformers: el bundle permite comparar T=1, T=2 y T=3 sobre el mismo checkpoint sin reentrenar, util para estudiar el efecto de la recurrencia de profundidad.
- Prototipado de agentes conversacionales en Mac: el runner `loop4hc-mlx` y la API `Loop4HCMlxRunner` permiten integrar el modelo en scripts Python locales con generacion multi-turno.
- Evaluacion de eficiencia de razonamiento: las gráficas de "token compression" y "thinking budget" sugieren su uso para medir el trade-off entre tokens de pensamiento y precision en tareas de razonamiento.
- Desarrollo y depuracion de runners MLX: el paquete incluye un runner standalone verificado contra `mlx-lm`, util como referencia para implementar variantes con recurrencia.
- Inferencia privada en estacion de trabajo Apple: al ejecutarse en local sobre Metal, permite procesar prompts sensibles sin salida a la nube, adecuado para prototipos con datos confidenciales.
- Comparativa de cuantizacion: sirve para evaluar el impacto de la cuantizacion 8-bit frente al sidecar FP32 en la calidad de las pasadas recurrentes.

## Benchmarks y rendimiento

La model card referencia varias imagenes de evaluacion (`benchmark_grid_t1_t2_t3.png`, `vllm_fp8_8suite_grid.png`, `vllm_fp8_thinking_efficiency.png`, `less_thinking_proof.png`) pero no se incluyen los valores numericos en la informacion proporcionada. No se han publicado resultados de benchmarks con cifras en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 60,0 GB; los pesos base son 55,79 GiB en 8 bits, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar el modelo completo con margen para cachés.
- GPU recomendadas: Apple Silicon con Metal (el runner esta verificado en Apple Silicon Metal); no se mencionan GPU NVIDIA, A100 ni H100 en la informacion.
- Cabe en consumer GPU: no aplica en el sentido tradicional; esta disenado para Apple Silicon, no para GPU discretas NVIDIA/AMD.
- Opciones de despliegue: `mlx-lm` (con soporte `qwen4_exp`/`qwen4_moe`), runner `loop4hc-mlx` incluido, API `Loop4HCMlxRunner` y `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (la model card menciona vLLM solo para la evaluacion del modelo base en FP8, no para este bundle).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B MLX 8bit | 55.964.637.075 | no disponible | 8-bit + sidecar BF16/FP32 | Apache-2.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-8bit | no disponible | no disponible | 8-bit | no disponible | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | original (FP8 en evaluacion) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados como base en la informacion proporcionada; no se dispone de datos de rendimiento comparado con cifras.

## Limitaciones y advertencias

- El sidecar anade computo por token proporcional al numero de pasadas (T=3 implica 72 slots de cache en lugar de los de una sola pasada), lo que incrementa el uso de memoria y la latencia.
- El modelo esta disenado y verificado exclusivamente para Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- La cuantizacion 8-bit del base puede degradar la calidad frente al modelo original en FP8/FP16; el sidecar se ejecuta en FP32 para mitigar, pero el base sigue cuantizado.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- No se especifican idiomas soportados; el uso multilingue no esta garantizado.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las condiciones del modelo base Qwen4-35B-A3B y de la variante MLX de la comunidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente y sin validacion externa.
- Las capacidades de vision implicitas en el pipeline `image-text-to-text` no se detallan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-8bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion MLX: no disponible en la informacion proporcionada.
