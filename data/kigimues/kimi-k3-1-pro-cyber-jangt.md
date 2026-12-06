# kigimues/Kimi-K3.1-Pro-CYBER-JANGT

## Resumen

Kimi-K3.1-Pro-CYBER-JANGT es una redistribución cuantizada y "desalineada" (uncensored) del modelo multimodal Moonshot Kimi K3.1 Pro, publicada por el usuario kigimues bajo el paraguas de DealignAI. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con aproximadamente 141.750 millones de parámetros totales, y añade un encoder de visión nativo MoonViT-V2, contexto de hasta 1M de tokens mediante los mecanismos KDA (Kimi Delta Attention) y DSA (DeepSeek Sparse Attention), y modo de razonamiento extendido con niveles low/high/max. La variante JANGT hace referencia a un formato de pesos "Pure Ragged" (405,93 GB) empaquetado para su despliegue sobre clústeres de 4× NVIDIA DGX Spark.

El modelo resuelve el problema de ejecutar un LLM multimodal de gran tamaño en hardware de borde (edge) de NVIDIA, con un runtime nativo en C++/CUDA/Rust que evita Python, PyTorch, vLLM o SGLang, y que sirve APIs compatibles con OpenAI y Anthropic. La inclusión de un drafter especulativo DFlash2 integrado permite decodificación especulativa con paridad greedy exacta, lo que se traduce en velocidades de generación de entre 20 y 46 tok/s en un solo DGX Spark.

Es relevante ahora porque demuestra un patrón de despliegue de modelos MoE de ~140B en clústeres de 4 nodos con memoria unificada de 128 GB por nodo, sin necesidad de GPUs de centro de datos, y porque su licencia "dealignai-community-v0.3" y su naturaleza uncensored lo sitúan en un nicho concreto de uso (investigación de alineación, red teaming, generación sin filtros), alejado de los usos comerciales convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con vision encoder MoonViT-V2, atencion KDA + DSA |
| Parametros totales | 141.754.080.000 (~141,75 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.320 tokens (1M, sin duplicacion de KV) |
| Tipos de cuantizacion | Pesos "Pure Ragged JANGT" empaquetados en contenedores .k3w (91,72 GiB por Spark); no disponible el detalle de bits por tensor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | dealignai-community-v0.3 (licencia "other", ver LICENSE del repo) |
| Formato de pesos | safetensors + contenedor propietario .k3w para el runtime DGX Spark; repo de 411,6 GB |
| Modelo base | moonshotai/Kimi-K3.1-Pro (relacion: quantized) |
| Pipeline | image-text-to-text (multimodal vision-lenguaje) |
| Libreria | transformers (custom_code) |
| Modo de razonamiento | Extended Thinking con niveles low / high / max (por defecto max) |
| Drafter especulativo | DFlash2 integrado (K=6, T=0) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Moonshot Kimi K3.1 Pro, que emplea una arquitectura MoE con 93 capas y un encoder de vision nativo MoonViT-V2 en BF16. La innovacion arquitectonica principal es la combinacion de KDA (Kimi Delta Attention) con DSA (DeepSeek Sparse Attention), que permite un contexto de 1M de tokens con "zero-duplication" de paginas KV, es decir, sin replicar el cache de atencion entre los nodos del clúster. El modelo incorpora un drafter especulativo DFlash2 empaquetado en el directorio `dflash2/`, que se usa para decodificacion especulativa adaptativa con paridad greedy exacta respecto a la generacion sin drafter.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card no documenta el proceso de "de-alineamiento" (dealign) aplicado por DealignAI, mas alla de la etiqueta `uncensored` y la referencia a la licencia community. El runtime nativo documentado (repositorio `kimi-k3.1-dealign-dgx-spark`) implementa un servidor multi-API con `reasoning_effort` por defecto en "max", `tool_choice` configurable y vision MoonViT-V2 en los tres endpoints (OpenAI chat, OpenAI responses y Anthropic messages).

## Capacidades

- Generacion de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) con el encoder MoonViT-V2.
- Razonamiento extendido con modo thinking configurable en tres niveles (low, high, max; max por defecto).
- Generacion de codigo: la model card reporta pruebas con TypeScript y refactorizacion de codigo.
- Razonamiento matematico y logico: se documentan pruebas de matematicas y logica con `reasoning="max"`.
- Tool calling / function calling: soporte de `tool_choice` en modos `auto` y `required`, y funcion forzada.
- Compatibilidad con APIs de agentes: OpenAI `/v1/chat/completions`, OpenAI `/v1/responses` (incluye `previous_response_id`) y Anthropic `/v1/messages` + `/v1/messages/count_tokens`, lo que permite usar clientes como Codex CLI, Claude Code, Cursor o Cline.
- Contexto largo: recuperacion exacta en needle-in-a-haystack sobre 21.832 tokens via HTTP, y prefill acumulado hasta 1M de tokens.
- Multilingue limitado a ingles y chino.
- Capacidad "uncensored": el modelo se distribuye sin los filtros de alineacion del original, orientado a generacion sin restricciones.
- Decodificacion especulativa integrada (DFlash2) con paridad greedy exacta.

## Casos de uso

- Despliegue en clúster de borde con 4× DGX Spark: el runtime nativo `k3spark` permite arrancar el modelo completo en unos 13,6 s (15,55 s con vision) y servir peticiones HTTP sin Python, PyTorch, vLLM ni NCCL, lo que simplifica la operacion en entornos con hardware NVIDIA GB10.
- Atencion al cliente automatizada multi-turno: con 1M de tokens de contexto y prefix cache con paridad exacta (431.172 tok/s efectivos en hit completo de 2.048 tokens, TTFT de 4,75 ms), se pueden mantener historiales largos y prompts de sistema compartidos sin recalcular.
- Generacion de codigo en produccion: soporta tool calling y APIs compatibles con OpenAI y Anthropic, por lo que se puede integrar en pipelines tipo Codex CLI o Claude Code para refactorizacion (la model card reporta 43,62 tok/s en refactorizacion de codigo via SSE).
- Analisis de documentos e imagenes: al ser image-text-to-text con MoonViT-V2, sirve para extraccion de informacion de capturas, diagramas o documentos escaneados dentro de un flujo multimodal.
- Red teaming y research de alineacion: al ser una variante uncensored, es adecuado para estudiar comportamientos sin filtros, generar conjuntos de datos adversarios o evaluar robustez de clasificadores.
- Recuperacion sobre corpus largos (RAG de contexto masivo): el prefill acumulado de 1M tokens a 350,2 tok/s y la recuperacion exacta en needle-in-a-haystack permiten indexar y consultar documentos extensos en una sola pasada.
- Agentes multi-paso con razonamiento: el modo `reasoning_effort="max"` y el soporte de `previous_response_id` encajan en flujos de agentes que encadenan llamadas con estado persistente.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de runtime sobre 4× NVIDIA DGX Spark (GB10, SM12.1a, 128 GB LPDDR5X-8533 por nodo), no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible para esas metricas.

| Metrica de runtime | Valor medido | Detalle |
|---|---|---|
| Carga de pesos O_DIRECT NVMe (366,89 GiB) | 42,22 - 42,37 GB/s | 9,45 s max en 4 Sparks |
| Cold boot total del clúster | 13,64 s (15,55 s con MoonViT-V2) | Listo para HTTP |
| Prefix cache 2.048/2.048 full hit | 431.172 tok/s efectivos | TTFT 4,75 ms, paridad greedy exacta |
| Prefix cache 4.096 + 64 compartido | 7.896,5 tok/s efectivos | TTFT 526,82 ms |
| Cold prefill 512 tokens | 427,4 tok/s | 1,20 s |
| Cold prefill 2.048 tokens | 598,9 tok/s | 3,42 s |
| Cold prefill 4.096 tokens | 563,8 tok/s | 7,26 s |
| Cold prefill 8.192 tokens | 524,2 tok/s | 15,63 s |
| Cold prefill 16.384 tokens | 504,5 tok/s | 32,47 s |
| Cold prefill 32.768 / 65.536 / 100.000 tokens | 488,9 / 480,1 / 464,6 tok/s | 67,02 / 136,50 / 215,25 s |
| Prefill acumulado 0 a 1M tokens | 350,2 tok/s | 2.993,30 s |
| Decodificacion B=1 con DFlash2 (K=6, T=0) | 41,86 - 46,13 tok/s | 109,2 ms/step, 4,57-5,04 tokens/step |
| HTTP SSE refactorizacion codigo (T=0) | 43,62 tok/s (37,59 tok/s E2E) | - |
| HTTP SSE razonamiento max matematicas (T=0) | 33,58 tok/s | Sin drops de reasoning_content |
| HTTP SSE TypeScript (T=0) | 33,32 - 33,88 tok/s | 32,03-32,39 tok/s E2E |
| HTTP SSE razonamiento extendido (effort=high, T=0,6) | 27,51 tok/s | 26,33 tok/s E2E |
| HTTP SSE prosa tecnica (T=0,6) | 20,35 tok/s | 19,86 tok/s E2E |

## Requisitos de hardware

- VRAM / memoria unificada: el bundle completo ocupa 405,93 GB en disco y 366,89 GiB de pesos empaquetados; el despliegue documentado requiere 4 nodos con 128 GB de memoria unificada LPDDR5X cada uno (512 GB agregados), con 9,1-11,7 GiB de RAM libre por Spark tras el arranque.
- GPU recomendadas: 4× NVIDIA DGX Spark (GB10, SM12.1a) como configuracion nativa y validada. No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no cabe en una GPU de consumo individual; el modelo requiere un clúster multi-nodo con interconexion RDMA.
- Red: anillo dual-200GbE ConnectX-7 RoCEv2 sin switch entre los 4 nodos.
- Opciones de despliegue: runtime nativo `k3spark` (binarios C++20/CUDA 13/ibverbs RDMA/Rust, ~10,2 MB) con servidor `k3front` que expone APIs OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (TTFT de 4,75 ms en full hit de prefix cache; 33-46 tok/s en decodificacion single-stream; 350-599 tok/s en prefill).
- Almacenamiento: contenedor .k3w de 91,72 GiB por Spark generado mediante `./k3spark pack`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-CYBER-JANGT (este) | ~141,75 B (MoE) | 1M | Texto + vision | dealignai-community-v0.3 | 4× DGX Spark, runtime nativo |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la informacion | 1M (heredado) | Texto + vision | licencia del autor original (no disponible) | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre benchmarks academicos ni sobre otros modelos comparables en la documentacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Modelo uncensored: la variante CYBER elimina los filtros de alineacion del original, por lo que puede generar contenido danino, ilegal o sesgado; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de tasa de alucinacion; el modo de razonamiento extendido no garantiza correccion.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como idioma soportado.
- Licencia "dealignai-community-v0.3" con clausula de atribucion (credito a DealignAI y enlace al repo); las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el archivo LICENSE.
- Hardware muy especifico: el despliegue validado requiere 4× DGX Spark con ConnectX-7; no hay soporte documentado para GPUs de centro de datos convencionales ni para stacks como vLLM o llama.cpp.
- Contexto de 1M tokens con coste de prefill alto: 2.993 s para llenar el contexto completo a 350,2 tok/s, lo que limita su uso interactivo en prompts muy largos sin prefix cache.
- Formato de pesos propietario (.k3w) y `custom_code` en transformers: la portabilidad a otros runtimes no esta garantizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-06): madurez y soporte comunitario no verificables.
- Sin datos publicados de benchmarks academicos (MMLU, HumanEval, GSM8K) que permitan comparar calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kigimues/Kimi-K3.1-Pro-CYBER-JANGT
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio del runtime 4× DGX Spark: https://github.com/jjang-ai/kimi-k3.1-dealign-dgx-spark
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Cuenta de X de DealignAI: https://x.com/dealignai
