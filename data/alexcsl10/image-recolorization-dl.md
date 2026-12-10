# alexcsl10/image-recolorization-dl

## Resumen

`alexcsl10/image-recolorization-dl` es un conjunto de checkpoints y exportaciones ONNX para colorización de imágenes en el espacio de color CIELAB, desarrollado por el autor alexcsl10 como proyecto final de la asignatura COMP6826001 (Deep Learning) de la Universidad BINUS. El modelo resuelve el problema de image-to-image de pasar una imagen en escala de grises (canal L) a una imagen a color (canales a y b), empleando arquitecturas clásicas de visión: un autoencoder CNN de referencia, una U-Net con backbone ResNet-18, una Pix2Pix con discriminador PatchGAN y, como experimento adicional, un modelo de difusión basado en paleta.

El repositorio tiene un tamaño de 0,4 GB e incluye pesos en PyTorch (`.pt`) y exportaciones ONNX autocontenidas (opset 17) pensadas para ejecutarse en navegador mediante `onnxruntime-web`, lo que lo hace especialmente útil como material didáctico y como demo interactiva. No se trata de un modelo de lenguaje ni de propósito general: es un modelo de visión especializado, con una ventana de entrada fija de 256x256 píxeles y sin soporte de texto, tool calling ni capacidades multilingües.

Su relevancia actual es acotada: sirve como referencia reproducible de un pipeline completo de colorización con métricas objetivas (PSNR, SSIM, LPIPS, FID) sobre 1.200 imágenes de COCO, y como ejemplo de despliegue ONNX en el navegador. No compite con modelos de difusión modernos para colorización en calidad visual, pero sí ofrece un punto de comparación claro entre enfoques generativos y deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-18; Pix2Pix con discriminador PatchGAN; autoencoder CNN; difusión basada en paleta (variante experimental) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 256x256 píxeles |
| Tipos de cuantizacion | no disponible (solo se documentan pesos FP32 en `.pt` y exportaciones ONNX) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo principal (`ft_unet_resnet18`) es una U-Net cuyo encoder es un ResNet-18, entrenada para predecir los canales a y b de CIELAB a partir del canal L. El entrenamiento se realizó en dos fases: 30 épocas iniciales y 15 épocas de fine-tuning con una función de pérdida combinada de L1 y LPIPS, junto con un scheduler de learning rate coseno. La variante Pix2Pix (`ft_pix2pix`) emplea un generador U-Net y un discriminador PatchGAN, con fine-tuning adicional que incorpora L1, LPIPS, EMA de pesos y cosine LR. También se incluye un autoencoder CNN de referencia y un modelo de difusión basado en paleta con muestreo DDIM de 50 pasos, que obtuvo resultados muy inferiores.

El conjunto de evaluación son 1.200 imágenes de COCO redimensionadas a 256x256. No se especifica en la información disponible el número de imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de data augmentation más allá del redimensionado. La innovación técnica destacable es la exportación ONNX autocontenida para `onnxruntime-web`, que permite inferencia en el navegador sin backend, y la comparación sistemática entre enfoques deterministas (U-Net, Pix2Pix) y generativos (difusión) bajo las mismas métricas.

## Capacidades

- Colorización de imágenes en escala de grises a color en el espacio CIELAB, con entrada fija de 256x256 píxeles.
- Generación de los canales cromáticos a y b a partir del canal de luminancia L.
- Inferencia en navegador mediante ONNX (opset 17) y `onnxruntime-web`.
- Inferencia en Python con PyTorch a partir de los checkpoints `.pt`.
- Evaluación cuantitativa reproducible con PSNR, SSIM, LPIPS y FID sobre COCO.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: es exclusivamente visión.
- No dispone de modo thinking, visión multimodal, audio ni otras capacidades especiales.

## Casos de uso

- Restauración de fotografías antiguas en blanco y negro: el modelo `ft_unet_resnet18` ofrece el mejor PSNR (24,30 dB) y SSIM (0,9413), adecuado para colorizar retratos y escenas históricas con resultados deterministas y reproducibles.
- Demo interactiva en navegador: las exportaciones ONNX permiten integrar la colorización en una web sin servidor, usando `onnxruntime-web` para procesar imágenes del usuario en el cliente.
- Material didáctico en cursos de deep learning: el repositorio incluye cuatro arquitecturas comparadas con métricas homogéneas, lo que facilita explicar las diferencias entre autoencoders, U-Net, GANs y difusión.
- Preprocesado en pipelines de visión: colorizar imágenes en escala de grises antes de alimentar modelos de detección o segmentación que esperan entrada RGB.
- Generación de variantes cromáticas para ilustración y cómic: la variante Pix2Pix (`ft_pix2pix`), con el mejor FID (31,55), produce resultados más plausibles perceptualmente aunque con peor PSNR.
- Investigación comparativa de métricas: el conjunto permite estudiar la correlación entre PSNR/SSIM y LPIPS/FID en tareas de colorización, ya que las arquitecturas ordenan de forma distinta según la métrica.
- Prototipado rápido de colorización en aplicaciones móviles o de escritorio: el tamaño reducido del repo (0,4 GB) y la exportación ONNX facilitan el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de COCO (1.200 imágenes, 256x256), según la model card:

| Experimento | Arquitectura | Épocas | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---:|---:|---:|---:|---:|
| `baseline_cnn_ae` | Baseline CNN AE | 30 | 23,57 | 0,9258 | 0,1839 | 51,36 |
| `e2_unet_resnet18` | U-Net ResNet-18 | 30 | 24,13 | 0,9410 | 0,1646 | 41,29 |
| `ft_unet_resnet18` | U-Net ResNet-18 FT (L1 + LPIPS + Cosine LR) | 30 + 15 | 24,30 | 0,9413 | 0,1526 | 39,97 |
| `m2_pix2pix` | Pix2Pix PatchGAN | 30 | 22,61 | 0,9132 | 0,1817 | 32,97 |
| `ft_pix2pix` | Pix2Pix FT (L1 + LPIPS + EMA + Cosine LR) | 30 + 15 | 23,21 | 0,9182 | 0,1672 | 31,55 |
| `m3_palette` | Palette Diffusion (50-step DDIM) | 30 | 12,07 | 0,4869 | 0,5300 | 69,57 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repo (0,4 GB para todos los checkpoints) y la arquitectura ResNet-18/U-Net, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia a 256x256; una RTX 3060 o superior ofrece margen amplio.
- Cabe en GPU de consumo: sí, incluidas GTX 1650, RTX 3050 y similares; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (`.pt`), ONNX Runtime en Python, `onnxruntime-web` en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Métricas reportadas |
|---|---|---|---|---|---|
| `alexcsl10/image-recolorization-dl` | U-Net ResNet-18 / Pix2Pix / difusión | 256x256 | MIT | Hugging Face + ONNX | PSNR 24,30; SSIM 0,9413; FID 31,55 |
| Colorization de Zhang et al. (2016) | Red profunda con clasificación de color | variable | no disponible | Referencia académica | no disponible |
| DeOldify | GAN (NoGAN) | variable | MIT | GitHub | no disponible |
| Colorful Image Colorization (caffe) | CNN con rebalanceo de clases | variable | no disponible | Caffe model zoo | no disponible |

No se dispone de datos de benchmarks homogéneos para comparar directamente con estas alternativas en la información proporcionada; las cifras del modelo de alexcsl10 corresponden a su propio protocolo de evaluación sobre COCO.

## Limitaciones y advertencias

- Entrada fija de 256x256 píxeles: imágenes de mayor resolución deben redimensionarse, lo que degrada el detalle fino.
- La colorización es intrínsecamente ambigua: el modelo puede producir colores plausibles pero incorrectos respecto a la realidad (por ejemplo, tonos de piel o cielos).
- El modelo de difusión basado en paleta presenta métricas muy pobres (PSNR 12,07; SSIM 0,4869), por lo que no es recomendable para producción.
- No se documentan sesgos demográficos ni geográficos, pero al entrenarse sobre COCO puede reflejar la distribución de escenas y objetos de ese dataset.
- Riesgo de resultados poco saturados o desaturados en imágenes con iluminación atípica o dominantes de color.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No apto para tareas de texto, agentes, tool calling ni procesamiento multilingüe.
- La fecha de creación indicada (2026-12-10) es futura respecto a la información disponible; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexcsl10/image-recolorization-dl
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/alexcsl10/image-recolorization-dl
- Código fuente y experimentos en GitHub: https://github.com/alexcsl/image-recolorization-using-DL
