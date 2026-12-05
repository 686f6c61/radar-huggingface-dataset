# exalandru/RealESR-general-wdn-x4v3-MLX

## Resumen

RealESR-general-wdn-x4v3-MLX es una conversion a formato MLX del checkpoint `realesr-general-wdn-x4v3.pth` del modelo Real-ESRGAN, publicado por el autor Xintao Wang et al. y redistribuido aqui por el usuario exalandru como parte del ecosistema Quantum Suite para Apple Silicon. No se trata de un modelo de lenguaje ni de un modelo generativo multimodal, sino de una red convolucional de superresolucion de imagenes (image-to-image) que escala una entrada x4 y aplica un desenfoque/denoising reforzado sobre imagenes y fotogramas de video reales.

El modelo resuelve el problema de la superresolucion ciega en condiciones del mundo real (ruido, compresion, artefactos) mediante entrenamiento con datos sinteticos puros, segun el paper de Real-ESRGAN presentado en ICCVW 2021. La variante `wdn` (con mayor denoising) esta pensada para fuentes con ruido o artefactos de compresion, y se usa en la etapa "Hone" del pipeline Quantum Video Upscaler, mezclada con `realesr-general-x4v3`.

Es relevante ahora porque ofrece una copia lista para Apple Silicon (float16, layout MLX) de un modelo pequeno (1,2 M de parametros, 2,4 MB de pesos) que puede ejecutarse en memoria unificada de equipos Mac con un pico medido de aproximadamente 1,4 GB para una salida de 1024x1024. La licencia BSD 3-Clause permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (32 convoluciones, 64 features, activacion PReLU) |
| Parametros totales | 1,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 sin cuantizar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD 3-Clause (Copyright 2021 Xintao Wang) |
| Formato de pesos | safetensors (float16, layout MLX, 101 tensores, 2.434.656 bytes) |
| Pipeline | image-to-image |
| Factor de escala | x4 |
| Entrada / salida | imagen o fotograma de video; salida 4x la resolucion de entrada |
| Memoria unificada recomendada | 4 GB (pico medido ~1,4 GB para salida 1024x1024) |

## Arquitectura y entrenamiento

La arquitectura es SRVGGNetCompact, una red convolucional compacta con 32 capas convolucionales, 64 canales de features y activacion PReLU, disenada para superresolucion eficiente. El checkpoint original fue entrenado por los autores de Real-ESRGAN con datos sinteticos puros que simulan degradaciones del mundo real (ruido gaussiano, desenfoque, compresion JPEG, reescalados multiples), siguiendo el enfoque de "blind super-resolution" descrito en el paper de ICCVW 2021. La variante `wdn` incorpora un entrenamiento orientado a un mayor denoising respecto a `realesr-general-x4v3`.

La version alojada en este repositorio no ha sido reentrenada, afinada ni fusionada. La conversion realizada por el autor del repo consiste en: ordenar los tensores por nombre, mantener los nombres originales, convertir todos los tensores de float32 a float16, y transponer los pesos convolucionales 4-D de formato PyTorch `[out, in, kH, kW]` a formato MLX `[out, kH, kW, in]`. El proceso es determinista y produce 101 tensores. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.), ya que no aplica a este tipo de modelo.

## Capacidades

- Superresolucion de imagenes con factor de escala x4.
- Denoising reforzado sobre imagenes y fotogramas de video con ruido o artefactos de compresion.
- Procesamiento de imagenes reales (no solo sinteticas) gracias al entrenamiento con degradaciones sinteticas variadas.
- Integracion en pipelines de video (etapa "Hone" del Quantum Video Upscaler, mezclada con `realesr-general-x4v3`).
- Ejecucion en Apple Silicon mediante la libreria MLX, con pesos en float16 y layout nativo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision semantica, audio ni otras capacidades generativas.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion: el modelo escala x4 y aplica denoising, adecuado para escaneos con ruido o artefactos de compresion, con un pico de memoria de ~1,4 GB para salidas de 1024x1024.
- Mejora de fotogramas de video en pipelines de upscaling: se usa como etapa "Hone" en Quantum Video Upscaler, mezclado con `realesr-general-x4v3`, para reducir ruido y artefactos de compresion en cada frame antes del reescalado final.
- Preparacion de material grafico para impresion o visualizacion en pantallas de alta densidad: al ser un modelo x4, una entrada de 512x512 produce una salida de 2048x2048 utilizable en maquetas o presentaciones.
- Preprocesado en pipelines de vision por computador: mejora de resolucion y reduccion de ruido antes de tareas posteriores (deteccion, segmentacion, OCR) cuando las imagenes de origen son de baja calidad.
- Restauracion de capturas de pantalla o imagenes comprimidas en flujos de trabajo de documentacion: el denoising reforzado ayuda con artefactos JPEG y reescalados previos.
- Prototipado y experimentacion en Mac con Apple Silicon: al ocupar 2,4 MB en disco y ~1,4 GB de memoria en inferencia, permite iterar rapidamente en un portatil sin GPU dedicada.
- Integracion en aplicaciones de escritorio para macOS a traves del model store de Quantum Suite: carga directa desde la libreria MLX sin necesidad de conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "no se publica ninguna evaluacion de calidad" y que la unica validacion realizada consistio en escalar un recorte de 256x256 a 1024x1024 comprobando que la salida es finita y distinta de un reescalado bicubico.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB (pico medido de aproximadamente 1,4 GB para una salida de 1024x1024).
- GPU: no requiere GPU dedicada; esta disenado para Apple Silicon (MLX). No se documenta soporte para A100, H100 ni RTX 4090 en esta version.
- Cabe en cualquier Mac con Apple Silicon y al menos 4 GB de memoria unificada disponibles; el peso del modelo es de solo 2,4 MB.
- Opciones de despliegue: libreria MLX y aplicaciones de Quantum Suite a traves de su model store compartido. Para PyTorch deben usarse los pesos originales de los releases de Real-ESRGAN (el layout MLX no es directamente compatible con PyTorch sin transponer).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESR-general-wdn-x4v3-MLX (este) | 1,2 M | x4 | SRVGGNetCompact con denoising reforzado, formato MLX | BSD 3-Clause | Hugging Face (repo de terceros) |
| realesr-general-x4v3 (original) | 1,2 M | x4 | SRVGGNetCompact sin denoising reforzado, PyTorch | BSD 3-Clause | Releases de GitHub de xinntao/Real-ESRGAN |
| Real-ESRGAN x4plus | no disponible en la informacion | x4 | RRDBNet (generador GAN) | BSD 3-Clause | Releases de GitHub de xinntao/Real-ESRGAN |

La comparativa se limita a variantes del propio proyecto Real-ESRGAN, ya que no se dispone de datos de otros modelos de superresolucion en la informacion proporcionada. No se dispone de cifras de rendimiento comparativas.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de Real-ESRGAN; es una redistribucion de terceros con conversion de formato.
- No se ha publicado ninguna evaluacion de calidad (PSNR, SSIM, LPIPS) en la model card; la unica validacion es que la salida es finita y distinta de un bicubico.
- Los pesos estan en float16, lo que puede introducir diferencias numericas menores frente al checkpoint original en float32.
- El layout MLX `[out, kH, kW, in]` no es directamente compatible con PyTorch; para uso en PyTorch deben emplearse los pesos originales.
- Al ser un modelo x4 fijo, no admite otros factores de escala sin reescalado adicional.
- No se documentan sesgos especificos, pero como modelo de superresolucion puede amplificar artefactos o introducir detalles plausibles no presentes en la imagen original (alucinacion visual), especialmente en rostros y texturas.
- La licencia BSD 3-Clause permite uso comercial con atribucion; debe conservarse el aviso de copyright de Xintao Wang y el archivo NOTICE incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion externa.
- No se dispone de informacion sobre latencia, throughput ni comportamiento en GPUs no Apple.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exalandru/RealESR-general-wdn-x4v3-MLX
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release upstream v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Asset original `realesr-general-wdn-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-wdn-x4v3.pth
- Paper de Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
- Libreria MLX de Apple: https://github.com/ml-explore/mlx
