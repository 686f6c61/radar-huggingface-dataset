# ArgoSA/D-FINE-seg-instance-segmentation

## Resumen

D-FINE-seg es un framework de segmentacion de instancias en tiempo real desarrollado por ArgoSA (ArgoAI), con pesos preentrenados sobre COCO en cinco tamanos (N, S, M, L y X) que cubren desde 4,2 hasta 64,6 millones de parametros. Se presenta explicitamente como una alternativa con licencia Apache-2.0 a los modelos de segmentacion de Ultralytics YOLO, un punto relevante para equipos que necesitan uso comercial sin las restricciones de la licencia AGPL de Ultralytics.

El modelo se basa en la familia D-FINE de detectores con arquitectura DETR, a la que anade una rama de segmentacion para producir simultaneamente cajas delimitadoras y mascaras de instancia para las 80 clases de COCO. Su propuesta tecnica combina un diseno de transformer de deteccion (DETR) con refinamiento de distribucion en la tarea de regresion, e incluye soporte de despliegue multi-backend con exportacion a TensorRT, ONNX, OpenVINO y CoreML.

Su relevancia actual radica en el equilibrio entre precision y latencia: en el benchmark de Cityscapes publicado por los autores, D-FINE-seg S alcanza un F1 de 0,661 con 3,09 ms de extremo a extremo en una RTX 5070 Ti, superando en F1 y en latencia a modelos bastante mas grandes como YOLO26-M (26,98 M de parametros, F1 0,599) o RF-DETR-seg-medium (35,4 M de parametros, F1 0,62).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (DETR) con refinamiento de distribucion de grano fino (D-FINE) y rama de segmentacion de instancias |
| Parametros totales | Cinco variantes: N 4,2 M; S 11,87-12,0 M; M 21,3 M; L 33,0 M; X 64,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, 640x640 en los benchmarks con D-FINE-seg S) |
| Tipos de cuantizacion | No disponible; se documenta exportacion a TensorRT FP16, ONNX, OpenVINO y CoreML |
| Idiomas soportados | Ingles (etiquetas de las 80 clases COCO) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (.pt) y exportaciones a TensorRT, ONNX, OpenVINO y CoreML |

## Arquitectura y entrenamiento

D-FINE-seg parte de D-FINE, un detector basado en DETR (arquitectura de transformer de deteccion end-to-end) cuyo principal cambio respecto a los DETR clasicos es reformular la tarea de regresion de cajas como un refinamiento de distribucion de probabilidad de grano fino (*fine-grained distribution refinement*). Sobre esa base, D-FINE-seg anade una rama de segmentacion de instancias que devuelve, para cada deteccion, cajas, puntuaciones de confianza y mascaras de segmentacion (`boxes`, `scores`, `masks`). El modelo sigue un pipeline de deteccion y segmentacion sin postprocesado clasico de NMS.

Los pesos publicados estan preentrenados sobre el conjunto de datos COCO (anotaciones bajo CC BY 4.0) para las 80 clases de la version estandar de COCO. El proceso de entrenamiento de las variantes N a X se describe en el paper arXiv:2602.23043 de Saakyan y Solntsev (2026). Se desconoce el numero exacto de tokens/imagenes de entrenamiento, la composicion detallada del dataset y el uso concreto de tecnicas de ajuste de alineacion o RL, que no se documentan en la informacion proporcionada.

Los pesos se distribuyen en Python con la libreria `dfine-seg`, con API `load_model(...)` y soporte de exportacion multi-backend (TensorRT, ONNX, OpenVINO, CoreML), lo que permite desplegar la misma variante en GPUs NVIDIA, CPU, Intel y Apple Silicon.

## Capacidades

- Deteccion de objetos y segmentacion de instancias (cajas delimitadoras y mascaras) para las 80 clases de COCO.
- Inferencia en tiempo real: segun los autores, 3,09 ms de extremo a extremo y 1,9 ms de motor en TensorRT FP16 con D-FINE-seg S sobre RTX 5070 Ti.
- Refinamiento de distribucion de grano fino para las coordenadas de cajas (herencia de D-FINE).
- Exportacion multi-backend: TensorRT, ONNX, OpenVINO y CoreML, con un mismo conjunto de pesos.
- Cinco tamanos (N, S, M, L, X) para ajustar el compromiso precision/latencia y recursos.
- Ajuste fino sobre datos propios documentado en el repositorio de GitHub.
- No dispone de soporte de tool calling, agentes, capacidades multimodales texto-imagen ni generacion de texto: es un modelo puramente visual.

## Casos de uso

- Analisis de trafico y movilidad urbana: segmentacion de vehiculos, peatones y senalizacion en flujos de video de camaras fijas, con D-FINE-seg N o S (4,2-12 M de parametros) para procesar muchos streams por GPU aprovechando latencias de 2-3 ms por fotograma.
- Conteo y control de aforo en retail: deteccion y segmentacion de personas para contar ocupantes y generar mapas de calor de ocupacion, desplegando el modelo exportado a ONNX o TensorRT sobre GPU de gama media o a OpenVINO sobre CPU.
- Automatizacion industrial y control de calidad: segmentacion de componentes o defectos en cadenas de produccion tras un ajuste fino con imagenes propias, usando la variante M o L para mayor precision en objetos pequenos.
- Edicion y retoque de imagen: generacion de mascaras por instancia para aislar objetos (fondos, recortes, inpainting) en herramientas de diseno, gracias a la salida directa de mascaras por objeto.
- Robo mobiliario en interior: segmentacion de obstaculos y objetos en plataformas embebidas, exportando a CoreML (Apple Silicon) o OpenVINO para dispositivos sin GPU NVIDIA.
- Agricultura de precision: segmentacion de plantas, frutos o malas hierbas en imagenes de campo capturadas por drones, con ajuste fino sobre un dataset propio y despliegue a bordo con TensorRT.
- Analisis de imagenes medicas o cientificas orientativa: generacion de mascaras de regiones de interes para pipelines de segmentacion asistida, siempre con validacion humana y ajuste especifico de dominio.
- Alternativa comercial a YOLO segmentation: sustitucion directa de modelos Ultralytics en productos propietarios sin obligacion de liberar codigo, gracias a la licencia Apache-2.0 de codigo y pesos.

## Benchmarks y rendimiento

Los resultados publicados por los autores no corresponden a los pesos COCO sin ajustar, sino a una version **ajustada en Cityscapes** con 500 imagenes de validacion a resolucion original 2048x1024, TensorRT FP16, batch 1 y RTX 5070 Ti, con la confianza optimizada por framework para maximizar F1 (protocolo en `cityscapes-benchmark`).

| Modelo | Parametros (M) | Entrada | Conf. | F1 | Precision | Recall | IoU | e2e ms | Motor ms |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| D-FINE-seg S | 11,87 | 640x640 | 0,5 | 0,661 | 0,748 | 0,592 | 0,375 | 3,09 | 1,9 |
| YOLO26-M | 26,98 | 640x640 | 0,25 | 0,599 | 0,688 | 0,53 | 0,312 | 5,32 | 2,05 |
| RF-DETR-seg-medium | 35,4 | 432x432 | 0,35 | 0,62 | 0,789 | 0,51 | 0,346 | 16,81 | 1,77 |

No se han publicado en la informacion disponible resultados de benchmarks estandar sobre COCO (AP de mascara o caja) para estas variantes.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, el repositorio completo pesa 0,5 GB para las cinco variantes, lo que sugiere pesos de decenas de MB por checkpoint.
- GPUs recomendadas: la medicion oficial usa una RTX 5070 Ti con TensorRT FP16. Por tamano, las variantes N y S son adecuadas para GPUs de consumo de gama media (GTX/RTX), mientras que L y X estan orientadas a GPUs de gama alta o de centro de datos (A100, H100) si se necesita maximo rendimiento en lotes grandes.
- GPU de consumo: si, las variantes N (4,2 M) y S (12,0 M) estan disenadas para ejecutarse en GPUs de consumo, dado su bajo numero de parametros y su inferencia en milisegundos.
- Opciones de despliegue: PyTorch (`dfine-seg`), TensorRT, ONNX Runtime, OpenVINO y CoreML. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplica a un modelo de vision de este tipo).
- Latencia y throughput: en el benchmark citado, D-FINE-seg S alcanza 3,09 ms de extremo a extremo y 1,9 ms de motor con TensorRT FP16, batch 1. No hay datos de throughput agregado ni de otros backends.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Entrada | F1 (Cityscapes) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| D-FINE-seg S | 11,87 | 640x640 | 0,661 | Apache-2.0 | Hugging Face y GitHub |
| YOLO26-M | 26,98 | 640x640 | 0,599 | No disponible en esta informacion (Ultralytics) | No disponible |
| RF-DETR-seg-medium | 35,4 | 432x432 | 0,62 | No disponible en esta informacion | No disponible |

A igualdad de tarea (segmentacion de instancias en tiempo real), D-FINE-seg S obtiene el mejor F1 y la menor latencia extremo a extremo en el protocolo citado, con menos de la mitad de parametros que YOLO26-M y un tercio de los de RF-DETR-seg-medium. RF-DETR-seg-medium consigue el mejor tiempo de motor puro (1,77 ms frente a 1,9 ms), pero su latencia extremo a extremo es 5 veces mayor (16,81 ms). No se dispone de datos sobre COCO ni de otras alternativas (Mask R-CNN, YOLOv8-seg) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark publicados son sobre Cityscapes tras ajuste fino, no sobre los pesos COCO sin reentrenar; extrapolar la comparativa a otros dominios requiere validacion propia.
- No se documenta el comportamiento en dominios fuera de COCO (medico, aereo, industrial): el rendimiento puede degradarse sin ajuste fino.
- Riesgo de alucinacion y falsos positivos en objetos pequenos o con oclusiones, habitual en detectores DETR sobre escenas densas; la metrica de recall de 0,592 en D-FINE-seg S indica que puede dejar instancias sin detectar.
- Solo etiquetas en ingles (clases originales de COCO); no hay multilinguismo ni descripciones textuales.
- ROC: la licencia Apache-2.0 permite uso comercial, pero se debe mantener la nota de atribucion y el aviso de licencia.
- Los pesos derivan de anotaciones COCO bajo CC BY 4.0; conviene revisar los terminos del dataset si se redistribuye.
- No hay informacion sobre sesgos demograficos o geograficos del conjunto de entrenamiento, un punto critico si el modelo se usa en vigilancia o reconocimiento de personas.
- El propio nombre de los checkpoints indica que son versiones de segmentacion sobre COCO; las tareas de deteccion se distribuyen en el repositorio principal ArgoSA/D-FINE-seg y no se detallan aqui.
- No se documentan limitaciones de resolucion de entrada: los experimentos usan 640x640 en D-FINE-seg S y 432x432 en RF-DETR-seg-medium, por lo que el rendimiento a otras resoluciones no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ArgoSA/D-FINE-seg-instance-segmentation
- Repositorio principal de pesos (todas las tareas): https://huggingface.co/ArgoSA/D-FINE-seg
- GitHub del proyecto: https://github.com/ArgoHA/D-FINE-seg
- Guia de inicio rapido y ajuste fino: https://github.com/ArgoHA/D-FINE-seg#quick-start
- Demos: https://dfine-seg.argoai.space
- Paper D-FINE-seg: https://arxiv.org/abs/2602.23043
- Paper D-FINE original: https://arxiv.org/abs/2410.13842
- Paper citado arXiv:2206.02777: https://arxiv.org/abs/2206.02777
- Protocolo de benchmark: https://github.com/ArgoHA/cityscapes-benchmark
- Dataset COCO: https://cocodataset.org/
