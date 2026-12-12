# fastforks/marigold

## Resumen

Marigold es un modelo de estimación de profundidad monocular (mono-depth) basado en difusión, desarrollado originalmente por el grupo PRS-ETH (Ke et al., 2023). El repositorio `fastforks/marigold` no contiene pesos: es una model card que actúa como envoltorio de distribución, descargando los pesos originales del autor (`prs-eth/marigold-depth-v1-1`) y verificándolos mediante SHA-256. La implementación se apoya en la librería `fastforks`, con dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados).

Técnicamente, el modelo parte de un UNet de Stable Diffusion 2 afinado para eliminar ruido de un latente de profundidad condicionado por el latente de la imagen de entrada. La variante v1-1 emplea pocos pasos DDIM, lo que reduce el coste de inferencia respecto a la formulación original de muestreo completo. La salida es un mapa de profundidad o profundidad inversa, con tipo declarado en el campo `kind` del resultado: `metric` (metros), `scale_invariant`, `affine_invariant`, `affine_invariant_log` o `affine_invariant_inverse` (relativos, sin escala absoluta).

Su relevancia actual reside en que ofrece profundidad afín-invariante de alta calidad a partir de una sola imagen RGB, con soporte para resoluciones muy altas (probado hasta 3000x4000 píxeles) y un coste de memoria contenido (unos 3,0 GiB pico en fp16 sobre una RTX 5060 Ti de 16 GB). La licencia OpenRAIL++-M permite uso comercial con restricciones de uso que deben propagarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión derivado de Stable Diffusion 2, condicionado por latente de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen H x W >= 8) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras |
| Idiomas soportados | no disponible (modelo de profundidad, sin procesamiento de lenguaje) |
| Licencia | OpenRAIL++-M (CreativeML Open RAIL++-M) para pesos; Apache-2.0 para el código |
| Formato de pesos | safetensors (unet, vae, text_encoder); no se distribuyen GGUF |
| Modelo base | prs-eth/marigold-depth-v1-1 |
| Pipeline | depth-estimation |
| Entrada | una imagen RGB; opcionalmente intrínsecos K [3,3] en píxeles |
| Salida | mapa de profundidad o profundidad inversa; `result.kind` indica la semántica |
| Backends | portable, kernels |
| Resolución de entrada | cualquier H x W >= 8, redimensionada o rellenada internamente |

## Arquitectura y entrenamiento

Marigold es un modelo de difusión para profundidad monocular afín-invariante. Se construye sobre el UNet de Stable Diffusion 2, que se afina para denoizar un latente de profundidad condicionado por el latente de la imagen de entrada. La variante v1-1 utiliza pocos pasos DDIM en lugar del muestreo completo, lo que reduce sustancialmente el tiempo de inferencia. El pipeline incluye un VAE y un text encoder heredados de SD2, cuyos pesos también se descargan y verifican.

El entrenamiento parte de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afina sobre los conjuntos sintéticos Hypersim y Virtual KITTI 2, según los artículos de Marigold (arXiv 2312.02145 y 2505.09358). No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset de afinado, ni si hubo RLHF o DPO (no aplica en un modelo de profundidad). La innovación principal es el enfoque de difusión para profundidad afín-invariante con pocos pasos, que combina la calidad de los modelos generativos con un coste de inferencia moderado.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Producción de mapas de profundidad con distintas semánticas: métrica (metros), escala-invariante, afín-invariante, afín-invariante logarítmica y afín-invariante inversa.
- Soporte de intrínsecos de cámara opcionales (`model(image, intrinsics=K)`) para modelos que los requieren; en esta variante concreta, la información disponible no detalla si usa intrínsecos.
- Procesamiento de imágenes de resolución arbitraria (H x W >= 8), con redimensionado o relleno interno.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados), con aceleración de hasta 1,6x frente a portable.
- Compatibilidad con `torch.compile` y TensorRT (fp16), con reducciones de latencia adicionales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de una sola imagen se obtiene un mapa de profundidad afín-invariante que puede usarse para generar nubes de puntos o mallas preliminares, útil en pipelines de captura con drones o escaneo de interiores donde no se dispone de estereoscopía.
- Realidad aumentada y virtual: la profundidad por píxel permite ocluir objetos virtuales detrás de elementos reales en tiempo de ejecución; el modelo procesa imágenes de hasta 12 MP con unos 435 ms en backend `kernels`, adecuado para previsualización o generación offline.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad permite aplicar efectos de bokeh sintético o separación de planos en postproducción, con la ventaja de funcionar sobre una única toma sin necesidad de hardware estéreo.
- Segmentación y comprensión de escenas: la profundidad sirve como señal auxiliar para separar primer plano y fondo, mejorar la segmentación semántica o alimentar modelos de detección que se benefician de información geométrica.
- Navegación de robots y vehículos autónomos en entornos controlados: la profundidad monocular complementa a los sensores activos (LiDAR, ultrasonidos) en caso de fallo o para densificar la percepción; el modelo cabe en GPUs de consumo y puede ejecutarse a bordo.
- Generación de datasets sintéticos de profundidad: útil para aumentar datos de entrenamiento de otros modelos de visión que requieran pares imagen-profundidad, dado el bajo coste por imagen y la resolución soportada.
- Previsualización en herramientas de modelado 3D: integración en flujos de trabajo de escultura digital o layout para obtener un proxy de profundidad rápido a partir de referencias fotográficas.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y memoria, no de precisión (métricas como RMSE o δ1 no se publican en la información proporcionada).

| Escenario | Entrada | Tiempo (ms) | Memoria pico (MiB, alloc/reserved) |
|---|---|---|---|
| Sintético, portable | 994x1482 | 410 | 2776 / 2938 |
| Sintético, kernels | 994x1482 | 261 | 2343 / 2500 |
| Middlebury 2014, original fp32 | 994x1482 | 963 | 3414 / 3580 |
| Middlebury 2014, portable | 994x1482 | 439 | no disponible |
| torch.compile, portable | 994x1482 | 342 | 2341 / 2418 |
| TensorRT fp16 | 994x1482 | 172 | 4263 / 4318 (engine + torch) |
| Portable, 480x640 | 480x640 | 455,3 | 2898 / 3650 |
| Kernels, 480x640 | 480x640 | 433,0 | 2636 / 3464 |
| Portable, 720x1280 | 720x1280 | 351,7 | 2648 / 3306 |
| Kernels, 720x1280 | 720x1280 | 324,3 | 2452 / 3070 |
| Portable, 1080x1920 | 1080x1920 | 351,8 | 2661 / 3378 |
| Kernels, 1080x1920 | 1080x1920 | 324,9 | 2465 / 3142 |
| Portable, 12 MP 3000x4000 | 3000x4000 | 458,1 | 3033 / 3844 |
| Kernels, 12 MP 3000x4000 | 3000x4000 | 435,6 | 2770 / 3552 |

Tiempos de carga y primera llamada: carga de 1,32 s (original), 11,04 s (portable, 518x770) y 2,49 s (kernels, 518x770); primera llamada de 0,60 s (original), 0,89 s (portable) y 0,50 s (kernels). Preparación de `torch.compile`: 127 s en frío; construcción de ONNX + engine TensorRT: 285 s.

## Requisitos de hardware

- VRAM estimada: en fp16, alrededor de 2,3-3,0 GiB pico asignados según resolución (hasta 3,0 GiB en 12 MP con backend `kernels`); en fp32 original, unos 3,4 GiB pico a 994x1482.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), RTX 4090, A100, H100. Cualquier GPU con al menos 4-6 GiB de VRAM libre puede ejecutar el modelo en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 5060 Ti); con 6 GB es ajustado pero viable a resoluciones moderadas.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT (fp16). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de profundidad).
- Latencia: 172-458 ms por imagen según backend y resolución; throughput estimado de 2-6 imágenes por segundo en una RTX 5060 Ti 16 GB con backend `kernels`, dependiendo del tamaño de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/marigold (marigold-depth-v1-1) | Difusión (UNet SD2) | no disponible | imagen H x W >= 8 | OpenRAIL++-M | Hugging Face (card + pesos del autor) |
| prs-eth/marigold-depth-v1-0 | Difusión (UNet SD2) | no disponible | imagen arbitraria | OpenRAIL++-M | Hugging Face |
| Depth Anything V2 | Transformer (ViT) | no disponible en la información | imagen arbitraria | no disponible en la información | Hugging Face |
| ZoeDepth | Transformer | no disponible en la información | imagen arbitraria | no disponible en la información | Hugging Face |

La información proporcionada no incluye datos de precisión comparativos entre estos modelos, por lo que la comparación se limita a aspectos de arquitectura, licencia y disponibilidad. No se dispone de cifras de benchmarks de precisión para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la descarga desde `prs-eth/marigold-depth-v1-1` y de la verificación SHA-256; si el repositorio del autor cambia o desaparece, la reproducibilidad se ve afectada.
- La licencia OpenRAIL++-M permite uso comercial pero impone restricciones de uso que deben propagarse a los derivados; los términos de los datos de entrenamiento (LAION-5B, Hypersim, Virtual KITTI 2) no se verifican en la card.
- El modelo produce profundidad afín-invariante o escala-invariante en la mayoría de configuraciones; no garantiza metros absolutos salvo que se use un modelo métrico con intrínsecos correctos (esta variante no documenta ese modo).
- Riesgo de alucinación geométrica en regiones ambiguas (superficies reflectantes, texturas repetitivas, oclusiones), inherente a los modelos de difusión.
- No procesa lenguaje ni texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- El rendimiento en fp16 puede degradarse ligeramente frente a fp32; no se documentan métricas de precisión para cuantizaciones más agresivas (int8, int4).
- La latencia depende fuertemente del backend y de la resolución; el backend `portable` tiene una carga inicial de 11 s, lo que puede ser problemático en entornos serverless con arranques frecuentes.
- No se dispone de información sobre sesgos demográficos o geográficos del modelo; al entrenarse sobre Hypersim y Virtual KITTI 2 (entornos sintéticos), puede generalizar peor en escenas del mundo real muy distintas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/marigold
- Pesos del autor: https://huggingface.co/prs-eth/marigold-depth-v1-1
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Marigold: https://github.com/prs-eth/Marigold (commit `2bfbdea`)
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/marigold/card.toml
- Paper Marigold (arXiv 2312.02145): https://arxiv.org/abs/2312.02145
- Paper Marigold v1-1 (arXiv 2505.09358): https://arxiv.org/abs/2505.09358
- Evidencia de licencia: https://huggingface.co/prs-eth/marigold-depth-v1-1/blob/9571e7123e258cf052b4e54241f17971c290e9a8/README.md
