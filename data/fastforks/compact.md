# fastforks/compact

## Resumen

Real-ESRGAN Compact es un modelo de superresolución y restauración de imagen basado en la arquitectura SRVGGNetCompact (Wang et al.), una red convolucional de estilo VGG muy compacta que realiza upscaling ciego (blind super-resolution) de imágenes RGB reales degradadas. El modelo aquí empaquetado, `realesr-general-x4v3`, es el modelo general x4 de Real-ESRGAN: 32 convoluciones de 64 canales, aproximadamente 1,2 millones de parámetros, entrenado con degradaciones sintéticas del mundo real. El repositorio `fastforks/compact` no contiene pesos propios: es una model card que documenta cómo fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256.

La relevancia actual radica en su extrema ligereza y velocidad: con solo 1,2 M de parámetros procesa una imagen de 512x512 en 24-42 ms según el backend, con un pico de memoria de unos 125-157 MiB. Esto lo hace adecuado para restauración de imágenes en producción con requisitos de latencia estrictos, incluso en GPU de consumo. El paquete `fastforks` ofrece dos backends (`portable` y `kernels`) y soporta procesamiento por teselas (`tile=`) para imágenes grandes, replicando el comportamiento de ComfyUI.

El modelo es experimental según la propia model card, está publicado bajo licencia BSD-3-Clause y su uso comercial está permitido. No es un modelo de lenguaje: es un modelo image-to-image de restauración, por lo que las capacidades de texto, razonamiento, código o tool calling no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (VGG-style, convoluciones 3x3 con PReLU, pixel-shuffle + entrada reescalada nearest) |
| Parametros totales | ~1,2 M (32 convs, 64 canales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada de cualquier H x W >= 1 |
| Tipos de cuantizacion | fp32, fp16 (por defecto en GPU); no se documentan otras |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.pth` (checkpoint PyTorch original de los autores); no se alojan pesos en el repo |
| Escala de salida | x4 (modelo `realesr-general-x4v3`) |
| Backends | `portable`, `kernels` |
| Pipeline | image-to-image |
| Libreria | fastforks |

## Arquitectura y entrenamiento

SRVGGNetCompact es una red convolucional puramente feed-forward: una pila de 32 convoluciones 3x3 con activación PReLU operando a la resolución de entrada, seguida de un pixel-shuffle que eleva la resolución al factor de escala, más una suma con la entrada reescalada mediante interpolación nearest. Con 64 canales y ~1,2 M de parámetros, es órdenes de magnitud más pequeña que las arquitecturas basadas en GAN con bloques residuales densos, lo que explica su baja latencia. El método `load(path)` permite cargar otros checkpoints Compact con cualquier escala, número de canales y profundidad.

El entrenamiento sigue el protocolo de Real-ESRGAN: datos de alta resolución DF2K (DIV2K, 1000 imágenes 2K del NTIRE 2017, más Flickr2K, 2650 imágenes 2K) y OutdoorSceneTraining (OST, de SFTGAN), a los que se aplican degradaciones sintéticas del mundo real (desenfoque, ruido, compresión JPEG, etc.) para lograr superresolución ciega. El modelo general v3 no detalla más su composición de datos. No se documenta RLHF ni DPO (no aplica). La innovación destacable es la eficiencia: paridad numérica con el código original (diferencia máxima <= 1e-06 en CPU fp32; error absoluto medio <= 0.00093 y p99 <= 0.004 en GPU fp16) y aceleración de 1,8x frente al código original con el backend `kernels`.

## Capacidades

- Restauración y superresolución de imágenes RGB reales con degradaciones del mundo real (ruido, desenfoque, compresión), no solo downscaling bicúbico.
- Upscaling x4 de una imagen RGB de entrada, con salida en [0, 1] y dimensiones `scale` x las de entrada.
- Procesamiento por teselas solapadas (`tile=`) para imágenes de gran tamaño, al estilo de ComfyUI.
- Carga de otros checkpoints Compact con cualquier escala, canales y profundidad mediante `load(path)`.
- Ejecución en dos backends (`portable` y `kernels`) con selección automática del preferido según mediciones registradas.
- Compatibilidad con `torch.compile` y TensorRT (exportación ONNX + engine) para reducir latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de imagen.

## Casos de uso

- Restauración de fotografías de archivo y patrimonio digital: el modelo elimina ruido y artefactos de compresión de escaneos antiguos y los reescala x4, con procesamiento por teselas para imágenes de alta resolución sin agotar memoria.
- Mejora de imágenes en pipelines de e-commerce: upscaling de fotos de producto de baja resolución a tamaño de catálogo en 24-42 ms por imagen de 512x512, lo que permite procesar lotes grandes en GPU de consumo.
- Preprocesado para modelos de visión: restaurar imágenes degradadas antes de pasarlas a detectores u otros modelos image-to-image, mejorando la calidad de entrada con un coste computacional mínimo.
- Restauración en tiempo casi real en aplicaciones de escritorio o web: con 11,9 ms por imagen (TensorRT fp16) y ~220 MiB de pico, es viable en GPUs de gama media y en entornos con presupuesto de memoria ajustado.
- Generación de assets para videojuegos y contenido digital: upscaling de texturas y sprites de baja resolución a x4 con un modelo de 1,2 M de parámetros que cabe holgadamente en cualquier GPU moderna.
- Procesamiento por lotes en servidores modestos: el bajo consumo de memoria (125-157 MiB asignados) permite ejecutar varias instancias en paralelo en una sola GPU, útil para servicios de restauración de imágenes a escala.
- Integración en flujos de ComfyUI: el soporte de `tile=` replica el comportamiento de teselado de ComfyUI, facilitando su uso como nodo de restauración en pipelines de generación de imagen.

## Benchmarks y rendimiento

Rendimiento medido en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130, entrada sintética 512x512:

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico asignada/reservada (MiB) original / portable / kernels |
|---|---|---|---|---|---|---|---|
| `realesr-general-x4v3` | – | 42,1 ms | 30,1 ms | 24,0 ms | 1,8x | 1,3x | 157/206 · 125/164 · 125/164 |

Arranque y primera llamada:

| Modelo | Carga (s) original / portable / kernels | Primera llamada (s) original / portable / kernels |
|---|---|---|
| `realesr-general-x4v3` | 0,16 / 0,40 / 0,31 | 0,20 / 0,29 / 0,05 |

`torch.compile` y TensorRT (512x512):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile (primera llamada en frío) | ONNX + engine build | Memoria pico (MiB) portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|---|
| `realesr-general-x4v3` | 30,1 ms | 22,6 ms | 11,9 ms | 24,0 ms | 3,89 s | 15,3 s | 125/164 · 125/144 · 125/164 · 220/228 |

Precisión en DIV2K validation (50 imágenes, LR bicúbico x4 -> HR, PSNR/SSIM en canal Y):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `realesr-general-x4v3` | 26,70 / 0,7701 | 26,70 / 0,7701 | 26,70 / 0,7701 | 26,70 / 0,7701 | 26,70 / 0,7701 |

Nota: el PSNR es bajo porque Real-ESRGAN está entrenado para degradaciones reales, no bicúbicas; las cifras comparan los modos de fastforks con el original, no con upscalers orientados a PSNR.

## Requisitos de hardware

- VRAM estimada: ~125-157 MiB de memoria asignada para 512x512 en fp16 (hasta ~228 MiB con TensorRT incluyendo engine y torch).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120). Funciona en CPU en fp32 con paridad numérica.
- Cabe en cualquier GPU de consumo: incluso GPUs con 4-8 GB de VRAM pueden ejecutarlo sobradamente.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), backends `portable` y `kernels`, exportación ONNX + TensorRT, `torch.compile`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de imagen).
- Latencia: 24-42 ms por imagen 512x512 según backend; 11,9 ms con TensorRT fp16. Primera llamada en frío de 0,05-0,29 s. Carga del modelo de 0,16-0,40 s.
- Memoria en CPU: no se documenta; el modelo es lo bastante pequeño para ejecutarse en CPU en fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Escala | Licencia | Uso comercial | Contexto/entrada | Notas |
|---|---|---|---|---|---|---|
| Real-ESRGAN Compact (`realesr-general-x4v3`) | ~1,2 M | x4 | BSD-3-Clause | Sí | Cualquier H x W >= 1 | Ultra ligero, 24-42 ms a 512x512 |
| Real-ESRGAN (RRDBNet, x4plus) | ~16,7 M | x4 | BSD-3-Clause | Sí | Cualquier H x W | Mayor calidad potencial, mucho más pesado; no se aportan datos de benchmark en la información disponible |
| SwinIR | no disponible en la información | x2/x4 | Apache-2.0 (según versión) | Depende | no disponible | Basado en transformers; no se aportan datos comparativos en la información disponible |

No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada; los datos de PSNR/SSIM de la tabla anterior solo comparan los modos de fastforks con el código original de Real-ESRGAN.

## Limitaciones y advertencias

- Modelo experimental según la propia model card; no se garantiza estabilidad de API ni de resultados en producción.
- El repositorio no contiene pesos: depende de la descarga desde los enlaces del autor y de la verificación SHA-256; si los enlaces cambian o desaparecen, el modelo deja de ser reproducible.
- PSNR bajo en degradaciones bicúbicas (26,70 dB en DIV2K): está optimizado para degradaciones reales, no para downscaling limpio; no es la mejor opción si la entrada es de alta calidad.
- Riesgo de artefactos y alucinación de texturas en imágenes muy degradadas o con contenido ambiguo, inherente a los modelos de superresolución.
- No es un modelo de lenguaje: no soporta texto, razonamiento, código, tool calling ni capacidades multilingües.
- La licencia del código es BSD-3-Clause y el uso comercial está permitido, pero la model card advierte que el paquete es de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- La información sobre la composición exacta de los datos de entrenamiento del modelo general v3 no está detallada.
- No se documentan sesgos específicos, pero al ser un modelo de imagen puede amplificar sesgos presentes en los datos de entrenamiento (DF2K, OST) en cuanto a contenido y estética.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/compact
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Real-ESRGAN (commit a4abfb2979a7): https://github.com/xinntao/Real-ESRGAN
- Pesos `realesr-general-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- Release v0.2.5.0 de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Licencia de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/compact/card.toml
