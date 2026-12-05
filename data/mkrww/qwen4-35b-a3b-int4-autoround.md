# MKRWW/Qwen4-35B-A3B-int4-AutoRound

## Resumen

Qwen4-35B-A3B-int4-AutoRound es una cuantización int4 weight-only del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MKRWW en Hugging Face. El modelo base es un MoE de la familia Qwen4 con capacidad image-text-to-text, y esta versión cuantizada se creó con AutoRound (Intel) en formato compatible con GPTQ (`auto_round:auto_gptq`), con el objetivo explícito de ejecutar el modelo completo, con cabeza MTP y contexto largo, en una única tarjeta de 24 GB (RTX 3090) mediante vLLM.

El checkpoint sustituye la tabla de embeddings n-gram (una tabla de 10M × 2048, unos 20,5 GB) por la versión FP8 del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, que vLLM puede leer desde disco sin ocupar VRAM ni RAM de host. Esto permite desplegar el modelo con hasta 96K de contexto en una RTX 3090, algo inviable con el checkpoint original en bf16.

Es relevante porque demuestra una receta práctica de cuantización agresiva (expertos, atención y lm_head en int4, con componentes críticos como el experto compartido, el router y el codificador de visión en bf16) preservando el soporte de decodificación especulativa MTP y tool calling en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (transformer con atención lineal en parte de las capas), qwen4_moe, con capa MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 21.930.481.520 (dato real de safetensors; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B por token (indicado por el sufijo A3B del modelo base; dato exacto no disponible) |
| Longitud de contexto | 98.304 tokens verificados en la configuración recomendada (96K); máximo nativo no disponible |
| Tipos de cuantizacion | int4 weight-only, grupo 128, simétrica (expertos dirigidos, atención, proyecciones lineales y lm_head); bf16 para experto compartido, router, hiperconexiones, embeddings de tokens, normas y codificador de visión; FP8 (float8_e4m3fn) para la tabla n-gram |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de cuantización `auto_round:auto_gptq`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 40 capas que combinan proyecciones de atención convencional y de atención lineal (linear_attn), pesos de hiperconexión, un experto compartido además de los expertos dirigidos, y una capa MTP (multi-token prediction) para decodificación especulativa. Incluye además una tabla de embeddings n-gram de 10M × 2048 en la capa 2 (mecanismo PLE), y un codificador de visión para las capacidades image-text-to-text.

La cuantización se realizó con auto-round 0.17.0 y transformers 5.26.0, con `bits=4`, `group_size=128`, `sym=True`, 128 muestras, 200 iteraciones, `seqlen=2048` y `lr=0.005`, en modo fast. Se cuantizaron los bloques de capas del modelo de lenguaje y las capas MTP; la capa MTP se cuantizó por round-to-nearest sin ajuste fino. La tabla n-gram bf16 se eliminó de los shards y se sustituyó por la tabla FP8 del checkpoint oficial FP8, copiando los tensores sin cambios. El proceso de ajuste, con el modelo transmitido bloque a bloque desde disco, tardó 48 minutos en una RTX PRO 6000 de 96 GB, con picos de 64 GB de RAM de host y 57 GB de VRAM.

## Capacidades

- Generación de texto con razonamiento (thinking mode, con parser `qwen4` en vLLM).
- Comprensión de imagen-texto-a-texto (pipeline image-text-to-text), aunque el codificador de visión se mantiene en bf16 sin modificar y no fue evaluado por el autor.
- Tool calling / function calling nativo (parsers `--enable-auto-tool-choice --tool-call-parser qwen4` en vLLM).
- Decodificación especulativa MTP con 3 tokens especulativos, acelerando la inferencia.
- Contexto largo: hasta ~96K tokens verificados en una sola RTX 3090.
- Capacidades multilingues: heredadas del modelo base, pero no especificadas en la documentación disponible.

## Casos de uso

- Chatbot con razonamiento en hardware de consumo: con la configuración recomendada (FP8 KV cache + MTP, 96K de contexto) el modelo completo cabe en una RTX 3090 de 24 GB, ideal para despliegues locales privados de asistentes con thinking mode.
- Agentes con tool calling: vLLM expone el endpoint OpenAI-compatible con parsers de tool calls de Qwen4, lo que permite construir agentes multi-step que llaman funciones en cada turno.
- Procesamiento de documentos largos: la ventana de ~96K tokens permite resumir o responder preguntas sobre contratos, informes o bases de código extensos en una sola GPU.
- Servidores de inferencia de bajo coste: al activar `--engram-config '{"disk_offload": true}'` la tabla n-gram de 20,5 GB se lee desde SSD, eliminando el requisito de RAM de host para alojarla.
- Prototipado rápido de pipelines cuantizados: el formato `auto_round:auto_gptq` es compatible con el ecosistema GPTQ, útil para validar cuantizaciones int4 antes de escalar a producción.
- Despliegue multimodal económico: el pipeline image-text-to-text permite descripción de imágenes o VQA en local; conviene tener en cuenta que en 24 GB se recomienda `--language-model-only` para liberar ~0,85 GiB y ganar contexto, por lo que el uso multimodal en esa configuración requiere una GPU con más memoria o sacrificar ventana de contexto.
- Acceleración de generación por lotes pequeños: con MTP activado y `--max-num-seqs 2`, es adecuado para uso monousuario o de equipos pequeños con baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publicó mediciones propias de memoria y rendimiento en RTX 3090 (2026-12-04), con thinking activado y peticiones individuales, no oficiales y con conjuntos de prueba pequeños:

| Medición | Valor |
|---|---|
| Pesos en GPU (sin MTP) | 18,5 GiB |
| Pesos en GPU (con MTP) | 18,98 GiB |
| Capacidad KV a 98.304 de contexto (bf16 KV, sin MTP) | ~103–106K tokens |
| Capacidad KV a 98.304 de contexto (FP8 KV + MTP) | 101K tokens |
| Capacidad KV a 32.768 de contexto, 2 secuencias (bf16) | 83K tokens (tabla truncada; resto no disponible) |
| Tiempo de arranque del servidor | 4–5 minutos (compilación y CUDA graphs) |
| Codificador de visión | ~0,85 GiB adicionales si se carga |

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,5 GiB de pesos (19 GiB con MTP) más KV cache; la configuración recomendada encaja en 24 GB.
- GPU recomendada: RTX 3090 (24 GB) es el objetivo declarado del checkpoint; la cuantización se generó en una RTX PRO 6000 de 96 GB (48 minutos, pico de 57 GB de VRAM durante el tuning).
- Sí cabe en GPU de consumo: RTX 3090 de 24 GB con `--language-model-only`, KV cache FP8, MTP y contexto de 96K. Sin descartar el codificador de visión, la KV cache no cabe ni para 32K en 24 GB.
- RAM y almacenamiento: 41,6 GB en disco; con `--engram-config '{"disk_offload": true}'` la tabla n-gram (20,5 GB) se lee desde disco, por lo que se recomienda un SSD rápido y el checkpoint alojado en él.
- Opciones de despliegue: vLLM es el runtime validado (imagen `vllm/vllm-openai:qwen4`, vLLM `0.1.dev26393+gf247de72b`). Las builds antiguas de vLLM requieren un parche de una línea para cuantizar el `lm_head` (fix incluido en main desde el 2026-12-05, PR vllm-project/vllm#71999). Compatibilidad con llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles (no se publicaron mediciones de tokens/s).

## Comparativa con modelos similares

| | Qwen4-35B-A3B-int4-AutoRound | Qwen/Qwen4-35B-A3B (base) | Qwen/Qwen4-35B-A3B-FP8 |
|---|---|---|---|
| Parametros | 21,93B (safetensors) | 35B (comercial) | 35B (comercial) |
| Precision | int4 (pesos) + bf16 + tabla n-gram FP8 | bf16 | FP8 |
| Tamaño en disco | ~41,6 GB | no disponible | no disponible |
| Contexto verificado en RTX 3090 | 96K | no cabe en 24 GB | no disponible |
| MTP | Sí (int4, sin tuning) | Sí | Sí |
| Visión | Sí (bf16, sin evaluar) | Sí | Sí |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Runtime validado | vLLM | ecosistema Qwen/transformers | vLLM |

Alternativas de la misma categoría (MoE ~3B activos cuantizados por terceros): no disponible con datos suficientes para comparar rendimiento.

## Limitaciones y advertencias

- El codificador de visión no fue evaluado tras la cuantización; las capacidades multimodales de este checkpoint no están validadas por el autor.
- La capa MTP se cuantizó por round-to-nearest sin ajuste con AutoRound, lo que puede degradar la eficiencia de la decodificación especulativa respecto al original.
- Las mediciones de rendimiento son propias del autor, con conjuntos de prueba pequeños y sin carácter oficial; no hay benchmarks estandarizados que confirmen que la calidad int4 iguala al modelo base.
- Compatibilidad de vLLM: builds anteriores al 2026-12-05 fallan al cargar el checkpoint (`no module or parameter named 'lm_head.qweight'`) si no se aplica el parche al `lm_head`; sin el parche en `mtp.py`, el modelo carga sin MTP pero falla al activarlo.
- El arranque tarda 4–5 minutos por compilación y captura de CUDA graphs, lo que penaliza despliegues efímeros o serverless.
- La lectura de la tabla n-gram desde disco exige un SSD rápido; en almacenamiento lento la latencia por paso puede degradarse de forma apreciable.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la documentación de este checkpoint (heredados del modelo base Qwen4-35B-A3B, cuya model card debería consultarse).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- Repositorio muy reciente (diciembre de 2026) con solo 39 descargas: escaso rodaje en producción.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/MKRWW/Qwen4-35B-A3B-int4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial (origen de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- AutoRound (Intel): https://github.com/intel/auto-round
- Parche de vLLM para el lm_head: https://github.com/vllm-project/vllm/pull/71999
