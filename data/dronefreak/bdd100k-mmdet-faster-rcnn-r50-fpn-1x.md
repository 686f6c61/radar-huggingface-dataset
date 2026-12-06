# dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-1x

## Resumen

Faster R-CNN R50-FPN 1x sobre BDD100K es un checkpoint de deteccion de objetos para escenas de conduccion, publicado originalmente en 2020 como baseline oficial del conjunto de datos BDD100K y espejado en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje ni un modelo generativo: es un detector clasico de dos etapas (Faster R-CNN con backbone ResNet-50 y cuello FPN) entrenado para localizar y clasificar diez categorias de trafico (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren) en imagenes de camara a bordo.

El modelo resuelve el problema de la deteccion densa de objetos en entornos viales heterogeneos, con variaciones de iluminacion dia/noche y condiciones meteorologicas diversas, que es precisamente lo que caracteriza al dataset BDD100K. Su relevancia actual es la de un punto de referencia reproducible: el espejo anade un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2), un script `infer.py` para imagen, video y webcam, y una verificacion numerica contra las predicciones originales de los autores.

Con 41,4 millones de parametros y un peso de repositorio de 0,7 GB, es un modelo ligero pensado para validacion, comparacion de baselines y prototipado de pipelines de vision para conduccion autonoma, no para despliegue en produccion sin ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas, backbone ResNet-50 + FPN, RoIAlign, cabeza de cajas con 2 capas FC compartidas |
| Parametros totales | 41.447.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes GGUF, ONNX ni INT8) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | bdd100k (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config.json y original_config.py |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos sobre los mapas de caracteristicas del backbone, y una segunda etapa refina las cajas y clasifica cada region mediante RoIAlign y una cabeza compartida de dos capas fully-connected. El backbone es ResNet-50 inicializado con pesos ImageNet de torchvision, acoplado a un Feature Pyramid Network que explota caracteristicas multiescala para objetos de tamanos muy distintos (desde senales pequenas hasta autobuses). La entrada se ajusta a 1333 x 800 manteniendo la relacion de aspecto (una imagen 1280 x 720 pasa a 1333 x 750).

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 12 epocas (protocolo 1x), con SGD a learning rate 0.02, decaimiento en los pasos 8 y 11, batch de 16 (4 GPU x 4 imagenes) y 52.404 iteraciones totales. Se ejecuto el 22 de octubre de 2020 sobre GPU Tesla P100-PCIE-16GB. En inferencia se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo discriminativo de vision.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con diez clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Localizacion precisa de cajas delimitadoras con puntuaciones de confianza por instancia.
- Procesamiento de imagen suelta, carpetas de imagenes, ficheros de video y flujo de webcam en tiempo real mediante `infer.py`.
- Exportacion de resultados en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3) para ajustar el equilibrio entre precision y recall.
- Funcionamiento tanto en GPU (CUDA 11.8) como en CPU con el mismo resultado numerico verificado.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un detector visual.

## Casos de uso

- Baseline de referencia para investigacion en deteccion vial: sirve como punto de comparacion reproducible contra el que medir detectores modernos (YOLO, DETR, RT-DETR) sobre el mismo split de validacion de BDD100K, gracias a la verificacion exacta de cajas y scores contra las predicciones originales.
- Prototipado de sistemas ADAS: permite construir rapidamente un pipeline de deteccion de peatones, vehiculos y senales para validar la logica de alerta antes de invertir en un modelo entrenado a medida.
- Analisis offline de grabaciones de flota: procesar videos de camara a bordo para extraer estadisticas de trafico (conteo de vehiculos por clase, presencia de ciclistas y motos) con la exportacion JSON en formato BDD100K.
- Etiquetado asistido (pre-labeling): generar cajas candidatas sobre imagenes nuevas para acelerar el etiquetado humano en un pipeline de anotacion, filtrando por umbral de score.
- Validacion de entornos de inferencia: al estar verificado en GPU y CPU con resultados identicos, es util para comprobar la correccion de despliegues de mmdetection antes de migrar a modelos mayores.
- Demostraciones y docencia: el script `infer.py` con soporte de webcam permite mostrar en vivo el funcionamiento de un detector de dos etapas clasico en charlas o cursos de vision por computador.
- Pruebas de robustez dia/noche: el modelo se ha validado sobre clips nocturnos y diurnos de BDD100K, lo que lo hace util para estudiar el deterioro de deteccion en condiciones de baja iluminacion.

## Benchmarks y rendimiento

Resultados declarados por los autores sobre el split de validacion de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 29,3 |
| AP50 | 54,4 |
| AP75 | 27,1 |
| APs (objetos pequenos) | 13,2 |
| APm (objetos medianos) | 34,6 |
| APl (objetos grandes) | 50,2 |

AP por clase:

| Clase | AP |
|---|---|
| person | 32,4 |
| rider | 23,0 |
| car | 47,5 |
| bus | 44,8 |
| truck | 42,7 |
| bike | 23,4 |
| motor | 20,8 |
| traffic light | 22,4 |
| traffic sign | 36,0 |
| train | 0,0 |

Rendimiento de inferencia medido en este espejo: 0,06 s/imagen en una RTX 4070 SUPER y 1,8 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision completa, dado el tamano del modelo (41,4 M de parametros, unos 166 MB en FP32) y la resolucion de entrada de 1333 x 800; los mapas de activacion de FPN son el principal consumidor de memoria.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM. Verificado en RTX 4070 SUPER; funciona en Tesla P100 (entrenamiento original) y en GPU consumer de gama media.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida, aunque con mayor latencia.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`). Tambien es posible exportar a ONNX o TensorRT, aunque no se documenta en la model card.
- Latencia y throughput: 0,06 s/imagen (aproximadamente 16 FPS) en RTX 4070 SUPER y 1,8 s/imagen (aproximadamente 0,55 FPS) en CPU con 8 hilos, con umbral de score 0.05 y NMS IoU 0.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50:95 en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faster R-CNN R50-FPN 1x (este) | 41,4 M | 1333 x 800 | 29,3 | bdd100k (solo investigacion) | Hugging Face (espejo) |
| YOLOv8 / YOLO11 (Ultralytics) | 3-68 M segun variante | 640 x 640 tipico | no disponible en esta ficha | AGPL-3.0 / comercial | GitHub, pip, Hugging Face |
| DETR / Deformable DETR | 41 M / 40 M aprox. | 800 x 1333 | no disponible en esta ficha | Apache 2.0 (DETR) | Hugging Face, torchvision |
| RT-DETR (baidu) | 20-76 M | 640 x 640 | no disponible en esta ficha | Apache 2.0 | Hugging Face, Ultralytics |

Nota: no se dispone de resultados de los modelos alternativos sobre BDD100K en la informacion proporcionada; la comparacion cuantitativa de rendimiento queda por tanto no disponible. La ventaja principal de este checkpoint es la trazabilidad exacta contra las predicciones oficiales de 2020, no su precision absoluta, que es baja para estandares actuales.

## Limitaciones y advertencias

- Precision moderada: un mAP@50:95 de 29,3 esta muy por debajo de los detectores modernos; no es adecuado para produccion sin ajuste fino o sustitucion.
- Clase train con AP 0,0: el modelo no detecta trenes en la practica, probablemente por escasez de ejemplos en el split de entrenamiento.
- Objetos pequenos: APs de 13,2 indica un rendimiento pobre en instancias de baja resolucion (senales lejanas, peatones a distancia), critico en conduccion.
- Licencia restrictiva: la licencia BDD100K permite solo uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere permiso explicito y no esta cubierto por la model card.
- Sesgos del dataset: BDD100K se recopilo en ciudades y carreteras de Estados Unidos; el modelo puede degradarse en escenarios de otros paises (senales distintas, arquitectura urbana diferente, tipos de vehiculo no representados).
- Riesgo de falsos negativos y positivos en condiciones adversas (lluvia intensa, nieve, deslumbramiento) no cuantificado en la model card.
- Entorno antiguo: requiere versiones fijadas de mmcv y mmdetection; la configuracion original de mmdetection 2.5.0 no tiene kernels para GPU actuales, lo que obliga a usar el entorno adaptado del espejo.
- Sin soporte de cuantizacion documentado: no se ofrecen pesos GGUF, ONNX ni INT8, lo que limita el despliegue en dispositivos de borde.
- Verificacion parcial: los resultados de benchmark estan marcados como no verificados por el autor del espejo; solo se ha comprobado la coincidencia de cajas y scores con las predicciones originales en 20 imagenes de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
- Paper Faster R-CNN: https://arxiv.org/abs/1506.01497
- Paper FPN: https://arxiv.org/abs/1612.03144
