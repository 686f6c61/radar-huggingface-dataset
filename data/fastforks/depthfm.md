# fastforks/depthfm

## Resumen

DepthFM es un modelo de estimación de profundidad monocular desarrollado por Gui et al. (2024) en CompVis, que predice un mapa de profundidad invariante a transformaciones afines a partir de una única imagen RGB. La aproximación consiste en un UNet derivado de Stable Diffusion 2.1 ajustado mediante flow matching entre el latente de la imagen y el latente de profundidad, resuelto con unos pocos pasos de Euler y un ensamblado de muestras de ruido (variante v1).

El repositorio `fastforks/depthfm` no aloja los pesos: es una model card que describe cómo fastforks descarga los ficheros del autor y los verifica con SHA-256. El paquete incluye dos backends (`portable` y `kernels`) y soporta entradas de cualquier tamaño H x W >= 1, redimensionadas o con padding interno.

Su relevancia actual reside en que combina una arquitectura de difusión ya conocida con un esquema de flow matching que reduce drásticamente el número de pasos de inferencia, logrando tiempos de ejecución competitivos (alrededor de 350 ms a 480x640 con el backend `kernels` en una RTX 5060 Ti 16 GB) para un modelo de su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet derivado de Stable Diffusion 2.1 con flow matching (imagen latente a profundidad latente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen, no de texto) |
| Tipos de cuantizacion | fp16 y fp32 (según la precision de portable y del código original); no se documentan cuantizaciones GGUF o INT8 |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | LicenseRef-CreativeML-OpenRAIL-PlusPlus-M AND LicenseRef-CreativeML-OpenRAIL-M (código MIT) |
| Formato de pesos | `depthfm-v1.ckpt` (checkpoint) y `vae/diffusion_pytorch_model.safetensors` |
| Tarea | depth-estimation (profundidad monocular) |
| Salida | mapa de profundidad o profundidad inversa; tipo `affine_invariant` (relativa, sin escala absoluta) |
| Entrada | una imagen RGB de cualquier tamaño H x W >= 1 |
| Backends | `portable`, `kernels` |
| Version | `depthfm-v1@1` |

## Arquitectura y entrenamiento

DepthFM emplea un UNet de Stable Diffusion 2.1 adaptado a la tarea de estimación de profundidad mediante flow matching entre el latente de la imagen y el latente de profundidad. La inferencia se resuelve con unos pocos pasos de Euler y un ensamblado de muestras de ruido (v1). El VAE utilizado es el de Stable Diffusion 1.5.

Según la model card, el UNet se ajusta fino desde Stable Diffusion 2.1 (con datos procedentes de subconjuntos de LAION-5B) sobre los conjuntos sintéticos Hypersim y Virtual KITTI 2, tal como describe el artículo de DepthFM (arXiv 2403.13788). No se detalla el número de pasos de entrenamiento ni la composición exacta del dataset más allá de esas dos fuentes sintéticas.

La salida es una profundidad invariante a transformaciones afines (`kind` = `affine_invariant`), es decir, relativa, sin escala ni desplazamiento conocidos, y no en metros. No se documentan mecanismos adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB.
- Salida de profundidad o profundidad inversa con escala relativa (afín-invariante).
- Acepta entradas de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Ejecución en CUDA con PyTorch (fp16 y fp32).
- Dos backends de ejecución: `portable` y `kernels` (este último con kernels específicos y aceleración respecto a `portable`).
- Compatible con `torch.compile` y exportación a ONNX y TensorRT (fp16).
- No soporta tool calling, agentes, texto ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Reconstrucción 3D y levantamiento de escenas: un pipeline de fotogrametría puede usar DepthFM como estimador de profundidad por fotograma para generar nubes de puntos o mallas densas a partir de vídeo o imágenes sueltas.
- Realce de vídeo y control de profundidad: en postproducción, la profundidad estimada permite aplicar desenfoque selectivo, efecto bokeh sintético o separación de plano foreground/background.
- Robótica y navegación: un robot con cámara monocular puede obtener una señal de profundidad relativa para planificación de movimiento y evitación de obstáculos en tiempo real con el backend `kernels` (alrededor de 350 ms a 480x640).
- Realidad aumentada: la profundidad relativa sirve para ocluir objetos virtuales tras elementos reales en aplicaciones de AR móvil o de escritorio con GPU.
- Generación condicionada por profundidad en pipelines de imagen: el mapa de profundidad puede alimentar modelos de difusión tipo ControlNet o similares para generar imágenes con estructura espacial coherente.
- Análisis de escenas industriales: estimación de distancias relativas entre componentes en inspección visual automatizada cuando no se requiere escala absoluta.
- Herramientas de accesibilidad: generación de mapas de profundidad para describir la escena a usuarios con discapacidad visual a partir de una sola cámara.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y memoria medidos en una RTX 5060 Ti 16 GB (sm_120), pero no benchmarks de precisión (AbsRel, RMSE, delta1, etc.). Se reproduce la información disponible:

### Velocidad y memoria (imagen sintética 994x1482)

| Modelo | Entrada | Tiempo original fp32 | Portable | Kernels | Aceleración kernels vs portable | Pico memoria portable (MiB) | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `depthfm-v1` | 994x1482 | OOM | 4901 ms | 2166 ms | 2.3x | 4893 / 5950 | 3689 / 4252 |

### Arranque y primera llamada

| Modelo | Carga portable | Carga kernels | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|
| `depthfm-v1` | 1.08 s | 1.12 s | 5.21 s | 2.40 s |

### `torch.compile` y TensorRT

| Modelo | Entrada | Portable | Compile | TensorRT fp16 | Kernels | Pico memoria portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `depthfm-v1` | 994x1482 | 4901 ms | 3947 ms | 2235 ms | 2166 ms | 4893 / 5950 | 9240 / 10292 | 3689 / 4252 | 12696 / 12746 |
| `depthfm-v1` | 480x640 | 907 ms | – | 353 ms | – | 4430 / 7296 | – | – | 3479 / 3494 |

### Velocidad y memoria a tamaño fijo

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `depthfm-v1` | portable | 910.8 ms / 4428 / 6978 | 7564.5 ms / 6020 / 8156 |
| `depthfm-v1` | kernels | 354.6 ms / 3669 / 3954 | 3406.3 ms / 4311 / 5106 |

Las celdas indican tiempo (ms) / memoria pico asignada / memoria pico reservada (MiB). No se han publicado resultados de benchmarks de precisión (AbsRel, RMSE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el pico reservado medido es de 4252 MiB con el backend `kernels` y 5950 MiB con `portable` para una entrada de 994x1482; 3954 MiB (`kernels`) y 6978 MiB (`portable`) para 480x640; y alrededor de 5106 MiB (`kernels`) y 8156 MiB (`portable`) para 1080x1920.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA (el autor ha probado en RTX 5060 Ti 16 GB, sm_120). Para entradas grandes se recomienda al menos 8 GB de VRAM con el backend `kernels`.
- Cabe en GPU de consumo: sí, con el backend `kernels` cabe en GPUs de 8 GB para resoluciones habituales y de 16 GB para entradas de hasta 1024x1024 (9.8 GiB asignados y 15.0 GiB reservados en pruebas del autor).
- Opciones de despliegue: PyTorch con el paquete `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto.
- Latencia y throughput: alrededor de 354 ms (kernels) o 911 ms (portable) a 480x640; alrededor de 2.2 s (kernels) a 994x1482; alrededor de 3.4 s (kernels) a 1080x1920.

## Comparativa con modelos similares

La model card menciona otros modelos de profundidad en el ecosistema fastforks, aunque no aporta métricas comparativas de precisión. La siguiente tabla resume la información disponible sobre ellos:

| Modelo | Tipo de salida | Requiere intrínsecos | Licencia | Uso comercial | Notas |
|---|---|---|---|---|---|
| `depthfm-v1` | `affine_invariant` (relativa) | no | OpenRAIL++-M + OpenRAIL-M | sí, con restricciones | Flow matching, UNet SD 2.1 |
| `da3mono-large` | `scale_invariant` | no | no disponible | no disponible | Relative-only |
| `da3metric-large` | `metric` (metros) | sí (focal; 300 px por defecto) | no disponible | no disponible | Metros = salida x focal / 300 |
| `metric3d-vit-large` | `metric` (metros) | sí (matriz K 3x3) | no disponible | no disponible | Backbone ViT-L |
| `unidepth-v2-vitl14` | `metric` / relativo | no (estima cámara) | no disponible | no disponible | Backbone ViT-L/14 |
| `zoedepth-nk` | relativo | no | no disponible | no disponible | Sin intrínsecos |

Nota: la model card no incluye datos de precisión comparativa (AbsRel, RMSE, delta1) entre estos modelos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La salida es relativa (invariante a escala y desplazamiento): no proporciona distancias en metros ni es adecuada para mediciones métricas sin calibración adicional.
- No hay benchmarks de precisión publicados en la información disponible; no se conocen errores absolutos relativos ni comparativas cuantitativas frente a otros modelos.
- Sesgos no evaluados: el autor no documenta análisis de sesgo ni de robustez en dominios ajenos a Hypersim y Virtual KITTI 2 (escenas interiores y de conducción sintéticas).
- Riesgo de degradación en escenas fuera de la distribución de entrenamiento (por ejemplo, exteriores naturales reales, objetos cercanos sin contexto de escena).
- Dependencia de licencias OpenRAIL++-M (UNet derivado de Stable Diffusion 2.1) y OpenRAIL-M (VAE de Stable Diffusion 1.5): permiten uso comercial con restricciones de uso que deben propagarse. Los términos de los datos de entrenamiento no están verificados.
- El paquete se marca como tier experimental: no es una versión con garantías de estabilidad para producción.
- Esta model card no aloja los pesos; la descarga depende de enlaces externos de terceros y de la verificación por SHA-256. La disponibilidad de los ficheros originales puede cambiar.
- La resolución de entrada no está limitada, pero el pico de memoria crece con ella; entradas de 12 MP o mayores pueden agotar la VRAM en GPUs de consumo.
- El modelo acepta exclusivamente imágenes RGB: no maneja texto, audio ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/depthfm
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de DepthFM (CompVis): https://github.com/CompVis/depth-fm (commit `da632c8`)
- Pesos `depthfm-v1.ckpt`: https://ommer-lab.com/files/depthfm/depthfm-v1.ckpt
- VAE (Stable Diffusion 1.5): https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Articulo DepthFM: https://arxiv.org/abs/2403.13788
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de definición de la model card (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/depthfm/card.toml
- Licencia de Stable Diffusion 2.1 (OpenRAIL++-M): https://huggingface.co/sd2-community/stable-diffusion-2/blob/2511124fabf8bf30c0ca9dccd9729e7f0f2fa669/LICENSE-MODEL
- Licencia de Stable Diffusion 1.5: https://github.com/CompVis/stable-diffusion/blob/21f890f9da3cfbeaba8e2ac3c425ee9e998d5229/LICENSE
