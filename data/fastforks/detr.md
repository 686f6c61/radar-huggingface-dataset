# fastforks/detr

## Resumen

DETR (Detection Transformer) es un modelo de detección de objetos end-to-end presentado por Carion et al. en 2020 desde Facebook AI Research. Sustituye los componentes clásicos de detección (anchors, NMS) por un transformer encoder-decoder de 6+6 capas que opera sobre 100 object queries y un backbone ResNet-50 o ResNet-101, produciendo cajas, etiquetas y puntuaciones directamente en una sola pasada. Este repositorio, publicado por el usuario `fastforks`, no aloja pesos propios: es una model card que referencia los pesos originales de los autores y los verifica mediante SHA-256.

La relevancia actual de esta ficha reside en el envoltorio `fastforks`, una implementación portable del modelo con kernels optimizados para CUDA que reporta aceleraciones de hasta 5,8x frente al código original en fp32 y reducciones de memoria de aproximadamente el 40 %. El modelo mantiene la precisión del original (mAP de caja 43,59 en COCO val2017 para ResNet-50, 44,04 para ResNet-101) y añade modos de ejecución portable y kernels, además de soporte para `torch.compile` y TensorRT.

El modelo está pensado para detección de objetos e instancias sobre imágenes RGB de resolución arbitraria (múltiplo de 32, mínimo 32x32), con licencia Apache-2.0 y uso comercial permitido según la evidencia recogida en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (6+6 capas) con backbone ResNet-50 o ResNet-101, 100 object queries, sin NMS |
| Parámetros totales | no disponible (no se especifica en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, múltiplo de 32 |
| Tipos de cuantización | fp32, fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos, uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en el repo, se descargan desde los enlaces de los autores |
| Backends | `portable`, `kernels` |
| Salidas | `boxes`, `scores`, `labels` (e máscaras de instancia según la card) |
| Pipeline | object-detection |
| Variantes | `detr-r50-coco@1`, `detr-r101-coco@1` |

## Arquitectura y entrenamiento

DETR combina un backbone convolucional ResNet-50 o ResNet-101 (inicializado desde torchvision con pesos de ImageNet-1k) con un transformer encoder-decoder de 6+6 capas. El decoder procesa 100 object queries aprendidas y produce directamente un conjunto fijo de predicciones (clase y caja normalizada), eliminando la necesidad de anchors y de supresión de no máximos (NMS). La función de pérdida es un matching bipartito húngaro entre predicciones y anotaciones reales. La salida del módulo portable incluye logits de clase y cajas normalizadas.

El entrenamiento se realizó sobre COCO 2017 (split de train, anotaciones de instancia) durante 500 épocas, con el backbone inicializado desde un modelo ImageNet-1k (ILSVRC 2012). No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión de 2020. La innovación técnica principal es la eliminación de componentes heurísticos (anchors, NMS) en favor de un pipeline end-to-end diferenciable, junto con la implementación `fastforks` que añade kernels CUDA optimizados y verificación de integridad de pesos por SHA-256.

## Capacidades

- Detección de objetos: produce cajas delimitadoras, etiquetas de clase COCO y puntuaciones para hasta 100 objetos por imagen.
- Segmentación de instancias: la card indica salida de máscaras de instancia, aunque el pipeline principal es object-detection.
- Procesamiento de imágenes RGB de resolución variable: cualquier H x W >= 32, con padding a múltiplo de 32; probado hasta 3000x4000 (12 MP).
- Ejecución en fp32 y fp16, con paridad numérica frente al código original (diferencia máxima <= 0,002 en CPU fp32).
- Backends `portable` y `kernels`, con aceleración de hasta 5,8x frente al original fp32.
- Compatibilidad con `torch.compile` y TensorRT (fp16), con tiempos de compilación y construcción de engine documentados.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Detección de objetos en imágenes de alta resolución: el modelo procesa entradas de hasta 12 MP (3000x4000) con un pico de memoria de 636 MiB en modo portable, adecuado para inspección de imágenes satelitales o fotografías de gran formato.
- Análisis de vídeo en tiempo casi real: con tiempos de 7,7-9,8 ms por frame a 480x640-1080x1920 en modo kernels sobre RTX 5060 Ti, puede integrarse en pipelines de vídeo a decenas de FPS.
- Sistemas de visión embebidos en producción: el modo portable reduce el pico de memoria a 218-280 MiB en 800x1344, lo que permite desplegarlo en GPUs de gama media junto con otros modelos.
- Preprocesado para pipelines de OCR o análisis documental: la detección de regiones de interés (objetos COCO) sirve como etapa previa para recortar y enviar zonas a modelos de texto.
- Automatización de inventario y logística: detección de productos o cajas en imágenes de almacén, con etiquetas COCO cuando las categorías coinciden o mediante fine-tuning sobre el checkpoint.
- Investigación y reproducción de resultados: el repositorio verifica pesos por SHA-256 y ofrece paridad numérica con el código original, útil para experimentos reproducibles de detección end-to-end.
- Despliegue con TensorRT en entornos de baja latencia: el modo TensorRT fp16 alcanza 4,40 ms para ResNet-50 y 6,60 ms para ResNet-101 a 800x1344, adecuado para aplicaciones de inspección industrial en tiempo real.

## Benchmarks y rendimiento

Precisión en COCO val2017 (cada 10ª imagen, mAP de caja, top 100 detecciones por imagen, pycocotools COCOeval):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `detr-r50-coco` | 43,59 | 43,53 | 43,59 | 43,56 | 43,62 |
| `detr-r101-coco` | 44,04 | 44,00 | 44,11 | 44,05 | 44,05 |

Velocidad y memoria a 800x1344 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|
| `detr-r101-coco` | 78,9 | 18,7 | 13,7 | 5,8x | 254 / 328 |
| `detr-r50-coco` | 55,5 | 12,4 | 9,93 | 5,6x | 218 / 272 |

Velocidad a resoluciones fijas (modo kernels, tiempo / memoria asignada / reservada en MiB):

| Modelo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|
| `detr-r101-coco` | 10,5 ms / 228 / 278 | 13,0 ms / 248 / 294 | 13,3 ms / 262 / 354 | 19,8 ms / 637 / 678 |
| `detr-r50-coco` | 7,7 ms / 191 / 240 | 8,9 ms / 211 / 256 | 9,8 ms / 225 / 316 | 16,7 ms / 600 / 640 |

`torch.compile` y TensorRT (800x1344):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| `detr-r101-coco` | 18,7 ms | 14,7 ms | 6,60 ms | 13,7 ms |
| `detr-r50-coco` | 12,4 ms | 9,27 ms | 4,40 ms | 9,93 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico de memoria asignada en modo kernels va de 191 MiB (480x640, ResNet-50) a 637 MiB (12 MP, ResNet-101); en modo portable, de 241 a 636 MiB.
- GPU recomendadas: los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120); el modelo cabe holgadamente en GPUs consumer de 8 GB o menos, dado el bajo consumo de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA con al menos 1-2 GB de VRAM libre; también se documenta ejecución en CPU en fp32 con paridad numérica.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios), `torch.compile` y TensorRT fp16; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: 7,7-19,8 ms por imagen en modo kernels según resolución; TensorRT fp16 alcanza 4,40 ms (ResNet-50) y 6,60 ms (ResNet-101) a 800x1344. El tiempo de carga es de 0,22-0,28 s en modo kernels y la primera llamada de 0,01-0,03 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | mAP COCO val2017 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DETR ResNet-50 (este repo) | no disponible | H x W >= 32, múltiplo de 32 | 43,59 | Apache-2.0 | Pesos en dl.fbaipublicfiles.com |
| DETR ResNet-101 (este repo) | no disponible | H x W >= 32, múltiplo de 32 | 44,04 | Apache-2.0 | Pesos en dl.fbaipublicfiles.com |
| Alternativas (DETR original, Deformable DETR, YOLO) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables (Deformable DETR, YOLOv8, RT-DETR) para establecer una comparativa cuantitativa fiable; los únicos datos verificables son los del propio repositorio frente al código original de Facebook.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la descarga y verificación de pesos depende de enlaces externos de los autores y de la integridad SHA-256.
- Modelo de 2020: no incorpora mejoras posteriores como Deformable DETR o RT-DETR, por lo que su precisión y velocidad quedan por debajo de detectores más modernos.
- Sin capacidades lingüísticas, de razonamiento, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Las etiquetas se limitan a las 80 clases de COCO; para otras categorías requiere fine-tuning.
- Riesgo de alucinación en el sentido de detecciones falsas positivas en escenas ambiguas, inherente a cualquier detector; la card no reporta análisis específico de sesgos.
- La card indica que las cadenas de licencia del código original se registran tal cual y que se trata de un paquete de uso de investigación; conviene revisar la licencia antes de usos distintos, aunque la evidencia apunta a Apache-2.0 con uso comercial permitido.
- Los benchmarks se realizaron en una única GPU (RTX 5060 Ti, sm_120) y con versiones concretas de torch y fastforks; el rendimiento puede variar en otro hardware.
- No se documentan sesgos demográficos ni de otro tipo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/detr
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original DETR: https://github.com/facebookresearch/detr (commit `29901c51d7fe`)
- Pesos ResNet-101: https://dl.fbaipublicfiles.com/detr/detr-r101-2c7b67e5.pth
- Pesos ResNet-50: https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://github.com/facebookresearch/detr/blob/29901c51d7fe8712168b8d0d64351170bc0f83e0/README.md
