# NekoPatsu/Anima-NoVAE-PixelDecoder

## Resumen

Anima-NoVAE-PixelDecoder (también denominado Qwen2D PiD v5.0) es una familia de decodificadores de píxel neuronales 2D puros desarrollada por NekoPatsu, pensada para sustituir al VAE pesado de Wan2.1 / Qwen-Image en flujos de generación de imagen. El repositorio agrupa siete variantes (cuatro en la suite Full, tres en la suite Lite) con pesos de entre 24,8 MiB y 61,5 MiB, compatibles con cualquier modelo que comparta el espacio latente de 16 canales de Wan2.1 / Qwen-Image, incluidos Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1.

El problema que resuelve es el coste de decodificación: el VAE 3D de Wan/Qwen ocupa 242 MB en disco y unos 2,85 GB de VRAM en decodificación, mientras que estos decodificadores 2D en FP16 nativo consumen entre 270 MB y 751 MB de VRAM pico y decodifican una imagen de 1K en 67-126 ms en una RTX 4070. La familia v5.0 añade modelos 2× que decodifican directamente en 2K (1664×2432 o 2048×2048) sin necesidad de un upscaler externo, lo que reduce el tiempo total de un txt2img extremo a extremo a 13,3-14,6 s frente a los 17,2 s del WanVAE estándar a 1×.

Su relevancia actual reside en que elimina dependencias pesadas y simplifica el pipeline en Forge-Neo y ComfyUI mediante plugins incluidos, manteniendo la fidelidad respecto al VAE original (hasta 52,89 dB de paridad PNG de 8 bits en la variante base) y sin requerir captura de características del DiT (zero DiT feature tap).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de píxel neuronal 2D puro (`arch: qwen2d_pid`), sin VAE 3D; operadores con `F.rms_norm` en CUDA y streaming por franjas horizontales con halo exacto en L2-cache |
| Parametros totales | No disponible (el dato publicado es el tamaño de pesos: 24,83-61,49 MiB por variante) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de decodificación de imagen); espacio latente de 16 canales compatible con Wan2.1 / Qwen-Image |
| Tipos de cuantizacion | Pesos en PyTorch FP16 nativo; fallback automático a BF16/FP32 ante salida no finita o con `--vae-in-fp32`. No se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (el modelo procesa latentes de imagen, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; distribución en ZIP con plugins para Forge-Neo y ComfyUI; librería declarada: tensorrt |

## Arquitectura y entrenamiento

Cada variante es un decodificador 2D puro que refactoriza el VAE single-frame de Wan2.1/Qwen en 2D y reconstruye la imagen directamente desde el latente de 16 canales, sin necesidad de capturar características intermedias del DiT. La implementación incluye streaming horizontal por franjas con halo exacto (`1/2 → 1/1`), fusión en L2-cache con error de costura declarado de `0.000000`, `F.rms_norm` en CUDA y fallback automático a BF16/FP32 ante valores no finitos o en GPUs GTX 16xx.

Las variantes Full (48,29-61,49 MiB) se entrenan por destilación de maestros en FP32: `1x-SuperScale_RPLKSR_S` para el refinador 1×, `2x-AnimeSharpV4_RCAN` para el 2× anime/2.5D y una mezcla 70/30 de `4xNomosWebPhoto` y `4xPurePhoto RealPLKSR` para el 2× fotorrealista. Las variantes Lite (24,83-25,77 MiB, `d=96, r=1`) usan destilación por conocimiento exacta por canal en cuatro escalas y saturación con más de 2.500 muestras no vistas. Los modelos 2× de la versión v5 emplean el esquema `v5_hybrid2k`: SFT por píxel multi-escala (`1/4 + 1/2 + 1/1`) más un refinador de píxel de 32 canales con streaming fusionado, y mezclas de datos 80/20 (real/3D frente a 2D/textiles) con proporción 3:2 entre 1K y 2K.

## Capacidades

- Decodificación de latentes de 16 canales a imágenes RGB, compatible con Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1.
- Funcionamiento independiente del número de pasos de muestreo, sampler, CFG o LoRA empleados.
- Decodificación directa en 1× (832×1216, 1024×1024) y en 2× nativo (1664×2432, 2048×2048) sin upscaler externo.
- Variantes especializadas por dominio visual: anime/2.5D (`fullpid_anime2x`) y fotorrealismo/3D CGI (`fullpid_real2x`).
- Refinadores 1× (`fullpid_sharp`, `litepid_sharp`) que combinan nitidez y reparación de micro-pérdidas.
- Integración con SD WebUI Forge-Neo mediante selector nativo de VAE/Text Encoder y con ComfyUI mediante nodos personalizados (Beta) con flujo directo `KSampler → Qwen2D PiD / Anima Pixel Decode → SaveImage`.
- Modo de decodificación 2K directo con streaming para limitar el pico de VRAM.

## Casos de uso

- Generación de imagen en producción con Forge-Neo: sustituir el WanVAE por una variante Full o Lite reduce el tiempo E2E de `txt2img` (20 pasos, `832×1216`) de 17,2 s a 13,3-14,6 s y libera más de 2 GB de VRAM pico.
- Salida nativa en 2K: las variantes `anime2x` y `real2x` generan 1664×2432 o 2048×2048 directamente desde el latente, eliminando el pipeline de upscaling posterior y sus artefactos de doble paso.
- Despliegue en GPUs de gama media: la suite Lite (24,8-25,8 MiB) permite decodificar 1K con 270 MB de VRAM pico y 67-71 ms, adecuada para tarjetas con poca memoria o entornos con cuota de VRAM compartida.
- Aceleración de prototipado con ComfyUI: los nodos incluidos eliminan la dependencia del nodo de captura de píxel (Pixel Tap), simplificando los grafos de trabajo al conectar `KSampler` directamente con el decodificador.
- Integración en pipelines de CI/CD de generación de arte: el modelo es determinista para un mismo latente y no depende de samplers ni LoRA, lo que facilita pruebas de regresión visual comparando contra el VAE de referencia.
- Decodificación de vídeo o secuencias de frames de Wan2.1 en modo single-frame: al operar sobre frames individuales del mismo espacio latente, puede utilizarse como decodificador ligero para tareas de imagen fija derivadas de modelos Wan.
- Investigación sobre decodificación de latentes sin VAE: el código y los pesos permiten analizar fidelidad reconstrucción (hasta 52,89 dB de paridad PNG frente a WanVAE) y el efecto de destilaciones de superresolución sobre el detalle fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible; se trata de un modelo de imagen, no de lenguaje. Sí se publican métricas de reconstrucción (PSNR/dB) y rendimiento medidos en una RTX 4070 en PyTorch FP16:

| Variante | Escala | Tamano | Latencia 832×1216 / 1024 | VRAM pico | Metrica de fidelidad |
|---|---|---|---|---|---|
| `qwen2d_fullpid` | 1× | 48,29 MiB | 119,6 / 125,5 ms | 291 MB | 70-78 dB FP16 vs FP32; 52,89 dB paridad PNG 8-bit vs WanVAE |
| `qwen2d_fullpid_sharp` | 1× | 48,92 MiB | 150,6 / 157,6 ms | 295 MB | 46,551 dB (+0,61 dB vs v3.0) |
| `qwen2d_fullpid_anime2x` | 2× | 61,49 MiB | 242,5 / 254,7 ms | 728 MB | 42,915 dB (+0,684 dB vs v3.0, 23 % más rápido) |
| `qwen2d_fullpid_real2x` | 2× | 61,49 MiB | 242,7 / 255,0 ms | 728 MB | 41,352 dB (+1,091 dB vs v3.0) |
| `qwen2d_litepid` | 1× | 24,83 MiB | 67,4 / 71,1 ms | 270 MB | Anime 40,80 dB / Skin Pores 51,15 dB / costura 0,000000 |
| `qwen2d_litepid_sharp` | 1× | 25,47 MiB | 96,5 / 101,0 ms | 270 MB | No disponible |
| `qwen2d_litepid_2x` | 2× | 25,77 MiB | 104,2 / 109,5 ms | 623 MB | +4,89 dB sobre bicúbico |

Rendimiento extremo a extremo declarado en Forge-Neo (`anima_baseV10`, 20 pasos, `832×1216`): 13,3-14,6 s en los siete modelos, frente a 17,2 s del WanVAE 1× de referencia.

## Requisitos de hardware

- VRAM pico de decodificación: 270-295 MB para las variantes 1× (Lite y Full), 623-643 MB para `litepid_2x` y 728-751 MB para las variantes Full 2×, según mediciones del autor en RTX 4070.
- Sustituye un consumo de referencia de 2,85 GB en decodificación del VAE 3D de Wan/Qwen.
- Cabe en GPUs de consumo: la suite Lite (270 MB pico en 1×) es apta para tarjetas con 4 GB o menos; las variantes Full y 2× caben holgadamente en 8-12 GB.
- Las mediciones publicadas corresponden a una RTX 4070; no hay datos de rendimiento en A100, H100 u otras GPU de centro de datos.
- Opciones de despliegue: PyTorch FP16 nativo (sin dependencias extra), extensión para SD WebUI Forge-Neo y nodos personalizados de ComfyUI incluidos en el repositorio. La librería declarada en el repositorio es `tensorrt`, aunque la documentación detalla ejecución en PyTorch.
- Fallback automático a BF16/FP32 si se detectan valores no finitos o en GPUs GTX 16xx mediante `--vae-in-fp32`.
- Latencia de decodificación en RTX 4070: 67-71 ms (Lite 1×), 120-126 ms (Full 1×), 104-110 ms (Lite 2×) y 243-255 ms (Full 2×). El throughput no se publica como imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | VRAM pico de decodificación | Latencia 1K (RTX 4070) | Salida 2K nativa | Licencia |
|---|---|---|---|---|---|---|
| Anima-NoVAE-PixelDecoder v5.0 (Lite) | Decodificador 2D puro | 24,8-25,8 MiB | 270-623 MB | 67-110 ms | Sí (`litepid_2x`) | Apache-2.0 |
| Anima-NoVAE-PixelDecoder v5.0 (Full) | Decodificador 2D puro | 48,3-61,5 MiB | 291-751 MB | 120-255 ms | Sí (`anime2x`, `real2x`) | Apache-2.0 |
| VAE 3D de Wan2.1 / Qwen-Image | VAE 3D convolutional | 242 MB | 2,85 GB | No disponible (E2E de referencia: 17,2 s) | No (requiere upscaler) | Según el modelo base |
| Upscalers dedicados (`2x-AnimeSharpV4_RCAN`, `4xNomosWebPhoto`, `1x-SuperScale_RPLKSR_S`) | Redes de superresolución 1×/2×/4× | No disponible | No disponible | No disponible | Sí, en etapa separada | No disponible |

La ventaja diferencial frente al VAE 3D es el orden de magnitud en VRAM pico (hasta 10 veces menos) y la ausencia de una etapa de upscaling separada en las variantes 2×; sus maestros de superresolución se usan como referencia de calidad, con PSNR de 41,3-46,6 dB en los refinadores Full.

## Limitaciones y advertencias

- Solo es compatible con latentes de 16 canales del espacio Wan2.1 / Qwen-Image; no funciona con otros VAE o espacios latentes de distinto número de canales.
- La documentación está orientada a imagen fija single-frame; no se documenta coherencia temporal para vídeo.
- Las métricas de fidelidad (PSNR en dB) se han medido frente a maestros de superresolución y al WanVAE; no hay evaluación perceptiva independiente ni comparativas con métricas estándar de generación de imagen (FID, CLIP score).
- Los datos de rendimiento proceden de una única GPU (RTX 4070) en PyTorch FP16; no hay mediciones en hardware de centro de datos ni en TensorRT a pesar de la librería declarada.
- Las variantes 2× (`v5_hybrid2k`) y la Lite (`v4_bwopt`) exigen actualizar los plugins de Forge-Neo y ComfyUI desde el ZIP del repositorio; versiones anteriores no las cargan.
- La integración en ComfyUI está marcada como Beta.
- Posible sesgo de dominio: las variantes `anime2x` y `real2x` están entrenadas para dominios concretos (anime/2.5D y fotorrealismo/3D), por lo que pueden degradar en otros estilos.
- El repositorio registra 0 descargas en el momento de la consulta y 3 me gusta; es un proyecto reciente (creado el 15 de diciembre de 2026) sin validación comunitaria extensa.
- Aunque la licencia es Apache-2.0, el uso comercial debe además cumplir las licencias de los modelos base referenciados (`Qwen/Qwen-Image`, `circlestone-labs/Anima`) y de los maestros de destilación empleados en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/Anima-NoVAE-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- Plugins incluidos en el repositorio: `sd-forge-qwen-pixel-decoder.zip` (Forge-Neo) y `ComfyUI-Anima-NoVAE-PixelDecoder-Beta.zip` (ComfyUI)
