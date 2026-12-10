# fastforks/drct

## Resumen

DRCT (Dense Residual Convolutional Transformer, Hsu et al., CVPRW 2024) es un modelo de superresolución de imagen que combina grupos residuales densos con capas de Swin Transformer. Cada capa recibe las activaciones de todas las anteriores dentro de su grupo (conexiones densas), de modo que la entrada crece 32 canales por capa, y la atención se calcula en ventanas de 16 x 16 píxeles que se desplazan cada dos capas. El resultado es un upscaler de factor 4 entrenado con pérdida PSNR sobre degradaciones bicúbicas, orientado a restauración fiel más que a reconstrucción perceptual de degradaciones reales.

El repositorio `fastforks/drct` no contiene pesos: es una model card operativa de la herramienta fastforks, que descarga los checkpoints originales de los autores y los valida contra un SHA-256 registrado. Ofrece dos variantes, `drct-x4` (6 grupos, modelo clásico) y `drct-l-x4` (12 grupos, modelo grande), con dos backends de ejecución (`portable` en PyTorch y `kernels` con kernels optimizados) y soporte de procesado por teselas para imágenes grandes.

Es relevante para desarrolladores que necesitan un upscaler x4 determinista y con licencia MIT (código y pesos) integrable en pipelines de restauración por lotes, con métricas de velocidad y memoria publicadas sobre una RTX 5060 Ti de 16 GB. No es un modelo generativo ni multimodal: es una red image-to-image especializada, sin capacidades de texto, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con grupos residuales densos y Swin Transformer (atención en ventanas de 16 x 16, desplazamiento cada dos capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 (por defecto en backend portable), fp32; TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (código y pesos de ambas variantes, uso comercial permitido) |
| Formato de pesos | `.pth` (checkpoints PyTorch de los autores, no alojados en el repo) |

## Arquitectura y entrenamiento

DRCT apila grupos de capas Swin Transformer con conexiones densas: la entrada de cada capa concatena las salidas de todas las capas previas del grupo, añadiendo 32 canales por capa. La atención se restringe a ventanas de 16 x 16 píxeles y la partición de ventanas se desplaza en capas alternas para permitir interacción entre ventanas. La variante `drct-x4` usa 6 grupos y `drct-l-x4` usa 12, ambas con factor de escala x4 y salida RGB en [0, 1]. El modelo procesa imágenes de cualquier tamaño H x W >= 32, con padding a múltiplo de 32, y admite ejecución por teselas solapadas para entradas grandes.

El entrenamiento sigue un esquema en dos fases: preentrenamiento en ImageNet-1k (ILSVRC 2012) y ajuste fino sobre DF2K (DIV2K, 1000 imágenes 2K, más Flickr2K, 2650 imágenes 2K) con degradaciones bicúbicas, optimizando PSNR. La model card no especifica el número exacto de iteraciones ni la opción de entrenamiento que produjo los archivos publicados. No hay RLHF ni DPO: es un modelo puramente supervisado de regresión de imagen.

## Capacidades

- Superresolución de imagen x4: amplía una imagen RGB de entrada a cuatro veces su tamaño con reconstrucción fiel orientada a PSNR.
- Restauración de imagen: corrige artefactos de compresión y degradaciones suaves en el marco de la superresolución bicúbica.
- Procesado por teselas: parámetro `tile=` para ejecutar imágenes grandes en mosaicos solapados, con el mismo comportamiento que ComfyUI.
- Dos backends: `portable` (PyTorch puro) y `kernels` (kernels optimizados), con aceleración de 1,2x del segundo sobre el primero y hasta 11,2x frente al código original.
- Compatibilidad con torch.compile y TensorRT (exportación ONNX y construcción de engine).
- Entrada de cualquier tamaño H x W >= 32 (padding a múltiplo de 32); probado hasta 1024 x 1024 en fp16 sobre 16 GB de VRAM.
- No soporta tool calling, agentes, texto, visión general, audio ni razonamiento multi-paso.

## Casos de uso

- Restauración por lotes de fotografía histórica o de archivo: el modelo amplía x4 imágenes escaneadas con degradación bicúbica suave, manteniendo fidelidad medible (PSNR 30,76 en DIV2K x4) y sin introducir texturas inventadas, lo que es adecuado para fondos documentales.
- Mejora de miniaturas y assets en pipelines de e-commerce: integración como paso previo a la publicación, con ejecución por teselas para imágenes de catálogo de gran resolución y latencia de 674-810 ms por imagen de 512 x 512 en el backend `kernels`.
- Preprocesado en pipelines de visión por computador: upscaling x4 de recortes de baja resolución antes de detección o segmentación, aprovechando que el modelo es determinista y no alucina objetos.
- Restauración de fotogramas en postproducción de vídeo: procesado cuadro a cuadro con TensorRT fp16 (731 ms por frame de 512 x 512 en `drct-x4`), adecuado para material de archivo o animación con degradación controlada.
- Integración en ComfyUI y flujos de difusión: uso como nodo de upscaling previo o posterior a modelos generativos, con el mismo esquema de teselas que ComfyUI para imágenes grandes.
- Servicio de upscaling bajo demanda en GPU de consumo: `drct-x4` cabe en una RTX 5060 Ti de 16 GB con 1,6 GiB de memoria pico asignada a 512 x 512, lo que permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Validación de pipelines de restauración: al publicar PSNR/SSIM reproducibles sobre DIV2K, sirve como referencia de calidad para comparar otros upscalers en el mismo protocolo.

## Benchmarks y rendimiento

Aceleración y memoria en restauración sintética 512 x 512 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | Portable | Kernels | Aceleración kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `drct-l-x4` | 14651 ms | 1567 ms | 1314 ms | 11,2x | 1675 / 1950 | 1603 / 1790 |
| `drct-x4` | 7492 ms | 810 ms | 674 ms | 11,1x | 1608 / 1888 | 1560 / 1748 |

Precisión en DIV2K validation (50 imágenes, LR bicúbica x4, PSNR / SSIM en canal Y):

| Variante | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|
| `drct-x4` | 30,76 / 0,8388 | 30,76 / 0,8388 | 30,76 / 0,8388 | 30,76 / 0,8388 |
| `drct-l-x4` | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Tiempos de arranque y primera llamada: `drct-l-x4` carga en 0,79 s (portable) y 1,84 s (kernels), con primera llamada de 1,70 s y 1,45 s respectivamente; `drct-x4` carga en 0,39 s y 1,32 s, con primera llamada de 1,02 s y 0,77 s. Con torch.compile, `drct-l-x4` a 512 x 512 baja a 1210 ms; con TensorRT fp16, a 1412 ms (kernels: 1314 ms).

## Requisitos de hardware

- VRAM estimada: 1,6-1,7 GiB pico asignada para 512 x 512 en ambos modelos con backend portable o kernels; 10,0 GiB pico asignada (13,9 GiB reservada) para 1024 x 1024 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), RTX 4090, A100 y H100 para lotes grandes o resoluciones superiores a 1024 x 1024.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para 512 x 512; 16 GB recomendables para 1024 x 1024.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels optimizados), torch.compile, TensorRT fp16 vía exportación ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia: 674-810 ms por imagen 512 x 512 en `kernels`; 1314-1567 ms en `portable`; 289 ms para `drct-l-x4` a 256 x 256 con TensorRT.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Contexto de entrada | PSNR DIV2K x4 (Y) | Licencia | Pesos en el repo |
|---|---|---|---|---|---|---|
| `drct-x4` (este) | Swin Transformer denso | x4 | H x W >= 32 | 30,76 | MIT | No (descarga externa) |
| `drct-l-x4` (este) | Swin Transformer denso | x4 | H x W >= 32 | no disponible | MIT | No (descarga externa) |
| Real-ESRGAN | GAN | x4 | no disponible | no comparable (entrenado para degradaciones reales, no bicúbicas) | BSD-3 | Sí |
| SwinIR | Swin Transformer | x4 | no disponible | no disponible en la información | Apache 2.0 | Sí |

La model card advierte explícitamente de que Real-ESRGAN está entrenado para degradaciones del mundo real y no para bicúbicas, por lo que su PSNR no es comparable con la de DRCT. No se dispone de datos de benchmarks de SwinIR en la información proporcionada.

## Limitaciones y advertencias

- Orientado a degradaciones bicúbicas: no está entrenado para degradaciones reales (ruido de sensor, desenfoque de movimiento, artefactos JPEG severos), por lo que su rendimiento perceptual en esos casos puede ser inferior al de modelos GAN como Real-ESRGAN.
- Factor de escala fijo x4: no admite otras escalas sin remuestreo externo.
- Resolución de entrada limitada en la práctica: probado hasta 1024 x 1024 en 16 GB; por encima es necesario usar `tile=`, lo que puede introducir costuras si el solape no es suficiente.
- El repositorio no aloja pesos: la reproducibilidad depende de que los enlaces de Google Drive de los autores sigan activos y de que el SHA-256 coincida; si cambian, la validación falla.
- La model card indica que el README original no especifica qué opción de entrenamiento produjo los archivos publicados, lo que limita la trazabilidad exacta del checkpoint.
- Licencia MIT declarada para código y pesos, con uso comercial permitido; no obstante, la model card recomienda revisar las cadenas de licencia del código original antes de otros usos.
- Sin capacidades de texto, razonamiento, tool calling ni agentes: no debe evaluarse como un LLM ni usarse en tareas de lenguaje.
- Riesgo de alucinación no aplica en el sentido generativo, pero el modelo puede inventar texturas plausibles en regiones con información insuficiente, aunque en menor medida que los modelos GAN.
- No se publican sesgos demográficos ni de contenido; al ser un modelo de restauración, el riesgo principal es la amplificación de artefactos preexistentes en la imagen de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/drct
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original DRCT: https://github.com/ming053l/DRCT (commit `c0a8b51e6924`)
- Licencia del código original: https://github.com/ming053l/DRCT/blob/c0a8b51e69241cf7f8ae598053235ff498517935/LICENSE
- README del código original: https://github.com/ming053l/DRCT/blob/c0a8b51e69241cf7f8ae598053235ff498517935/README.md
- Model zoo (pesos de los autores): https://drive.google.com/drive/folders/1QJHdSfo-0eFNb96i8qzMJAPw31u9qZ7U
- Pesos `DRCT-L_X4.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1bVxvA6QFbne2se0CQJ-jyHFy94UOi3h5
- Pesos `DRCT_X4.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1jw2UWAersWZecPq-c_g5RM3mDOoc_cbd
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/drct/card.toml
