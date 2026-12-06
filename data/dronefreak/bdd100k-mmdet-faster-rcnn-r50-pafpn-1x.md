# dronefreak/bdd100k-mmdet-faster-rcnn-r50-pafpn-1x

## Resumen

El modelo `dronefreak/bdd100k-mmdet-faster-rcnn-r50-pafpn-1x` es un detector de objetos basado en Faster R-CNN con backbone ResNet-50 y cuello PAFPN (PANet), entrenado sobre el conjunto de datos BDD100K para deteccion en escenas de conduccion. Lo publica el usuario dronefreak como espejo (mirror) de un checkpoint oficial de 2020 del benchmark de deteccion de BDD100K, que originalmente se distribuyo sin documentacion en el servidor de Berkeley. El modelo resuelve la tarea de localizar y clasificar 10 clases de objetos tipicas de escenas de trafico: persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren.

Se trata de un modelo de vision por computador, no de un modelo de lenguaje: tiene 44.987.906 parametros y un tamano de repositorio de 0.7 GB. Su relevancia actual es la de servir como linea base reproducible y verificada del benchmark BDD100K, con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) que permite ejecutarlo en GPUs modernas, algo que la configuracion original de 2020 no permitia. El autor verifica que las predicciones coinciden con las del checkpoint original tanto en GPU como en CPU.

La ficha cubre las especificaciones tecnicas, el proceso de entrenamiento, las capacidades, casos de uso realistas, los resultados declarados en el model-index, requisitos de hardware, comparativa con detectores similares y las limitaciones derivadas de su licencia y de su naturaleza como detector de 10 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50, cuello PAFPN (PANet), RoIAlign y cabecera de cajas con 2 capas FC compartidas |
| Parametros totales | 44.987.906 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors y el .pth original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos sin procesamiento de lenguaje) |
| Licencia | bdd100k (educational, research and not-for-profit use; ver LICENSE.txt) |
| Formato de pesos | safetensors (model.safetensors, mismos tensores que el .pth), config.json, original_config.py |

## Arquitectura y entrenamiento

La arquitectura es un detector de dos etapas Faster R-CNN. El backbone es un ResNet-50 inicializado con pesos ImageNet de torchvision, seguido de un cuello PAFPN (Path Aggregation Feature Pyramid Network, variante de PANet) que agrega caracteristicas multiescala. La etapa de regiones usa RoIAlign y una cabecera de cajas con dos capas totalmente conectadas compartidas. La entrada se ajusta a 1333 x 800 manteniendo la proporcion (una imagen de 1280 x 720 pasa a 1333 x 750). En test se aplica un umbral de puntuacion de 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD y learning rate 0.02, pasos de decaimiento en las epocas 8 y 11, batch de 16 (4 GPUs x 4 imagenes) y 52.404 iteraciones totales, el 23 de octubre de 2020 sobre GPUs TITAN Xp. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un detector de objetos. La innovacion practica del espejo es la fijacion de un entorno moderno que carga los pesos con `torch.load(weights_only=True)` y reproduce exactamente las predicciones del autor original.

## Capacidades

- Deteccion de objetos en imagenes y video con 10 clases de BDD100K: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y webcam en directo mediante `infer.py`.
- Exportacion de resultados en formato BDD100K mediante la opcion `--json`, con umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (CUDA 11.8) y en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, audio o thinking mode: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Analisis de video de trafico: procesar grabaciones de camaras de vigilancia o dashcams para extraer trayectorias y conteos de vehiculos, peatones y ciclistas, aprovechando que el modelo acepta directamente archivos de video con `infer.py`.
- Linea base academica en investigacion de deteccion: reproducir el benchmark BDD100K con un entorno fijado y pesos verificados por SHA-256, lo que permite comparaciones justas con nuevos metodos.
- Preetiquetado de datasets de conduccion: generar cajas candidatas sobre imagenes nuevas para acelerar el etiquetado humano, con exportacion en formato BDD100K.
- Prototipado de sistemas ADAS: detectar peatones, vehiculos y senales en imagenes de camara frontal como componente inicial de un pipeline de asistencia a la conduccion.
- Auditoria y validacion de checkpoints: comprobar que una reimplementacion o un nuevo entorno produce las mismas 679 cajas y puntuaciones que las predicciones originales del autor.
- Educacion y docencia en vision por computador: disponer de un detector de dos etapas completo, con configuracion y script de inferencia, para ensenar el funcionamiento de Faster R-CNN y PAFPN.
- Demostraciones en tiempo real: ejecutar sobre webcam (`python infer.py 0 --show`) para visualizar detecciones en directo con una latencia de 0.05 s por imagen en una RTX 4070 SUPER.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de validacion de BDD100K (no verificados de forma independiente; `verified: false` en el model-index). Box AP en porcentaje:

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 29.6 |
| AP50 | 54.7 |
| AP75 | 27.5 |
| APs (objetos pequenos) | 13.3 |
| APm (objetos medianos) | 35.0 |
| APl (objetos grandes) | 50.4 |

Desglose por clase (AP):

| Clase | AP |
|---|---|
| person | 32.5 |
| rider | 23.1 |
| car | 47.7 |
| bus | 45.2 |
| truck | 43.2 |
| bike | 23.8 |
| motor | 21.6 |
| traffic light | 22.6 |
| traffic sign | 36.0 |
| train | 0.0 |

No se han publicado en la informacion disponible resultados de benchmarks de otros modelos comparados en la misma tabla; los anteriores son los unicos datos numericos aportados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 44,99 millones de parametros en precision FP32 los pesos ocupan aproximadamente 0,18 GB, por lo que la VRAM necesaria es modesta y dominada por las activaciones de imagen (entrada 1333 x 800).
- GPU recomendadas: el autor verifica el funcionamiento en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado); cualquier GPU NVIDIA con soporte CUDA 11.8 deberia servir. El entrenamiento original uso TITAN Xp.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; se ha probado en una RTX 4070 SUPER.
- Opciones de despliegue: entorno Python 3.10 con `uv`, PyTorch 2.0.1, mmcv-full 1.7.2 y mmdetection 2.28.2 (requirements-cu118.txt para GPU o requirements-cpu.txt para CPU); inferencia mediante `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0.05 s por imagen en una RTX 4070 SUPER y 1.9 s por imagen en CPU con 8 hilos (datos del autor).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de otros detectores sobre BDD100K que permitan una comparacion numerica fiable, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto/entrada | mAP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R50-PAFPN 1x) | 44.987.906 | imagen 1333 x 800 | 29.6 (AP) | bdd100k (solo investigacion/educacion) | Hugging Face, mmdetection |
| Otros detectores de la familia BDD100K (p. ej. variantes YOLO o RetinaNet) | no disponible | no disponible | no disponible | depende del modelo | no disponible en la informacion |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K permite unicamente uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- Rendimiento bajo en objetos pequenos (APs 13.3) y practicamente nulo en la clase train (AP 0.0), lo que limita su uso en escenarios con trenes o elementos de trafico lejanos.
- Solo 10 clases: no detecta otras categorias (por ejemplo, animales, obstaculos no catalogados o senalizacion especifica de pais) fuera del conjunto BDD100K.
- Sesgo de dominio: entrenado con imagenes de conduccion de BDD100K, por lo que su rendimiento puede degradarse en condiciones de iluminacion, clima o geografia distintas a las del dataset.
- Riesgo de falsos positivos y negativos inherente a un detector de dos etapas con umbral bajo (0.05 en test); en produccion conviene ajustar `--score-thr`.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks de NLP.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El checkpoint original data de 2020 y requiere un entorno fijado; versiones mas recientes de mmdetection pueden no cargar la configuracion sin adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-pafpn-1x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-pafpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio original del benchmark (servidor de Berkeley, deprecado): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
