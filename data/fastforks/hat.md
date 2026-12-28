# fastforks/hat

## Resumen
HAT (Hybrid Attention Transformer) es una arquitectura de superresolución de imagen propuesta por Chen et al. (CVPR 2023) que combina bloques de atención por ventanas de 16 x 16 con una rama convolucional de atención por canales y un bloque de atención cruzada con solapamiento por cada grupo residual. Este repositorio, `fastforks/hat`, no aloja pesos: es una model card que describe cómo la librería fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256 antes de cargarlos.

El paquete expone tres variantes: `hat-s-x4` (modelo pequeño de 144 canales), `hat-x4` (modelo clásico x4 preentrenado en ImageNet y ajustado en DF2K) y `real-hat-gan-x4` (modelo GAN para degradaciones del mundo real según Real-ESRGAN). La entrada es una imagen RGB y la salida es la imagen restaurada o reescalada a `model.scale` veces el tamaño original, en RGB normalizado a [0, 1].

Su relevancia práctica reside en el soporte de dos backends, `portable` y `kernels`, que según la model card multiplican por entre 7,6 y 8,7 la velocidad respecto al código original en fp16 sobre una RTX 5060 Ti de 16 GB, con una reducción de memoria pico de más del 80 % en el backend `kernels`. Está marcado como tier experimental y con 27 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (grupos residuales con bloques de atención por ventanas de 16 x 16, rama convolucional de atención por canales y bloque de atención cruzada con solapamiento por grupo) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen; entrada H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantización | No disponible (fp16 documentado en las pruebas de rendimiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y pesos de las variantes; la model card indica "research-use package" y remite a los ficheros de licencia originales) |
| Formato de pesos | `.pth` (PyTorch) de los autores, verificados por SHA-256 |

## Arquitectura y entrenamiento
HAT se basa en grupos residuales sucesivos. Cada grupo contiene bloques de atención híbrida que operan en paralelo sobre dos ramas: una de atención por ventanas de 16 x 16 (self-attention local) y otra convolucional con atención por canales; ambas se fusionan antes de pasar al bloque de atención cruzada con solapamiento, que intercambia información entre ventanas adyacentes para compensar la falta de contexto global de la atención local. Esta combinación busca capturar tanto dependencias locales como de largo alcance sin el coste cuadrático de la atención completa.

Los datos de entrenamiento documentados son ImageNet-1k (ILSVRC 2012, clasificación), DIV2K (NTIRE 2017, 1000 imágenes 2K) y Flickr2K (2650 imágenes 2K de Flickr, EDSR). El modelo `hat-x4` se preentrena primero en ImageNet y después se ajusta en DF2K (DIV2K + Flickr2K) con degradación bicúbica. La variante `real-hat-gan-x4` incorpora una pérdida adversarial y degradaciones sintéticas del tipo Real-ESRGAN para escenarios reales. No se documenta el número de tokens ni el uso de RLHF/DPO, por ser un modelo de visión. Las pruebas de rendimiento utilizan precisión fp16 salvo indicación contraria.

## Capacidades
- Superresolución x4 de imágenes RGB (una imagen de entrada, salida `model.scale` x el tamaño original).
- Restauración de imagen mediante la variante `real-hat-gan-x4`, entrenada con degradaciones realistas.
- Procesamiento por mosaicos con solapamiento (`tile=`) para imágenes grandes, al estilo de ComfyUI.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA específicos de fastforks).
- Compatible con `torch.compile` y con exportación a ONNX y TensorRT (fp16).
- Entrada mínima de 32 x 32 píxeles, con relleno interno a múltiplos de 32.
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- No dispone de capacidades de texto, tool calling, agentes, visión por comprensión ni audio.

## Casos de uso
- Restauración de fotografías históricas o escaneos de baja resolución: la variante `real-hat-gan-x4`, entrenada con degradaciones realistas, es la adecuada para recuperar detalle perceptivo en imágenes con ruido y compresión; el modo `tile=` permite procesar escaneos grandes sin agotar la VRAM.
- Reescalado de assets para catálogos de comercio electrónico: `hat-x4` convierte miniaturas de 512 x 512 en imágenes de 2048 x 2048 con calidad perceptiva; en una RTX 5060 Ti 16 GB el backend `kernels` procesa una 512 x 512 en 398 ms.
- Superresolución de fotogramas de vídeo en pipelines offline: con ~6,6 s por fotograma 1080p en el backend `kernels` (modelo `hat-x4`), es viable para remasterizaciones por lotes en GPU de consumo, no para tiempo real.
- Mejora previa a tareas de visión por computador: reescalar imágenes médicas o satelitales antes de la segmentación o detección, aprovechando que el modelo admite cualquier tamaño H x W mayor o igual que 32.
- Integración en flujos de trabajo de edición con ComfyUI: el procesamiento por mosaicos solapados (`tile=`) se comporta como ComfyUI y permite insertar la restauración dentro de un pipeline de difusión como paso previo o posterior.
- Servicio de impresión de alta resolución: ampliar imágenes 4x antes de preparar artes para impresión, con verificación SHA-256 de los pesos en el arranque para entornos reproducibles.
- Despliegue en producción con TensorRT: exportar a ONNX y compilar un engine fp16 reduce el tiempo de una 512 x 512 a 961-962 ms en `hat-x4` y `real-hat-gan-x4` (frente a 1185 ms en portable), con un coste de preparación de ~92-98 s.

## Benchmarks y rendimiento
La model card no publica métricas de calidad (PSNR, SSIM, LPIPS) ni comparativas con otros modelos. Sí publica mediciones de tiempo y memoria en una RTX 5060 Ti de 16 GB:

| Modelo | Entrada | Original (ms) | Portable (ms) | Kernels (ms) | TensorRT (ms) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `hat-s-x4` | 512x512 | 2402 | 862 | 277 | 604 | 1177 / 1510 | 717 / 732 |
| `hat-x4` | 512x512 | 3038 | 1185 | 398 | 962 | 1380 / 1732 | 949 / 982 |
| `real-hat-gan-x4` | 512x512 | 3038 | 1185 | 398 | 961 | 1380 / 1732 | 949 / 980 |
| `hat-s-x4` | 480x640 | – | 982,5 | 694,7 | – | 1364 / 2792 | 944 / 1658 |
| `hat-x4` | 480x640 | – | 1414,0 | 963,9 | – | 1599 / 3278 | 1207 / 1576 |
| `hat-s-x4` | 1080x1920 | – | 6649,5 (n=3) | 4733,1 (n=3) | – | 8757 / 14180 | 2604 / 2816 |
| `hat-x4` | 1080x1920 | – | 9934,9 (n=3) | 6588,8 (n=3) | – | 10217 / 13588 | 3806 / 5070 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware
- VRAM estimada: para 1024 x 1024 en fp16, `hat-s-x4` alcanza 7,5 GiB asignados (11,1 reservados) y `hat-x4` y `real-hat-gan-x4` 9,4 GiB asignados (14,7 reservados) en el backend portable. Con `kernels`, una 1080 x 1920 requiere 3,8 GiB asignados (5,1 reservados) en `hat-x4` y 2,6 GiB (2,8 reservados) en `hat-s-x4`.
- GPU recomendadas: la model card solo documenta pruebas en RTX 5060 Ti 16 GB; no detalla otras GPU (A100, H100, RTX 4090) ni sus cifras.
- ¿Cabe en GPU de consumo? Sí, según los datos de la model card cabe en 16 GB para entradas de hasta 1024 x 1024 en las tres variantes; el modo `tile=` permite tamaños mayores.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` de fastforks; exportación a ONNX y TensorRT; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de imagen).
- Latencia y throughput: 277 ms (`hat-s-x4`) y 398 ms (`hat-x4`) por imagen 512 x 512 con `kernels`; hasta 6,6 s por fotograma 1080p en `kernels`. La primera llamada tarda entre 0,34 y 0,52 s (256 x 256) según variante; la carga de pesos entre 0,60 y 0,66 s en portable y kernels. La preparación con `torch.compile` requiere 41,9-54,3 s; ONNX + engine TensorRT, 89,1-98,7 s.

## Comparativa con modelos similares
No se ha publicado información sobre modelos comparables (Real-ESRGAN, SwinIR, HAT original u otros) en la información disponible.

## Limitaciones y advertencias
- No se han publicado resultados de PSNR, SSIM o LPIPS, por lo que no es posible evaluar la calidad objetiva frente a otras alternativas sin pruebas propias.
- La model card etiqueta el paquete como "research-use package" y remite a los ficheros de licencia originales; aunque la licencia declarada es Apache-2.0, conviene revisar los ficheros de licencia del repositorio original antes de su uso comercial.
- Tier experimental: el autor no garantiza estabilidad en producción; solo se ha validado en una RTX 5060 Ti 16 GB.
- Requiere GPU CUDA; no se documenta soporte para CPU ni para otros aceleradores.
- La entrada debe tener al menos 32 x 32 píxeles y se rellena a múltiplos de 32, lo que implica un pequeño desperdicio de cómputo en imágenes de tamaños arbitrarios.
- La primera llamada por sesión tiene entre 0,34 y 0,52 s de sobrecoste, y el `torch.compile` o la construcción de engines TensorRT de casi 42-99 s no es apto para arranques frecuentes.
- Los pesos no están alojados en Hugging Face; la disponibilidad depende de los enlaces de Google Drive de los autores y de que las comprobaciones SHA-256 coincidan.
- El idioma no aplica; no se ha encontrado información sobre sesgos de contenido de las imágenes generadas o reconstruidas.

## Enlaces
- Hugging Face: https://huggingface.co/fastforks/hat
- Repositorio de código: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de HAT: https://github.com/XPixelGroup/HAT (commit 1638a9a82258)
- `card.toml` con los hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/hat/card.toml
- Pesos `hat-s-x4@1` (HAT-S_SRx4.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1YvU9PF1XqlP8TVzH7P0bg-YlfP1TKDPC
- Pesos `hat-x4@1` (HAT_SRx4_ImageNet-pretrain.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1cxls85ZE7kalhNy47eBJI_L_Lwf9hxRI
- Pesos `real-hat-gan-x4@1` (Real_HAT_GAN_SRx4.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1Ma12vCWT27P9M99-s2RXnynKN-OQsBrv
- Licencia del código original: https://github.com/XPixelGroup/HAT/blob/1638a9a822581657811867bf670717f8371fc3e5/LICENSE
- README original con enlaces a modelos preentrenados: https://github.com/XPixelGroup/HAT/blob/1638a9a822581657811867bf670717f8371fc3e5/README.md
