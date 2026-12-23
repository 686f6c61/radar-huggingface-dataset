# disillusioned/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

`disillusioned/Qwen3.8-27B-Uncensored-NVFP4` es una cuantización NVFP4 (4 bits) del modelo `orcarouter/Qwen3.8-27B-Uncensored`, una versión "abliterated" (sin mecanismos de rechazo) de Qwen3.8-27B, un modelo multimodal de tipo vision-language con arquitectura híbrida que combina atención completa con atención lineal (Gated DeltaNet). El autor de la cuantización es el usuario de Hugging Face `disillusioned`, mientras que el modelo base en BF16 proviene de OrcaRouter.

La relevancia de esta ficha radica en que reduce el peso de todos los módulos lineales del modelo de lenguaje a FP4 (formato E2M1 con escalas FP8-E4M3 en grupos de 16), dejando en BF16 el `lm_head`, los embeddings, la torre de visión, las convoluciones cortas y la cabeza MTP. Según la model card, los pesos ocupan 18,6 GiB con la torre de visión cargada, lo que permite contextos largos (hasta 131.072 tokens en las pruebas del autor) en una GPU de 32 GB.

El modelo está orientado a casos de uso de red teaming, seguridad ofensiva y evaluación de IA, dado su carácter "uncensored" y su licencia Apache 2.0. El repositorio tiene 40,3 GB de tamaño y 104 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y atención lineal (Gated DeltaNet), más torre de visión y cabeza MTP |
| Parametros totales | No disponible (el nombre indica 27B, pero el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens probados con vLLM en la model card |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en grupos de 16 con escalas FP8-E4M3); capas lineales del LM en FP4, resto en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es una versión abliterated de Qwen3.8-27B, con arquitectura híbrida que combina capas de atención completa con capas de atención lineal Gated DeltaNet, además de una torre de visión (pipeline `image-text-to-text`) y una cabeza MTP (Multi-Token Prediction) que permite decodificación especulativa. La cuantización NVFP4 se aplicó a todas las capas lineales del modelo de lenguaje: atención completa, atención lineal (Gated DeltaNet) y MLP. Se mantuvieron en BF16 el `lm_head`, los embeddings, la torre de visión, las convoluciones cortas y la cabeza MTP.

La cuantización se realizó con `llm-compressor` 0.15.0 y `compressed-tensors` 0.20.1, usando 256 muestras de calibración de hasta 4.096 tokens, mitad de `oyildirim/cyberstrike-sft-120k` y mitad de `mlabonne/open-perfectblend`. La calibración solo mide rangos de valores, no entrena el modelo. Se aplicaron escalas globales compartidas para los pares de capas que vLLM empaqueta juntas (`q/k/v_proj`, `gate/up_proj`, `in_proj_qkv`+`in_proj_z` e `in_proj_b`+`in_proj_a`). La pérdida de validación en 320 filas de chat retenidas (496.823 tokens de Q&A de seguridad, uso de herramientas, chat y código) fue de 0,634 para el BF16 original y 0,655 para esta versión NVFP4, ambas evaluadas con vLLM.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (parser `qwen3` en vLLM).
- Comprensión de imágenes y texto (vision-language, pipeline `image-text-to-text`).
- Llamada a funciones y herramientas (function calling), con parser `qwen3_xml` en vLLM; la model card reporta 58/60 llamadas correctas a `web_search` en una prueba de 60 muestras con cuatro herramientas ofrecidas.
- Capacidades de agente y razonamiento multi-paso con seguimiento de resultados de herramientas.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante la cabeza MTP (hasta 307 tok/s con un token especulativo en B300).
- Recuperación de información en contextos largos: 4 de 4 códigos ocultos recuperados en un prompt de 120.000 tokens.
- Modo "uncensored" (sin mecanismos de rechazo) por ablación del modelo base, orientado a red teaming y seguridad ofensiva.

## Casos de uso

- Red teaming y evaluación de seguridad de IA: el modelo, al estar abliterated, permite generar y analizar contenido que los modelos alineados rechazarían, lo que lo hace útil para pruebas de robustez, generación de casos adversarios y auditoría de sistemas de moderación.
- Investigación en seguridad ofensiva: la calibración incluye datos de `cyberstrike-sft-120k` y la model card lo etiqueta como `ai-red-team`, por lo que encaja en tareas de análisis de vulnerabilidades y reproducción de exploits en entornos controlados.
- Agentes con uso de herramientas en producción: soporta function calling con parser `qwen3_xml` en vLLM y la model card valida el seguimiento de resultados de herramientas, lo que permite integrarlo en pipelines de agentes que consultan APIs o ejecutan comandos.
- Procesamiento de documentos largos con imágenes: con contexto de hasta 131.072 tokens y torre de visión, puede analizar informes extensos, capturas o diagramas junto con texto en una sola pasada.
- Generación y revisión de código en pipelines de CI/CD: la validación incluye código y la model card reporta uso de herramientas como `bash`, lo que permite integrarlo en flujos de análisis estático o generación de parches.
- Despliegue en GPU de 32 GB con contexto largo: al ocupar 18,6 GiB los pesos con visión, deja margen para KV cache en FP8 y contextos de decenas de miles de tokens en tarjetas consumer de gama alta o profesionales de 32 GB.
- Investigación académica sobre cuantización FP4: el repo incluye `quant_info.json` con versiones, receta, estadísticas de calibración y grupos de escala compartida, útil para reproducir y comparar métodos de cuantización NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados en la model card son:

| Metrica | Valor |
|---|---|
| Pérdida de validación (BF16 origen) | 0,634 |
| Pérdida de validación (NVFP4) | 0,655 |
| Recuperación en contexto de 120k tokens | 4/4 códigos |
| Llamada a herramienta correcta (60 muestras) | 58/60 `web_search` |
| Decode single stream (B300) | 206 tok/s |
| Prefill (prompt de 11k tokens, B300) | 53.043 tok/s |
| Decode con MTP especulativo (1 token) | 307 tok/s |
| Tamaño de pesos con visión | 18,6 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,6 GiB de pesos con la torre de visión cargada, más KV cache en FP8 para el contexto deseado. Con 131.072 tokens de contexto se requiere una GPU de 32 GB o superior según las pruebas del autor.
- GPU recomendadas: NVIDIA B300 (probado por el autor con vLLM 0.34.0); cualquier GPU con soporte NVFP4 y al menos 24-32 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB o más si se reduce el contexto; en 32 GB (por ejemplo, RTX 5090) permite contextos largos según la model card.
- Opciones de despliegue: vLLM 0.34.0 (probado), con `--kv-cache-dtype fp8`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y, opcionalmente, `--speculative-config.method mtp --speculative-config.num_speculative_tokens 1`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 206 tok/s en decode single stream y 53.043 tok/s de prefill en un prompt de 11k tokens en B300; 307 tok/s con decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Qwen3.8-27B-Uncensored-NVFP4 | No disponible (nombre indica 27B) | 131.072 tokens probados | NVFP4 (4-bit) | Apache 2.0 | Hugging Face, 104 descargas |
| orcarouter/Qwen3.8-27B-Uncensored | No disponible (nombre indica 27B) | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Build NVFP4 + FP8 de orcarouter | No disponible | No disponible | NVFP4 + FP8 (atención lineal en FP8) | Apache 2.0 | Hugging Face (mencionado en la model card) |

La diferencia principal frente al build NVFP4 + FP8 de orcarouter es que esta versión cuantiza también la atención lineal (Gated DeltaNet) a FP4, lo que reduce el tamaño de pesos y deja más margen para contexto largo en una GPU de 32 GB. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): no aplica mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o peligroso. Su uso en producción requiere filtros y políticas de moderación externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la pérdida de validación de 0,655 en NVFP4 frente a 0,634 en BF16 indica una degradación pequeña pero medible por la cuantización.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La cuantización NVFP4 solo es compatible con hardware y runtimes que soporten FP4 (vLLM con compressed-tensors); no se menciona soporte en llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el carácter abliterated del modelo traslada al usuario la responsabilidad legal y ética sobre los contenidos generados.
- El recuento de parámetros del repositorio no está verificado; el tamaño real de pesos debe inferirse del repo (40,3 GB) y de la model card (18,6 GiB en NVFP4), no del nombre del modelo.
- La calibración se realizó con datos de seguridad y chat; el rendimiento en dominios muy distintos (por ejemplo, matemáticas o visión médica) no está validado.
- La cabeza MTP y la torre de visión se mantienen en BF16, por lo que el ahorro de memoria es menor que si se cuantizaran también.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- OrcaRouter: https://www.orcarouter.ai
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Dataset de calibración 1: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset de calibración 2: https://huggingface.co/datasets/mlabonne/open-perfectblend
