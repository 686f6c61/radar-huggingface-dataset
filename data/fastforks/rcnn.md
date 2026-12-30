# fastforks/rcnn

## Resumen

fastforks/rcnn es una ficha de empaquetado (no un modelo entrenado por fastforks) que distribuye las implementaciones de Mask R-CNN y Faster R-CNN del zoo de detectron2, con backbone ResNet-50 y FPN, entrenadas sobre COCO 2017. La librería fastforks actúa como envoltorio portable: el repositorio de Hugging Face no contiene pesos, sino metadatos y enlaces a los checkpoints originales publicados por el equipo de Facebook AI Research (detectron2), verificados mediante SHA-256.

El modelo resuelve detección de objetos e instancia de segmentación sobre una única imagen RGB de entrada, devolviendo cajas, etiquetas de clase, puntuaciones e máscaras de instancia. La variante `mask-rcnn-r50-fpn-3x-coco` añade la rama de máscaras; la variante `faster-rcnn-r50-fpn-3x-coco` solo devuelve cajas. Ambas fueron entrenadas con el calendario 3x sobre COCO 2017 train, con el backbone ResNet-50 inicializado desde el modelo ImageNet-1k de MSRA.

Es relevante porque demuestra una vía práctica de ejecutar arquitecturas R-CNN clásicas de detectron2 en tiempos de inferencia competitivos (hasta 3,7x más rápidas que la implementación original en fp32 en una RTX 5060 Ti) a través de dos backends (`portable` y `kernels`), sin necesidad de reentrenar. La licencia de los pesos es CC-BY-SA-3.0 y la del código de fastforks es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN / Faster R-CNN con backbone ResNet-50 + FPN (detectron2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | no aplica (modelo de vision, ventana de entrada H x W >= 32, padding a multiplo de 32) |
| Tipos de cuantizacion | no disponible (se documenta fp16 y fp32) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | CC-BY-SA-3.0 (pesos); Apache-2.0 (codigo de fastforks) |
| Formato de pesos | checkpoints originales de detectron2 (.pkl) referenciados por enlace, no alojados en el repositorio |

## Arquitectura y entrenamiento

Ambas variantes siguen el diseño estándar de detectron2: backbone ResNet-50 preentrenado en ImageNet-1k (MSRA), seguido de un Feature Pyramid Network (FPN), una Region Proposal Network (RPN) que genera propuestas y cabeceras ROIAlign con una rama de clasificación/regresión de cajas. La variante Mask R-CNN añade una rama paralela de segmentación por instancia que produce máscaras a la resolución de la entrada. El módulo portable expone únicamente backbone + FPN como pieza reutilizable.

El entrenamiento se realizó sobre COCO 2017 train con anotaciones de instancia, calendario 3x, según el model zoo de detectron2. No se documenta en la ficha información sobre RLHF/DPO ni sobre innovaciones adicionales más allá de la reimplementación portable y los kernels optimizados. La novedad técnica del proyecto fastforks es el envoltorio: dos backends (`portable` y `kernels`) que reproducen el pipeline RoIAlign/ROIHeads con kernels propios y verifican la integridad SHA-256 de los pesos antes de cargarlos.

## Capacidades

- Detección de objetos: devuelve cajas delimitadoras (`boxes`), puntuaciones (`scores`) y etiquetas (`labels`) para clases COCO.
- Segmentación de instancia: la variante Mask R-CNN devuelve máscaras (`masks`) a resolución de entrada.
- Una imagen RGB por inferencia; entradas H x W >= 32 con padding a múltiplo de 32.
- Dos backends de ejecución intercambiables: `portable` (PyTorch portable) y `kernels` (kernels CUDA optimizados de fastforks).
- Compatible con `torch.compile` y exportación a ONNX/TensorRT (documentado para backbone + FPN).
- No soporta tool calling, agentes, razonamiento multi-paso, visión-lenguaje ni audio; es un modelo puramente de visión por computador.

## Casos de uso

- Detección en pipelines de visión industrial: cajas y puntuaciones por imagen a ~11-24 ms según resolución en una RTX 5060 Ti, suficiente para inspección en línea con cámara continua.
- Segmentación de instancia en imágenes de satélite o aéreas: la variante Mask R-CNN produce máscaras a 3000x4000 con ~0,6 GiB de pico de memoria asignada, lo que permite trabajar con imágenes grandes sin recortar.
- Análisis de escenas para conducción asistida o robótica: cajas + máscaras por instancia con latencia baja en GPU consumer (11,1 ms en 800x1344 con backend `kernels`).
- Conteo y localización en inventario comercial o retail: detección de productos en estanterías con Faster R-CNN (sin rama de máscaras, menor coste).
- Anonimización o recorte automático de sujetos: usar las máscaras de instancia para recortar o pixelar personas y objetos en pipelines de preprocesado.
- Prototipado rápido de modelos de visión: usar el módulo `portable` como backbone + FPN reutilizable para tareas aguas abajo (clasificación, fine-tuning) sin partir del zoo original de detectron2.
- Validación de rendimiento en entornos sin servidor GPU de datacenter: despliegue en RTX 4090 / 5060 Ti o GPUs consumer con 8-16 GB mediante backend `portable` o `kernels`.

## Benchmarks y rendimiento

Precisión sobre COCO val2017 (cada décima imagen, COCOeval top 100):

| Variante | Metrica | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| mask-rcnn-r50-fpn-3x-coco | box mAP / mask mAP | 42,13 / 38,67 | 42,13 / 38,66 | 42,12 / 38,65 | 42,13 / 38,66 | 42,10 / 38,64 |
| faster-rcnn-r50-fpn-3x-coco | box mAP | 41,54 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

Velocidad y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 800x1344):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | Pico MiB (alloc / reserved) portable | Pico MiB kernels |
|---|---|---|---|---|---|---|---|
| faster-rcnn-r50-fpn-3x-coco | 83,6 ms | 41,4 ms | 22,0 ms | 11,1 ms | 3,7x (2,0x vs portable) | 331 / 382 | 281 / 342 |
| mask-rcnn-r50-fpn-3x-coco | 85,4 ms | 43,5 ms | 23,4 ms | 12,3 ms | 3,5x (1,9x vs portable) | 342 / 402 | 286 / 342 |

Rendimiento a tamaños fijos (portable / kernels, tiempo ms):

| Modelo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|
| faster-rcnn (portable) | 18,5 | 21,5 | 22,2 | 27,2 |
| faster-rcnn (kernels) | 16,1 | 18,7 | 18,4 | 24,6 |
| mask-rcnn (portable) | 18,1 | 23,1 | 25,1 | 27,1 |
| mask-rcnn (kernels) | 15,6 | 19,6 | 22,3 | 24,6 |

`torch.compile` y TensorRT: portable 22,0 ms → compile 18,9 ms → TensorRT (solo backbone + FPN) 5,35 ms → kernels 11,1 ms en Faster R-CNN a 800x1344. La preparación requiere 26 s de compilación en frío y 15,6 s de build ONNX + engine.

## Requisitos de hardware

- VRAM estimada: pico asignado de 281-607 MiB según backend y resolución; con reserva del allocator hasta ~736 MiB en 12 MP. Cabe en cualquier GPU consumer con >= 4 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (probado), RTX 4090, A100, H100. Las cifras documentadas se midieron en RTX 5060 Ti sm_120.
- Cabe en GPU consumer: sí, incluidas RTX 3060/4060/5060 y superiores.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernel-libs de fastforks), `torch.compile`, exportación ONNX + TensorRT, y el código original de detectron2 como referencia.
- Latencia y throughput: ~11-12 ms por imagen 800x1344 con backend `kernels`; ~24,6 ms en 12 MP; tiempos de carga 0,28-0,40 s y primera llamada 0,29-0,37 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rcnn (Mask/Faster R-CNN R50-FPN) | no disponible | HxW >= 32, padding 32; probado hasta 3000x4000 | box mAP 42,13 / mask 38,67 (mask-rcnn); box 41,54 (faster-rcnn) | CC-BY-SA-3.0 (pesos) + Apache-2.0 (codigo) | Hugging Face (tarjeta), pesos en dl.fbaipublicfiles.com |
| detectron2 Mask R-CNN R50-FPN 3x original | no disponible | misma configuracion | mismos pesos, misma precisión | CC-BY-SA-3.0 | github.com/facebookresearch/detectron2 |
| Faster R-CNN R50-FPN 3x (detectron2 original) | no disponible | misma configuracion | box mAP 41,54 | CC-BY-SA-3.0 | github.com/facebookresearch/detectron2 |
| Otros detectores modernos tipo YOLO/DETR | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene los pesos: fastforks los descarga desde los enlaces de Facebook AI y comprueba SHA-256. La disponibilidad depende de que esos enlaces sigan activos.
- Licencia CC-BY-SA-3.0 con cláusula share-alike: cualquier uso derivado de los pesos debe mantener la misma licencia. Las imágenes COCO tienen además sus propias licencias.
- La ficha original indica "research-use package; check them before any other use" sobre las cadenas de licencia del código original; conviene revisar antes de uso comercial.
- Modelo de visión cerrado a las 80 clases COCO; no detecta categorías fuera de ese conjunto sin reentrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos o cajas con confianza alta sobre objetos dudosos; no se documentan umbrales recomendados.
- Entrada de una única imagen RGB; no hay procesamiento de vídeo nativo, ni multi-imagen, ni prompts de texto.
- No hay información de sesgos ni de rendimiento por subgrupos demográficos o dominios; los datos de precisión son agregados sobre COCO val2017.
- El modo TensorRT documentado solo cubre backbone + FPN (5,35 ms); el pipeline completo no está validado en TensorRT según la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rcnn
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Detectron2 original: https://github.com/facebookresearch/detectron2 (commit 1e3e13b)
- Pesos Faster R-CNN R50-FPN 3x: https://dl.fbaipublicfiles.com/detectron2/COCO-Detection/faster_rcnn_R_50_FPN_3x/137849458/model_final_280758.pkl
- Pesos Mask R-CNN R50-FPN 3x: https://dl.fbaipublicfiles.com/detectron2/COCO-InstanceSegmentation/mask_rcnn_R_50_FPN_3x/137849600/model_final_f10217.pkl
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Model zoo de detectron2 (licencia): https://github.com/facebookresearch/detectron2/blob/1e3e13bbf607b54f62205c4c33922521822fb298/MODEL_ZOO.md
- Card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rcnn/card.toml
