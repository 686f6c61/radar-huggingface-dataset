# dronefreak/bdd100k-mmdet-faster-rcnn-r101-pafpn-1x

## Resumen

Este repositorio aloja un checkpoint de deteccion de objetos basado en Faster R-CNN con backbone ResNet-101 y cuello PAFPN (PANet), entrenado sobre el conjunto de datos BDD100K para 10 clases de escenas de conduccion. No es un modelo de lenguaje ni un modelo fundacional: es un espejo documentado de un baseline oficial de 2020 publicado originalmente por el equipo de BDD100K en el servidor de Berkeley sin documentacion, y que el autor de esta copia (usuario `dronefreak`) ha reempaquetado con un entorno fijado, un script `infer.py` y verificacion numerica frente a las predicciones originales.

El modelo resuelve la tarea de deteccion de objetos en imagenes de trafico (peatones, ciclistas, coches, autobuses, camiones, bicicletas, motos, semaforos, senales de trafico y trenes). Su relevancia actual es fundamentalmente practica: permite reproducir un baseline historico de BDD100K con un stack moderno (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) que si funciona en GPUs actuales, algo que el entorno original (mmdetection 2.5.0, CUDA 10.2) ya no permite.

El checkpoint tiene 64.032.258 parametros en formato safetensors (0,9 GB de repositorio) y declara un mAP@50:95 de 30,2 en el split de validacion de BDD100K, con un mAP@50 de 55,1. La licencia es la de BDD100K, restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-101, cuello PAFPN (PANet), RoIAlign y cabeza de cajas con 2 capas FC compartidas |
| Parametros totales | 64.032.258 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (solo pesos completos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; no procesa texto) |
| Licencia | BDD100K (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuracion en `config.json` y `original_config.py` |
| Numero de clases | 10 (person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train) |
| Resolucion de entrada | ajuste a 1333 x 800 manteniendo relacion de aspecto (1280 x 720 pasa a 1333 x 750) |
| Umbral de score por defecto | 0,05 en test; 0,3 en `infer.py` |
| NMS | IoU 0,5, maximo 100 cajas por imagen |
| Libreria | mmdetection 2.28.2 (entorno fijado), mmcv-full 1.7.2, PyTorch 2.0.1 |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos sobre un mapa de caracteristicas compartido, y una cabeza de clasificacion y regresion refina cada region mediante RoIAlign. En este checkpoint el extractor es una ResNet-101 inicializada con pesos ImageNet de torchvision, y el cuello es un PAFPN (Path Aggregation Feature Pyramid Network, variante de PANet) que agrega caracteristicas multi-escala para mejorar la deteccion de objetos de distinto tamano. La cabeza de cajas usa dos capas totalmente conectadas compartidas entre clases.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (protocolo "1x"), con SGD de tasa de aprendizaje 0,02, decaimiento en los pasos 8 y 11, batch de 16 (4 GPUs x 4 imagenes) y 52.404 iteraciones totales, el 1 de noviembre de 2020 sobre GPUs TITAN Xp. No se documenta uso de RLHF, DPO ni tecnicas de alineacion (no aplican a un detector). La innovacion practica de este espejo no esta en el modelo sino en el reempaquetado: el autor verifica que las 617 cajas y scores de 20 imagenes aleatorias coinciden con las predicciones originales de los autores, tanto en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) como en CPU, y publica el SHA-256 de los pesos (`03088bbf06def9fabcbfad265da5dec0e08b4d2887c74b2ad3861d3ec974ed6d`).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: persona, rider, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren.
- Procesamiento de imagenes individuales, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K (JSON) mediante la opcion `--json`, ademas de visualizacion con cajas y scores.
- Regresion de cajas con supresion de no maximos (NMS) configurable por umbral de score e IoU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo "thinking", vision multimodal ni audio.

## Casos de uso

- Reproduccion de baselines academicos: util para investigadores que necesitan comparar nuevos detectores contra el baseline oficial de BDD100K de 2020 sin depender del servidor de Berkeley ni de entornos obsoletos; el stack fijado garantiza que los resultados coinciden con los originales.
- Validacion de pipelines de deteccion: sirve como referencia de comportamiento conocido (mAP@50:95 = 30,2) para comprobar que un pipeline de preprocesado, inferencia y postprocesado esta correctamente implementado antes de sustituir el modelo por uno mas moderno.
- Prototipado de sistemas de asistencia a la conduccion: el modelo detecta peatones, vehiculos y senales de trafico en imagenes de trafico real, lo que permite construir demos de alerta temprana o analisis de escenas sin entrenar desde cero.
- Analisis offline de video de trafico: `infer.py` acepta ficheros de video y genera detecciones por fotograma, adecuado para estudios de aforo vehicular o analisis de comportamiento en grabaciones, no para tiempo real estricto.
- Docencia y formacion: ejemplo didactico completo de un detector de dos etapas con configuracion mmdetection, pesos verificados y script de inferencia listo para ejecutar en CPU o GPU.
- Benchmarking de hardware: con latencias documentadas de 0,07 s/imagen en RTX 4070 SUPER y 2,3 s/imagen en 8 hilos de CPU, permite medir el rendimiento de nuevas maquinas o configuraciones de despliegue con una carga de trabajo reproducible.
- Generacion de datos anotados de forma automatica: las detecciones en formato BDD100K pueden usarse como preanotaciones para revisión humana en tareas de etiquetado de escenas de conduccion.

## Benchmarks y rendimiento

Resultados declarados por los autores del modelo original en el split de validacion de BDD100K (no verificados de forma independiente por el autor del espejo, aunque este confirma la coincidencia de predicciones):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 30,2 |
| AP50 (mAP@50) | 55,1 |
| AP75 (mAP@75) | 28,1 |
| APs (objetos pequenos) | 13,4 |
| APm (objetos medianos) | 35,5 |
| APl (objetos grandes) | 51,6 |

Rendimiento por clase (AP, %):

| Clase | AP |
|---|---|
| person | 32,8 |
| rider | 24,9 |
| car | 47,7 |
| bus | 46,8 |
| truck | 44,6 |
| bike | 24,7 |
| motor | 21,3 |
| traffic light | 22,5 |
| traffic sign | 36,2 |
| train | 0,0 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada de forma explicita; con 64 millones de parametros y entrada de 1333 x 800, el modelo cabe holgadamente en GPUs de consumo. Una estimacion conservadora situa el uso en torno a 2-4 GB en FP32, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA con soporte para CUDA 11.8; el autor verifica el funcionamiento en una RTX 4070 SUPER. Tambien funciona en CPU (entorno `requirements-cpu.txt`).
- Cabe en GPU de consumo: si, incluidas RTX 4070 SUPER y previsiblemente modelos con 4 GB o mas de VRAM.
- Opciones de despliegue: script `infer.py` incluido (imagen, carpeta, video, webcam), entorno fijado con `uv` y `requirements-cu118.txt` o `requirements-cpu.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (aproximadamente 14 imagenes por segundo) y 2,3 s/imagen en 8 hilos de CPU (aproximadamente 0,43 imagenes por segundo).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores en la informacion proporcionada. Como referencia de categoria, este checkpoint es un baseline de dos etapas (Faster R-CNN) sobre BDD100K; los detectores de una etapa (por ejemplo, las familias YOLO o RetinaNet) suelen ofrecer menor latencia a costa de precision, pero no se aportan cifras concretas en esta ficha.

| Modelo | Parametros | Contexto/entrada | mAP@50:95 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Faster R-CNN R101-PAFPN 1x) | 64,0 M | 1333 x 800 | 30,2 | BDD100K (no comercial) | Hugging Face |
| Alternativas de una etapa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigacion y sin animo de lucro; no se permite uso comercial sin autorizacion adicional.
- Clase "train" con AP 0,0: el modelo no detecta trenes de forma util en la validacion, probablemente por escasez de ejemplos; no debe usarse para esa clase en produccion.
- Rendimiento bajo en objetos pequenos (APs = 13,4) y en clases minoritarias (motor 21,3, traffic light 22,5, bike 24,7), lo que limita su uso en escenas con objetos lejanos o poco representados.
- Es un baseline de 2020: los detectores modernos superan ampliamente estas cifras; usarlo en produccion solo tiene sentido como referencia o en prototipos.
- Riesgo de falsos positivos y negativos inherente a un detector con umbral de score bajo (0,05 en test); el umbral por defecto de `infer.py` (0,3) es mas conservador.
- Entorno original obsoleto: la configuracion de entrenamiento (mmdetection 2.5.0, CUDA 10.2) no funciona en GPUs actuales; el espejo solo garantiza la inferencia con el stack fijado.
- No procesa texto ni soporta tareas multimodales; cualquier uso fuera de deteccion de objetos en imagenes de conduccion queda fuera de su alcance.
- El autor advierte que las predicciones originales de los autores restan 1 pixel a `x2` e `y2`; las comparaciones numericas deben tenerlo en cuenta.
- No se documentan sesgos demograficos o geograficos especificos, pero al entrenarse solo con BDD100K (escenas de conduccion de determinadas regiones) su generalizacion a otras geografias o condiciones de iluminacion no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdetection-faster-rcnn-r101-pafpn-1x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdetection-faster-rcnn-r101-pafpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Repositorio oficial de BDD100K: https://github.com/bdd100k/bdd100k
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- mmdetection: https://github.com/open-mmlab/mmdetection
