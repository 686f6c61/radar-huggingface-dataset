# dronefreak/bdd100k-detectron2-faster-rcnn-r101-fpn-1x

## Resumen

Faster R-CNN R101-FPN 1x sobre BDD100K es un checkpoint de deteccion de objetos para escenas de conduccion autonoma, publicado originalmente en 2020 por el equipo de BDD100K en el servidor de Berkeley y espejado en Hugging Face por el usuario dronefreak. Detecta diez clases de interes vial (peatonal, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) sobre imagenes de conduccion diurna y nocturna.

El modelo emplea la arquitectura Faster R-CNN con backbone ResNet-101 y Feature Pyramid Network (FPN), con ROIAlignV2 y una cabeza de cajas de dos capas fully connected. El checkpoint original no incluia configuracion, nombres de clase ni versiones; el espejo reconstruye la configuracion a partir del model zoo de detectron2 y la valida contra los pesos, anadiendo un `infer.py` y un entorno con versiones fijadas.

Es relevante como referencia historica y como baseline reproducible para deteccion en BDD100K: permite ejecutar inferencia sobre imagen, video o webcam con un stack pinned (detectron2 0.6, torch 1.10, Python 3.9) y ofrece las metricas oficiales del autor junto con predicciones de test originales. Su licencia restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con ResNet-101 + FPN, ROIAlignV2, cabeza de cajas de 2 FC |
| Parametros totales | 60.491.844 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (deteccion visual, sin capacidades linguisticas) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original |
| Entrada | lado corto redimensionado a 800, lado largo maximo 1333, BGR, media [103.53, 116.28, 123.675], std [1.0, 1.0, 1.0] |
| Clases | pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Umbral de score (por defecto) | 0.3 en `infer.py`; 0.05 en la evaluacion oficial |
| NMS IoU | 0.5, maximo 100 cajas por imagen |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas con backbone ResNet-101 y FPN. La configuracion se reconstruyo a partir de `COCO-Detection/faster_rcnn_R_50_FPN_1x.yaml` del model zoo de detectron2, sustituyendo el backbone por ResNet-101 (el zoo solo ofrece configuraciones 1x para R50). La cabeza de clasificacion y regresion de cajas usa ROIAlignV2 y dos capas fully connected.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 52.500 iteraciones con SGD (lr 0.02, momentum 0.9, weight decay 0.0001), decaimiento en los pasos 36.000 y 48.000 y 1.000 iteraciones de warm-up. El batch size no esta almacenado en el checkpoint; por el numero de iteraciones se estiman 12 epocas con el batch por defecto de detectron2 (16). La inicializacion del backbone no esta registrada, aunque las estadisticas de pixel almacenadas coinciden con los pesos MSRA ImageNet ResNet-101 (estilo Caffe) de detectron2. No consta RLHF, DPO ni tecnicas de decodificacion especulativa; es un detector supervisado clasico.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con diez clases viales.
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video y webcam (via `infer.py`).
- Salida en formato BDD100K mediante `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Funcionamiento en CPU (2,0 s/imagen con 8 hilos) y en GPU (0,07 s/imagen en RTX 4070 SUPER).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- Sin modo thinking, vision multimodal ni audio: solo vision por computador para deteccion.

## Casos de uso

- Baseline academico para deteccion en BDD100K: sirve como punto de partida reproducible para comparar nuevos detectores sobre el mismo split y las mismas metricas (AP, AP50, AP75, APs, APm, APl).
- Analisis offline de grabaciones de trafico: procesar videos de dashcam con `infer.py drive.mov` y exportar detecciones en JSON para estudiar la distribucion de clases (coches, peatones, senales) por franja horaria.
- Prototipado de sistemas ADAS en investigacion: integrar el detector en pipelines de percepcion para validar logica de alerta de peatones o lectura de semaforos antes de sustituirlo por un modelo mas moderno.
- Etiquetado asistido (pre-anotacion): generar cajas con score >= 0.3 sobre un nuevo conjunto de imagenes de conduccion y revisarlas manualmente para acelerar la creacion de datasets.
- Auditoria de escenas nocturnas: el espejo incluye clips de validacion diurnos y nocturnos no usados en entrenamiento, utiles para medir la degradacion del detector en condiciones de baja iluminacion.
- Demostracion educativa de detectron2: el entorno fijado (Python 3.9, torch 1.10, detectron2 0.6) permite reproducir el flujo completo en un curso o taller sin resolver conflictos de dependencias.
- Verificacion de integridad de checkpoints: el SHA-256 documentado y las predicciones originales permiten validar que un despliegue carga exactamente los pesos publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BDD100K val (Box AP, %):

| Metrica | Valor |
|---|---|
| AP | 31.7 |
| AP50 | 58.1 |
| AP75 | 29.8 |
| APs | 14.8 |
| APm | 36.8 |
| APl | 53.5 |

AP por clase (%):

| Clase | AP |
|---|---|
| person | 33.6 |
| rider | 25.5 |
| car | 50.7 |
| bus | 48.2 |
| truck | 45.5 |
| bike | 24.8 |
| motor | 23.8 |
| traffic light | 26.3 |
| traffic sign | 38.7 |
| train | 0.0 |

Nota: las metricas estan marcadas como no verificadas (`verified: false`) en el model-index. La clase train obtiene 0.0, probablemente por escasez de ejemplos en validacion. En la verificacion del espejo, 745 de las 777 cajas de las predicciones de test del autor coinciden a IoU >= 0.5 (774 en el espejo), con scores dentro de 0.2; la causa de la discrepancia es desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 60,5 M de parametros; en FP32 ocupa aproximadamente 0,24 GB de pesos, por lo que con activaciones y buffers de deteccion cabe holgadamente en GPUs de 4 GB o mas.
- GPU recomendadas: RTX 4070 SUPER medida a 0,07 s/imagen; cualquier GPU con CUDA 11.3 o superior (hasta RTX 40) funciona con el entorno `requirements-cu113.txt`. A100/H100 no aportan ventaja significativa por el reducido tamano del modelo.
- CPU: 2,0 s/imagen con 8 hilos; viable para lotes pequenos o pruebas.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: detectron2 0.6 con torch 1.10 y Python 3.9 (stack fijado en `env/requirements-cu113.txt` y `env/requirements-cpu.txt`); `infer.py` como punto de entrada. No se publican variantes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Throughput estimado: aproximadamente 14 imagenes/s en RTX 4070 SUPER y 0,5 imagenes/s en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | mAP BDD100K val | Licencia |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R101-FPN 1x) | Faster R-CNN + ResNet-101 + FPN | 60,5 M | imagen 800/1333 px | 31.7 AP | BDD100K (solo investigacion) |
| Faster R-CNN R50-FPN 1x (baseline BDD100K) | Faster R-CNN + ResNet-50 + FPN | no disponible en la informacion | imagen 800/1333 px | no disponible en la informacion | BDD100K |
| Otros detectores de BDD100K (YOLO, mmdetection) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados en la informacion proporcionada para modelos alternativos sobre el mismo split; la comparativa queda limitada al baseline R50 del zoo de detectron2, cuyas metricas no se incluyen en la model card.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido.
- La clase train obtiene AP 0.0 en validacion; no es fiable para detectar trenes.
- Rendimiento bajo en objetos pequenos (APs 14.8) y en clases minoritarias (motor 23.8, bike 24.8, traffic light 26.3).
- El checkpoint original no almacena configuracion, nombres de clase ni versiones; la configuracion del espejo es una reconstruccion validada contra los pesos, no el archivo original del autor.
- Discrepancia no explicada entre las predicciones del espejo y las originales del autor (745/777 cajas coincidentes a IoU >= 0.5); no debe asumirse equivalencia bit a bit.
- Entrenado solo con datos de BDD100K (escenas de conduccion, predominantemente entornos urbanos y de carretera); no se garantiza generalizacion a otras camaras, paises o condiciones meteorologicas.
- Sin capacidades de lenguaje, tool calling ni agentes; no es adecuado para tareas conversacionales.
- El stack de dependencias esta fijado a versiones antiguas (detectron2 0.6, torch 1.10, Python 3.9); integrarlo en entornos modernos requiere aislamiento o contenedores.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja visibilidad; el autor incluye clips de validacion nocturnos pero no publica metricas desagregadas por condicion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r101-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r101-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de Berkeley (checkpoint 2020): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Demo banner (video en la model card): https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r101-fpn-1x/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r101-fpn-1x/resolve/main/assets/demo_banner_poster.jpg
- Paper de BDD100K: Yu, Fisher et al., "BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning" (referencia bibtex incluida en la model card)
