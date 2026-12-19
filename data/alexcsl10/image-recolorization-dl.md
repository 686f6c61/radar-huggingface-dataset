# alexcsl10/image-recolorization-dl

## Resumen

`alexcsl10/image-recolorization-dl` es un repositorio de checkpoints de deep learning para colorizacion de imagenes en escala de grises, desarrollado por el usuario alexcsl10 en el marco del proyecto final de la asignatura COMP6826001 Deep Learning de la BINUS University. El modelo resuelve la tarea image-to-image de reconstruir los canales de cromaticidad (a, b) del espacio CIELAB a partir del canal de luminancia (L), y se publica como pesos PyTorch (`*_best.pt`) junto con exportaciones ONNX listas para ejecutarse en navegador mediante `onnxruntime-web`.

El repositorio incluye tres arquitecturas entrenadas y comparadas experimentalmente: un autoencoder CNN base, una U-Net con backbone ResNet-18 y un generador Pix2Pix con discriminador PatchGAN, ademas de un experimento de difusion por paletas (Palette Diffusion con DDIM de 50 pasos). Los mejores resultados se obtienen con la U-Net ResNet-18 afinada (PSNR 24,30 dB, SSIM 0,9413, LPIPS 0,1526, FID 39,97) y con Pix2Pix afinado en terminos de FID (31,55).

Es relevante como referencia reproducible y ligera (repo de 0,4 GB) para tareas de colorizacion, con licencia MIT, demo web publica en Hugging Face Spaces y codigo fuente disponible en GitHub. No es un modelo de lenguaje: no tiene parametros de lenguaje, contexto ni soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-18; Pix2Pix (generador + discriminador PatchGAN); autoencoder CNN base; Palette Diffusion (experimento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-image) |
| Tipos de cuantizacion | no disponible (exportacion ONNX opset 17; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17, autocontenido para `onnxruntime-web`) |

## Arquitectura y entrenamiento

El repositorio agrupa varios experimentos de colorizacion en CIELAB a resolucion 256x256. La arquitectura principal es una U-Net con encoder ResNet-18 preentrenado, entrenada inicialmente durante 30 epocas y afinada 15 epocas adicionales con una combinacion de perdidas L1 + LPIPS y programacion de learning rate coseno (`ft_unet_resnet18`). En paralelo se entrena un Pix2Pix con generador U-Net y discriminador PatchGAN, tambien afinado 15 epocas con L1 + LPIPS, EMA y cosine LR (`ft_pix2pix`). Como linea base se incluye un autoencoder CNN simple (`baseline_cnn_ae`) y, como experimento adicional, una Palette Diffusion con muestreo DDIM de 50 pasos, que obtiene resultados muy inferiores.

La evaluacion se realiza sobre 1.200 imagenes de COCO a 256x256 con las metricas PSNR, SSIM, LPIPS y FID. No se documenta el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de la evaluacion sobre COCO; no se menciona RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo generativo de vision supervisado. Los checkpoints exportados a ONNX en opset 17 estan pensados para inferencia en navegador con `onnxruntime-web`, lo que constituye el principal rasgo de despliegue destacable.

## Capacidades

- Colorizacion de imagenes en escala de grises a color en espacio CIELAB (prediccion de canales a y b a partir de L).
- Generacion image-to-image a resolucion 256x256.
- Tres variantes seleccionables segun el compromiso entre fidelidad perceptual y realismo: U-Net ResNet-18 afinada (mejor PSNR/SSIM/LPIPS) y Pix2Pix afinado (mejor FID).
- Exportacion ONNX autocontenida para inferencia en navegador via `onnxruntime-web`.
- Demo web publica en Hugging Face Spaces.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision de alto nivel, audio ni otras modalidades.

## Casos de uso

- Restauracion de fotografias historicas en blanco y negro: la U-Net ResNet-18 afinada (SSIM 0,9413, LPIPS 0,1526) produce colorizaciones perceptuales coherentes sobre imagenes de 256x256, adecuada para archivos y colecciones digitalizadas.
- Colorizacion en el navegador sin backend: las exportaciones ONNX opset 17 permiten ejecutar la inferencia en cliente con `onnxruntime-web`, util para aplicaciones web de edicion fotografica que no quieren enviar imagenes a un servidor.
- Prototipado academico y docencia: el repositorio incluye cuatro experimentos comparados con metricas estandar (PSNR, SSIM, LPIPS, FID) y codigo en GitHub, lo que lo hace util como material de referencia para asignaturas de deep learning.
- Preprocesado para pipelines de vision: colorizar imagenes monocromas antes de alimentar modelos posteriores que esperan entrada RGB, por ejemplo en clasificacion o deteccion sobre datasets historicos.
- Generacion de variantes cromaticas para aumentacion de datos: aplicar la colorizacion a imagenes en grises de un dataset para obtener pares L/RGB adicionales de entrenamiento.
- Evaluacion comparativa de arquitecturas image-to-image: usar los checkpoints base, U-Net y Pix2Pix como lineas base reproducibles frente a nuevos metodos de colorizacion.
- Demo interactiva en Spaces: el Space publico permite probar la colorizacion sin instalar dependencias, util para validar calidad antes de integrar el modelo en un producto.

## Benchmarks y rendimiento

Resultados en el conjunto de test de COCO (1.200 imagenes, 256x256) segun la model card:

| Experimento | Arquitectura | Epocas | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---:|---:|---:|---:|---:|
| `baseline_cnn_ae` | Baseline CNN AE | 30 | 23,57 | 0,9258 | 0,1839 | 51,36 |
| `e2_unet_resnet18` | U-Net ResNet-18 | 30 | 24,13 | 0,9410 | 0,1646 | 41,29 |
| `ft_unet_resnet18` | U-Net ResNet-18 FT (L1 + LPIPS + Cosine LR) | 30 + 15 | 24,30 | 0,9413 | 0,1526 | 39,97 |
| `m2_pix2pix` | Pix2Pix PatchGAN | 30 | 22,61 | 0,9132 | 0,1817 | 32,97 |
| `ft_pix2pix` | Pix2Pix FT (L1 + LPIPS + EMA + Cosine LR) | 30 + 15 | 23,21 | 0,9182 | 0,1672 | 31,55 |
| `m3_palette` | Palette Diffusion (50-step DDIM) | 30 | 12,07 | 0,4869 | 0,5300 | 69,57 |

No se proporcionan comparaciones con modelos externos de colorizacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 0,4 GB y las exportaciones ONNX estan disenadas para ejecutarse en navegador, por lo que la huella de inferencia es reducida (compatible con CPU).
- GPU recomendadas: no se especifican; al tratarse de una U-Net con backbone ResNet-18 a 256x256, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es mas que suficiente para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; tambien en CPU.
- Opciones de despliegue: PyTorch (checkpoints `.pt`), ONNX Runtime (`onnx/*.onnx`, opset 17) y `onnxruntime-web` para navegador; demo publica en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre las propias variantes del repositorio se resume a continuacion:

| Variante | PSNR (dB) | SSIM | LPIPS | FID | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| `ft_unet_resnet18` | 24,30 | 0,9413 | 0,1526 | 39,97 | MIT | PyTorch, ONNX |
| `ft_pix2pix` | 23,21 | 0,9182 | 0,1672 | 31,55 | MIT | PyTorch, ONNX |
| `baseline_cnn_ae` | 23,57 | 0,9258 | 0,1839 | 51,36 | MIT | PyTorch, ONNX |

## Limitaciones y advertencias

- Resolucion fija de 256x256 en los experimentos documentados; no se indica soporte para resoluciones mayores.
- El experimento Palette Diffusion obtiene metricas muy bajas (PSNR 12,07; SSIM 0,4869), por lo que no es recomendable para uso practico.
- Sesgos conocidos: no documentados; al entrenarse sobre COCO, la colorizacion puede reflejar la distribucion de escenas y objetos de ese dataset.
- Riesgo de alucinacion cromatica: la colorizacion es inherentemente ambigua (una imagen en grises admite multiples colorizaciones plausibles); el modelo puede asignar colores incorrectos a objetos poco representados.
- Sin soporte de idiomas ni de texto; no es un modelo de lenguaje ni de proposito general.
- Licencia MIT: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni mantenimiento documentado.
- Proyecto academico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- No se documentan cuantizaciones ni requisitos de hardware especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexcsl10/image-recolorization-dl
- Demo web (Hugging Face Space): https://huggingface.co/spaces/alexcsl10/image-recolorization-dl
- Codigo fuente y experimentos (GitHub): https://github.com/alexcsl/image-recolorization-using-DL
