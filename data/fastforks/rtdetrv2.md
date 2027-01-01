# fastforks/rtdetrv2

## Resumen

RT-DETRv2 es un detector de objetos en tiempo real de extremo a extremo desarrollado por Baidu (Lv et al., 2024). A diferencia de los detectores basados en DETR clásicos, elimina la necesidad de NMS (supresión no máxima) mediante un decodificador de atención deformable sobre 300 consultas seleccionadas. El modelo emplea un backbone ResNet-vd y un codificador híbrido que combina una capa de atención con una pirámide de características CSP-RepVGG.

La ficha corresponde al repositorio `fastforks/rtdetrv2`, que actúa exclusivamente como model card: no aloja los pesos, sino que documenta cómo el framework `fastforks` descarga los pesos originales de los autores y los verifica mediante SHA-256. Se ofrecen cinco variantes (S, M, M*, L y X) con backbones ResNet-18vd, ResNet-34vd, ResNet-50vd-M y ResNet-101vd, todas entrenadas sobre COCO 2017 con inicialización ImageNet-1k.

El modelo es relevante para despliegues de detección en producción que requieran baja latencia y ausencia de postprocesado NMS, con soporte para resoluciones de entrada arbitrarias (múltiplos de 32) y backend acelerado mediante kernels CUDA personalizados (`kernels`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DETR-like) con backbone ResNet-vd, codificador híbrido (atención + CSP-RepVGG FPN) y decodificador de atención deformable |
| Parametros totales | No disponible (depende de la variante: S con R18vd, M con R34vd, M* con R50vd-M, L con R50vd, X con R101vd; cifras exactas no publicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen arbitraria H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | No disponible (se menciona fp16 en pruebas; no se detallan esquemas de cuantización) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código Apache-2.0; pesos sin licencia separada declarada ("Apache-2.0 assumed from code" según el autor del repo). Licencia raíz: "other / see-model-card" |
| Formato de pesos | `.pth` (PyTorch) descargados desde enlaces de los autores; el repo no aloja pesos |

## Arquitectura y entrenamiento

RT-DETRv2 sigue el paradigma DETR (DEtection TRansformer) pero optimizado para inferencia en tiempo real. El backbone es una ResNet-vd (variante con convoluciones deformables en las etapas finales) preentrenada en ImageNet-1k (ILSVRC 2012) mediante PaddleClas. Sobre él se construye un codificador híbrido que combina una única capa de auto-atención con una pirámide de características CSP-RepVGG, reduciendo el coste computacional frente a los codificadores transformer completos. El decodificador emplea atención deformable sobre 300 consultas seleccionadas y produce directamente cajas, puntuaciones y etiquetas sin necesidad de NMS posterior.

El entrenamiento se realizó sobre COCO 2017 (split de entrenamiento, anotaciones de instancia). Según la model card, las variantes se entrenaron entre 72 y 84 épocas (con variantes de 6x, 7x y 120 épocas según el modelo). No se especifica en la información disponible si se empleó RLHF/DPO (no aplica en detección) ni el número exacto de tokens o imágenes procesadas. La innovación técnica principal es la eliminación de NMS y la selección de consultas iniciales, junto con los kernels CUDA personalizados del backend `kernels` que aceleran la inferencia entre 6,2x y 8,2x respecto al código original en fp32.

## Capacidades

- Detección de objetos en imágenes RGB con salida de cajas, etiquetas de clase (80 clases COCO) y puntuaciones de confianza.
- Segmentación de instancias (según los tags del repositorio: `instance-segmentation`; la model card describe la salida como "boxes, class labels, scores and instance masks").
- Inferencia de extremo a extremo sin NMS, con 300 consultas seleccionadas por imagen.
- Soporte de resolución de entrada arbitraria: cualquier H x W >= 32, con padding a múltiplo de 32 (probado hasta 3000x4000 con 0,5-0,6 GiB de memoria pico asignada en fp16).
- Dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a TensorRT (fp16).
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- **Vigilancia y videovigilancia en tiempo real**: el modelo procesa imágenes 800x1344 en 2,1-5,6 ms con el backend `kernels`, lo que permite análisis de flujos de vídeo a alta tasa de fotogramas en GPUs de gama media.
- **Detección en imágenes de alta resolución**: al soportar entradas de hasta 3000x4000 sin reescalado obligatorio y con bajo consumo de memoria (0,5-0,6 GiB pico en fp16), es adecuado para inspección industrial, teledetección o análisis de documentos donde los objetos son pequeños.
- **Integración en pipelines de visión en producción sin NMS**: la naturaleza end-to-end elimina el postprocesado NMS, simplifica el pipeline y reduce la latencia total, facilitando el despliegue en entornos con requisitos estrictos de latencia.
- **Inspección industrial automatizada**: con la variante X (ResNet-101vd) y TensorRT fp16 (3,32 ms a 800x1344), puede ejecutarse en líneas de fabricación para detección de defectos aérea con alta cadencia.
- **Análisis de imágenes médicas o microscopía**: la resolución arbitraria y la salida de máscaras de instancia permiten segmentar células u objetos en imágenes de gran tamaño.
- **Sistemas embebidos o edge con GPU NVIDIA**: la variante S (ResNet-18vd) consume 114-146 MiB en backend portable a 800x1344, cabiendo en GPUs consumer como la RTX 5060 Ti 16 GB (ya probada por el autor) o GPUs de menor VRAM.
- **Aplicaciones de robótica y conducción autónoma**: la inferencia determinista sin NMS y la tasa de 6,2x-8,2x de aceleración con kernels facilitan el cumplimiento de presupuestos de tiempo real en percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP COCO, etc.) en la información disponible. La model card proporciona únicamente datos de latencia, consumo de memoria y tiempos de arranque:

| Variante | Entrada | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | TensorRT fp16 (ms) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| rtdetrv2-l-coco | 800x1344 | 30,3 | 12,1 | 3,70 | 3,32 | 158 / 180 |
| rtdetrv2-m-coco | 800x1344 | 17,1 | 9,56 | 2,75 | 2,42 | 136 / 170 |
| rtdetrv2-ms-coco | 800x1344 | 24,7 | 9,27 | 2,92 | 2,62 | 147 / 182 |
| rtdetrv2-s-coco | 800x1344 | 14,1 | 7,66 | 2,13 | 1,81 | 114 / 146 |
| rtdetrv2-x-coco | 800x1344 | 36,3 | 14,4 | 5,64 | no disponible | 234 / 258 |

Aceleración de `kernels` frente a `portable`: 3,3x (L), 3,5x (M), 3,2x (M*), 3,6x (S), 2,6x (X). Frente al original fp32: 8,2x, 6,2x, 7,7x, 6,6x y 6,4x respectivamente. Los tiempos de compilación fría de `torch.compile` oscilan entre 28,3 y 41,6 s, y la construcción del engine TensorRT entre 42,2 y 48,3 s.

## Requisitos de hardware

- **VRAM estimada**: entre 114 y 258 MiB en backend portable (800x1344) según variante; 118-320 MiB con kernels. En entradas 3000x4000 la memoria pico asignada fue de 0,5-0,6 GiB.
- **GPU probadas por el autor**: RTX 5060 Ti 16 GB (referencia de las pruebas de memoria y latencia).
- **GPU recomendadas**: cualquier GPU NVIDIA con soporte CUDA; las variantes S y M caben holgadamente en GPUs consumer (RTX 3060, RTX 4060, RTX 5060 Ti). Las variantes L y X se benefician de TensorRT para maximizar throughput.
- **Cabe en GPU consumer**: sí, todas las variantes, incluso en tarjetas de 4-8 GB de VRAM.
- **Opciones de despliegue**: PyTorch nativo (backend `portable`), kernels CUDA personalizados (`kernels`), `torch.compile`, exportación ONNX y TensorRT fp16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- **Latencia y throughput**: 1,81 ms (S, TensorRT fp16) a 5,64 ms (X, kernels) por imagen 800x1344; throughput no publicado explícitamente, aproximadamente 177-552 imágenes/segundo por GPU en las condiciones probadas.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Salida sin NMS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-DETRv2 (este repo) | DETR en tiempo real | ResNet-18/34/50/101vd | Sí | Apache-2.0 (código); pesos sin licencia declarada | Repo fastforks (pesos externos) |
| RT-DETR original (Baidu) | DETR en tiempo real | ResNet-vd / HGNetv2 | Sí | Apache-2.0 (código) | GitHub lyuwenyu/RT-DETR |
| YOLOv8 / YOLOv11 (Ultralytics) | Detector one-stage | CSPDarknet / C2f | No (requiere NMS) | AGPL-3.0 (Ultralytics) | Ultralytics + HF |
| DETR (Facebook) | DETR clásico | ResNet-50 | Sí | Apache-2.0 | HF facebook/detr-resnet-50 |

No se dispone de datos de precisión (mAP) para comparar objetivamente con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Licencia de los pesos**: el autor del repo asume Apache-2.0 a partir de la licencia del código original, pero los autores no declaran una licencia separada para los pesos. Antes de uso comercial conviene verificar directamente el repositorio original.
- **Sesgos**: no hay información sobre sesgos demográficos o de dominio; el modelo se entrenó únicamente con las 80 clases de COCO 2017, lo que limita su aplicación a categorías fuera de ese conjunto.
- **Alucinación / falsos positivos**: como todo detector DETR con 300 consultas fijas, puede generar detecciones espurias en escenas con objetos fuera de dominio o baja confianza; se recomienda umbral de puntuación y validación por lote.
- **Dominio limitado**: no cubre clases personalizadas sin reentrenamiento; no es un modelo fundacional de visión con capacidades abiertas (no responde a texto ni prompts).
- **Idioma**: no aplica (modelo de visión), pero no soporta OCR ni descripción textual.
- **Caveats de producción**: la primera llamada con `portable` es más lenta (0,33-0,53 s) que en `kernels` (0,17-0,29 s); la compilación con `torch.compile` o la construcción de engine TensorRT requiere 28-48 s y debe hacerse fuera de la ruta crítica. El repo no aloja los pesos, por lo que la descarga depende de los enlaces externos de GitHub (lyuwenyu/storage) y su disponibilidad.
- **Resolución**: entradas demasiado pequeñas (<32 píxeles) no están soportadas; el padding a múltiplo de 32 añade coste computacional en resoluciones no alineadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/rtdetrv2
- Código del framework fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original RT-DETR (Baidu): https://github.com/lyuwenyu/RT-DETR (commit `df2a96c8c3a0`)
- Licencia del código original: https://github.com/lyuwenyu/RT-DETR/blob/df2a96c8c3a098567a1149bf0248da6efe6d495d/LICENSE
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rtdetrv2/card.toml
- Pesos variante L: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_6x_coco_ema.pth
- Pesos variante M: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r34vd_120e_coco_ema.pth
- Pesos variante M*: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_m_7x_coco_ema.pth
- Pesos variante S: https://github.com/lyuwenyu/storage/releases/download/v0.2/rtdetrv2_r18vd_120e_coco_rerun_48.1.pth
- Pesos variante X: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r101vd_6x_coco_from_paddle.pth
