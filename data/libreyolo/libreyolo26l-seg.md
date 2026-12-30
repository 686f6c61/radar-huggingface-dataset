# LibreYOLO/LibreYOLO26l-seg

## Resumen

LibreYOLO26l-seg es el modelo de segmentación de instancias de tamano grande (variante "l") de la familia LibreYOLO26, desarrollo abierto de la organización LibreYOLO. Resuelve el problema de la segmentación de instancias en tiempo real sobre las 80 clases de COCO, tomando imagenes de 640 x 640 pixeles y produciendo mascaras por objeto además de las cajas correspondientes. Se construye como un finetune del detector LibreYOLO26l sobre COCO train2017.

La relevancia practica reside en que ofrece una licencia Apache 2.0 sobre los pesos, sin las restricciones de uso comercial que históricamente han acompanado a configuraciones tempranas de otras familias YOLO, y con una arquitectura encadenada de entrenamiento sobre Objects365 v2 que le da una base de representación amplia antes del ajuste a COCO.

En cuanto a prestaciones, declara 47,99 de Mask mAP 50:95 en COCO val2017 con 33,13 millones de parámetros, 106,1 GFLOPs y 10,52 ms por imagen en una GPU T4, lo que lo sitúa en el rango de la segmentación de instancias de un solo paso en tiempo real para servidores de inferencia de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de detección y segmentación de una sola etapa tipo YOLO, backbone HGNetv2 (herencia de D-FINE), cabezal de segmentación de instancias |
| Parametros totales | 33,13 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (tarea de visión por computador; sin procesado de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (`LibreYOLO26l-seg.pt`, 133,6 MB, SHA-256 `0e8d1685bd43c9c431da8e688188f8ede2a45f83184c1e33f65f9500bbc03b57`) |
| Coste computacional | 106,1 GFLOPs |
| Resolucion de entrada | 640 x 640 |
| Clases | 80 clases de COCO |
| Libreria | libreyolo (desde la version 1.10.0) |

## Arquitectura y entrenamiento

El modelo es una red de segmentación de instancias de una sola etapa, con backbone HGNetv2 (el mismo tipo de backbone empleado por D-FINE) y un cabezal que produce simultáneamente detecciones y mascaras por instancia. No se dispone de la descripción completa de capas ni del detalle del cabezal en la documentación proporcionada.

La cadena de entrenamiento está documentada en cuatro fases: (1) el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE, `dfine_l_obj365.pth`, que a su vez partió de pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, lo que origina LibreYOLO26l-obj365; (3) se ajusta sobre COCO train2017, dando LibreYOLO26l (detector, 56,0 box mAP); y (4) se ajusta ese detector para segmentación de instancias sobre COCO train2017, generando este LibreYOLO26l-seg. El modelo base en Hugging Face es LibreYOLO/LibreYOLO26l con relación de finetune. No se indican en la información disponible datos sobre número de tokens equivalentes, aumentos de datos, funciones de pérdida ni uso de RLHF/DPO (no aplicable en visión).

## Capacidades

- Segmentación de instancias: genera mascaras por objeto además de cajas, para las 80 clases de COCO.
- Detección de objetos: al derivar de LibreYOLO26l, el tronco y el cabezal de detección están ajustados a la misma taxonomía de 80 clases.
- Inferencia en tiempo real: 10,52 ms por imagen en T4 con 640 x 640.
- Modelo de un solo paso, sin necesidad de propuestas de región ni postprocesado de dos etapas.
- Integración con la libreria `libreyolo` mediante la clase `LibreYOLO`, con descarga automática de pesos en el primer uso.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión-lenguaje ni audio: es exclusivamente un modelo de visión discriminativa.

## Casos de uso

- Seguridad vial y conteo de vehículos: el modelo separa instancias de coches, peatones y motocicletas con mascaras precisas, útil para analitica de trafico en directo con latencias de decenas de milisegundos por fotograma.
- Control de calidad en línea de producción: segmentar piezas y defectos sobre imagen de 640 x 640 para inspección automatica en cadena, aprovechando los 106,1 GFLOPs para despliegue en GPU de gama media.
- Automatizacion agricola: delimitación de plantas, frutos y malas hierbas por instancia en imagenes aéreas o de campo, con la ventaja de no requerir hardware de gama alta.
- Edicion de imagen y video con selección de objetos: las mascaras por instancia sirven de entrada para pipelines de recorte, retoque o eliminación de objetos.
- Robótica y manipulación: localizar y delimitar objetos concretos sobre la escena para planificación de agarre, usando la mascara como region de interés para algoritmos de pose.
- Analitica de retail y aforo: segmentar personas y productos en camaras de tienda a 640 x 640 para estimar ocupación y comportamiento sin infraestructura pesada.
- Etiquetado asistido en anotación de datos: pre-anotar mascaras sobre COCO-like antes de revisión humana, acelerando la construcción de nuevos datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor (campo `verified: false` en el model-index):

| Metrica | Dataset | Valor |
|---|---|---|
| Mask mAP 50:95 | COCO val2017 | 47,99 (48,0 redondeado) |

Comparativa de la familia LibreYOLO26 en segmentación (datos de la model card):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, AP por tamano de objeto, FPS en otras GPU o comparativas con modelos externos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,13 M de parámetros y pesos en `float32` (133,6 MB), la huella de pesos es baja y el consumo dominante sera la activación a 640 x 640. Una GPU con 4-8 GB de VRAM debería ser suficiente en la practica, pero es una estimación no corroborada por el autor.
- GPU de servidor: T4 sirve de referencia con 10,52 ms por imagen; A100, H100 y L4 mejoran el throughput proporcionalmente, aunque la documentación no publica esas cifras.
- GPU de consumo: por tamano de modelo (33,13 M de parámetros, 106,1 GFLOPs) es viable en RTX 4090, RTX 4080, RTX 3080 y similares; en GPUs de entrada será utilizable con latencia en decenas de milisegundos, sin datos oficiales.
- Despliegue: la via oficial es la libreria `libreyolo` (`pip install -U libreyolo`). No se documentan en la información disponible adaptadores para vLLM, llama.cpp, Ollama o TGI, ni exportaciones a ONNX, TensorRT o CoreML.
- Latencia: 10,52 ms por imagen en T4 a 640 x 640. Throughput en otras plataformas no disponible.
- Uso en CPU: no documentado.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Mask mAP 50:95 | Contexto/entrada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LibreYOLO26l-seg | 33,13 | 48,0 | 640 x 640 | Apache 2.0 | Hugging Face, libreria `libreyolo` |
| LibreYOLO26xl-seg | 57,46 | 49,5 | 640 x 640 | Apache 2.0 | Hugging Face, misma colección |
| LibreYOLO26m-seg | 13,41 | 45,4 | 640 x 640 | Apache 2.0 | Hugging Face, misma colección |
| Segment Anything (SAM) | no disponible en la informacion | No aplica (es promptable, sin mAP COCO comparable) | Resolucion variable, sin limite de clases fijo | No disponible en la informacion | No disponible en la informacion |

La comparativa con modelos fuera de la familia LibreYOLO no está respaldada por datos en la información proporcionada; no se aportan cifras de Mask R-CNN, YOLOv8-seg, YOLOv9-seg ni RT-DETR-seg que permitan una comparación rigurosa. Dentro de la propia familia, el modelo l equilibra precisión (48,0) frente al xl (49,5 con 73% más de parámetros) y al m (45,4 con menos de la mitad de parámetros).

## Limitaciones y advertencias

- El valor de Mask mAP está marcado como no verificado (`verified: false`) en el model-index: procede del autor y no de un benchmark independiente.
- El alcance se limita a las 80 clases de COCO; objetos fuera de la taxonomía no serán detectados ni segmentados.
- No hay datos sobre sesgos, robustez frente a dominios adversos, iluminación extrema, oclusión o resoluciones distintas de 640 x 640.
- Resolución de entrada fija de 640 x 640: no se documenta soporte multiescala para objetos muy pequenos o muy grandes.
- Riesgo de mascaras imprecisas en objetos amontonados o parcialmente ocluidos, inherente a los modelos de una sola etapa; no hay cifras de AP por tamano que permitan acotar el riesgo.
- Licencia Apache 2.0 sobre los pesos: permite uso comercial con atribución y cumplimiento de los términos; las piezas de terceros (backbone HGNetv2 de PaddleClas, checkpoint D-FINE sobre Objects365) están recogidas en el archivo NOTICE, que conviene revisar.
- El acceso al modelo requiere la libreria `libreyolo` 1.10.0 o superior; no se documentan formatos alternativos, lo que puede condicionar la integración en pipelines existentes.
- No se documentan capacidades de cuantización; el despliegue en hardware de muy bajos recursos no está respaldado por pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper / metodología: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (detector): https://huggingface.co/LibreYOLO/LibreYOLO26l
- Checkpoint heredado del backbone (D-FINE Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Licencia Apache 2.0: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg/blob/main/LICENSE
- Metodología de resultados: https://github.com/LibreYOLO/libreyolo26#results
