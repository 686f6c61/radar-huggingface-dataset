# ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered

## Resumen

DeepSeek-V4.1-Flash-1017-FLARE-Steered es un paquete de runtime preparado por el usuario ebfio para el modelo DeepSeek-V4.1-Flash-1017 de DeepSeek. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado optimizado del checkpoint original (arquitectura MoE de 522B parametros con tablas Engram de 188,8 GiB, modalidad texto y vision, y una ventana de contexto de 1.048.576 tokens) junto con kernels CUDA compilados para arquitecturas concretas y grafos de ejecucion capturados, todo ello bajo el runtime propietario Flare de NVIDIA.

La innovacion principal es la incorporacion de un mecanismo de direccionamiento de activaciones (activation steering) por peticion. Mediante un sidecar de 684 KB derivado del modelo WARMIND-1017 v1.1 (variante `orth4c`), el runtime permite interpolar en tiempo de inferencia entre el comportamiento original alineado de DeepSeek (`steering_scale = 0.0`) y un comportamiento "abliterated" sin rechazos (`steering_scale = 1.0`), pasando por cualquier valor continuo intermedio. Esto se aplica por peticion, de modo que un mismo lote en GPU puede mezclar escalas distintas sin contaminacion cruzada entre ranuras.

El paquete es relevante porque demuestra un patron de despliegue de modelos masivos en hardware Blackwell (GB300 y RTX PRO 6000) con alto rendimiento medido, pero tambien porque introduce consideraciones serias de seguridad y gobernanza: la capacidad de desactivar total o parcialmente las salvaguardas del modelo original con un simple parametro de API. La licencia declarada es MIT, aunque el modelo base y el runtime subyacente tienen sus propias condiciones que conviene revisar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram (texto + vision) |
| Parametros totales | 522B (mas 188,8 GiB de tablas Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (segun tags del repositorio); pesos empaquetados en formato Flare |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repositorio) |
| Formato de pesos | Cores de runtime Flare (no compatibles con safetensors estandar, GGUF ni transformers) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de mezcla de expertos (MoE) con 522B parametros y tablas Engram adicionales de 188,8 GiB, capacitado para entrada imagen-texto y con un contexto de 1.048.576 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base; esos datos corresponderian a la model card original de DeepSeek, no incluida aqui.

La contribucion tecnica del paquete es el runtime Flare: en lugar de distribuir pesos en formatos convencionales, el autor publica "cores" con pesos preparados, kernels CUDA compilados para SM103 (GB300) y SM120 (RTX PRO 6000) y grafos de ejecucion CUDA capturados. Sobre esta base se anade el direccionamiento de activaciones: un sidecar de 684.060 bytes (`warmind-v1.1-orth4c-steering.safetensors`) que no muta los 476 GiB de pesos del checkpoint, sino que inyecta vectores de direccion en las activaciones en tiempo de inferencia segun el valor de `steering_scale`. El hashing de la cache de prefijos incorpora la escala para aislar prefijos entre peticiones con distinta escala.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Entrada multimodal imagen-texto (pipeline declarado `image-text-to-text`).
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Control por peticion del grado de alineacion mediante `steering_scale` en `[0.0, 1.0]`, con `0.0` equivalente al modelo original y `1.0` al comportamiento abliterated de WARMIND v1.1.
- Soporte de modo thinking mediante `enable_thinking` o `thinking_mode` en la plantilla nativa de DeepSeek.
- Endpoints compatibles con OpenAI (`/v1/chat/completions` y `/v1/completions`), integrables tras proxies como LiteLLM.
- Aislamiento de cache de prefijos por escala, permitiendo lotes mixtos sin fuga entre ranuras.
- No se dispone de informacion sobre soporte de tool calling, function calling ni agentes multi-paso en la documentacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y robustez: el parametro `steering_scale` permite estudiar de forma controlada como varia la tasa de rechazos y el estilo de respuesta al interpolar entre comportamiento alineado y abliterated, con aislamiento de cache por escala para comparaciones limpias.
- Evaluacion comparativa de salvaguardas: un mismo servidor puede atender peticiones con `steering_scale = 0.0` y `1.0` en el mismo lote, lo que facilita experimentos A/B sobre seguridad de modelos sin levantar dos despliegues.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto y capacidad de vision, el modelo puede ingerir contratos, informes o expedientes completos con imagenes adjuntas en una sola peticion.
- Despliegue en infraestructura Blackwell de alta densidad: el core `gb202` permite servir el modelo en 4x RTX PRO 6000 (384 GiB GDDR7) con TP4 y hasta 17 millones de tokens de capacidad KV en RAM Engram, util para equipos sin acceso a GB300.
- Servicio de inferencia de alto throughput: con prefill medido en torno a 39.000-40.500 tok/s y decodificacion C8 de 1.371,8 tok/s en `gb202`, es adecuado para cargas batch y atencion a usuarios concurrentes.
- Enrutamiento unificado: ambos cores (`gb300` y `gb202`) pueden situarse tras un mismo pool de LiteLLM, lo que simplifica la gestion de flotas heterogeneas.
- Pruebas de red teaming: la capacidad de elevar `steering_scale` a `1.0` permite a equipos de seguridad evaluar respuestas sin rechazos del modelo base en entornos controlados.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia del runtime, no de calidad en benchmarks academicos (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion proporcionada.

| Metrica | gb300 (1x GB300, TP1) | gb202 (4x RTX PRO 6000, TP4) |
|---|---|---|
| Decodificacion C1 (n=5) | 424,6 tok/s (rango 357,6-438,2) | 449,9 tok/s |
| Decodificacion C8 (n=5) | no disponible | 1.371,8 tok/s |
| Prefill (8,8k, nonce frio) | 40.512,8 tok/s (39.918,8-40.967,0) | 39.294,3 tok/s |
| Capacidad KV (RAM Engram) | 14.068.352 tokens (11,78 GiB, 109.909 paginas, 1.224 snapshots) | 17.010.176 tokens (59,3 GiB, 132.892 paginas/GPU, 1.610 snapshots) |
| Tamano del paquete | 563,42 GiB (50 archivos) | 496,53 GiB (197 archivos) |

## Requisitos de hardware

- GPU objetivo: NVIDIA GB300 Blackwell Ultra (SM103, 252 GiB HBM3e) con CPU Grace en aarch64, o 4x NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GiB GDDR7 cada una, 384 GiB en total) en x86_64.
- No cabe en GPUs de consumo (RTX 4090, 5090 ni similares): el paquete pesa entre 496 y 563 GiB y requiere arquitecturas SM103 o SM120.
- Almacenamiento: al menos 500-570 GiB libres para descargar la rama correspondiente (`--revision gb300` o `--revision gb202`).
- Despliegue exclusivamente mediante el binario `flare` incluido (28 MB aarch64, 33 MB x86_64, solo glibc, sin dependencias de Python ni CUDA toolkit). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni transformers.
- El soporte de `steering_scale` por peticion requiere un binario `flare` construido con el PR #404 de NVIDIA/hyperflare-inference; los binarios precompilados del repositorio ya lo incluyen.
- Latencia y throughput: ver tabla de benchmarks; el prefill ronda 39.000-40.500 tok/s y la decodificacion C1 en torno a 425-450 tok/s.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el propio modelo base y con el modelo de direccionamiento:

| Modelo | Parametros | Contexto | Steering | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FLARE-Steered | 522B MoE + 188,8 GiB Engram | 1.048.576 | Si, por peticion (0.0-1.0) | MIT (declarada) | Core Flare |
| DeepSeek-V4.1-Flash-1017 (base) | 522B MoE + 188,8 GiB Engram | 1.048.576 | No | segun DeepSeek | safetensors (presumiblemente) |
| WARMIND-1017 v1.1 (orth4c) | no disponible | no disponible | Modelo de direccionamiento | no disponible | safetensors (sidecar) |

No se han publicado comparaciones con otros modelos de la misma categoria (por ejemplo, otros MoE de gran escala con vision y contexto millonario) en la informacion disponible.

## Limitaciones y advertencias

- El formato de pesos es propietario del runtime Flare: no se puede cargar con transformers, vLLM, SGLang, llama.cpp ni Ollama, lo que limita la portabilidad y ata el despliegue al binario y a las arquitecturas SM103/SM120.
- El comportamiento abliterated (`steering_scale > 0.0`) desactiva total o parcialmente las salvaguardas del modelo original; su uso en produccion orientada a usuarios finales conlleva riesgos legales, reputacionales y de seguridad.
- La licencia MIT declarada en el repositorio debe verificarse contra las condiciones del modelo base DeepSeek-V4.1-Flash-1017 y del runtime Flare de NVIDIA, que pueden imponer restricciones adicionales para uso comercial.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el binario `flare` depende de un PR no fusionado (NVIDIA/hyperflare-inference#404), lo que implica un riesgo de mantenimiento y de compatibilidad futura.
- El autor (`ebfio`) es un particular, no DeepSeek ni NVIDIA; la procedencia del sidecar de direccionamiento y su calidad no estan auditadas de forma independiente en la informacion disponible.
- El contexto de 1.048.576 tokens es teoricamente soportado, pero la capacidad KV efectiva depende de la RAM Engram disponible (14-17 millones de tokens), por lo que cargas muy concurrentes con contextos largos pueden agotar la cache.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered
- Rama gb300: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/gb300
- Rama gb202: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/gb202
- Sidecar de direccionamiento: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/main/sidecar
- Recetas y parches: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/main/recipe
- Binarios flare: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1017-FLARE-Steered/tree/main/bin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo de direccionamiento WARMIND-1017: https://huggingface.co/jcartu/WARMIND-1017
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- PR #404 de hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference/pull/404
