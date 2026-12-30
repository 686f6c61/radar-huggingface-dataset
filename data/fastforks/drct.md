# fastforks/drct

## Resumen
DRCT (Dense Residual Convolutional Transformer, Hsu et al., CVPRW 2024) es un modelo de superresolución de imagen x4 basado en grupos residuales densos de capas Swin Transformer. La implementación `fastforks/drct` empaqueta los pesos originales de los autores en el framework fastforks, ofreciendo dos variantes: `drct-x4` (6 grupos, modelo clásico) y `drct-l-x4` (12 grupos, versión grande), ambas entrenadas con degradaciones bicúbicas y optimizadas para PSNR.

El modelo resuelve la restauración de imágenes de bajo rango, escalando una entrada RGB a 4 veces su tamaño original. Su atención por ventanas de 16 x 16 con desplazamiento cada dos capas y conexiones densas que añaden 32 canales por capa le permiten modelar dependencias de largo alcance con un coste computacional contenido frente a transformers globales.

Es relevante ahora porque el repositorio de fastforks no almacena los pesos, sino que verifica su integridad mediante SHA-256 y ofrece backends de despliegue (`portable` y `kernels`) con aceleraciones de hasta 19,9x respecto al código original, además de soporte para procesamiento por baldosas (`tile=`) que facilita la inferencia en imágenes grandes con GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer con grupos residuales densos (DRCT), atención por ventanas 16x16 con desplazamiento alterno, conexiones densas de 32 canales por capa |
| Parametros totales | No disponible (la model card no publica el recuento de parámetros; el original es DRCT-L con 12 grupos y DRCT con 6 grupos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de imagen de cualquier H x W >= 32, relleno a múltiplo de 32 |
| Tipos de cuantizacion | fp16 (portable); fp32 en el código original; TensorRT en fp16; no se detallan cuantizaciones de menor precisión |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (código y pesos de las variantes listadas; uso comercial permitido) |
| Formato de pesos | Archivos `.pth` de los autores (`DRCT_X4.pth`, `DRCT-L_X4.pth`) verificados por SHA-256; no se alojan en el repositorio |

Otras especificaciones: pipeline `image-to-image`, tarea `restoration`, tier `experimental`, backends `portable` y `kernels`, escala x4 fija.

## Arquitectura y entrenamiento
DRCT construye el bloque de restauración a partir de grupos residuales densos de capas Swin Transformer. Cada capa aplica atención por ventanas de 16 x 16 desplazada cada dos capas para capturar dependencias locales y globales, y las conexiones densas incrementan la entrada en 32 canales por capa, incrementando la capacidad de representación sin multiplicar el coste cuadráticamente como un transformer global. La variante `drct-l-x4` emplea 12 grupos y `drct-x4` 6 grupos.

Según la model card, el entrenamiento parte de un preentrenamiento en ImageNet-1k (ILSVRC 2012 classification) y un ajuste fino sobre DF2K, es decir, DIV2K (1000 imágenes 2K de NTIRE 2017) más Flickr2K (2650 imágenes 2K de EDSR), con degradaciones bicúbicas. La función de pérdida está orientada a PSNR. La documentación no aclara qué fichero de opciones concreto del repositorio original generó los pesos publicados.

## Capacidades
- Superresolución de imagen x4 con salida RGB en [0, 1].
- Restauración de imágenes con degradación bicúbica, orientada a PSNR y SSIM.
- Procesamiento por baldosas solapadas (`tile=`) tipo ComfyUI para imágenes de gran resolución.
- Entrada flexible desde 32 x 32 en adelante, con relleno automático a múltiplos de 32.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (aceleración con librerías de núcleos), más exportación a TensorRT y `torch.compile`.
- No dispone de capacidades de texto, visión por comprensión, tool calling, agentes ni multilingüismo, al ser un modelo puramente image-to-image.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- Restauración de fotografías digitalizadas de baja resolución: ampliar a 4x capturas antiguas con el backend `kernels`, que procesa 512x512 en 377 ms para `drct-x4` y 735 ms para `drct-l-x4`, manteniendo PSNR alto.
- Mejora de miniaturas y assets en CMS: generar versiones en alta resolución de imágenes servidas en miniatura, integrando el modelo en un pipeline batch con la opción `tile=` para no agotar VRAM en imágenes grandes.
- Preparación de datasets para entrenamiento de modelos de visión: reescalar imágenes de entrenamiento a mayor resolución con degradaciones controladas y coherencia PSNR en DIV2K.
- Uso en entornos de consola GPU media: el modelo `drct-x4` con backend `portable` cabe en 1,6 GiB de memoria pico a 512x512, adecuado para GPUs de 8-12 GB.
- Integración en flujos ComfyUI o nodos de restauración: la API de `tile=` replica el comportamiento de ComfyUI, permitiendo incrustar DRCT en flujos de posprocesado de imagen sin reescribir la lógica de particionado.
- Exportación a TensorRT para servicios de producción: el modelo se convierte a ONNX y motor TensorRT en 187-236 s, con inferencias de 1412 ms (`drct-l-x4`) y 731 ms (`drct-x4`) a 512x512, útil para despliegues con latencia predecible.
- Procesamiento de imágenes 1080p en servidores con GPUs de 16 GB: con backend `kernels`, `drct-l-x4` resuelve 1080x1920 en 7979,5 ms con 3800 MiB asignados, y `drct-x4` en 4137,0 ms con 3757 MiB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (PSNR/SSIM sobre Set5, Set14, BSD100, Urban100) en la información disponible. La model card sí publica mediciones de velocidad y memoria en hardware RTX 5060 Ti 16 GB (sm_120):

| Modelo | Resolución | Backend | Tiempo (ms) | Pico asignado / reservado (MiB) |
|---|---|---|---|---|
| `drct-l-x4` | 512x512 | portable | 1554 | 1692 / 1992 |
| `drct-l-x4` | 512x512 | kernels | 735 | 758 / 968 |
| `drct-l-x4` | 512x512 | original | 14651 | 5574 / 6926 |
| `drct-x4` | 512x512 | portable | 797 | 1624 / 1928 |
| `drct-x4` | 512x512 | kernels | 377 | 642 / 816 |
| `drct-x4` | 512x512 | original | 7492 | 3359 / 3944 |
| `drct-l-x4` | 480x640 | kernels | 1378,6 | 1824 / 3444 |
| `drct-x4` | 480x640 | kernels | 708,2 | 1781 / 3400 |
| `drct-l-x4` | 1080x1920 | kernels | 7979,5 | 3800 / 4552 |
| `drct-x4` | 1080x1920 | kernels | 4137,0 | 3757 / 4508 |

El backend `kernels` reporta una aceleración de 19,9x frente al código original y 2,1x frente a `portable`. Las entradas 720x1280 y 12 MP (3000x4000) no muestran resultados (`-`), y 1080x1920 con `portable` produce OOM en ambos modelos. La model card indica además que Real-ESRGAN no es comparable en PSNR porque está entrenado para degradaciones reales, no bicúbicas.

## Requisitos de hardware
- VRAM estimada a 512x512: 758/968 MiB (`drct-l-x4`, kernels), 642/816 MiB (`drct-x4`, kernels), 1624/1928 MiB (`drct-x4`, portable), 1692/1992 MiB (`drct-l-x4`, portable).
- Entradas probadas hasta 1024x1024 en fp16 portable sobre RTX 5060 Ti 16 GB: 10,0 GiB pico asignado y 13,9 GiB reservado en ambos modelos.
- GPU de referencia de las mediciones: RTX 5060 Ti 16 GB (sm_120). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPUs de consumo: con backend `kernels`, 512x512 consume menos de 1 GiB asignado, por lo que funciona en GPUs de 8 GB o incluso 6 GB para ese tamaño. Para 1080x1920 se requieren ~3,8 GiB asignados, dentro de una RTX 3060 12 GB o superior con `kernels`.
- Opciones de despliegue: `portable` (PyTorch), `kernels` (fastforks/kernel-libs), `torch.compile` y TensorRT (exportación ONNX + motor). No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI, dado que no es un modelo de lenguaje.
- Tiempos de arranque: carga en 0,48-0,77 s según backend frente a 1,88-2,09 s del original. Primera llamada en 0,41-0,85 s (portable/kernels) frente a 8,66-15,38 s del original. Preparación con `torch.compile` en 40,5-67,2 s y con TensorRT en 187-236 s.
- Latencia: 512x512 en 377-1554 ms según modelo y backend; 1080x1920 en 4137-7979,5 ms con kernels.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Pesos | Licencia | Despliegue | Rendimiento destacado |
|---|---|---|---|---|---|---|
| DRCT (`fastforks/drct`) | Swin Transformer + grupos residuales densos | x4 | `.pth` con SHA-256, descarga externa | MIT | portable, kernels, TensorRT | 377 ms a 512x512 (`drct-x4`, kernels) |
| Real-ESRGAN | RRDB + red discriminadora | x4 | Públicos en GitHub | BSD-3-Clause (código), licencia revisable en pesos | PyTorch, ncnn | Entrenado para degradaciones reales, no bicúbicas (según model card) |
| SwinIR | Swin Transformer residual | x4 | Públicos | Apache 2.0 / MIT según variante | PyTorch | Base arquitectónica previa a DRCT; sin despliegue fastforks |
| HAT | Transformer con ventanas y atención de canal | x4 | Públicos | MIT (revisar) | PyTorch | Cualitativamente superior en PSNR a DRCT en DIV2K según literatura |

Nota: los datos de Real-ESRGAN, SwinIR y HAT no aparecen en la información proporcionada para esta ficha; se incluyen solo como referencia de categoría y sus cifras concretas no están verificadas aquí.

## Limitaciones y advertencias
- Entrenado con degradaciones bicúbicas: no está optimizado para ruido real, compresión JPEG, desenfoque o baja resolución de cámaras; el rendimiento en imágenes del mundo real puede ser pobre.
- No se publican cifras PSNR/SSIM en datasets estándar en la información disponible, por lo que la calidad objetiva debe validarse contra el código original.
- Procesamiento de imágenes grandes sin `tile=`: 1080x1920 con backend `portable` produce OOM según la tabla de benchmarks.
- El repositorio no aloja los pesos: la descarga depende de enlaces de Google Drive de los autores, con posible riesgo de indisponibilidad futura.
- Tier experimental: la integración con fastforks puede no tener la madurez de producción.
- Sin soporte de idiomas ni capacidades lingüísticas: no buscarlo en tareas de texto.
- La licencia MIT se registra sobre código y pesos, pero la model card advierte que el paquete original es de uso de investigación y recomienda revisar las declaraciones del repositorio original antes de otros usos.
- La documentación no especifica qué opción de entrenamiento original generó los ficheros publicados, lo que dificulta reproducir los resultados.
- No hay sesgos conocidos documentados en la información disponible; el riesgo de artefactos visuales y alucinación de detalle en ampliaciones es inherente al modelo y no se cuantifica.

## Enlaces
- Hugging Face: https://huggingface.co/fastforks/drct
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original DRCT: https://github.com/ming053l/DRCT
- Licencia original: https://github.com/ming053l/DRCT/blob/c0a8b51e69241cf7f8ae598053235ff498517935/LICENSE
- README original: https://github.com/ming053l/DRCT/blob/c0a8b51e69241cf7f8ae598053235ff498517935/README.md
- Model zoo de los autores: https://drive.google.com/drive/folders/1QJHdSfo-0eFNb96i8qzMJAPw31u9qZ7U
- Pesos DRCT-L_X4: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1bVxvA6QFbne2se0CQJ-jyHFy94UOi3h5
- Pesos DRCT_X4: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1jw2UWAersWZecPq-c_g5RM3mDOoc_cbd
- Metodología de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/drct/card.toml
