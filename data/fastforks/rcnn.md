# fastforks/rcnn

## Resumen

fastforks/rcnn es un contenedor de modelos de detección e instancia-segmentación basados en las arquitecturas Mask R-CNN y Faster R-CNN de detectron2 (Meta AI / Facebook Research), con backbone ResNet-50 + FPN y cabezas RPN y ROIAlign. El repositorio no aloja pesos propios: actúa como ficha de modelo y mecanismo de verificación, descargando los checkpoints originales del autor desde los enlaces de detectron2 y validándolos contra hashes SHA-256 registrados. Está pensado para su uso a través de la librería `fastforks`, que ofrece backends `portable` y `kernels` sobre PyTorch y CUDA.

El modelo resuelve tareas clásicas de visión por computador: detección de objetos (cajas, etiquetas y puntuaciones) e instancia-segmentación (máscaras por instancia) sobre una única imagen RGB de entrada. La relevancia actual reside en que permite ejecutar estos detectores consolidados con una aceleración sustancial respecto al código original (hasta 2,1x en latencia y reducción de memoria pico) en GPUs consumer modernas, manteniendo la precisión del checkpoint original de COCO.

Se ofrecen dos variantes: `faster-rcnn-r50-fpn-3x-coco@1` (solo detección) y `mask-rcnn-r50-fpn-3x-coco@1` (detección + máscaras). Ambas usan el schedule 3x sobre COCO 2017 y admiten entradas de cualquier tamaño H x W ≥ 32, con relleno a múltiplo de 32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mask R-CNN / Faster R-CNN (detectron2), backbone ResNet-50 + FPN, RPN + ROIAlign box head (+ mask head) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier H x W ≥ 32) |
| Tipos de cuantización | fp32 (original), fp16 (portable/kernels); TensorRT fp16 documentado |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | cc-by-sa-3.0 (pesos del model zoo de detectron2); código Apache-2.0 |
| Formato de pesos | `.pkl` (checkpoints originales de detectron2, descargados de los enlaces del autor) |

## Arquitectura y entrenamiento

Se trata de dos detectores de dos etapas de la familia R-CNN. El backbone es una ResNet-50 inicializada desde el modelo ImageNet-1k de MSRA, seguida de una Feature Pyramid Network (FPN). Sobre las pirámides de características opera una Region Proposal Network (RPN) que genera propuestas, y una cabeza de cajas basada en ROIAlign que refina cajas y clasifica. En la variante Mask R-CNN se añade una cabeza de máscaras que produce una segmentación por instancia. El módulo `portable` de fastforks encapsula backbone + FPN como componente reutilizable.

El entrenamiento se realizó sobre COCO 2017 (split de train con anotaciones de instancia) con el schedule 3x, que corresponde a los checkpoints publicados en el model zoo de detectron2. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de alineación, al no tratarse de un modelo generativo de lenguaje. La innovación técnica destacable en este contenedor es la doble implementación de inferencia: backend `portable` (PyTorch, fp16) y backend `kernels` (kernels CUDA específicos), con soporte adicional de `torch.compile` y TensorRT para el backbone + FPN.

## Capacidades

- Detección de objetos: devuelve cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Instancia-segmentación: la variante Mask R-CNN devuelve además máscaras por instancia a la resolución de entrada.
- Entrada de imagen única en RGB, con cualquier tamaño H x W ≥ 32 (padded a múltiplo de 32); probado hasta 3000x4000.
- Salidas estructuradas: `boxes`, `scores`, `labels`, `masks`.
- Backends de ejecución: `portable` y `kernels`, con aceleración vía `torch.compile` y TensorRT (backbone + FPN).
- Verificación de integridad de pesos mediante SHA-256 registrado en la ficha.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Detección de objetos en tiempo casi real sobre vídeo o streaming: con latencias de ~16-25 ms por frame a resoluciones de 480x640 a 1080x1920 en el backend `kernels`, es adecuado para pipelines de vigilancia, conteo de personas o control de aforo en GPU consumer.
- Segmentación de instancias en imágenes de alta resolución: la variante Mask R-CNN procesa imágenes de hasta 12 MP (3000x4000) con ~0,6 GiB de memoria pico, útil para inspección industrial, análisis de satélite o imágenes médicas de gran tamaño.
- Preprocesado para pipelines de visión downstream: las cajas y máscaras generadas pueden alimentar etapas de OCR, reconocimiento de acciones o clasificación fina en sistemas de análisis documental y automatización.
- Anotación asistida y etiquetado semi-automático: el modelo puede generar propuestas de cajas y máscaras sobre grandes lotes de imágenes para revisión humana, reduciendo el coste de creación de datasets.
- Robótica y manipulación: la detección de objetos con cajas y puntuaciones permite a un brazo robótico localizar y agarrar objetos; la baja latencia del backend `kernels` facilita el control en bucle cerrado.
- Despliegue en edge con GPUs de consumo: al requerir ~350-600 MiB de memoria pico en fp16, cabe en tarjetas como la RTX 5060 Ti 16 GB y en GPUs de gama media, permitiendo inferencia local sin infraestructura de datacenter.
- Análisis de imágenes médicas o de microscopía: la segmentación por instancia a alta resolución es aplicable a conteo de células o detección de lesiones, siempre que se valide el dominio (entrenado en COCO).

## Benchmarks y rendimiento

Precisión sobre COCO val2017 (cada 10ª imagen, COCOeval top-100):

| Variante | Métrica | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| mask-rcnn-r50-fpn-3x-coco | box mAP / mask mAP | 42,13 / 38,67 | 42,13 / 38,66 | 42,12 / 38,65 | 42,13 / 38,66 | 42,10 / 38,64 |
| faster-rcnn-r50-fpn-3x-coco | box mAP | 41,54 | 41,44 | no disponible | no disponible | no disponible |

Latencia y memoria (entrada 800x1344, RTX 5060 Ti 16 GB, sm_120):

| Modelo | original fp32 | original | portable | kernels | Aceleración kernels vs original | Memoria pico (MiB, alloc/reserved) portable |
|---|---|---|---|---|---|---|
| faster-rcnn-r50-fpn-3x-coco | 83,6 ms | 41,4 ms | 22,8 ms | 19,5 ms | 2,1x | 390 / 490 |
| mask-rcnn-r50-fpn-3x-coco | 85,4 ms | 43,5 ms | 24,6 ms | 21,0 ms | 2,1x | 352 / 440 |

Latencia a tamaños fijos (portable / kernels):

| Modelo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| faster-rcnn-r50-fpn-3x-coco | 18,5 / 16,1 ms | 21,5 / 18,7 ms | 22,2 / 18,4 ms | 27,2 / 24,6 ms |
| mask-rcnn-r50-fpn-3x-coco | 18,1 / 15,6 ms | 23,1 / 19,6 ms | 25,1 / 22,3 ms | 27,1 / 24,6 ms |

`torch.compile` y TensorRT (800x1344): `faster-rcnn` portable 22,8 ms, compile 18,9 ms, TensorRT 5,35 ms (solo backbone + FPN); `mask-rcnn` portable 24,6 ms, compile 21,5 ms, TensorRT 5,34 ms (solo backbone + FPN).

## Requisitos de hardware

- VRAM estimada: ~350-600 MiB de memoria pico asignada en fp16 para entradas de 480x640 a 12 MP; reservada hasta ~736 MiB en 12 MP.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16; los benchmarks se realizaron en RTX 5060 Ti 16 GB (sm_120). A100/H100 no son necesarias por el reducido consumo.
- Cabe en GPUs consumer: sí, en tarjetas con ≥1 GB de VRAM efectiva (RTX 3060, RTX 4060, RTX 5060 Ti, etc.).
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile` y TensorRT para el backbone + FPN; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector visual).
- Latencia: 15,6-27,2 ms por imagen según resolución y backend; throughput no documentado explícitamente, pero la latencia por frame permite decenas de FPS en GPUs consumer.
- Arranque: carga en 0,14-1,50 s según backend; primera llamada entre 0,04 y 0,84 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Precisión COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastforks/rcnn (mask/faster R50-FPN 3x) | Mask/Faster R-CNN + ResNet-50 FPN | no disponible | imagen HxW ≥ 32 | box 42,13 / mask 38,67 mAP | cc-by-sa-3.0 | Hugging Face (ficha, pesos vía detectron2) |
| detectron2 model zoo (original) | Mask/Faster R-CNN + ResNet-50 FPN | no disponible | imagen HxW ≥ 32 | idéntica al checkpoint | cc-by-sa-3.0 | GitHub / fbaipublicfiles |
| Otros detectores de una etapa (p. ej. YOLO) | CNN de una etapa | no disponible | imagen fija | no disponible en esta ficha | variable | múltiples |

No se dispone en la información proporcionada de datos comparativos con alternativas de una etapa ni de otros tamaños de backbone; los datos de precisión del original y de fastforks son equivalentes al compartir checkpoint.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente sobre COCO 2017: las 80 clases de COCO limitan su uso a dominios cubiertos; el rendimiento cae en categorías fuera de distribución.
- Riesgo de falsos positivos y negativos en objetos pequeños, ocluidos o con apariencia atípica; la precisión reportada (mAP ~42 box) es moderada en términos absolutos.
- No es un modelo generativo: no produce texto, no razona y no soporta instrucciones en lenguaje natural.
- Licencia cc-by-sa-3.0 (share-alike) sobre los pesos: el uso comercial está permitido, pero las obras derivadas deben compartirse bajo la misma licencia; las imágenes de COCO tienen sus propias licencias.
- El repositorio no aloja pesos: requiere descarga desde los enlaces del autor y verificación SHA-256; sin conexión a esos enlaces el modelo no es utilizable.
- Los benchmarks de latencia se realizaron en una única GPU (RTX 5060 Ti, sm_120); el rendimiento en otras arquitecturas puede variar.
- TensorRT solo cubre backbone + FPN, no el pipeline completo de detección.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de COCO val2017.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rcnn
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original detectron2: https://github.com/facebookresearch/detectron2 (commit `1e3e13b`)
- Model zoo de detectron2 (licencias): https://github.com/facebookresearch/detectron2/blob/1e3e13bbf607b54f62205c4c33922521822fb298/MODEL_ZOO.md
- Pesos Faster R-CNN R50-FPN 3x: https://dl.fbaipublicfiles.com/detectron2/COCO-Detection/faster_rcnn_R_50_FPN_3x/137849458/model_final_280758.pkl
- Pesos Mask R-CNN R50-FPN 3x: https://dl.fbaipublicfiles.com/detectron2/COCO-InstanceSegmentation/mask_rcnn_R_50_FPN_3x/137849600/model_final_f10217.pkl
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rcnn/card.toml
