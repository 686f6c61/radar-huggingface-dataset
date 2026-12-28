# NekoPatsu/Anima-NoVAE-PixelDecoder

## Resumen

Anima-NoVAE-PixelDecoder (identificado internamente como Qwen2D PiD `v6.0`, arquitectura `qwen2d_pid`) es una familia de decodificadores de pixel 2D puros desarrollada por el usuario NekoPatsu. Su funcion es sustituir el VAE 3D de Wan2.1/Qwen-Image (242 MB, unos 2,85 GB de VRAM en decodificacion) por un decodificador 2D en PyTorch FP16 de entre 24,8 y 61,5 MiB, sin necesidad de capturar caracteristicas del DiT.

El modelo esta pensado para el ecosistema de generacion de imagen: cualquier pipeline que use el espacio latente de 16 canales de Wan2.1/Qwen-Image (Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image, Wan2.1) puede usar estos decodificadores como reemplazo directo del VAE. Incluye variantes 1x (base y refiner) y 2x (smooth y anime) para decodificacion directa a 1K y 2K.

Su relevancia actual radica en que elimina el cuello de botella de VRAM y latencia del VAE 3D en Forge-Neo y ComfyUI, con plugins ya incluidos en el repositorio y cifras de tiempo y VRAM medidas en una RTX 4070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2d_pid (decodificador de pixel 2D puro, red neuronal convolucional/multiescala segun la descripcion del autor) |
| Parametros totales | No disponible (el autor reporta tamano de fichero, no conteo de parametros); los ficheros pesan entre 24,83 y 61,49 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision/decodificacion, no de texto) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16 nativo; el autor menciona fallback automatico a BF16/FP32) |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (.safetensors), libreria TensorRT declarada en el repo |

## Arquitectura y entrenamiento

La arquitectura `qwen2d_pid` es un decodificador de pixel 2D puro que opera sobre el espacio latente de 16 canales compartido por Wan2.1 y Qwen-Image, sin acceder a caracteristicas internas del DiT. El autor describe tecnicas concretas: streaming horizontal por franjas con cache L2 y halo exacto (`1/2 -> 1/1`, error de costura de 0,000000), `F.rms_norm` en CUDA y fallback automatico a BF16/FP32 cuando la salida no es finita o en GPUs GTX 16xx.

Las variantes se obtienen por destilacion y ajuste sobre profesores de superresolucion: los modelos `sharp` usan `1x-SuperScale_RPLKSR_S`, las variantes `smooth2x` combinan `remacri_extrasmoother + blur33` y las `anime2x` usan `2x-AnimeSharpV4_RCAN + blur33`. Los conjuntos de datos incluyen mezclas etiquetadas por estilo (`3D:2D = 8:2` para smooth, `2D:3D = 9:1` para anime, reparto `1K:2K = 7:3`), con datos curados de `curated-danbooru-2026` y `niji`, y cantidades declaradas de 3.000 imagenes mas 500N ampliadas. Los modelos Lite se destilan de los Full con destilacion de conocimiento por canales a 4 escalas (`d=96, r=1`) y un extra de 2.500 imagenes no vistas.

## Capacidades

- Decodificacion de latentes de 16 canales (Wan2.1/Qwen-Image/Anima) a imagen RGB sin VAE 3D.
- Salida nativa a 1K (832x1216 / 1024x1024) y a 2K directa (1664x2432 / 2048x2048) en las variantes 2x.
- Compatibilidad con cualquier sampler, CFG, numero de pasos y LoRA, segun el autor.
- Variante 1x base sin perdida (paridad de 52,89 dB en PNG de 8 bits frente a WanVAE).
- Variantes refiner 1x para nitidez y variantes 2x especializadas en estilos suave/fotorrealista y anime/estilizado.
- Integracion como plugin nativo en SD WebUI Forge-Neo y en ComfyUI mediante el paquete `sd-forge-qwen-pixel-decoder.zip`.
- No soporta generacion de texto, tool calling ni capacidades linguisticas: es un modulo de imagen.

## Casos de uso

- Sustitucion del VAE en pipelines txt2img de Forge-Neo con Anima o Qwen-Image: el plugin incluido permite seleccionar el decodificador en el desplegable de VAE/Text Encoder y evitar el WanVAE de 242 MB. El autor reporta una generacion completa de 13,3 a 14,6 s (20 pasos, 832x1216) frente a 17,2 s con el VAE estandar.
- Decodificacion directa a 2K en ComfyUI sin upscaler externo: las variantes `smooth2x` y `anime2x` generan 1664x2432 o 2048x2048 en 243-255 ms (Full) o 104-110 ms (Lite) con 623-751 MB de VRAM pico, evitando el artefacto de piel "snakeskin".
- Produccion de arte anime estilizado: la variante `anime2x` esta ajustada con mezcla 9:1 de 2D frente a 3D y consigue 42,28 dB de PSNR (Full) con desviacion de color de 0,064/255, adecuada para flujos de ilustracion.
- Entornos con poca VRAM o GPUs consumer: las variantes Lite (24,83-25,76 MiB) reducen la decodificacion 1K a 67-71 ms con 270 MB de VRAM, utiles en equipos con 8 GB o en entornos compartidos.
- Refinado 1x de imagenes generadas: las variantes `sharp` (Full, 150-158 ms) aplican un ajuste de nitidez sobre la decodificacion base sin cambiar la resoluciion.
- Integracion en pipelines de investigacion sobre latentes: al no requerir captura de caracteristicas del DiT, permite decodificar latentes almacenados con distintos samplers o numero de pasos manteniendo consistencia de color.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K no aplican). El autor si reporta metricas propias de calidad de imagen y rendimiento:

| Metrica | Full smooth2x | Full anime2x | Lite smooth2x | Lite anime2x |
|---|---|---|---|---|
| Tamano del fichero | 61,49 MiB | 61,49 MiB | 25,76 MiB | 25,76 MiB |
| PSNR | 46,71 dB (+10,00 vs Bicubic) | 42,28 dB (+9,16 vs Bicubic) | 37,30 dB (+2,99) | 34,12 dB (+2,83) |
| ColorMAE | 0,260/255 | 0,064/255 | 0,442/255 | 0,360/255 |
| Latencia 1K (832x1216 / 1024) | 242,7 / 255,0 ms | 242,5 / 254,7 ms | 104,2 / 109,5 ms | 104,2 / 109,5 ms |
| VRAM pico 1K | 728 MB | 728 MB | 623 MB | 623 MB |

Datos adicionales medidos por el autor en RTX 4070: 1K en Full Base 119,6-125,5 ms (291 MB); Lite Base 67,4-71,1 ms (270 MB); retrato 3D en Full smooth2x 48,17 dB; el error de costura por streaming horizontal es 0,000000.

## Requisitos de hardware

- VRAM pico de decodificacion en 1K: 270 MB (Lite base), 291-295 MB (Full base y sharp), 623 MB (Lite 2x), 728 MB (Full 2x). Muy inferior al VAE Wan de 2,85 GB.
- VRAM total del pipeline: no disponible; depende del modelo DiT y del text encoder, no del decodificador.
- GPU recomendadas: el autor mide en RTX 4070; por el tamano y la naturaleza FP16 del modulo, cabe en cualquier GPU consumer con unos 1 GB libre durante la decodificacion. En GPUs GTX 16xx se activa el fallback automatico a BF16/FP32.
- Opciones de despliegue: plugin nativo de SD WebUI Forge-Neo (`sd-forge-qwen-pixel-decoder.zip`), extension de ComfyUI, y uso directo como modulo PyTorch FP16 con safetensors. La libreria declarada en el repo es TensorRT, aunque el autor describe la inferencia en PyTorch FP16.
- Latencia: 67-71 ms (Lite base 1K), 119-125 ms (Full base 1K), 104-110 ms (Lite 2x), 243-255 ms (Full 2x). El autor reporta 13,3-14,6 s de extremo a extremo en txt2img con Anima base V10, 20 pasos, 832x1216.
- Throughput: no disponible de forma aislada; se deduce de las latencias por imagen (entre 4 y 14 imagenes por segundo en decodificacion pura en RTX 4070).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | VRAM decodificacion | Funcion | Licencia |
|---|---|---|---|---|---|
| Anima-NoVAE-PixelDecoder Full 2x | Decodificador 2D qwen2d_pid | 61,49 MiB | 728 MB (1K, 4070) | Decodifica latentes 16 ch de Wan2.1/Qwen-Image a RGB 1K/2K | Apache 2.0 |
| Anima-NoVAE-PixelDecoder Lite 2x | Decodificador 2D qwen2d_pid | 25,76 MiB | 623 MB (1K, 4070) | Igual, version compacta destilada | Apache 2.0 |
| Wan2.1 / Qwen VAE 3D (referencia) | VAE 3D | 242 MB | 2,85 GB | Decodifica latentes de Wan2.1/Qwen-Image | Segun el modelo base |
| No disponible | - | - | - | Otros decodificadores sin VAE comparables no aparecen en la informacion | - |

## Limitaciones y advertencias

- El modelo es un decodificador de imagen, no un modelo de lenguaje: no genera texto, codigo ni soporta razonamiento o tool calling.
- Idoneidad ligada al espacio latente: solo funciona con latentes de 16 canales de Wan2.1/Qwen-Image; no sirve para otras arquitecturas latentes.
- Las metricas de calidad (PSNR, ColorMAE) y las latencias son mediciones del autor en una RTX 4070, no replicadas de forma independiente.
- La variante `real2x` anunciada por el autor esta en entrenamiento y no se incluye todavia en el repo.
- El fallback BF16/FP32 en GTX 16xx puede alterar tiempos y precision respecto a las cifras declaradas para FP16.
- Licencia Apache 2.0: permite uso comercial, pero el autor pide respetar las condiciones de los modelos base citable (Anima, Qwen-Image) y de los profesores de superresolucion usados en el entrenamiento, cuyos terminos no se detallan en la informacion disponible.
- El repositorio se declara con libreria TensorRT, aunque las cifras de rendimiento son de PyTorch FP16; no hay datos de rendimiento en TensorRT.
- Riesgo de sesgos y alucinaciones propio de los modelos de imagen: no hay evaluacion reportada de sesgos ni de fidelidad semantica frente a la imagen base.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-NoVAE-PixelDecoder
- README en chino (citado en la model card): ./README_zh.md
- Modelo base citado: circlestone-labs/Anima (referencia en la model card, sin URL directa proporcionada)
- Modelo base citado: https://huggingface.co/Qwen/Qwen-Image
- Plugin Forge-Neo: `sd-forge-qwen-pixel-decoder.zip` incluido en el repositorio (sin URL separada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
