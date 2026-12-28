# fastforks/realesrgan

## Resumen

Real-ESRGAN es un modelo de superresolucion y restauracion de imagenes propuesto por Wang et al. (ICCVW 2021), basado en la arquitectura RRDBNet de ESRGAN y entrenado con un esquema GAN sobre degradaciones sinteticas del mundo real (desenfoque, ruido, compresion JPEG, en dos etapas). Este repositorio, `fastforks/realesrgan`, no aloja pesos: es unicamente una model card que describe las variantes oficiales y enlaza los pesos de los autores, verificandolos mediante SHA-256.

La ficha cubre tres variantes: `realesrgan-x2plus` (x2), `realesrgan-x4plus` (x4 general) y `realesrgan-x4plus-anime-6b` (x4 de 6 bloques optimizado para imagenes de anime). El modelo resuelve el problema de restaurar imagenes degradadas y aumentar su resolucion en un factor fijo, y resulta relevante porque la implementacion de fastforks incluye backends optimizados (`portable` y `kernels`) que reducen el tiempo de inferencia hasta 3,6 veces y la memoria pico hasta 7,7 veces respecto a la implementacion original.

Es un modelo de vision por computador (image-to-image), no de lenguaje, por lo que no tiene parametros de contexto, idiomas ni capacidades de razonamiento textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (23 bloques residual-in-residual densos de convoluciones 3x3, seguidos de dos upsamplings nearest x2 con convoluciones); variante anime con 6 bloques |
| Parametros totales | no disponible (no se indica el recuento; los ficheros de pesos son `.pth`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada H x W >= 32, rellenada a multiplo de 32) |
| Tipos de cuantizacion | no disponible (el repositorio menciona fp16 en las pruebas; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause (codigo y pesos de las tres variantes; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargados desde los enlaces oficiales de los autores; no se alojan en el repositorio |

Variantes y verificacion de pesos:

| Variante | Fichero de pesos | SHA-256 (12 hex) | Escala | Uso comercial |
|---|---|---|---|---|
| `realesrgan-x2plus@1` | `RealESRGAN_x2plus.pth` | `49fafd45f8fd` | x2 | si |
| `realesrgan-x4plus@1` | `RealESRGAN_x4plus.pth` | `4fa0d38905f7` | x4 | si |
| `realesrgan-x4plus-anime-6b@1` | `RealESRGAN_x4plus_anime_6B.pth` | `f872d837d3c9` | x4 | si |

## Arquitectura y entrenamiento

La arquitectura es RRDBNet, heredada de ESRGAN: una pila de bloques residual-in-residual densos con convoluciones 3x3, seguida de dos etapas de upsampling nearest-neighbor con convoluciones. La variante `realesrgan-x4plus-anime-6b` reduce la pila a 6 bloques para ajustarse mejor a imagenes de anime. En `realesrgan-x2plus`, la entrada se somete primero a un pixel-unshuffle antes de pasar por la red.

El entrenamiento emplea un esquema GAN con degradaciones sinteticas del mundo real en dos etapas (desenfoque, ruido y compresion JPEG), disenado para que el modelo funcione en condiciones reales y no solo en degradaciones ideales. Los datos de entrenamiento documentados son DIV2K (1000 imagenes 2K de NTIRE 2017), Flickr2K (2650 imagenes 2K de Flickr, de EDSR) y OutdoorSceneTraining (OST, de SFTGAN): en conjunto DF2K (DIV2K + Flickr2K) + OST, usando solo imagenes de alta resolucion. Para el modelo de anime se usan imagenes de anime, sin que la model card especifique la fuente.

La implementacion de fastforks anade dos backends de ejecucion (`portable` y `kernels`) que no modifican la arquitectura pero si la eficiencia: el backend `kernels` acelera la inferencia entre 2,2 y 2,8 veces respecto a `portable` y entre 2,9 y 3,6 veces respecto a la implementacion original. Tambien soporta `tile=` para procesar imagenes grandes en teselas solapadas, al estilo de ComfyUI.

## Capacidades

- Superresolucion de imagenes RGB en factores fijos x2 y x4 segun la variante.
- Restauracion de imagenes degradadas de forma realista: desenfoque, ruido y artefactos de compresion JPEG.
- Procesamiento de imagenes de cualquier tamano H x W >= 32 (rellenado a multiplo de 32).
- Ejecucion por teselas (`tile=`) para imagenes de gran resolucion con memoria acotada.
- Backends `portable` y `kernels`, con soporte de `torch.compile` y TensorRT (fp16) segun los benchmarks publicados.
- Variante especializada en imagenes de anime (`realesrgan-x4plus-anime-6b`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de imagen a imagen.

## Casos de uso

- Restauracion de fotografia antigua o escaneada: el modelo corrige desenfoque, ruido y artefactos JPEG tipicos de escaneos y aumenta la resolucion x4, adecuado porque fue entrenado con degradaciones sinteticas realistas.
- Mejora de material de archivo en video: procesando fotograma a fotograma con `realesrgan-x4plus`, se puede reescalar metraje de baja resolucion a 1080p o 4K; el modo `tile=` permite manejar fotogramas de alta resolucion sin agotar VRAM.
- Reescalado de ilustraciones y contenido de anime: `realesrgan-x4plus-anime-6b` esta especializado en este dominio y consume menos recursos (6 bloques), por lo que es la opcion indicada para pipelines de arte digital.
- Pipeline de e-commerce o catalogacion de imagenes: ampliar miniaturas o imagenes de producto a resolucion de catalogo x2 con `realesrgan-x2plus`, que es la variante mas rapida (44,4 ms por imagen 512x512 con `kernels`).
- Preprocesado para modelos de vision: mejorar la resolucion de imagenes de entrada antes de pasarlas a un detector o clasificador, reduciendo la perdida de detalle en objetos pequenos.
- Servicio de mejora de imagenes en produccion: desplegando el backend `kernels` con TensorRT en una GPU consumer (por ejemplo, RTX 5060 Ti 16 GB), con latencias de 44 a 177 ms por imagen 512x512 y memoria pico inferior a 300 MiB en modo `kernels`.
- Restauracion de capturas o imagenes comprimidas para impresion: la variante x4 genera salidas de 4 veces el tamano de entrada, util para preparar material de baja resolucion para impresion de pequeno formato.

## Benchmarks y rendimiento

Restauracion sintetica, entrada 512x512 (tiempo en ms y memoria pico en MiB, asignada / reservada):

| Modelo | Original | Portable | Kernels | Aceleracion kernels vs original | Memoria original | Memoria portable | Memoria kernels |
|---|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 128 | 97,3 | 44,4 | 2,9x | 592 / 656 | 184 / 214 | 172 / 194 |
| `realesrgan-x4plus` | 631 | 472 | 177 | 3,6x | 2266 / 2496 | 292 / 354 | 293 / 314 |
| `realesrgan-x4plus-anime-6b` | 205 | 157 | 56,2 | 3,6x | 2243 / 2472 | 269 / 330 | 269 / 290 |

Arranque y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 1,54 | 0,25 | 0,51 | 0,42 | 0,14 | 0,07 |
| `realesrgan-x4plus` | 1,62 | 0,25 | 0,52 | 1,64 | 0,52 | 0,19 |
| `realesrgan-x4plus-anime-6b` | 1,30 | 0,15 | 0,29 | 0,50 | 0,27 | 0,08 |

`torch.compile` y TensorRT (entrada 512x512, fp16):

| Modelo | Portable | Compile | TensorRT | Kernels | Preparacion compile | Preparacion ONNX+engine | Memoria portable | Memoria compile | Memoria kernels | Memoria TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `realesrgan-x2plus` | 97,3 ms | 85,2 ms | 59,7 ms | 44,4 ms | 33,2 s | 40,3 s | 184 / 214 | 323 / 394 | 172 / 194 | 476 / 500 |
| `realesrgan-x4plus` | 472 ms | 354 ms | 273 ms | 177 ms | 29,9 s | 55,2 s | 292 / 354 | 1091 / 1394 | 293 / 314 | 1546 / 1594 |
| `realesrgan-x4plus-anime-6b` | 157 ms | 114 ms | 83,1 ms | 56,2 ms | 10,0 s | 36,7 s | 269 / 330 | 1068 / 1370 | 269 / 290 | 1505 / 1552 |

Tamano fijo, tiempo / memoria pico asignada / reservada (MiB):

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `realesrgan-x2plus` | portable | 115,5 ms / 206 / 436 | 968,5 ms / 576 / 998 |
| `realesrgan-x2plus` | kernels | 62,0 ms / 193 / 402 | 424,2 ms / 576 / 614 |
| `realesrgan-x4plus` | portable | 560,0 ms / 339 / 588 | 4032,4 ms / 2096 / 3658 |
| `realesrgan-x4plus` | kernels | 252,2 ms / 339 / 358 | 1693,0 ms / 2096 / 2134 |
| `realesrgan-x4plus-anime-6b` | portable | 185,4 ms / 316 / 564 | 1357,3 ms / 2072 / 3634 |
| `realesrgan-x4plus-anime-6b` | kernels | 83,7 ms / 315 / 334 | 578,1 ms / 2073 / 2110 |

Los datos de 720x1280 y 12 MP (3000x4000) aparecen en la tabla original sin valores. Las pruebas se realizaron en una RTX 5060 Ti 16 GB (sm_120), en fp16. No se han publicado resultados de benchmarks de calidad (PSNR/SSIM) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 512x512, entre 172 y 293 MiB en modo `kernels` y entre 184 y 292 MiB en `portable`, segun variante. Para 1080x1920, hasta 2096 MiB asignados en `realesrgan-x4plus`.
- Tamano maximo probado en una RTX 5060 Ti 16 GB (portable, fp16): `realesrgan-x2plus` hasta 1988x2880 (11,9 GiB pico asignado, 14,6 reservado); `realesrgan-x4plus` y `realesrgan-x4plus-anime-6b` hasta 1024x2048 (12,7 GiB pico asignado, 14,9 reservado).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; los datos publicados corresponden a una RTX 5060 Ti 16 GB. No se aportan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con holgura en 512x512 (menos de 300 MiB) y con necesidad de 16 GB para imagenes de varios megapixeles sin teselado.
- Opciones de despliegue: libreria `fastforks` con backends `portable` y `kernels`; soporte de `torch.compile`, exportacion ONNX y TensorRT (fp16). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 44,4 ms (x2plus), 177 ms (x4plus) y 56,2 ms (anime-6b) por imagen 512x512 con `kernels`; 424,2 ms, 1693,0 ms y 578,1 ms respectivamente para 1080x1920. El tiempo de carga es de 0,15 a 0,52 s y la primera llamada de 0,07 a 0,52 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `fastforks/realesrgan` (este) | RRDBNet, 23 bloques (6 en anime) | x2 y x4 | BSD-3-Clause | Pesos enlazados desde el repo oficial de los autores; verificacion SHA-256 | Backends optimizados (`portable`, `kernels`), soporte TensorRT y `tile=` |
| Real-ESRGAN original (xinntao) | RRDBNet | x2 y x4 | BSD-3-Clause | GitHub oficial y releases | Implementacion de referencia; sin los backends optimizados de fastforks |
| ESRGAN (Wang et al., 2018) | RRDBNet | x4 | BSD-3-Clause (BasicSR) | Repositorios academicos | Predecesor; entrenado con degradaciones mas simples, peor en imagenes reales |
| BasicSR | Framework con varias arquitecturas | variable | BSD-3-Clause | GitHub de XPixelGroup | Base de codigo sobre la que se construye Real-ESRGAN |

No se dispone de comparativas cuantitativas de calidad (PSNR/SSIM) con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento con DF2K + OST puede favorecer escenas naturales y fotografia general frente a dominios muy especificos.
- Riesgo de alucinacion: como todo modelo GAN de superresolucion, puede inventar texturas y detalles plausibles que no estaban en la imagen original, especialmente en zonas muy degradadas.
- Limitaciones de contexto o idioma: no aplican (modelo de imagen). La entrada debe ser RGB y de al menos 32x32, rellenada a multiplo de 32.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, pero la model card advierte de que el paquete es de uso de investigacion y recomienda revisar las cadenas de licencia originales (`LICENSE`, `LICENSE-BasicSR`) antes de cualquier otro uso.
- Caveats para produccion: el repositorio no aloja los pesos; estos se descargan de los enlaces de los autores y se verifican por SHA-256. La model card clasifica la tarea como "Tier: experimental". El backend `kernels` y TensorRT requieren preparacion previa (compilacion de 10 a 33 s y construccion de engine ONNX de 36,7 a 55,2 s) y consumen mas memoria en el caso de TensorRT (hasta 1594 MiB reservados en `realesrgan-x4plus`). Las pruebas se limitan a una RTX 5060 Ti 16 GB; el rendimiento en otras GPU no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/realesrgan
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de Real-ESRGAN (commit `a4abfb2979a7`): https://github.com/xinntao/Real-ESRGAN
- Pesos `RealESRGAN_x2plus.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth
- Pesos `RealESRGAN_x4plus.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Pesos `RealESRGAN_x4plus_anime_6B.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
- Hashes completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/realesrgan/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE
- Releases de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/releases
- Licencia de BasicSR: https://github.com/XPixelGroup/BasicSR/blob/8d56e3a045f9fb3e1d8872f92ee4a4f07f886b0a/LICENSE.txt
