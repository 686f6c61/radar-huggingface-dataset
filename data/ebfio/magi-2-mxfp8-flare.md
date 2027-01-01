# ebfio/MAGI-2-MXFP8-FLARE

## Resumen

MAGI-2-MXFP8-FLARE es un núcleo de ejecución (runtime core) firmado para producción del modelo de generación de vídeo a partir de texto MAGI-2, empaquetado con el runtime NVIDIA HyperFlare (`flare`) por el usuario ebfio. No es un checkpoint convencional: es un paquete listo para servir en una única DGX Station GB300 (`SM103`, 250,7 GiB de HBM3e más 496 GiB de Grace LPDDR5X), con pesos preconvertidos a MXFP8/FP8, kernels CUDA compilados para SM103 y 126 grafos CUDA capturados. Se deriva del checkpoint oficial `sand-ai/MAGI-2` en BF16 y de la receta previa de cuatro GPU de acronjob.

La propuesta técnica es la cuantización de 8 bits extremo a extremo con "cero pesos de 4 bits": los bloques MoE del DiT usan CuTe-DSL MXFP8 W8A8, la atención usa FlashInfer BF16 varlen con attention sinks, y las capas densas y las normas mantienen exactitud FP32/BF16. El resultado es un footprint fijo de 224,23 GiB en HBM3e, con 309,83 GiB adicionales mapeados en la memoria NUMA de Grace y transmitidos asíncronamente sobre NVLink-C2C.

Es relevante ahora porque demuestra un patrón de despliegue alternativo para modelos de difusión de gran tamaño: en lugar de Python, PyTorch o GPUs auxiliares, se sirve un binario `flare` con grafos capturados y decodificación de vídeo H.264 mediante `ffmpeg` en CPU. El modelo soporta entradas de hasta 16.384 tokens de prompt y salidas de 96 variantes (12 resoluciones × 4 duraciones × 2 tasas de fotogramas) con audio estéreo a 44,1 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con capas MoE y codificador de texto/visión; text-to-video |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens de prompt |
| Tipos de cuantizacion | DiT MoE: MXFP8 W8A8 (FP8 E4M3 + escalas UE8M0 por bloque de 32); DiT denso: FP8 rowwise (E4M3); atención: BF16; normas/routers/mHC/adaptadores: FP32/BF16; codificador de texto: FP8; sin pesos de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (MAGI Model Community License Agreement v1.0) |
| Formato de pesos | safetensors (68 ficheros `.safetensors` en la rama `gb300`, más 5 ficheros de metadatos; shard máximo de 14,08 GB) |

## Arquitectura y entrenamiento

El paquete no describe un entrenamiento nuevo, sino una conversión de inferencia: 41 shards del DiT del checkpoint `sand-ai/MAGI-2` en BF16 se transformaron a MXFP8/FP8 para `SM103`. La pila completa la forman el codificador de texto `Qwen3.5-27B` en FP8, un codificador de visión ViT, un VAE 3D de Wan2.2 y un EAR-VAE de audio estéreo a 44,1 kHz. Los detalles del preentrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación principal del paquete está en la ejecución: 126 grafos CUDA capturados (20 de `diffusion_denoise`, 96 de `diffusion_decode`, 7 de `diffusion_encode` y 3 de visión), que despliegan 227 módulos y 371 kernels con ABI v6 y `max_concurrency = 1`. El número de pasos de inferencia (`num_inference_steps`) es dinámico en tiempo de ejecución, con 16 pasos Euler por defecto. Las 23 últimas de las 36 capas MoE del DiT se transmutan desde memoria host Grace hacia la GPU con un esquema ping-pong de dos slots sobre NVLink-C2C (`--hbm-moe-layers 13`), lo que permite encajar el modelo en una sola estación con 20,31 GiB de margen libre. Se añaden fallbacks automáticos en CPU con `ffmpeg` tanto para la codificación de salida H.264 (`libx264`) como para la decodificación de vídeo de referencia (`FfmpegVideoDecoder`).

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`) con el DiT de MAGI-2.
- Salidas en 96 variantes: 12 resoluciones de clase 540p y 720p (de 512x896 a 1280x720, incluidas 640x640 y 960x960), 4 duraciones (3 s, 5 s, 10 s y 15 s) y 2 tasas de fotogramas (12,5 fps y 25 fps).
- Generación de audio estéreo sincronizado a 44,1 kHz en FLAC mediante EAR-VAE.
- Prompts de hasta 16.384 tokens.
- Decodificación de vídeo de referencia mediante `FfmpegVideoDecoder` en CPU (fallback de `ffmpeg`).
- Codificación de vídeo H.264 en CPU con `libx264` cuando no hay codificador acelerado disponible.
- Ejecución en un único dispositivo con captura de grafos CUDA y concurrencia máxima 1.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión generativa ni modo de razonamiento.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo de 3 a 15 segundos en resoluciones de clase 720p con audio estéreo sincronizado, lo que permite iterar sobre variantes sin un segundo modelo de audio.
- Prototipado creativo en estudios de animación: con prompts de hasta 16.384 tokens se pueden describir escenas, estilo y guion con precisión, y las 96 combinaciones de resolución, duración y fps cubren tanto formatos horizontales como verticales de redes sociales.
- Síntesis de material para previsualización de guiones (previz): generar planos de 5 a 10 segundos a 540p con audio a 44,1 kHz para validar ritmo y puesta en escena antes de la producción.
- Explotación en estaciones de trabajo aisladas: el runtime `flare` no requiere Python, PyTorch ni GPU auxiliar, lo que evita el despliegue de dependencias en entornos de producción cerrados sobre DGX Station GB300.
- Servicio de vídeo bajo demanda con cola: la superficie de desplegabilidad es un binario `flare` `aarch64` con firma Ed25519 y grafos capturados, adecuado para servicios internos con peticiones en lote y `max_concurrency = 1`.
- Generación de fondos y b-roll en texto-a-vídeo a 12,5 fps: la tasa de 12,5 fps es suficiente para material de recurso que se va a reescalar o ralentizar en edición, y reduce el coste frente a los 25 fps.
- Evaluación de cuantización en investigación: el paquete sirve como referencia reproducible para comparar MXFP8/FP8 con 4 bits en modelos de difusión de gran tamaño, ya que documenta el reparto de pesos entre HBM y memoria host y los parches de receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Lo único que se aporta es una medida de rendimiento relativo: el autor indica una aceleración de 1,82× a 2,35× extremo a extremo frente a la receta previa de cuatro GPU en SM120 con TP4 (`acronjob/MAGI-2-NVFP4-TP4-FLARE`). No hay tablas de FVD, CLIP score ni métricas de comparación con otros modelos.

## Requisitos de hardware

- Hardware objetivo: 1× NVIDIA DGX Station GB300 (`SM103`), con 250,7 GiB de HBM3e y 496 GiB de Grace LPDDR5X sobre NVLink-C2C. No requiere GPU auxiliar.
- Ocupación en HBM3e: 224,23 GiB asignados de forma fija (240.765.632.512 bytes), 228,25 GiB en tiempo de ejecución, con 20,31 GiB de margen para caché y una reserva de 512 MiB.
- Memoria host mapeada: 309,83 GiB en `HOST_NUMA` (332.673.974.272 bytes) para las 23 capas MoE del DiT transmitidas sobre NVLink-C2C, el codificador de texto `Qwen3.5-27B` en FP8 y el codificador de visión ViT.
- No cabe en GPU de consumo (RTX 4090 o similares) ni en aceleradores con menos de 224 GiB de memoria; tampoco en una H100 de 80 GiB.
- Despliegue: binario propietario `flare` (EL 2.1 MB, aarch64, compilado desde `acronjob/flare-local-inference@c406a4e9`) más la rama `gb300` del repositorio. Transformers, Diffusers, ComfyUI, vLLM y SGLang no pueden cargar estos ficheros.
- Integración de vídeo: dependencia de `ffmpeg` en CPU para `libx264` y para la decodificación de vídeo de referencia; no hace falta `ffmpeg` con aceleración de vídeo.
- Latencia y throughput: no disponibles de forma absoluta; solo la aceleración relativa de 1,82×–2,35× indicada arriba, con 16 pasos Euler por defecto y valores de `num_inference_steps` configurables en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Dispositivo objetivo | Precisión | Estado del arte del paquete | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ebfio/MAGI-2-MXFP8-FLARE (este) | 1× GB300 (`SM103`) | MXFP8/FP8 + BF16, sin 4 bits | Core HyperFlare firmado, 126 grafos, 224,23 GiB HBM | magi-model-community-license | Rama `gb300` (489,78 GiB) |
| acronjob/MAGI-2-NVFP4-TP4-FLARE | 4× GPU `SM120`, tensor parallel 4 | NVFP4 (4 bits) | Receta previa, más lenta (1,82×–2,35×) | misma licencia comunitaria | disponible |
| ebfio/MAGI-2-NVFP4-FLARE | no disponible | NVFP4 (4 bits) | Paquete hermano, 279,92 GiB | misma licencia comunitaria | disponible |
| sand-ai/MAGI-2 | no disponible | BF16 | Pesos upstream; los runtimes de difusión estándar pueden cargarlos | misma licencia comunitaria | disponible |

No hay comparativa de parámetros totales, contexto ni benchmarks publicados en la información proporcionada para ninguno de estos modelos.

## Limitaciones y advertencias

- El paquete es específico de `SM103` (DGX Station GB300) y de `aarch64`: los grafos CUDA y los kernels CuTe-DSL compilados no son portables a otras arquitecturas.
- El formato de pesos es propietario del runtime HyperFlare: no puede importarse en Diffusers, ComfyUI, vLLM, SGLang ni en la API estándar de Transformers. Para entrenamiento o fine-tuning hay que volver al checkpoint `sand-ai/MAGI-2`.
- La licencia `magi-model-community-license` es comunitaria y no estándar; conviene revisar sus términos de uso comercial antes de cualquier despliegue productivo, ya que no se detallan en la información disponible.
- La concurrencia está limitada a un único lote (`max_concurrency = 1`): no es un servidor multi-tenant sin encolado.
- El margen de HBM es de 20,31 GiB; cargas adicionales en el mismo dispositivo pueden reducir ese margen y provocar errores de asignación.
- El modelo requiere 309,83 GiB de memoria host mapeada: una estación GB300 sin el subsistema Grace NVLink-C2C no puede ejecutar este paquete.
- Riesgo de alucinación visual y sesgos: no hay información disponible sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento de MAGI-2.
- Idioma: no se documentan los idiomas soportados; los 16.384 tokens de contexto de prompt corresponden al codificador `Qwen3.5-27B`, pero no se garantiza el comportamiento multilingüe en la salida.
- El audio generado por EAR-VAE y el vídeo H.264 codificado en CPU añaden latencia no cuantificada en la información disponible.
- El estado del repositorio son 68 shards en la rama `gb300` con 489,78 GiB, mientras que la rama `main` es ligera; hay que descargar la rama correcta para servir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebfio/MAGI-2-MXFP8-FLARE
- Checkpoint base: https://huggingface.co/sand-ai/MAGI-2
- Receta previa de acronjob: https://huggingface.co/acronjob/MAGI-2-NVFP4-TP4-FLARE
- Repositorio de recetas de acronjob: https://github.com/acronjob/hyperflare-diffusion-recipes/tree/magi2-nvfp4
- Paquete hermano en 4 bits: https://huggingface.co/ebfio/MAGI-2-NVFP4-FLARE
- Repositorio de inferencia local: https://github.com/acronjob/flare-local-inference (commit c406a4e9, rama magi2-nvfp4)
