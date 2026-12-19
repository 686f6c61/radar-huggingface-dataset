# NasserHossam/sketch-to-real-pix2pix

## Resumen

Sketch-to-real-pix2pix es un conjunto de tres generadores U-Net procedentes de una GAN condicional Pix2Pix, exportados a formato ONNX por NasserHossam para su ejecución en navegador. El modelo resuelve la tarea de traducción de bocetos (contornos oscuros sobre fondo blanco) a imágenes fotorrealistas en dominios concretos: zapatos, bolsos de mano y bocetos a mano alzada.

Los tres ficheros (`shoes.onnx`, `handbags.onnx` y `sketchy.onnx`) se entrenaron sobre los datasets Edges2Shoes (20.000 pares, 15 épocas), Edges2Handbags (10.000 pares, 15 épocas) y Sketchy (5.000 pares), respectivamente. El repositorio ocupa 0,4 GB y los pesos se almacenan en float16 aunque la computación se realiza en float32. La relevancia actual es limitada: se trata de un proyecto experimental con 0 descargas y 0 likes, orientado a demostraciones interactivas en el navegador más que a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net generadora de GAN condicional (Pix2Pix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | pesos en float16, computacion en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada fichero contiene un generador U-Net de una GAN condicional Pix2Pix. La variante `shoes.onnx` y `sketchy.onnx` emplean sobremuestreo mediante convolución transpuesta, mientras que `handbags.onnx` usa redimensionado seguido de convolución. Los modelos `shoes` y `handbags` se entrenaron en GPU de Kaggle durante 15 épocas; `sketchy` se entrenó en CPU con 5.000 pares y se etiqueta como experimental.

La entrada es un tensor float32 de forma `[1, 3, S, S]` con líneas oscuras sobre fondo blanco escaladas al rango [-1, 1], donde S es 256 píxeles (128 para Sketchy). La salida es un tensor float32 `[1, 3, S, S]` también en [-1, 1]. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de imagen.

## Capacidades

- Traducción de boceto a imagen fotorrealista en tres dominios: zapatos, bolsos de mano y bocetos a mano alzada.
- Generación condicional a partir de contornos: la estructura del boceto guía la imagen generada.
- Inferencia en navegador mediante el runtime ONNX (formato y pesos float16 pensados para ejecución web).
- Resolución de salida de 256x256 píxeles en `shoes` y `handbags`, y 128x128 en `sketchy`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Prototipado de productos de moda: a partir de un boceto de calzado o bolso, generar una imagen fotorrealista preliminar para validar el diseño antes de modelado 3D o fabricación.
- Demostraciones interactivas en navegador: el formato ONNX y los pesos float16 permiten ejecutar la inferencia en cliente sin servidor, útil para blogs, portfolios o herramientas educativas sobre GAN.
- Herramientas de sketching asistido: integrar el modelo en una aplicación de dibujo para ofrecer una vista previa fotorrealista del boceto del usuario en tiempo real.
- Generación de imágenes de relleno para catálogos: producir imágenes de zapatos o bolsos a partir de contornos para maquetas de comercio electrónico.
- Investigación y docencia sobre GAN condicionales: el código, el entrenamiento y los pesos PyTorch están publicados en GitHub, lo que facilita reproducir el pipeline Pix2Pix y comparar variantes de sobremuestreo.
- Pruebas de concepto de image-to-image en el borde: validar pipelines ONNX en dispositivos con recursos limitados antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 imágenes de validación:

| Fichero | Entrenamiento | Resolucion | Sobremuestreo | Val L1 ↓ | PSNR ↑ | SSIM ↑ |
|---|---|---|---|---|---|---|
| `shoes.onnx` | Edges2Shoes, 20.000 pares x 15 epocas | 256 px | conv transpuesta | 0,073 | 16,1 dB | 0,748 |
| `handbags.onnx` | Edges2Handbags, 10.000 pares x 15 epocas | 256 px | resize + conv | 0,111 | 13,8 dB | 0,641 |
| `sketchy.onnx` | Sketchy, 5.000 pares | 128 px | conv transpuesta | 0,239 | 10,8 dB | 0,204 |

No se han publicado comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,4 GB para tres modelos) y la resolución de 256 px, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también ejecutable en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o incluso integradas, dado el reducido tamaño.
- Opciones de despliegue: runtime ONNX (onnxruntime) en navegador o servidor, y pesos PyTorch disponibles en el repositorio de GitHub para entrenamiento o reexportación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sketch-to-real-pix2pix (este) | Pix2Pix U-Net ONNX | 128-256 px | MIT | Hugging Face + GitHub |
| Pix2Pix original (Isola et al.) | Pix2Pix U-Net | 256 px | BSD (código) | GitHub oficial |
| CycleGAN | GAN no emparejada | 256 px | BSD (código) | GitHub oficial |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Proyecto experimental con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación externa.
- `sketchy.onnx` presenta métricas muy bajas (SSIM 0,204, PSNR 10,8 dB) y el propio autor lo etiqueta como experimental; no es apto para uso realista.
- Dominio muy restringido: solo zapatos, bolsos y bocetos a mano alzada; no generaliza a otras categorías de objetos.
- Resolución fija de 256 px (128 px en Sketchy), insuficiente para aplicaciones que requieran detalle fino.
- Riesgo de artefactos y alucinaciones visuales propios de las GAN condicionales, especialmente con bocetos ambiguos.
- La licencia MIT permite uso comercial, pero las métricas publicadas (PSNR de 13-16 dB) indican calidad limitada para resultados profesionales.
- No hay información sobre sesgos del dataset ni sobre el origen de las imágenes de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NasserHossam/sketch-to-real-pix2pix
- Demo en Spaces: https://huggingface.co/spaces/NasserHossam/sketch-to-real-pix2pix
- GitHub (código, entrenamiento y pesos PyTorch): https://github.com/NasserHossam/Sketch-to-Real-Image-Translation-cGAN
