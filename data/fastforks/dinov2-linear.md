# fastforks/dinov2-linear

## Resumen

DINOv2 linear (fastforks) es un paquete de segmentacion semantica que combina el backbone ViT auto-supervisado DINOv2 con una sonda lineal (linear probe) de ADE20K. El modelo original lo desarrolla Meta AI (Oquab et al., 2023), mientras que el repositorio `fastforks/dinov2-linear` lo empaqueta para su ejecucion optimizada en CUDA/PyTorch mediante la libreria fastforks. El repositorio no aloja pesos: descarga los archivos oficiales de Meta y los valida con hashes SHA-256.

El pipeline resuelve segmentacion semantica en 150 clases de ADE20K: una imagen RGB entra y se obtiene una etiqueta de clase por pixel (o logits si se solicita). Es relevante porque ofrece tres variantes de backbone (ViT-S/14, ViT-B/14 y ViT-L/14) con decodificacion de ventana deslizante, soporte de entradas arbitrarias y kernels optimizados que aceleran la inferencia entre 1,9x y 2,6x frente al codigo original, con reduccion de memoria de hasta 3x.

Las variantes se distribuyen bajo Apache-2.0, son de uso estable y estan pensadas para cargas de trabajo de segmentacion en produccion sobre GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) auto-supervisado DINOv2 con cabeza linear probe (batch norm + clasificador 1x1) sobre los patch tokens del ultimo bloque |
| Parametros totales | No disponibles explicitamente en la informacion; variantes ViT-S/14, ViT-B/14 y ViT-L/14 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (vision); admite entradas de cualquier H x W >= 1 con redimensionado o padding interno |
| Tipos de cuantizacion | No disponible; se reportan ejecuciones en fp32 original y fp16 en portable/kernels/TensorRT |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y pesos de las tres variantes, uso comercial permitido) |
| Formato de pesos | No disponible (el repositorio no aloja pesos; se descargan archivos `.pth` de Meta en tiempo de ejecucion) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de DINOv2: un backbone ViT entrenado de forma auto-supervisada sobre el conjunto LVD-142M (imagenes web curadas, no publicadas) y, encima, una sonda lineal especifica para ADE20K (SceneParsing, 150 clases) tal y como la publican los autores. La sonda consiste en una capa de normalizacion por lotes y un clasificador 1x1 aplicado a los patch tokens del ultimo bloque. La inferencia se realiza con ventana deslizante (sliding-window) para segmentar imagenes de resolucion arbitraria y produce logits por pixel.

El paquete fastforks no reentrena: carga los pesos oficiales de Meta y los verifica contra el SHA-256 indicado en la model card. Ofrece dos backends (`portable` y `kernels`) orientados a CUDA, y soporta ejecucion con `torch.compile` y exportacion a ONNX/TensorRT. Los pesos de backbone y cabeza estan bajo Apache-2.0 en las tres variantes.

## Capacidades

- Segmentacion semantica de imagenes RGB con etiquetas por pixel en 150 clases de ADE20K.
- Produccion de logits por pixel (`logits=True`) para post-procesado personalizado.
- Resolucion de entrada arbitraria (H x W >= 1), con redimensionado o padding interno.
- Inferencia con ventana deslizante para imagenes de alta resolucion (probado hasta 3000x4000).
- Backends `portable` y `kernels` con aceleracion CUDA.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para despliegue.
- No se reportan capacidades de texto, tool calling, agentes, vision-language ni audio.

## Casos de uso

- Segmentacion de imagenes de alta resolucion en produccion: el modelo admite entradas arbitrarias y ha sido probado a 3000x4000 con picos de 7,2-7,7 GiB en fp16, adecuado para imagenes satelitales o medicas de gran tamano.
- Pre-procesado en pipelines de vision por computador: generar mascaras semanticas por pixel como entrada a modelos posteriores de deteccion o segmentacion de instancias.
- Clasificacion autonoma de escenas: con 150 clases de ADE20K se puede etiquetar escenas urbanas o de interior en aplicaciones de analisis de espacios.
- Procesamiento por lotes de galerias: con tiempo de 6,2-52,5 ms por imagen segun variante y resolucion, es adecuado para procesar miles de imagenes en pipelines offline.
- Despliegue en servidores con GPU unica: la variante ViT-S ocupa 479-556 MiB en kernels a 1024x2048, compatible con servidores modestos y con GPUs de consumo.
- Monitorizacion o analisis en near real-time: la variante ViT-S con kernels tarda 9,9 ms a 1080x1920, suficiente para procesamiento en streaming de video con margen.
- Investigacion sobre backbones DINOv2: usar la sonda lineal como referencia de rendimiento sobre ADE20K para comparar tecnicas de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mIoU, MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos proporcionados son de velocidad y memoria en inferencia, sobre entrada sintetica 1024x2048:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs portable | Pico miB (kernels, alloc/reserv) |
|---|---|---|---|---|---|
| dinov2-s-linear-ade20k | 55,8 | 17,4 | 9,49 | 1,8x | 488 / 556 |
| dinov2-b-linear-ade20k | 115 | 32,5 | 18,2 | 1,8x | 608 / 722 |
| dinov2-l-linear-ade20k | 332 | 83,7 | 49,1 | 1,7x | 1026 / 1122 |

Otros datos relevantes de la model card:

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 |
|---|---|---|---|---|---|
| dinov2-s | kernels | 6,2 ms / 342 / 424 | 9,3 ms / 463 / 550 | 9,9 ms / 476 / 582 | 66,8 ms (portable) / 2128 / 2374 |
| dinov2-b | kernels | 12,0 ms / 471 / 628 | 18,1 ms / 590 / 780 | 18,6 ms / 603 / 834 | 17,4 ms / 628 / 940 |
| dinov2-l | kernels | 32,0 ms / 880 / 1054 | 49,0 ms / 998 / 1214 | 49,8 ms / 1011 / 1230 | 37,4 ms / 1036 / 1284 |

Los valores miB indican memoria asignada / reservada.

## Requisitos de hardware

- VRAM estimada: 479-556 MiB (ViT-S, kernels, 1024x2048); 602-722 MiB (ViT-B); 1018-1122 MiB (ViT-L). A 3000x4000 el pico llega a 7,2-7,7 GiB en fp16.
- GPU probada: RTX 5060 Ti 16 GB. No se reportan pruebas en A100/H100 ni en GPU de menor VRAM.
- Cabe en GPU de consumo: al menos la ViT-S y ViT-B con resoluciones moderadas (512x512) y, segun la model card, las tres variantes a 1024x2048 por debajo de 1,2 GiB.
- Despliegue: libreria fastforks (backends `portable` y `kernels`), `torch.compile` y TensorRT fp16 (con compilacion ONNX + engine de 36-44 s).
- Latencia: primera llamada de 0,04-0,15 s segun variante y backend; carga/modelo de 0,16-0,38 s en portable/kernels frente a 4,02-12,01 s en el codigo original.
- Throughput: no disponible; solo se reporta tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dinov2-linear | DINOv2 + linear probe ADE20K | ViT-S/14, ViT-B/14, ViT-L/14 | Arbitraria H x W >= 1 | Apache-2.0 | Repositorio de model card; pesos en dl.fbaipublicfiles.com |
| DINOv2 original (facebookresearch/dinov2) | Backbone ViT auto-supervisado | ViT-S/B/L/14 | Arbitraria | Apache-2.0 (segun la evidencia enlazada) | GitHub y pesos oficiales |
| Otros segmentadores ADE20K (Mask2Former, SegFormer) | Transformers de segmentacion | No disponible en la informacion | Fija o multiplo de 32 | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos de precision (mIoU) en la informacion proporcionada; la comparativa se limita a arquitectura, licencia y formato de disponibilidad.

## Limitaciones y advertencias

- El modelo esta disenado solo para segmentacion semantica en las 150 clases de ADE20K; no cubre clases fuera de ese conjunto.
- Riesgo de alucinacion: no aplica de forma directa (no es un modelo generativo de texto), pero si pueden producirse etiquetas erroneas en regiones fuera de distribucion.
- Sesgos: no disponibles en la informacion, aunque se entrenp sobre LVD-142M y ADE20K, por lo que se heredan los sesgos de esos dataset.
- La sonda lineal es ua head especifica de ADE20K; el rendimiento en otros dominios (medico, satelital, etc.) no esta cuantificado.
- Restricciones de licencia: la model card indica que hay cadenas de texto del codigo original registradas como "research-use package" y recomienda revisarlas antes de cualquier uso; a pesar de la licencia Apache-2.0 de los pesos y del codigo, conviene verificar la evidencia enlazada.
- El repositorio no aloja pesos: la ejecucion depende de la descarga desde dl.fbaipublicfiles.com y de la verificacion de hashes; fallara si esa fuente no es accesible.
- No se reportan pruebas en GPU A100/H100 ni habitos de latencia para resoluciones intermedias distintas de las listadas.
- La model card no detalla cuantizaciones (INT8, INT4) ni formato GGUF; solo fp32/fp16.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-linear
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original DINOv2 (commit 7764ea0f912a): https://github.com/facebookresearch/dinov2
- Evidencia de licencia (README): https://github.com/facebookresearch/dinov2/blob/7764ea0f912e53c92e82eb78a2a1631e92725fc8/README.md#L660
- Pesos ViT-B/14 (backbone): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth
- Pesos ViT-B/14 (head ADE20K): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_ade20k_linear_head.pth
- Pesos ViT-L/14 (backbone): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Pesos ViT-L/14 (head ADE20K): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_ade20k_linear_head.pth
- Pesos ViT-S/14 (backbone): https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_pretrain.pth
- Pesos ViT-S/14 (head ADE20K): https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_ade20k_linear_head.pth
- card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/dinov2_linear/card.toml
