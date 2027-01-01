# Ilia-Iliev/Qwen4-35B-A3B-W8A8

## Resumen

Qwen4-35B-A3B-W8A8 es una conversión comunitaria, realizada por el usuario Ilia-Iliev, del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 a cuantización INT8 W8A8 (pesos y activaciones en 8 bits) para los expertos enrutados de su arquitectura MoE. El objetivo declarado es optimizar el *prefill* en dos NVIDIA RTX 3090 de 24 GB, aprovechando los Tensor Cores INT8 nativos de la arquitectura Ampere, que carece de aritmética FP8 nativa. El modelo no reduce el uso de VRAM respecto al FP8: ambos formatos leen un byte por peso.

La relevancia de esta ficha radica en que es un ejemplo de requantización sin calibración ni ajuste fino, usando el formato `compressed-tensors`, directamente cargable por vLLM estándar sin parches personalizados. Los metadatos del Hub indican 56.823.261.843 parámetros en los pesos completos, un tamaño de repositorio de 60,3 GB y un límite de contexto de configuración de 122.880 tokens en el preset de despliegue incluido. La licencia es Apache 2.0.

Se trata de un artefacto de despliegue orientado a un hardware concreto (2 × RTX 3090, TP=2, texto únicamente), no de un modelo nuevo: no se ha entrenado ni ajustado, y sus capacidades son las heredadas del modelo base Qwen4-35B-A3B-FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con expertos compartidos, cabeza LM en BF16 y tabla n-gram en CPU en FP8 |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | 122.880 tokens (límite del preset de despliegue) |
| Tipos de cuantizacion | INT8 W8A8 en expertos enrutados (formato `compressed-tensors`); atención, expertos compartidos y LM head en BF16; tabla n-gram en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4 con aproximadamente 35B de parámetros en el nombre y ~3B activos por token según la nomenclatura A3B, aunque los metadatos del Hub reportan 56,8B de parámetros totales en los pesos. Solo los expertos enrutados (proyecciones gate, up y down) están cuantizados a INT8 W8A8; la atención, los expertos compartidos y la LM head permanecen en BF16, y la tabla n-gram usada para decodificación especulativa (MTP) permanece en FP8 en CPU y ocupa unos 20,5 GB de memoria de host.

El proceso de conversión consistió en decodificar los bloques FP8 de 128 × 128 con sus escalas en FP32, redondear a BF16 y cuantizar cada fila de salida simétricamente a INT8 con paso igual al máximo absoluto de la fila dividido por 127 (con suelo en 1e-30). No se empleó datos de calibración ni ajuste fino. En inferencia, vLLM cuantiza dinámicamente las activaciones por token para las dos multiplicaciones de matriz de cada experto. El preset de despliegue usa TP=2, chunks de prefill de 4.096 tokens, tres tokens borrador MTP, *prefix caching* y 768 MiB de KV cache en NVFP4 por GPU.

## Capacidades

- Generación de texto en modo *chat* mediante plantilla compatible con la API OpenAI de vLLM.
- Razonamiento con modo *thinking* activable o desactivable (`enable_thinking` en `chat_template_kwargs`); el preset y las mediciones se realizaron con thinking desactivado.
- Decodificación especulativa con MTP (multi-token prediction) y tres tokens borrador.
- Procesamiento de prompts largos, con ventana configurada de hasta 122.880 tokens y *prefix caching* para turnos repetidos.
- Capacidades heredadas del modelo base Qwen4-35B-A3B-FP8 (código, matemáticas, tool calling, agentes, multilingüismo), aunque **no verificadas** en esta conversión: las pruebas publicadas solo cubren MMLU-Pro, GSM8K y perplejidad.
- Restricción explícita: solo texto; la inferencia multimodal no ha sido probada según la model card.

## Casos de uso

- **Servicio de chat sobre dos RTX 3090**: el modelo cabe en 2 × 24 GB con ~18,75 GiB de memoria de carga por GPU, y el preset incluido arranca un servidor compatible con OpenAI en 127.0.0.1:8081. Es el caso de uso directamente validado por el autor.
- **Revisión de código con prompts largos en pipeline de CI**: las mediciones de *code-review sweeps* con prompts de ~27k y ~97k tokens muestran tiempos hasta primer token de 2,945 s y 10,975 s, un 9–10% mejores que el FP8 equivalente; adecuado para revisiones de PR completos en entornos con hardware Ampere.
- **Despliegue en infraestructura Ampere sin FP8**: en GPUs con Tensor Cores INT8 pero sin aritmética FP8 nativa (RTX 3090, A100), esta versión evita la emulación de FP8 con Marlin y usa kernels Triton con INT8 nativo (etiqueta `rtx-3090` en el repo).
- **Generación con contexto largo y caché reutilizada**: el preset activa *prefix caching*; la medición de 24 turnos con caché dio 40,65 s frente a 40,76 s del FP8, lo que permite sistemas de preguntas encadenadas sobre documentos de ~100k tokens.
- **Evaluación comparativa de cuantización**: el repo incluye sondas de MMLU-Pro (784/1400 vs 782/1400), GSM8K (214/224 vs 213/224) y perplejidad (4,6107 vs 4,6097), útiles como referencia para investigar degradación de W8A8 sobre FP8.
- **Prototipado de agentes con tool calling**: al exponer una API compatible con OpenAI vLLM, se puede conectar a frameworks de agentes; no obstante, la model card advierte que la calidad de tool-use y código no ha sido validada en esta conversión.

## Benchmarks y rendimiento

Mediciones publicadas por el autor, con el mismo preset de servicio en dos RTX 3090 a 280 W, sin NVLink ni peer-to-peer, batch size 1. FP8 usó Marlin; W8A8 usó Triton con las teselas incluidas, sin fusionar:

| Metrica | FP8 (upstream) | W8A8 (esta version) |
|---|---:|---:|
| Prefill efectivo (tokens/s) | 8.042 | 8.887 |
| Mediana TTFT, prompt ~27k (6 peticiones) | 3,261 s | 2,945 s |
| Mediana TTFT, prompt ~97k (2 peticiones) | 12,133 s | 10,975 s |
| Decode con especulacion (tokens/s) | 234,3 | 228,9 |
| Total de 24 turnos con cache | 40,76 s | 40,65 s |
| Total de 50 peticiones | 126,26 s | 122,04 s |
| Memoria de carga por GPU (no pico) | 18,89 GiB | 18,75 GiB |

Sondas de calidad (decodificación greedy, thinking desactivado, semilla 3090):

| Sonda | FP8 (upstream) | W8A8 (esta version) |
|---|---:|---:|
| MMLU-Pro, elección forzada | 782/1.400 | 784/1.400 |
| GSM8K, entero final estricto | 213/224 | 214/224 |
| Perplejidad en pasajes cortos fijos | 4,6097 | 4,6107 |

Divergencia sobre 9.216 predicciones con *teacher forcing* (WikiText-2, código Python y soluciones GSM8K retenidas): KL media de vocabulario completo(FP8 ‖ W8A8) = 0,0414 nats/token y 93,23% de acuerdo top-1; una repetición FP8 contra sí misma dio 0,0343 nats/token y 93,91%, por lo que el ruido de referencia no está separado de la degradación de la cuantización. El intervalo bootstrap del cambio en decode es −4,27% a −0,36%. El autor indica explícitamente que estas cifras no son benchmarks oficiales ni evidencia de calidad equivalente en código, tool-use o contexto largo.

## Requisitos de hardware

- **VRAM estimada**: no cabe en una sola RTX 3090 (24 GB); requiere dos GPUs en tensor-parallel 2, con ~18,75 GiB por GPU de memoria de carga (no el pico). La cuantización no reduce el espacio frente a FP8, ya que ambos formatos ocupan un byte por peso.
- **Memoria de host**: el checkpoint ocupa 60,3 GB en disco; la tabla n-gram FP8 del modelo base consume ~20,5 GB de RAM de host; el autor indica 64 GB de RAM de host y NVMe en su equipo de pruebas.
- **GPU recomendadas**: el preset está ajustado a 2 × RTX 3090 (Ampere, Tensor Cores INT8). A100 y GPUs Ampere de mayores dimensiones compartirían la ventaja de aritmética INT8 nativa, pero la model card indica que otros modelos de GPU no han sido probados. H100 y RTX 4090 no se han validado.
- **Opciones de despliegue**: vLLM (librería declarada en el repo), concretamente nightly `0.36.0rc1.dev619+gc846675a6` con Python 3.13 gestionado por `uv` y `uv.lock`. El lanzador `deploy/serve.sh` usa `--trust-remote-code` y `VLLM_TUNED_CONFIG_FOLDER` con las teselas MoE para RTX 3090. En el log de arranque debe aparecer `TritonExperts [w=int8, a=int8]` en 40 capas principales y una capa MTP. No se ha probado llama.cpp, Ollama ni TGI, y el autor advierte de no añadir flags de cuantización en línea.
- **Latencia y throughput**: véanse los valores de la tabla de benchmarks (8.887 tokens/s de prefill efectivo, 228,9 tokens/s de decode con especulación, TTFT de 2,945 s para ~27k tokens en TP=2 con batch size 1). El throughput depende de los prompts y de la tasa de aceptación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8 (este) | 56,8B totales (metadatos Hub) | 122.880 tokens (preset) | Prefill 8.887 tok/s; decode 228,9 tok/s; MMLU-Pro 784/1400 en sonda propia | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Qwen/Qwen4-35B-A3B-FP8 (base) | mismos metadatos de pesos en origen (no confirmado) | mismo preset asumido | Prefill 8.042 tok/s; decode 234,3 tok/s; MMLU-Pro 782/1400 | Apache 2.0 (heredada) | Hugging Face oficial |
| Otras alternativas Qwen de 30–70B en W8A8 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es únicamente contra el checkpoint FP8 del que deriva: W8A8 gana ~10% en TTFT y ~10,5% en prefill efectivo, pierde ~2,3% en decode y ocupa 0,14 GiB menos por GPU en memoria de carga. No hay en la información proporcionada otros modelos cuantizados comparables de la misma familia.

## Limitaciones y advertencias

- **Solo expertos enrutados cuantizados**: atención, expertos compartidos y LM head permanecen en BF16; no se espera ni se ha producido reducción de VRAM frente al FP8, por lo que el modelo no cabe en una sola RTX 3090.
- **Degradación menor pero medible**: la KL media frente al FP8 es 0,0414 nats/token y el acuerdo top-1 del 93,23%, con un margen de variabilidad de la propia referencia (0,0343 nats/token) que impide atribuir toda la diferencia a la cuantización.
- **Validación restringida**: solo se probaron dos RTX 3090, TP=2, batch size 1, texto únicamente, thinking desactivado y decodificación greedy en las sondas. Otros layouts de tensor parallel, otros modelos de GPU, inferencia multimodal y otros runtimes no se han probado.
- **Sin verificación de calidad en código, tool-use ni contexto largo**: el autor lo declara explícitamente; las sondas de MMLU-Pro y GSM8K son subconjuntos reducidos (100 preguntas por asignatura; 224 preguntas con tope de 512 tokens) y no sustituyen evaluaciones oficiales.
- **Riesgo de alucinación**: el modelo hereda los sesgos y errores del base Qwen4-35B-A3B-FP8; esta conversión no ha pasado por RLHF adicional ni ajuste, y no hay datos de sesgo en la información disponible.
- **Idiomas no especificados**: la ficha del Hub no lista idiomas soportados; no debe asumirse cobertura multilingüe sin verificación.
- **Código de confianza**: el lanzador requiere `--trust-remote-code` porque carga código Python del modelo upstream; el autor recomienda revisar `deploy/serve.sh` y esos ficheros antes de habilitarlo.
- **Reproducibilidad del entorno**: depende de un nightly concreto de vLLM y de un `uv.lock` con Python 3.13; la primera ejecución descarga dependencias y compila kernels.
- **Licencia**: Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base, cuyos términos y posibles restricciones adicionales no se detallan en la información proporcionada.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con creación el 31 de diciembre de 2026; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ilia-Iliev/Qwen4-35B-A3B-W8A8
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/96ea0a8503cae69ab63ba4710bce595e50d2998e
- Commit de vLLM nightly usado en las pruebas: https://github.com/vllm-project/vllm/commit/c846675a62fa5ea0a946650bfbf9dedd47b24882
- Documentación de instalación de uv: https://docs.astral.sh/uv/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- No se han proporcionado otros enlaces (papers, blogs, demos) en la información disponible.
