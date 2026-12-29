# ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE-Steered es un paquete de runtime preparado por el usuario ebfio para el modelo DeepSeek-V4.1-Flash-1214 (desarrollado originalmente por DeepSeek) sobre el framework de inferencia Flare de NVIDIA. El modelo base es un MoE de 522B parámetros con capacidad de visión y texto y una ventana de contexto de 1.048.576 tokens, acompañado de tablas Engram de 188,8 GiB. La contribución de este repositorio es la integración de steering de activaciones por petición (per-request activation steering) mediante el sidecar WARMIND v1.1 (`orth4c`), remuestreado sobre el checkpoint `1214` mediante alineación de normas de fila entre checkpoints (V1b).

La relevancia principal es que un mismo núcleo cargado puede servir tanto el modelo base sin modificar (`steering_scale = 0.0`) como la variante con steering completo (`steering_scale = 1.0`), o cualquier valor continuo en `[0.0, 1.0]`, de forma individual por petición, incluso mezclando valores distintos dentro del mismo lote de GPU, sin interferencia entre slots y con aislamiento de caché de prefijo por escala. Además, el paquete incluye un binario upstream `x86_64` de Flare (38,1 MiB) que ya soporta steering nativo mediante el objeto `core_parameters`, sin necesidad de forks ni de PRs adicionales.

Es importante señalar que este no es un checkpoint cargable por Transformers, vLLM, SGLang ni llama.cpp: los archivos son cores de runtime Flare con pesos preparados, kernels CUDA compilados para arquitecturas específicas y grafos de ejecución CUDA capturados. El destino declarado es hardware Blackwell profesional: 4× NVIDIA RTX PRO 6000 Blackwell (SM120) con 384 GiB de GDDR7 en total, en configuración tensorial paralela TP4. La licencia del repositorio es MIT, pero el uso práctico está acotado por la disponibilidad del binario de Flare y de las GPU compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención MLA (multi-head latent attention) y tablas Engram; runtime Flare con kernels CUDA compilados para SM120 |
| Parámetros totales | 522B (modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | MXFP4 en el core; MTP-7 con cabeza draft en NVFP4 y cabeza Markov en FP8; compresión de escala de expertos `csf`; modo de cómputo MLA en `bf16` |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | Core de runtime Flare (pesos preparados + kernels CUDA compilados + grafos CUDA capturados); rama `gb202`, 483 GiB, 197 payloads |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE de 522B parámetros con atención MLA y módulos de memoria Engram que ocupan 188,8 GiB en RAM host. Soporta modalidades de texto y visión (`pipeline_tag: image-text-to-text`) y una ventana de contexto de más de un millón de tokens. No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio reside en el mecanismo de steering de activaciones y en su implementación en el runtime. Se incorpora WARMIND v1.1 (`orth4c`), un sidecar de steering que, mediante alineación V1b de normas de fila entre checkpoints, se remuestrea sobre el checkpoint `1214`. El steering se expone en la API a través de `core_parameters.steering_scale` con rango continuo `[0.0, 1.0]`, y el runtime garantiza que cada petición puede solicitar una escala distinta con aislamiento de caché de prefijo por escala. El perfil de build `gb202` activa `max_concurrency = 32`, `prefill_chunk = 8192`, `expert_scale_compression = csf`, `row_shard_prefill`, `row_shard_attention`, `vocabulary_parallel_sampling` y decodificación especulativa MTP-7.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" configurable mediante `chat_template_kwargs.enable_thinking`.
- Comprensión de imagen y texto (`image-text-to-text`).
- Ventana de contexto de 1.048.576 tokens para conversaciones y documentos extensos.
- Steering de comportamiento por petición y continuo en `[0.0, 1.0]`, que permite alternar entre comportamiento original (`0.0`) y comportamiento "abliterated" con WARMIND v1.1 (`1.0`).
- Modo de thinking activable o desactivable por petición.
- Sampler con vocabulario paralelo (`vocabulary_parallel_sampling`) optimizado para TP4.
- Decodificación especulativa MTP-7 (7 tokens de draft).
- Capacidad de agentes y razonamiento multi-paso: no se documenta explícitamente en la model card, pero el modelo base es de uso general para estas tareas.

## Casos de uso

- Investigación de seguridad y alineación: el steering continuo `[0.0, 1.0]` permite estudiar el comportamiento del modelo a distintos niveles de intervención sobre activaciones sin recargar el modelo, lo que resulta útil para analizar el efecto de WARMIND sobre la coherencia y el rechazo.
- Análisis de documentos largos: la ventana de 1.048.576 tokens permite procesar informes, expedientes o repositorios completos en una sola pasada, con soporte de imagen para diagramas y capturas.
- Atención al cliente multi-turno de alta concurrencia: el perfil `gb202` con `max_concurrency = 32` y 22.575.104 tokens de KV en GPU permite atender muchas conversaciones simultáneas con histórico largo.
- Servicios de visión de código: auditar capturas de errores, diagramas de arquitectura o tickets con imágenes, aprovechando el pipeline `image-text-to-text`.
- Evaluación comparativa de modelos base frente a modelos con steering: un mismo despliegue permite A/B testing con `steering_scale = 0.0` y `1.0` en el mismo lote de inferencia, ideal para benchmarks internos de calidad y seguridad.
- Investigación de decodificación especulativa: MTP-7 con draft head en NVFP4 y cabeza Markov en FP8 permite medir rendimiento de generación especulativa sobre hardware Blackwell.
- Prototipado de agentes con contexto masivo: tareas que requieren mantener el estado de un agente a lo largo de cientos de miles de tokens (por ejemplo, depuración de código a gran escala).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente métricas de rendimiento de inferencia del runtime `gb202`:

| Métrica (`gb202`, TP4, 4× RTX PRO 6000 Blackwell) | Valor |
|---|---|
| Decodificación single-stream MTP-7 (`n=8`), sin thinking | 384,7 ± 124,6 tok/s (rango 262,3–602,1) |
| Decodificación end-to-end con thinking | 334,5 tok/s (rango 220,3–452,6) |
| Capacidad de KV en GPU | 22.575.104 tokens (75,2 GiB, 176.368 páginas/GPU, 5.342 slots de snapshot) |
| Tamaño del paquete runtime | 483 GiB (197 payloads) |
| Tamaño del repositorio | 518,3 GB |

## Requisitos de hardware

- Hardware objetivo declarado: 4× NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GiB cada una, 384 GiB GDDR7 totales) en un sistema `x86_64`, con tensor parallel TP4.
- El modelo base tiene 522B parámetros más 188,8 GiB de tablas Engram, por lo que no cabe en GPUs de consumo individuales; el paquete `gb202` requiere un nodo de 4 GPU profesionales Blackwell.
- No hay información sobre cuantizaciones alternativas (GGUF, AWQ, GPTQ) ni soporte para otras cuantizaciones; el core está construido con MXFP4 y kernels SM120 específicos.
- Opciones de despliegue: únicamente runtime Flare. Transformers, vLLM, SGLang y llama.cpp no pueden cargar los archivos. Se distribuye un binario `x86_64` de Flare (38,1 MiB, solo glibc) que expone una API compatible con `/v1/chat/completions` y `/v1/models`.
- Latencia y throughput: solo se conocen las cifras de decodificación anteriores; el modelo card no reporta latencia de prefill ni TTFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 522B MoE | 1.048.576 | No disponible en la información | Hugging Face (`deepseek-ai/...`) | Modelo base sin steering; no se especifica si es cargable por runtime estándar |
| ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered (este modelo) | 522B MoE | 1.048.576 | MIT | Hugging Face (ramas `main` y `gb202`) | Runtime Flare con steering WARMIND v1.1 por petición; hardware Blackwell TP4 |
| jcartu/WARMIND-1017 (v1.1 `orth4c`) | No disponible | No disponible | No disponible | Hugging Face | Sidecar de steering de activaciones usado como base; no es un modelo generativo completo comparable |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El steering WARMIND es un mecanismo "abliterated" que modifica el comportamiento de alineación del modelo; su uso en producción altera la calidad y los riesgos de seguridad del modelo base, y exige una evaluación propia.
- La model card advierte de una diferencia incompatible en la API: en el binario upstream, `steering_scale` a nivel raíz o dentro de `chat_template_kwargs` se ignora silenciosamente y cae a `0.0`; es obligatorio usar `core_parameters.steering_scale`. Las cargas con claves no declaradas, booleanos o cadenas se rechazan con HTTP 400.
- Compatibilidad muy restringida: los archivos no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp; solo con el runtime Flare compilado para SM120 y el binario `x86_64` proporcionado.
- Requisitos de hardware severos: la única revisión documentada es `gb202` (4× RTX PRO 6000 Blackwell, 384 GiB); no hay revisión para GPUs de menor VRAM ni para arquitecturas anteriores.
- El repositorio ocupa 518,3 GB y el paquete runtime 483 GiB; la descarga y el almacenamiento son un factor práctico importante.
- No se documentan idiomas soportados, sesgos conocidos ni límites de idioma en la información disponible.
- La licencia MIT del repositorio cubre la distribución de los archivos, pero el modelo base pertenece a DeepSeek y su licencia y restricciones de uso comercial no se proporcionan en la información disponible.
- El modelo base es de diciembre de 2026 y el repositorio reporta 130 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación de calidad.
- El steering intrusionado en el archivo puede estar desactualizado si se actualiza el binario de Flare; la model card fija la versión `main @ 9ab3c99d` como referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered
- Rama `gb202` (runtime core): https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- WARMIND-1017: https://huggingface.co/jcartu/WARMIND-1017
- NVIDIA hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference
- PR #961 (auto `CUDA_DEVICE_MAX_CONNECTIONS=32`): https://github.com/NVIDIA/hyperflare-inference/pull/961
- PR #970 (CUDA VMM per-plane pinning): https://github.com/NVIDIA/hyperflare-inference/pull/970
- Receta de reproducción: `recipe/REPRODUCE.md` (dentro del repositorio)
- Sanitarios de verificación: `recipe/recompute_v1b_sidecar.py`, `recipe/verify_served_core.py`, `bin/linux-x86_64/SHA256SUMS`
