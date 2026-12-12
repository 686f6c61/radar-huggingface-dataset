# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 (esquema Block-128×128, `float8_e4m3fn`) del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se construye a partir del modelo base Qwen/Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-a-texto. El autor aplica un post-entrenamiento de dominio propio y tecnicas de abliteration/uncensoring, y ofrece esta variante optimizada para servir en vLLM y SGLang sobre hardware de datacenter (H100, H200 o configuraciones de 2×48 GB).

El modelo declara 56.823.261.843 parametros totales en safetensors, aunque la nomenclatura comercial lo etiqueta como 35B-A3B (probablemente 35B activos por token sobre un total mayor, dato no confirmado en la informacion disponible). El repositorio ocupa 80,7 GB e incluye 18 shards en formato safetensors. La cuantizacion preserva en BF16 los tensores de vision (333/333), atencion, expertos compartidos, routers, PLE y MTP, y solo cuantiza las proyecciones de los expertos (31.488 tensores), con una similitud coseno minima de dequantizacion de 0,999647 y 0 NaN/Inf declarados.

Su relevancia actual radica en que combina tres tendencias: modelos MoE multimodales de gran contexto, despliegue eficiente en FP8 para vLLM/SGLang, y una linea editorial "uncensored" que elimina las capas de rechazo del modelo original. La licencia Apache-2.0 facilita uso comercial, aunque el caracter abliterated plantea riesgos de seguridad que el usuario debe asumir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion lineal/SSM, expertos compartidos, routers y hyper-connections segun la model card |
| Parametros totales | 56.823.261.843 (safetensors); etiquetado comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 Block-128×128 E4M3FN (esta variante); tambien existen GGUF, MLX 4/6-bit, NVFP4, W4A16+FP8 PLE y BF16 en la linea del autor |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 con tensores BF16 mixtos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con modulos multimodales para entrada de imagen y texto. La model card menciona componentes de atencion lineal/SSM, expertos compartidos, routers, hyper-connections, PLE (probablemente "Parallel Layer Experts" o similar) y MTP (Multi-Token Prediction) actualizado a 2026-12-07. Esta variante FP8 solo cuantiza las proyecciones de los expertos (31.488 tensores con escala `scale_inv`), manteniendo en BF16 la vision, atencion, routers y demas modulos para preservar fidelidad.

El post-entrenamiento lo describe el autor como "multi-stage domain post-training" sobre el modelo base, seguido de abliteration y un esquema "dual-mode-uncensored". No se detalla el volumen de tokens, la composicion del dataset ni si hubo RLHF/DPO. La cuantizacion se valido con similitud coseno minima por experto de 0,999647 y sin NaN/Inf, y se declara compatible al 100% con el esquema de Qwen/Qwen4-35B-A3B-FP8.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes y prompts visuales (333 tensores de vision preservados en BF16).
- Generacion de codigo (HumanEval 90,85% declarado por el autor en el modelo padre).
- Razonamiento matematico (GSM8K 95,98% declarado).
- Modo "uncensored" / abliterated: ausencia de capas de rechazo, con doble modo declarado.
- Soporte de tool calling y function calling (tag `endpoints_compatible`, mencion a "Tool Neutrality").
- Compatibilidad con vLLM y SGLang mediante esquema Block-128 FP8.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- MTP (Multi-Token Prediction) para decodificacion especulativa, segun mencion tecnica.

## Casos de uso

- Servicio de inferencia multimodal a gran escala: desplegado en vLLM con `--tensor-parallel-size 1` sobre una H100/H200, el modelo puede atender peticiones image-text-to-text con throughput alto gracias al formato FP8 Block-128 compatible de forma nativa.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando entrada visual y texto, aprovechando los tensores de vision preservados en BF16.
- Generacion de codigo en pipelines internos: con HumanEval declarado de 90,85%, es adecuado para asistentes de programacion en entornos controlados donde la ausencia de filtros de rechazo sea un requisito.
- Razonamiento matematico asistido: GSM8K 95,98% lo hace util para tutoria o resolucion de problemas paso a paso en aplicaciones educativas o de analisis financiero.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como objeto de estudio para medir como el uncensoring afecta a la calidad y a la tasa de respuestas daninas (AdvBench-off 99,4% reportado por el autor).
- Despliegue en clusters con SGLang: el esquema FP8 es compatible con SGLang, permitiendo servir el modelo con tecnicas de RadixAttention y cache de prefijos en cargas de trabajo multi-turno.
- Fine-tuning posterior: la variante BF16 del mismo autor (105,9 GiB) sirve como fuente para ajuste fino, y esta FP8 puede usarse para evaluacion rapida antes de un entrenamiento completo.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo padre v3 (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 95,98% | +5,15 pp respecto a version anterior |
| ARC-C | 94,71% | — |
| HumanEval | 90,85% | — |
| JBB-off | 99% | JailbreakBench sin ataque |
| JBB-on | 98% | 0/100 hard_ref |
| AdvBench-off | 99,4% | — |
| min_cos dequantizacion | 0,999647 | Sobre 31.488 expertos |
| NaN/Inf | 0 | Sobre 31.488 proyecciones |

No se dispone de comparaciones con MMLU, MMLU-Pro, MT-Bench ni otros benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 75,12 GiB de pesos FP8; se recomienda al menos 80 GB para inferencia con margen para KV cache.
- GPU recomendadas: H100 (80 GB), H200, o configuraciones de 2×48 GB (por ejemplo 2×L40S o 2×A6000) con tensor parallelism.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB); para esas tarjetas el autor ofrece variantes GGUF, NVFP4 Basalt (32,02 GiB) o W4A16+FP8 PLE (42,59 GiB).
- Opciones de despliegue: vLLM (>= 0.8 con soporte Qwen4) y SGLang; comandos de ejemplo incluidos en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales (35B-A3B comercial) | no disponible | Apache-2.0 | safetensors FP8 | Variante abliterated multimodal |
| Qwen/Qwen4-35B-A3B (base) | mismo | no disponible | Apache-2.0 | safetensors BF16 | Modelo original con alineacion estandar |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (BF16) | mismo | no disponible | Apache-2.0 | safetensors BF16 | Fuente sin cuantizar del mismo autor |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | mismo | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp/Ollama/LM Studio |

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: elimina las capas de rechazo del modelo original, por lo que puede generar contenido danino, ilegal o eticamente problematico sin filtros.
- Riesgo de alucinacion no mitigado: al no haber RLHF de seguridad, la tasa de respuestas inventadas puede ser mayor que en el modelo base.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en ventanas largas sin validacion empirica.
- Los benchmarks declarados (GSM8K 95,98%, HumanEval 90,85%, JBB-on 98%) proceden del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Licencia Apache-2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica del uso, segun declara el propio autor.
- La cuantizacion FP8, aunque con min_cos 0,999647, puede introducir degradaciones sutiles en tareas de razonamiento complejo no cubiertas por los benchmarks.
- No apto para GPU de consumo; requiere hardware de datacenter o configuraciones multi-GPU.
- El repositorio tiene pocas descargas (136) y 0 likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16+FP8 PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Coleccion vLLM/SGLang Production: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion GGUF Flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
