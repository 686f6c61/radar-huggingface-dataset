# fastforks/compact

## Resumen

Real-ESRGAN Compact (fastforks) es una implementación ligera de los modelos Compact de Real-ESRGAN (SRVGGNetCompact, Wang et al.) para restauración de imagen y superresolución ciega. El repositorio `fastforks/compact` actúa como model card y no aloja pesos: descarga los ficheros originales de los autores y los valida mediante SHA-256. La librería subyacente es `fastforks`, con soporte de backends `portable` y `kernels`.

Incluye tres variantes: `realesr-general-x4v3` (32 convoluciones, 64 canales, aproximadamente 1,2 millones de parámetros), su gemelo de denoising débil `realesr-general-wdn-x4v3` y el modelo pequeño para vídeo anime `realesr-animevideov3` (16 convoluciones). El factor de escalado x4 lo determina el checkpoint y la red opera sobre una única imagen RGB de cualquier tamaño, con opción de procesado por tiles en imágenes grandes.

Su relevancia actual es de eficiencia: en una RTX 5060 Ti (sm_120, fp16) el modelo general x4 procesa una imagen de 512x512 en 11,8 ms con el backend `kernels` (frente a 42,1 ms del código original en fp32), con un pico de memoria asignada de 77 MiB. Es una opción práctica para pipelines de restauración de imagen en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (VGG compacta con convoluciones 3x3, PReLU, pixel-shuffle y suma de la entrada reescalada por nearest neighbor) |
| Parametros totales | Aproximadamente 1,2 M en `realesr-general-x4v3` (32 convoluciones, 64 canales); `realesr-animevideov3` con 16 convoluciones; `realesr-general-wdn-x4v3` sin dato de recuento explicito |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada H x W >= 1, redimensionada o con padding interno) |
| Tipos de cuantizacion | fp32 y fp16 (referenciados en benchmarks); no se documentan cuantizaciones tipo GGUF o int8 |
| Idiomas soportados | No disponible (modelo de imagen, sin entrada de texto) |
| Licencia | BSD-3-Clause (codigo y pesos de los originales); paquete marcado como research-use, revisar antes de otros usos |
| Formato de pesos | Checkpoints `.pth` (PyTorch) descargados de los releases del autor; exportacion a ONNX mencionada en el flujo de TensorRT |

## Arquitectura y entrenamiento

La red es una SRVGGNetCompact: secuencia de convoluciones 3x3 con activación PReLU a la resolución de entrada, un único pixel-shuffle a la resolución de salida y suma residual de la entrada escalada con nearest neighbor. El modelo general x4 tiene 32 convoluciones y 64 canales (unos 1,2 M de parámetros); la variante de anime en vídeo tiene 16 convoluciones. La función `load(path)` admite otros checkpoints Compact con cualquier escala, canales y profundidad.

El entrenamiento sigue la receta de Real-ESRGAN con degradaciones sintéticas del mundo real para superresolución ciega. Según la documentación de entrenamiento citada, los datos de alta resolución son DIV2K (NTIRE 2017, 1000 imágenes 2K), Flickr2K (2650 imágenes 2K de Flickr, EDSR) y OutdoorSceneTraining (OST, SFTGAN), es decir, DF2K más OST. La composición de datos de las variantes general v3 y anime vídeo no se detalla más. El parámetro `denoise` inferior a 1 mezcla el modelo general con su gemelo `realesr-general-wdn-x4v3`, que conserva más ruido y textura. La model card no documenta fases de RLHF ni DPO (no aplican a este tipo de modelo) ni un número total de tokens o pasos de entrenamiento.

## Capacidades

- Superresolución x4 de imagen RGB de cualquier tamaño de entrada, con salida en [0, 1] y escala `model.scale` aplicada al tamaño original.
- Restauración de imagen: corrige degradaciones reales sintéticas (ruido, difuminado, compresión) gracias al entrenamiento de Real-ESRGAN.
- Control de nivel de denoising mediante la mezcla con `realesr-general-wdn-x4v3` (el parámetro `denoise` ajusta entre más textura y más limpieza).
- Modo específico para vídeo anime (`realesr-animevideov3`), pensado para frames de animación.
- Procesado por tiles solapados (`tile=`) para imágenes muy grandes, con el mismo esquema que ComfyUI.
- Backends `portable` (PyTorch puro) y `kernels` (kernels compilados de fastforks), además de compatibilidad con `torch.compile` y TensorRT fp16.
- No incluye generación de texto, tool calling, razonamiento, visión semántica ni capacidades multilingües.

## Casos de uso

- Restauración masiva de fotografías digitales: procesar lotes de imágenes con el modelo general x4 para corregir compresión y ruido de JPEG; 512x512 en 11,8 ms con `kernels` permite gestionar miles de imágenes por GPU y hora.
- Superresolución de material de archivo de baja resolución: usar `realesr-general-x4v3` para ampliar capturas y escaneos hasta x4 sin necesidad de modelos difusivos, con salida determinista y baja latencia.
- Postprocesado de frames en pipelines de vídeo: `realesr-animevideov3` con 16 convoluciones (6,34 ms a 512x512 en `kernels`) reduce el coste por frame en vídeo de animación, apto para reescalado x4 en tiempo real acotado por GPU.
- Integración en flujos de ComfyUI: el procesado por tiles (`tile=`) replica el comportamiento de ComfyUI, de modo que el nodo de upscaling puede sustituirse por esta implementación con menor uso de memoria (77 MiB asignados frente a 157 MiB del original en 512x512).
- Servicio de API de restauración de imagen: desplegar con backend `portable` o `kernels` en una GPU de gama media; a 1080x1920 el modelo general x4 tarda 101,2 ms con `kernels` y consume 976 MiB asignados, encajando en una RTX 5060 Ti de 16 GB junto con el resto del servicio.
- Preparación de datasets de entrenamiento en visión: limpiar y ampliar imágenes pequeñas antes de alimentar pipelines de detección o segmentación, aprovechando el modo fp16 y la exportación a TensorRT (11,9 ms a 512x512).
- Prototipado en CPU o entornos sin CUDA: el backend `portable` en PyTorch permite ejecutar los checkpoints sin kernels específicos, útil para validar resultados antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR/SSIM completos) en la informacion disponible: la model card describe el protocolo (validación DIV2K HR con LR bicúbico oficial x4 o x2, PSNR y SSIM sobre el canal Y BT.601, borde de `scale` píxeles recortado) pero el texto se corta antes de ofrecer las cifras.

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), imagen sintética 512x512, fp16:

| Variante | Original fp32 | Portable | Kernels | Aceleracion (kernels vs original / vs portable) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `realesr-animevideov3` | – | 16,0 ms | 6,34 ms | – / 2,5x | 79 / 122 | 76 / 82 |
| `realesr-general-wdn-x4v3` | – | 29,9 ms | 11,8 ms | – / 2,5x | 80 / 124 | 77 / 84 |
| `realesr-general-x4v3` | 42,1 ms | 29,9 ms | 11,8 ms | 3,6x / 2,5x | 80 / 124 | 77 / 84 |

Comparativa de aceleradores para `realesr-general-x4v3` a 512x512:

| Modo | Tiempo (ms) | Preparacion | Memoria pico (MiB, asignada / reservada) |
|---|---|---|---|
| Portable | 29,9 | – | 80 / 124 |
| torch.compile | 22,6 | 3,89 s (primera llamada en frio) | 125 / 144 |
| TensorRT fp16 | 11,9 | 15,3 s (build ONNX + engine) | 220 / 228 (engine + torch) |
| Kernels | 11,8 | – | 77 / 84 |

Rendimiento a resoluciones fijas con `realesr-general-x4v3` (tiempo / memoria asignada / reservada en MiB):

| Modo | 480x640 | 1080x1920 |
|---|---|---|
| Portable | 34,2 ms / 146 / 246 | 224,0 ms / 976 / 1534 |
| Kernels | 15,0 ms / 146 / 246 | 101,2 ms / 976 / 1534 |

## Requisitos de hardware

- VRAM: el modelo general x4 cabe en 77 MiB asignados (84 MiB reservados) a 512x512 con `kernels`; una imagen de 12 MP (3000x4000) con `realesr-animevideov3` o `realesr-general-wdn-x4v3` alcanzó 3,5 GiB asignados y 6,5 GiB reservados en modo portable fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks; por el bajo consumo de memoria, cualquier GPU CUDA con >= 8 GB puede ejecutar el modelo, incluso en imágenes grandes con tiles.
- Cabe en GPU de consumo: sí, con margen amplio a 512x512 (menos de 100 MiB) y con hasta 12 MP en modo portable usando ~6,5 GiB reservados.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT fp16. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 11,8 ms por imagen 512x512 con `kernels`; 101,2 ms a 1080x1920 con `kernels` y 224,0 ms con `portable`. Carga del modelo en 0,14-0,16 s y primera llamada en 0,09-0,13 s (portable/kernels). El build de TensorRT requiere 15,3 s adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Arquitectura | Licencia | Estado en este repositorio |
|---|---|---|---|---|---|
| `realesr-general-x4v3` (este) | ~1,2 M | x4 | SRVGGNetCompact, 32 conv / 64 canales | BSD-3-Clause | Checkpoint descargado y verificado por SHA-256 |
| `realesr-general-wdn-x4v3` (este) | No disponible | x4 | SRVGGNetCompact (gemelo de denoising débil) | BSD-3-Clause | Checkpoint descargado y verificado por SHA-256 |
| `realesr-animevideov3` (este) | No disponible (16 conv) | x4 | SRVGGNetCompact | BSD-3-Clause | Checkpoint descargado y verificado por SHA-256 |
| Real-ESRGAN original (RRDBNet x4plus) | Mayor que Compact (no cifrado en la informacion) | x4 | RRDBNet con bloques residuales densos | BSD-3-Clause (según evidencia de licencia del proyecto) | No incluido en este repositorio; se usa como referencia de tiempos (42,1 ms fp32 a 512x512) |

No se dispone de datos comparativos de calidad (PSNR/SSIM) con otras familias de superresolución en la información proporcionada. La única comparación cuantitativa disponible es de rendimiento frente al código original de Real-ESRGAN (3,6x de aceleración con `kernels` a 512x512).

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar los `.pth` desde los releases de xinntao/Real-ESRGAN y validar SHA-256; sin ese paso la instalación no es funcional.
- La model card indica explícitamente un estatus experimental; no debe asumirse estabilidad de API o de resultados en producción.
- Los datos de calidad (PSNR/SSIM sobre DIV2K) están truncados en la documentación disponible: no es posible verificar el rendimiento perceptual o fiel frente a otros modelos.
- El repositorio se marca como research-use package; aunque el código y los pesos son BSD-3-Clause, la propia model card advierte de revisar las cadenas de licencia originales antes de cualquier otro uso.
- Riesgo de artefactos: los modelos Compact de Real-ESRGAN son más ligeros que los RRDBNet originales y, aunque no se cifra en la información, suelen generar menos detalle en texturas y rostros; además la mezcla con `wdn` conserva más ruido por diseño.
- El procesado de imágenes de 12 MP en modo portable consume hasta 6,5 GiB reservados; en GPUs con poca VRAM debe activarse `tile=`.
- Las pruebas de mayor resolución (3000x4000) solo se reportaron para animevideov3 y wdn en portable; `realesr-general-x4v3` se validó a 512x512, por lo que el comportamiento a 12 MP de esa variante no está documentado.
- Sin soporte de texto, idiomas, agentes ni tool calling: no es un modelo de lenguaje ni de visión semántica.
- Los benchmarks se midieron en una sola GPU (RTX 5060 Ti 16 GB, sm_120); los tiempos pueden variar en arquitecturas CUDA anteriores donde `kernels` no esté optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/compact
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original Real-ESRGAN (commit a4abfb2979a7): https://github.com/xinntao/Real-ESRGAN
- Licencia original: https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE
- Release v0.2.5.0 con los pesos: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Pesos `realesr-general-x4v3`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- Pesos `realesr-general-wdn-x4v3`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-wdn-x4v3.pth
- Pesos `realesr-animevideov3`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-animevideov3.pth
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/compact/card.toml
- Metodología de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
