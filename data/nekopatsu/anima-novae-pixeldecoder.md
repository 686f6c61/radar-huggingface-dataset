# NekoPatsu/Anima-NoVAE-PixelDecoder

## Resumen

Anima-NoVAE-PixelDecoder es un conjunto de decodificadores de píxeles 2D puros (familia `qwen2d_pid`, 24,8-61,5 MiB) desarrollado por NekoPatsu que sustituye al VAE 3D de Wan2.1/Qwen-Image (242 MB y 2,85 GB de VRAM en decodificación) en pipelines de generación de imagen. Es compatible con cualquier modelo que comparta el espacio latente de 16 canales de Wan2.1/Qwen-Image, incluyendo Anima 2B, Anima-2.9B, Anima Turbo, Qwen-Image y Wan2.1, sin necesidad de capturar características del DiT (zero DiT feature tap).

La relevancia del proyecto radica en dos aspectos: reduce drásticamente el coste de decodificación (270-291 MB de VRAM pico en 1K frente a 2,85 GB del VAE estándar) y ofrece decodificación directa a 2K (1664×2432 / 2048×2048) sin upscaler externo, con tiempos de 104-255 ms en RTX 4070. Se distribuye como safetensors en FP16 nativo de PyTorch, con plugins para SD WebUI Forge-Neo y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2d_pid (decodificador de píxeles 2D puro, sin VAE 3D) |
| Parametros totales | no disponible (tamaños de fichero entre 24,83 y 61,49 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de decodificación de imagen) |
| Tipos de cuantizacion | FP16 nativo en PyTorch; fallback automático a BF16/FP32 |
| Idiomas soportados | no disponibles (modelo de imagen, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La familia `qwen2d_pid` está formada por decodificadores de píxeles 2D puros que operan sobre el espacio latente de 16 canales compartido por Wan2.1 y Qwen-Image. La variante Lite emplea una arquitectura compacta (`d=96, r=1`, con `half=96×3` y `full=64×2` en la versión `v4_bwopt`), mientras que la suite Full usa un refactor 2D exacto del VAE de Wan2.1/Qwen (paridad de 52,89 dB en PNG de 8 bits frente a WanVAE). Las versiones 2× (`v5_hybrid2k`) incorporan un refiner de píxeles fusionado de 32 canales a 2K con escalas múltiples `1/4 + 1/2 + 1/1` y SFT pixel-wise.

El entrenamiento se basa en destilación de profesores FP32: `1x-SuperScale_RPLKSR_S` para la variante sharp, `2x-AnimeSharpV4_RCAN` para anime 2×, y una mezcla 70/30 de `4xNomosWebPhoto + 4xPurePhoto RealPLKSR` con SSAA para la variante fotorrealista 2×. Se emplearon conjuntos de saturación con `+500N` muestras estrictamente no vistas en 1K y 2K. La decodificación usa streaming por tiras horizontales con halo exacto L2-cache (`0.000000` de error de costura) y `F.rms_norm` en CUDA.

## Capacidades

- Decodificación de latentes de 16 canales a píxeles RGB para modelos basados en Wan2.1/Qwen-Image.
- Sustitución directa del VAE 3D sin captura de características del DiT.
- Decodificación 1× sin pérdida (base) y refinado 1× con nitidez aumentada (`sharp_refine=2`).
- Decodificación directa a 2K (2×) para anime/2.5D y para fotorrealismo/3D CGI.
- Compatible con cualquier sampler, número de pasos, CFG y LoRA.
- Streaming por tiras con halo exacto para evitar costuras en resoluciones grandes.
- Fallback automático a BF16/FP32 en salidas no finitas o en GPUs GTX 16xx.
- Integración con SD WebUI Forge-Neo (selector nativo en VAE/Text Encoder) y ComfyUI (nodos personalizados en beta).

## Casos de uso

- Generación de imagen en Forge-Neo con VRAM limitada: sustituir el VAE de 2,85 GB por un decodificador de 270-291 MB permite ejecutar txt2img en GPUs de 8-12 GB sin cuello de botella en decodificación, con tiempos E2E de 13,3-14,6 s en RTX 4070.
- Producción de ilustración anime a 2K: `qwen2d_fullpid_anime2x` decodifica directamente a 1664×2432 en 242,5 ms sin upscaler externo, con 42,915 dB frente al profesor `2x-AnimeSharpV4_RCAN`.
- Renderizado fotorrealista y 3D CGI a 2K: `qwen2d_fullpid_real2x` ofrece 41,352 dB con decodificación directa 2×, adecuado para pipelines de producto o arquitectura que requieren detalle fino.
- Pipelines de ComfyUI con KSampler: los nodos beta permiten conectar `KSampler` directamente al decodificador sin nodo Pixel Tap, simplificando grafos de generación.
- Prototipado rápido en GPUs consumer: la suite Lite (24,83-25,77 MiB) decodifica 1K en 67-71 ms con 270 MB de VRAM pico, ideal para iteración en RTX 3060/4060.
- Servicios de generación de imagen en lote: el streaming por tiras con halo exacto permite decodificar resoluciones grandes sin artefactos de costura, útil en APIs de generación bajo demanda.
- Fine-tuning y evaluación de modelos Anima/Qwen-Image: al ser compatible con cualquier LoRA y sampler, sirve como decodificador de referencia para comparar checkpoints sin cambiar el VAE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Paridad 8-bit PNG vs WanVAE (`fullpid` 1×) | 52,89 dB |
| Paridad FP16 vs FP32 (`fullpid` 1×) | 70-78 dB |
| `fullpid_sharp` 1× vs profesor | 46,551 dB (+0,61 dB sobre v3.0) |
| `fullpid_anime2x` 2× vs profesor | 42,915 dB (+0,684 dB sobre v3.0, 23% más rápido) |
| `fullpid_real2x` 2× vs profesor | 41,352 dB (+1,091 dB sobre v3.0) |
| `litepid` 1× (Anime / Skin Pores) | 40,80 dB / 51,15 dB |
| `litepid_2x` 2× vs Bicubic | +4,89 dB |
| Error de costura (streaming) | 0,000000 |
| Latencia 1K `litepid` (832×1216 / 1024×1024) | 67,4 / 71,1 ms, 270 MB VRAM pico |
| Latencia 1K `fullpid` | 119,6 / 125,5 ms, 291 MB VRAM pico |
| Latencia 2K `litepid_2x` | 104,2 / 109,5 ms, 623 MB VRAM pico |
| Latencia 2K `fullpid_anime2x` | 242,5 / 254,7 ms, 728 MB VRAM pico |
| Latencia 2K `fullpid_real2x` | 242,7 / 255,0 ms, 728 MB VRAM pico |
| E2E txt2img Forge-Neo (20 pasos, 832×1216) | 13,3-14,6 s (vs 17,2 s con WanVAE 1×) |

Todas las mediciones se realizaron en una RTX 4070 en PyTorch FP16 con 0 NaN.

## Requisitos de hardware

- VRAM pico en decodificación 1K: 270 MB (Lite) a 295 MB (Full sharp).
- VRAM pico en decodificación 2K directa: 623 MB (Lite 2×) a 751 MB (Full 2×).
- GPU recomendadas: RTX 4070 (mediciones oficiales); cualquier GPU con soporte CUDA y FP16 es apta.
- Cabe en GPUs consumer: sí, desde GTX 16xx (con fallback automático a BF16/FP32) y RTX 30/40.
- Opciones de despliegue: PyTorch FP16 nativo, SD WebUI Forge-Neo (plugin zip), ComfyUI (nodos beta), librería TensorRT listada en el repo.
- Latencia: 67-71 ms (Lite 1K), 120-126 ms (Full 1K), 104-110 ms (Lite 2K), 243-255 ms (Full 2K) en RTX 4070.
- Throughput: no disponible de forma explícita; los tiempos E2E de 13,3-14,6 s por imagen a 20 pasos implican aproximadamente 0,07-0,075 imágenes/s en el pipeline completo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | VRAM decodificacion | Salida 2K directa | Licencia |
|---|---|---|---|---|---|
| Wan2.1 / Qwen VAE 3D | VAE 3D | 242 MB | 2,85 GB | No (requiere upscaler) | no disponible |
| Anima-NoVAE-PixelDecoder Lite | Decodificador 2D | 24,83-25,77 MiB | 270-623 MB | Si (2×) | Apache-2.0 |
| Anima-NoVAE-PixelDecoder Full | Decodificador 2D | 48,29-61,49 MiB | 291-751 MB | Si (2×) | Apache-2.0 |

Frente al VAE estándar de Wan2.1/Qwen-Image, la suite reduce la VRAM de decodificación en un factor de aproximadamente 4-10× y elimina la necesidad de upscaler externo para 2K. No se dispone de comparativas con otros decodificadores 2D alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo es compatible con modelos que compartan el espacio latente de 16 canales de Wan2.1/Qwen-Image; no sirve para otros espacios latentes.
- No es un modelo de texto ni multimodal: no procesa lenguaje, solo decodifica latentes de imagen.
- Los plugins de Forge-Neo y ComfyUI deben actualizarse al zip de la versión v5 para cargar los modelos 2× (`v5_hybrid2k` y `Lite-v4-Mini`).
- Los nodos de ComfyUI están en estado beta.
- En GPUs GTX 16xx se activa el fallback a BF16/FP32, lo que puede aumentar la latencia y el uso de VRAM respecto a las cifras publicadas en RTX 4070.
- Las métricas de fidelidad (dB) se miden frente a profesores concretos; el rendimiento percibido puede variar según el contenido y el modelo base utilizado.
- No se han publicado datos sobre sesgos, alucinaciones ni evaluación multilingüe, al no ser aplicables a un decodificador de imagen.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base (Anima, Qwen-Image) tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-NoVAE-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
