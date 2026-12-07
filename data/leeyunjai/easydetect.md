# leeyunjai/easydetect

## Resumen

easydetect es una familia de modelos de detección de objetos en tiempo real desarrollada por el autor independiente leeyunjai (organización themakerrobot), publicada bajo licencia Apache-2.0. El modelo se distribuye como un paquete Python (`pip install easydetect`) que permite detectar, entrenar y exportar modelos con tres líneas de código, ejecutándose sin PyTorch en tiempo de inferencia mediante OpenVINO o ONNX Runtime sobre CPU, GPU o NPU de Intel, o incluso en una Raspberry Pi.

La familia incluye cinco variantes (ed-n, ed-s, ed-m, ed-l, ed-x) con backbones HGNetv2 (de B0 a B5) y decodificadores de 3 a 6 capas, con un rango de 4 a 62 millones de parámetros. La variante ed-s alcanza 0.485 COCO mAP50-95 con solo 10M de parámetros, y el modelo predice las cajas de forma end-to-end sin necesidad de ajustar NMS. La arquitectura sigue el enfoque D-FINE, evaluado sobre COCO val2017 a 640 px.

El modelo es relevante porque cubre un hueco práctico: detección de objetos con licencia permisiva, ligera de instalar y rápida en hardware de consumo sin GPU dedicada. Además de detección, el mismo backbone soporta segmentación (vía MobileSAM), detección de pose con 17 keypoints y clasificación de imágenes. El repo asociado ocupa 11.1 GB e incluye pesos en OpenVINO IR, ONNX y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detección de objetos end-to-end tipo D-FINE, backbone HGNetv2 (B0 a B5) con decodificador de 3 a 6 capas |
| Parametros totales | 4M (ed-n), 10M (ed-s), 19M (ed-m), 31M (ed-l), 62M (ed-x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen a 640 px o 320 px) |
| Tipos de cuantizacion | Pesos en 8 bits para Raspberry Pi (ed-s a 320 px en 8 bits); cuantización INT8 vía OpenVINO |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), ONNX (`.onnx`), PyTorch checkpoint (`.pt`) |

## Arquitectura y entrenamiento

easydetect emplea una arquitectura de detección end-to-end inspirada en D-FINE, con backbone HGNetv2 en cinco escalas (B0 para ed-n y ed-s, B2 para ed-m, B4 para ed-l, B5 para ed-x) y un decodificador de 3 capas (ed-n, ed-s), 4 capas (ed-m) o 6 capas (ed-l, ed-x). El modelo predice las cajas directamente sin NMS, lo que elimina el ajuste de umbrales de supresión y simplifica el despliegue en producción. La referencia al paper arXiv:2410.13842 en los tags sugiere que el entrenamiento sigue la receta de D-FINE.

Los modelos COCO se entrenan sobre las 80 clases de COCO y se evalúan sobre COCO val2017 a 640 px, siguiendo la metodología reportada por los autores de D-FINE. El paquete incluye además un hub con más de 200 modelos entrenados sobre datasets públicos (peces, cartas, trigo, residuos, células sanguíneas, placas de circuito, etc.), cada uno con sus nombres de clase embebidos y evaluado sobre las imágenes de validación de su propio dataset. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión).

La innovación técnica destacable es la ligereza del runtime: la inferencia usa OpenVINO o ONNX Runtime sin PyTorch, con soporte para CPU, GPU (vía OpenCL) y NPU de Intel. El paquete gestiona redimensionado, decodificación y dibujo, y elimina la caja duplicada rara sobre un mismo objeto cuando el IoU supera 0.7.

## Capacidades

- Detección de objetos end-to-end en 80 clases COCO (ed-n a ed-x) sin NMS.
- Segmentación de instancias mediante MobileSAM (`task="segment"`).
- Detección de pose con 17 keypoints corporales (`task="pose"`).
- Clasificación de imágenes sobre el mismo backbone (`Classifier`, con modelos del hub como fashion-mnist).
- Inferencia en tiempo real desde webcam con streaming (`model.predict(0, stream=True, show=True)`).
- Ejecución en CPU, GPU (OpenCL) y NPU de Intel mediante OpenVINO, y en ONNX Runtime para hardware ligero como Raspberry Pi.
- Entrenamiento y exportación desde el propio paquete (`model.train(...)`, `pip install "easydetect[train]"`).
- Etiquetado, entrenamiento y prueba sin código en el navegador mediante easydetect lab, con funcionamiento offline.
- Hub con más de 200 modelos listos para datasets públicos, cada uno en un único archivo con sus clases embebidas.

## Casos de uso

- **Vigilancia y control de accesos en dispositivos de borde**: ed-s a 640 px corre en 26 ms sobre CPU Intel y 38 ms sobre NPU, lo que permite procesar vídeo en tiempo real en un mini-PC sin GPU dedicada, dejando la CPU libre para otras tareas.
- **Inspección industrial en línea de producción**: el modelo ed-l a 640 px tarda 76 ms en CPU y 40 ms en GPU (RTX 5090 vía OpenCL), suficiente para detectar defectos o piezas en cintas transportadoras a varias decenas de imágenes por segundo.
- **Agricultura de precisión**: el hub incluye modelos como gwhd (espigas de trigo) que permiten contar y localizar espigas en imágenes de campo, ejecutables en Raspberry Pi 4B a 320 px en 8 bits (318 ms por imagen).
- **Clasificación de residuos y reciclaje**: el modelo `hub:taco/ed-l-640` detecta residuos de distintos materiales, adecuado para estaciones de reciclaje automatizadas o aplicaciones móviles de concienciación.
- **Análisis de células sanguíneas y microscopía**: los modelos del hub entrenados sobre datasets de células permiten contar y localizar células en imágenes de laboratorio, con la ventaja de ejecutarse en hardware de bajo coste.
- **Detección de piezas de ajedrez y cartas para aplicaciones educativas**: modelos del hub como rf100-chess-pieces permiten construir tableros digitales o asistentes de juego que reconocen el estado del tablero desde una cámara.
- **Análisis de pose para fitness o ergonomía**: la tarea `pose` con 17 keypoints permite evaluar posturas en tiempo real desde webcam, útil en aplicaciones de entrenamiento o prevención de lesiones.
- **Segmentación de objetos para edición de imagen**: la tarea `segment` con MobileSAM permite generar máscaras de objetos para pipelines de recorte o retoque automático.

## Benchmarks y rendimiento

Resultados COCO val2017 a 640 px, reportados según la metodología de los autores de D-FINE:

| Modelo | Backbone | Decoder | Params | COCO mAP50-95 |
|---|---|---|---|---|
| ed-n | HGNetv2-B0 | 3 capas | 4M | 0.428 |
| ed-s | HGNetv2-B0 | 3 capas | 10M | 0.485 |
| ed-m | HGNetv2-B2 | 4 capas | 19M | 0.523 |
| ed-l | HGNetv2-B4 | 6 capas | 31M | 0.540 |
| ed-x | HGNetv2-B5 | 6 capas | 62M | 0.558 |

Latencia del pipeline completo a 640 px sobre Core Ultra 5 250K Plus con OpenVINO 2026.4:

| `device=` | ed-s | ed-l |
|---|---|---|
| CPU | 26 ms | 76 ms |
| NPU | 38 ms (CPU libre) | 74 ms |
| GPU (RTX 5090 vía OpenCL) | 14 ms | 40 ms |

En Raspberry Pi 4B, ed-s a 320 px en 8 bits tarda 318 ms por imagen.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el caso general, ya que el modelo corre en CPU o NPU sin GPU dedicada. En GPU, ed-s y ed-l son lo bastante pequeños (10M y 31M de parámetros) para caber holgadamente en cualquier GPU consumer con 4 GB o más.
- **GPU recomendadas**: RTX 5090 (medida reportada: 14 ms para ed-s, 40 ms para ed-l vía OpenCL). Cualquier GPU Intel integrada o dedicada con soporte OpenCL puede usarse a través de OpenVINO.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna; también en hardware sin GPU (CPU Intel, NPU Intel, Raspberry Pi 4B).
- **Opciones de despliegue**: paquete `easydetect` (OpenVINO u ONNX Runtime), OpenVINO IR, ONNX Runtime, PyTorch para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- **Latencia y throughput**: 26 ms (ed-s CPU), 14 ms (ed-s GPU), 38 ms (ed-s NPU), 76 ms (ed-l CPU), 40 ms (ed-l GPU), 74 ms (ed-l NPU); 318 ms en Raspberry Pi 4B a 320 px en 8 bits.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | mAP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect ed-s | 10M | 640 px | 0.485 | Apache-2.0 | Hugging Face, PyPI |
| easydetect ed-x | 62M | 640 px | 0.558 | Apache-2.0 | Hugging Face, PyPI |
| YOLOv8n (referencia) | ~3M | 640 px | no disponible en la información | AGPL-3.0 | Ultralytics |
| D-FINE-S (referencia) | no disponible | 640 px | no disponible en la información | no disponible | GitHub |

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables (YOLO, D-FINE original, RT-DETR) para establecer una comparación numérica rigurosa. Los datos de mAP de easydetect corresponden a la metodología de evaluación de D-FINE, por lo que la comparación directa con otras familias requeriría verificar la consistencia del protocolo.

## Limitaciones y advertencias

- **Sesgos del dataset**: los modelos COCO heredan los sesgos de COCO en cuanto a distribución de clases, geografía y contexto de las imágenes; el rendimiento puede degradarse en dominios alejados de la distribución de entrenamiento.
- **Riesgo de alucinación**: en detección de objetos se traduce en falsos positivos y cajas espurias; el paquete aplica un filtro de duplicados con IoU > 0.7, pero no elimina falsos positivos de baja confianza.
- **Limitaciones de idioma**: no aplica, es un modelo de visión sin capacidades lingüísticas; los nombres de clase del hub están en inglés.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial sin obligación de abrir el código; no obstante, el hub incluye modelos entrenados sobre datasets de terceros cuyas licencias pueden imponer restricciones adicionales que deben verificarse caso por caso.
- **Caveats para producción**: el repo ocupa 11.1 GB y los modelos se descargan en el primer uso; la inferencia depende de OpenVINO u ONNX Runtime, por lo que el soporte de hardware está limitado principalmente a plataformas Intel y a CPU/ARM vía ONNX. No se documentan en la información disponible métricas de robustez ante condiciones adversas (oclusión, baja iluminación, imágenes de alta resolución).
- **Madurez del proyecto**: 96 descargas y 1 like en Hugging Face en la fecha de consulta; proyecto de autor independiente, sin el respaldo de una organización grande.

## Enlaces

- [Hugging Face: leeyunjai/easydetect](https://huggingface.co/leeyunjai/easydetect)
- [Hub de modelos easydetect](https://huggingface.co/leeyunjai/easydetect-hub)
- [Sitio web oficial](https://themakerrobot.github.io/easydetect/)
- [Repositorio GitHub](https://github.com/themakerrobot/easydetect)
- [Paquete PyPI](https://pypi.org/project/easydetect/)
- [easydetect lab (entrenamiento sin código)](https://themakerrobot.github.io/easydetect-lab/)
- [Documentación de rendimiento](https://github.com/themakerrobot/easydetect/blob/main/docs/performance.md)
- [Paper de referencia D-FINE (arXiv:2410.13842)](https://arxiv.org/abs/2410.13842)
