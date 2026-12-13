# fastforks/nafnet

## Resumen

NAFNet (Nonlinear Activation Free Network) es una arquitectura de restauración de imágenes presentada por Megvii Research en ECCV 2022. El repositorio `fastforks/nafnet` no contiene pesos propios: es una model card que documenta cómo el framework fastforks descarga, verifica y ejecuta los checkpoints originales de los autores, con dos variantes: `nafnet-gopro` (eliminación de desenfoque de movimiento, entrenada sobre GoPro) y `nafnet-sidd` (eliminación de ruido de sensor de smartphone, entrenada sobre SIDD).

El modelo resuelve tareas de restauración de imagen (image-to-image) mediante una U-Net de cuatro niveles que prescinde de funciones de activación no lineales tradicionales: usa LayerNorm por canales, convoluciones 1x1 y depthwise 3x3, una compuerta SimpleGate que multiplica dos mitades de canales y atención de canal simplificada. Ambas variantes tienen ancho 64 y operan sobre una única imagen RGB de entrada, devolviendo la imagen restaurada a la misma resolución (con opción de tiles para imágenes grandes).

La relevancia actual del repositorio es de infraestructura más que de investigación: ofrece backends `portable` y `kernels` con paridad numérica verificada frente al código original (diferencia máxima de 0,003 en CPU fp32) y aceleraciones de hasta 3,2x en GPU, además de verificación SHA-256 de los pesos descargados. Está marcado como tier experimental por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sin activaciones no lineales (NAFNet): LayerNorm por canales, conv 1x1, depthwise 3x3, SimpleGate, atención de canal simplificada, 4 niveles down/up 2x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32 y fp16 (los backends documentados); no se mencionan otras |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (código y pesos de ambas variantes; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), alojados por los autores originales; no se alojan en este repositorio |
| Variantes | `nafnet-gopro@1` (deblurring, ancho 64), `nafnet-sidd@1` (denoising, ancho 64) |
| Backends | `portable`, `kernels` |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

NAFNet sustituye las activaciones no lineales convencionales (ReLU, GELU) por bloques que combinan LayerNorm de canal, convolución 1x1, convolución depthwise 3x3, una compuerta SimpleGate que multiplica dos mitades del tensor de canales y una atención de canal simplificada. La red es una U-Net con cuatro niveles de downsampling y upsampling de factor 2. La variante `nafnet-gopro` se ejecuta con el test-time local converter, equivalente al `NAFNetLocal` del repositorio original.

Los datos de entrenamiento documentados corresponden a GoPro deblurring (GOPRO_Large, Nah et al. 2017): 3214 pares de fotogramas borroso/nítido, de los cuales 2103 pares se usan para entrenamiento con recortes de 256x256, según la configuración `options/train/GoPro/NAFNet-width64.yml`. Para `nafnet-sidd` la model card referencia la documentación de SIDD del repositorio original, pero no detalla la composición del dataset en el texto proporcionado. No se documentan fases de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de restauración de imagen.

La innovación destacable del repositorio fastforks es de implementación: backends `portable` y `kernels` con paridad numérica frente al código original (CPU fp32: max |diff| <= 0,003; GPU fp16: media <= 0,0015 y p99 <= 0,005), verificación SHA-256 de los pesos descargados y soporte de ejecución por tiles solapados para imágenes grandes.

## Capacidades

- Restauración de imagen RGB: eliminación de desenfoque de movimiento (`nafnet-gopro`) y eliminación de ruido de sensor de smartphone (`nafnet-sidd`).
- Entrada de una imagen RGB de cualquier tamaño H x W >= 1; el modelo redimensiona o rellena internamente.
- Salida de imagen RGB en [0, 1] a la resolución de entrada (o `model.scale` x la entrada según la card).
- Procesamiento por tiles solapados (`tile=`) para imágenes de gran resolución, con el mismo enfoque que ComfyUI.
- Ejecución en CPU (fp32) y GPU (fp16 por defecto), con backends `portable` y `kernels`.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT según las tablas de rendimiento.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de fotografías de archivo: `nafnet-gopro` puede recuperar nitidez en imágenes con desenfoque de movimiento, útil para digitalización de fondos fotográficos y patrimonio documental.
- Limpieza de fotografía móvil: `nafnet-sidd` elimina el ruido de sensor típico de cámaras de smartphone en condiciones de baja luz, aplicable en pipelines de edición automática.
- Preprocesado para pipelines de visión por computador: restaurar imágenes antes de pasarlas a detectores, segmentadores u OCR mejora la calidad de entrada sin cambiar la resolución.
- Procesamiento por lotes en servidores con GPU consumer: con 512x512 a 22,5-31,3 ms por imagen en una RTX 5060 Ti, es viable procesar miles de imágenes por hora en una sola tarjeta.
- Integración en aplicaciones de escritorio o herramientas de edición: el backend `portable` con 60,4 ms a 512x512 y 439 MiB de memoria permite ejecución local sin GPU de datacenter.
- Restauración de imágenes de gran tamaño: el modo `tile=` permite procesar imágenes de hasta 1988x2880 con 7,0-7,8 GiB de pico en una GPU de 16 GB, útil para fotografía de alta resolución.
- Despliegue en producción con TensorRT: la variante `nafnet-sidd` alcanza 24,5 ms a 512x512 con TensorRT fp16, adecuada para servicios de restauración en tiempo casi real.

## Benchmarks y rendimiento

Precisión en datasets públicos (PSNR / SSIM en RGB, redondeado a uint8, sin recorte de bordes, media sobre las imágenes):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `nafnet-gopro` | GoPro test (278 frames), deblurring | 33,73 / 0,9468 | 33,73 / 0,9468 | 33,73 / 0,9468 | 33,73 / 0,9468 |
| `nafnet-sidd` | SIDD validation (1280 crops), denoising | 40,21 / 0,9243 | 40,21 / 0,9243 | 40,21 / 0,9243 | 40,21 / 0,9243 |

Rendimiento a 512x512 en RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130:

| Variante | Original (ms) | Portable (ms) | Kernels (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Pico portable (MiB) | Pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `nafnet-gopro` | 63,7 | 60,4 | 31,3 | 37,3 | 52,6 | 439 / 472 | 376 / 408 |
| `nafnet-sidd` | 71,6 | 61,1 | 22,5 | 32,3 | 24,5 | 607 / 650 | 502 / 536 |

Carga y primera llamada:

| Variante | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `nafnet-gopro` | 1,50 | 0,35 | 0,64 | 0,39 | 0,28 | 0,23 |
| `nafnet-sidd` | 1,16 | 0,79 | 0,70 | 0,29 | 0,37 | 0,24 |

No se han publicado comparaciones con otros modelos de restauración en la información disponible.

## Requisitos de hardware

- VRAM estimada: 376-439 MiB de pico asignado a 512x512 con `nafnet-gopro` (408-472 MiB reservados); 502-607 MiB con `nafnet-sidd` (536-650 MiB reservados).
- Imágenes grandes: hasta 1988x2880 con 7,0 GiB de pico asignado (9,6 reservados) para `nafnet-gopro` y 7,8 GiB (10,1 reservados) para `nafnet-sidd`, en fp16 con backend portable.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se hicieron en una RTX 5060 Ti 16 GB (sm_120). Para imágenes grandes se recomienda al menos 12-16 GB de VRAM.
- Cabe en GPU consumer: sí, con amplio margen para 512x512 en cualquier GPU moderna con 4 GB o más; para resoluciones de ~2000x2900 se necesita una GPU de 16 GB.
- Opciones de despliegue: framework fastforks (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 22,5-60,4 ms por imagen de 512x512 según backend y variante; con TensorRT fp16, 24,5-52,6 ms. El backend `kernels` ofrece 1,9x-3,2x de aceleración frente al código original.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de restauración (Restormer, SwinIR, MPRNet u otros) en la información proporcionada. La model card solo compara las implementaciones del propio fastforks frente al código original de NAFNet.

| Modelo | Parametros | Contexto | PSNR GoPro | PSNR SIDD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `fastforks/nafnet` (nafnet-gopro / nafnet-sidd) | no disponible | no aplica | 33,73 / 0,9468 | 40,21 / 0,9243 | MIT | Pesos en enlaces de los autores, verificados por SHA-256 |
| Restormer | no disponible | no aplica | no disponible | no disponible | no disponible | no disponible |
| SwinIR | no disponible | no aplica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces de Google Drive de los autores originales, lo que puede afectar a la reproducibilidad y a la disponibilidad a largo plazo.
- Tier experimental según el propio autor: la API y el comportamiento pueden cambiar.
- Cada variante está especializada en una degradación concreta (desenfoque de movimiento o ruido de sensor); no es un modelo de restauración generalista ni corrige otras degradaciones como compresión JPEG o desenfoque de desenfoque.
- Riesgo de artefactos y alucinación visual: como todo modelo generativo de restauración, puede inventar texturas o detalles plausibles que no estaban en la imagen original, especialmente en zonas muy degradadas.
- La licencia MIT se aplica al código y a los pesos según la evidencia enlazada, pero la model card advierte que el paquete original es de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- No se documentan sesgos demográficos ni de contenido; al ser un modelo de bajo nivel, el riesgo de sesgo se limita a posibles diferencias de calidad según el tipo de escena o iluminación.
- El modo por tiles puede introducir costuras visibles si el solapamiento no es suficiente.
- No soporta entrada por lotes documentada ni vídeo de forma nativa; el procesamiento es de una imagen RGB por llamada.
- La fecha de creación del repositorio (2026-11-15) y las mediciones (2026-11-14) son posteriores a la fecha actual de referencia, dato a tener en cuenta al evaluar su madurez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/nafnet
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de NAFNet (Megvii Research): https://github.com/megvii-research/NAFNet
- Commit fijado del código original: https://github.com/megvii-research/NAFNet/tree/2b4af71ebe098a92a75910c233a3965a3e93ede4
- Licencia del código original: https://github.com/megvii-research/NAFNet/blob/2b4af71ebe098a92a75910c233a3965a3e93ede4/LICENSE
- Documentación GoPro: https://github.com/megvii-research/NAFNet/blob/2b4af71ebe098a92a75910c233a3965a3e93ede4/docs/GoPro.md
- Documentación SIDD: https://github.com/megvii-research/NAFNet/blob/2b4af71ebe098a92a75910c233a3965a3e93ede4/docs/SIDD.md
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `nafnet-gopro`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1S0PVRbyTakYY9a82kujgZLbMihfNBLfC
- Pesos `nafnet-sidd`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=14Fht1QQJ2gMlk4N1ERCRuElg8JfjrWWR
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/nafnet/card.toml
