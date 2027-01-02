# acronjob/MAGI-2-NVFP4-TP4-FLARE

## Resumen

MAGI-2-NVFP4-TP4-FLARE es un núcleo de ejecución precompilado para el runtime NVIDIA Hyperflare (`flare`) del modelo de generación de vídeo y audio MAGI-2, distribuido en cuantización NVFP4 y configurado para inferencia paralela en 4 GPU (`tp=4`) Blackwell SM120 / GB202 (RTX PRO 6000, 96 GiB por GPU). Lo publica el usuario acronjob y deriva de `mesmertech/MAGI-2-NVFP4`, que a su vez parte de `sand-ai/MAGI-2`.

El paquete incluye los pesos (299,5 GiB), kernels cubin compilados para Blackwell, 512 grafos CUDA (128 por GPU), el solucionador de flujo UniPC-BH2 de 8 pasos, tokenizador, plantilla de chat y `publisher.json`. No requiere Python, PyTorch, `b12x` ni `flashinfer` para servir el núcleo, aunque sí exige una versión parcheada de `flare` con extensiones específicas de MAGI-2.

Su relevancia radica en reunir en un único núcleo las 96 variantes oficiales de salida de MAGI-2 (12 resoluciones entre 540p y 720p, 4 duraciones de 3 a 15 s y 2 frecuencias de fotogramas), prompts de hasta 16.384 tokens, condicionamiento de referencia de vídeo de hasta 60 segundos y audio estéreo sincronizado a 44,1 kHz, todo con ejecución sin pérdida en NVFP4-CSF sobre SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el núcleo declara 36 capas MoE y un ViT Qwen3.5-27B en BF16 para acondicionamiento; no se detalla la topología completa del generador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens de prompt; presupuesto de referencia de 344.064 tokens de VAE y 7.680 tokens de ViT |
| Tipos de cuantizacion | NVFP4-CSF (compresión de escalas sin pérdida, 0 discrepancias), BF16 en el ViT, ejecución de 8 bits declarada por el autor |
| Idiomas soportados | no disponibles |
| Licencia | magi-model-community-license (`other`) |
| Formato de pesos | safetensors, con cubins compilados para Blackwell SM120 y grafos CUDA; runtime `hyperflare` / `flare-runtime-core` |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo generador: no se indica número de tokens, composición del conjunto de datos ni uso de RLHF o DPO. Lo que sí detalla es la arquitectura de inferencia y el pipeline multimodal que la rodea. El generador emplea un solucionador de flujo UniPC-BH2 de orden 2 con dos búferes, compatible con grafos CUDA y ajustado para coincidir con `diffusers.UniPCMultistepScheduler` con un error inferior a 1e-6 en FP32 (`VIDEO_SHIFT=7.0`, `AUDIO_SHIFT=3.0`). El valor por defecto es de 8 pasos, con un rango en tiempo de ejecución de 1 a 32, lo que sustituye al esquema Euler de 16 pasos y reduce el tiempo extremo a extremo entre 1,8 y 2,0 veces.

El acondicionamiento multimodal utiliza una tubería de visión de doble tasa desacoplada: decodificación por hardware NVDEC a 2,0 fps (hasta 120 fotogramas) para un ViT Qwen3.5-27B en BF16 con TP=4, y a 12,5 fps (hasta 750 fotogramas, equivalentes a 60 s) para un VAE 3D en streaming causal de rango 1 (`Wan2.2_VAE`). El despacho de denoising se organiza en cuatro niveles automáticos: Tier 0 (T2V/I2V compacto, `ref_max = 0`, hasta 512 tokens de prompt), Tier 0.5 (65.536 filas, hasta 4.096 tokens de prompt), Tier 1 (196.608 filas, hasta 16.384 tokens) y Tier 2 (460.800 filas, hasta 344.064 tokens de referencia). La cuantización NVFP4-CSF aplica compresión de escalas sin pérdida en las 36 capas MoE, con kernels CuTe-DSL de FlashInfer para SM120 y decodificación especulativa no documentada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en 12 resoluciones: 540p (896x512, 512x896, 832x624, 624x832, 720x720, 1120x480) y 720p (1280x720 por defecto, 720x1280, 1120x832, 832x1120, 960x960, 1472x640).
- Cuatro duraciones de salida: 3 s, 5 s, 10 s (por defecto) y 15 s.
- Dos frecuencias de fotogramas: 25 fps nativo y 12,5 fps rápido (2,0 a 2,6 veces más rápido, con duplicación de fotogramas en el kernel hasta 25 fps BT.709 H.264 MP4).
- Audio estéreo sincronizado a 44,1 kHz en FLAC mediante EAR-VAE.
- Prompts de hasta 16.384 tokens sin truncamiento a 512, con atención causal Flash/cuDNN SDPA y sin asignación de máscara T×T.
- Condicionamiento de referencia de vídeo de hasta 60 segundos, con una o varias clips, a través de `/v1/videos` (`video_reference`, `reference_videos`, `video` o `input_reference`).
- Image-to-video con fijación del fotograma 0 (`first_frame`) en todos los pasos UniPC-BH2, combinable con imágenes y vídeos de referencia.
- Presupuesto automático para múltiples imágenes (`figure_1..figure_N`) y múltiples vídeos (`video_1..video_K`) compartiendo los límites de ViT, Qwen3.5 y VAE.
- Campos opcionales `video_scale` e `image_scale` (0,25 a 1,0; por defecto 1,0) para reducir el área espacial de la referencia y encajar en niveles inferiores.
- Presets de `sparse_attn` por petición y perfiles de denoising universales compartidos por frecuencia de fotogramas.
- Punto de servicio HTTP `/v1/videos` con consumo de MP4 detectado automáticamente y límite de vigilancia de 600 s por grafo.
- No se documentan capacidades de razonamiento, código, matemáticas ni tool calling; el pipeline declarado es exclusivamente text-to-video con audio.

## Casos de uso

- Generación de clips publicitarios cortos: peticiones de 3 a 15 s a 720p con audio estéreo sincronizado en una sola pasada, útil para prototipado rápido de piezas para redes sociales.
- Extensión de vídeo a partir de referencia: usar `video_reference` con clips de hasta 60 s para mantener coherencia de estilo, personaje o escena en generaciones nuevas.
- Animación de imagen fija: fijar el fotograma 0 con `first_frame` para convertir ilustraciones o fotografías en clips de 5 a 10 s con movimiento controlado.
- Producción de vídeo vertical y panorámico: las resoluciones 9:16 (512x896, 720x1280) y 21:9 (1120x480, 1472x640) cubren formatos de móvil y cine sin reencuadres posteriores.
- Prompts largos y guiones detallados: con 16.384 tokens de contexto se pueden enviar descripciones escena por escena sin truncar a 512 tokens, relevante para guiones con continuidad narrativa.
- Reducción de coste en iteración: el modo de 12,5 fps y el ajuste `video_scale` a 0,5 reducen el tiempo de denoising de forma sustancial (el autor cita 40,6 s frente a 147,1 s para un clip de referencia de 5 s en Tier 0), adecuado para ciclos de exploración.
- Despliegue en infraestructura con 4 GPU Blackwell: el núcleo precompilado evita montar un entorno Python/PyTorch en el nodo de servicio, simplificando la operación de un servidor dedicado de generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cifras internas de rendimiento: reducción de 1,8 a 2,0 veces con el solucionador de 8 pasos frente a 16 pasos Euler, ganancia de 2,0 a 2,6 veces con la ruta de 12,5 fps y 12,6 GiB menos de peso en disco y VRAM gracias a NVFP4-CSF.

## Requisitos de hardware

- Objetivo declarado: 4 x RTX PRO 6000 Blackwell (SM120 / GB202, 96 GiB por GPU), con paralelismo de tensor `tp=4`.
- Peso del repositorio: 634,8 GB en disco; pesos del modelo citados como 299,5 GiB y 299,1 GiB tras la compresión NVFP4-CSF (12,6 GiB menos).
- 512 grafos CUDA compilados, 128 por GPU.
- No cabe en GPU de consumo: el núcleo requiere exclusivamente SM120 / GB202 y no se documenta ruta de ejecución alternativa (GGUF, llama.cpp, Ollama, vLLM ni TGI).
- El runtime exige compilar `flare` desde la rama `magi2-nvfp4` de `acronjob/flare-local-inference`; la versión upstream de `NVIDIA/hyperflare-inference` no carga este núcleo por las extensiones personalizadas de MAGI-2.
- Latencia y throughput: no se publican cifras agregadas; las referencias parciales del autor son 40,6 s frente a 147,1 s para la referencia de vídeo de 5 s en Tier 0 con `video_scale` a 0,5, y un límite de vigilancia de 600 s por grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acronjob/MAGI-2-NVFP4-TP4-FLARE | no disponible | 16.384 tokens de prompt; referencia de 344.064 tokens de VAE | No publicado; 8 pasos UniPC-BH2 por defecto | magi-model-community-license | Hugging Face, runtime Hyperflare parcheado |
| mesmertech/MAGI-2-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face; es el modelo base de este núcleo |
| sand-ai/MAGI-2 | no disponible | no disponible | no disponible | no disponible | Hugging Face; es el modelo base original |

No se dispone de datos de otros modelos de generación de vídeo con audio comparables en la información proporcionada. La comparativa se limita a la cadena de derivación indicada por los metadatos del repositorio.

## Limitaciones y advertencias

- El núcleo solo funciona en NVIDIA Blackwell SM120 / GB202 y con `tp=4`; no hay opciones documentadas para otros aceleradores ni para menos de 4 GPU.
- Requiere una compilación parcheada de `flare`: la versión upstream no admite las extensiones de MAGI-2 (slabs de decodificación exclusiva compartida, perfiles Tier 1/Tier 2, enrutado fraccionario a 12,5 fps, ingesta multipropósito de `/v1/videos`, watchdog de 600 s por grafo).
- La licencia `magi-model-community-license` no se detalla en la model card; antes de un uso comercial debe revisarse el archivo LICENSE del repositorio.
- No se informa de sesgos conocidos, pero al tratarse de un modelo generativo de vídeo y audio sin documentación de datos de entrenamiento, el riesgo de contenido incorrecto o no fiel al prompt no puede acotarse con la información disponible.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- No se declaran idiomas soportados ni comportamiento multilingüe; los prompts y el audio generado no tienen cobertura documentada.
- El límite de 60 s de referencia y los presupuestos por nivel (65.536, 196.608 y 460.800 filas) acotan los casos de uso; las peticiones fuera de esos márgenes deben redimensionarse con `video_scale` o `image_scale`, con pérdida de detalle.
- No se documenta compatibilidad con Python, PyTorch ni con otras herramientas de inferencia; el modelo base en PyTorch solo se incluye como referencia para comparaciones de calidad y rendimiento.
- La información de benchmarks no está publicada, por lo que no hay evidencia cuantitativa de calidad frente a MAGI-2 sin cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acronjob/MAGI-2-NVFP4-TP4-FLARE
- Modelo base NVFP4: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Modelo base original: https://huggingface.co/sand-ai/MAGI-2
- Runtime parcheado (rama `magi2-nvfp4`): https://github.com/acronjob/flare-local-inference/tree/magi2-nvfp4
- Recetas de exportación (rama `magi2-nvfp4`): https://github.com/acronjob/hyperflare-diffusion-recipes/tree/magi2-nvfp4
