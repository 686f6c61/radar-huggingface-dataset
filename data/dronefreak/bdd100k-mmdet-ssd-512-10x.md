# dronefreak/bdd100k-mmdet-ssd-512-10x

## Resumen

El modelo `dronefreak/bdd100k-mmdet-ssd-512-10x` es un detector de objetos SSD (Single Shot MultiBox Detector) con backbone VGG-16, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases de escenas de conduccion (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren). Lo publica el usuario dronefreak en Hugging Face como espejo (mirror) de un checkpoint original de 2020 distribuido por el servidor de Berkeley, que carecia de documentacion. El repositorio anade una configuracion compatible con versiones modernas de mmdetection, un script de inferencia y una verificacion numerica de las predicciones frente a las originales.

Se trata de un modelo de vision por computador clasico, no de un modelo de lenguaje: 36.038.196 parametros, entrada fija de 512 x 512 pixeles y pesos en formato safetensors (ademas del `.pth` original). Su relevancia actual es como linea base reproducible para deteccion en escenas de conduccion y como referencia historica de los baselines de BDD100K, no como modelo de produccion de altas prestaciones.

La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro, lo que limita su aplicacion comercial directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSD con backbone VGG-16, entrada 512 x 512 |
| Parametros totales | 36.038.196 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original, `config.json` |

## Arquitectura y entrenamiento

SSD es un detector de una sola etapa que predice cajas y clases directamente desde mapas de caracteristicas multi-escala. En esta variante el backbone es VGG-16 inicializado con pesos ImageNet de OpenMMLab (formato Caffe), con capas extra y normalizacion L2 que en mmdetection 2.14 se movieron a `SSDNeck`; la configuracion incluida usa el layout nuevo con las mismas capas y `infer.py` renombra las claves al cargar, replicando el comportamiento de `upgrade_ssd_version.py`.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 24 epocas (esquema 10x), con SGD de tasa de aprendizaje 0.002, decaimientos en los pasos 16 y 22, batch de 6 y 262.008 iteraciones totales, en GPUs Tesla P100-PCIE-16GB el 2020-10-09. Las imagenes se redimensionan a 512 x 512 sin mantener la relacion de aspecto. En test se aplica umbral de score 0.02, NMS con IoU 0.45 y un maximo de 200 cajas por imagen. La verificacion del espejo confirma que las 4.000 cajas y scores de 20 imagenes aleatorias coinciden con las predicciones originales del autor en GPU (RTX 4070 SUPER, TF32 desactivado) y en CPU (3.999 de 4.000 identicas, 4.000 a IoU >= 0.5).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video y webcam (`infer.py 0 --show`).
- Exportacion de resultados en formato BDD100K mediante `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Salida de cajas con coordenadas y puntuaciones; no incluye segmentacion, profundidad ni otras tareas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Linea base academica para deteccion en BDD100K: sirve como referencia reproducible para comparar nuevos detectores sobre el mismo split de validacion y las mismas 10 clases, gracias a la configuracion fijada y a la verificacion de pesos.
- Prototipado rapido de sistemas ADAS: permite generar detecciones de vehiculos, peatones y senalizacion en video de conduccion con un coste computacional bajo (0,04 s/imagen en RTX 4070 SUPER), adecuado para validar pipelines antes de pasar a modelos mayores.
- Etiquetado asistido (pre-anotacion): con `--json` se pueden volcar detecciones en formato BDD100K y usarlas como punto de partida para anotacion humana, reduciendo el coste en conjuntos propios de escenas viales.
- Analisis de trafico offline: procesar videos de camaras de trafico para contar coches, autobuses o camiones por fotograma, dado el bajo tiempo de inferencia por imagen.
- Demostraciones y docencia: el entorno fijado (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y los requisitos CUDA 11.8 o CPU facilitan reproducir el ejemplo en un curso sobre deteccion clasica.
- Pruebas de robustez dia/noche: la model card incluye clips de validacion diurnos y nocturnos, utiles para medir la degradacion del detector en condiciones de baja iluminacion.
- Integracion en pipelines de vision heredados: al ser un SSD de mmdetection 2.x, encaja en codigo existente basado en esa version sin migraciones grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BDD100K val (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 22.8 |
| AP50 | 45.5 |
| AP75 | 19.7 |
| APs (objetos pequenos) | 8.0 |
| APm (objetos medianos) | 27.2 |
| APl (objetos grandes) | 43.4 |

Rendimiento por clase (AP):

| Clase | AP |
|---|---|
| person | 16.0 |
| rider | 12.3 |
| car | 42.6 |
| bus | 41.9 |
| truck | 38.7 |
| bike | 15.1 |
| motor | 14.7 |
| traffic light | 15.9 |
| traffic sign | 30.7 |
| train | 0.0 |

Latencia: 0,04 s/imagen en RTX 4070 SUPER y 0,7 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB para inferencia en FP32 con entrada 512 x 512 (36 M de parametros); no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor verifica en RTX 4070 SUPER. El entrenamiento original uso Tesla P100-PCIE-16GB.
- Cabe en GPU de consumo: si, incluidas gamas medias y bajas con suficiente VRAM.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (CUDA 11.8 o CPU), mediante el `infer.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo).
- Latencia y throughput: 0,04 s/imagen en RTX 4070 SUPER (aproximadamente 25 imagenes/s) y 0,7 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | mAP@50:95 (BDD100K val) | Licencia |
|---|---|---|---|---|---|
| Este modelo (SSD512, 10x) | SSD + VGG-16 | 36,0 M | 512 x 512 | 22.8 | BDD100K (solo investigacion) |
| Faster R-CNN (baseline BDD100K) | Two-stage + ResNet | no disponible | no disponible | no disponible en la informacion | BDD100K |
| YOLO familia (detectores de una etapa) | CNN de una etapa | no disponible | variable | no disponible en la informacion | variable segun version |

No se dispone de datos comparativos verificados de otros detectores sobre BDD100K en la informacion proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion.
- Rendimiento global modesto (22.8 mAP@50:95) y muy bajo en objetos pequenos (8.0 APs), lo que limita su uso en produccion.
- Clases con AP practicamente nulo: train (0.0) y clases minoritarias como rider, motor, bike y traffic light por debajo de 16 AP.
- Riesgo de falsos negativos y positivos en condiciones nocturnas o de baja iluminacion, aunque el autor incluye clips de validacion dia/noche sin metricas desglosadas.
- Entrenamiento de 2020 con stack antiguo; el entorno actual requiere parches de compatibilidad (renombrado de pesos de SSDNeck).
- No incluye deteccion de carriles, profundidad, segmentacion ni otras tareas de BDD100K.
- Posibles sesgos del dataset BDD100K (geografia, condiciones meteorologicas y de iluminacion) que se trasladan al modelo.
- No se documentan evaluaciones independientes; los numeros de benchmark son los declarados por el autor y marcados como no verificados.
- El checkpoint original carecia de documentacion; parte de la informacion procede de la verificacion del espejo, no de documentacion oficial.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-ssd-512-10x
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmdet-ssd-512-10x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial BDD100K: https://bdd-data.berkeley.edu/
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
