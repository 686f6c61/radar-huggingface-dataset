# dronefreak/bdd100k-mmdet-cascade-rcnn-x101-32x4d-fpn-1x

## Resumen

Cascade R-CNN X101-32x4d-FPN 1x sobre BDD100K es un detector de objetos para escenas de conduccion, publicado originalmente por el equipo de BDD100K en 2020 como baseline oficial de deteccion del dataset y reempaquetado por el usuario dronefreak como espejo reproducible. No es un modelo de lenguaje: es un checkpoint de vision por computador entrenado con mmdetection 2.4.0 sobre las 70.000 imagenes del split de entrenamiento de BDD100K, con 10 clases de trafico (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren).

La arquitectura combina un backbone ResNeXt-101 32x4d inicializado desde pesos ImageNet de OpenMMLab con un cuello FPN y una cabeza Cascade R-CNN de tres etapas, que refina progresivamente las propuestas con umbrales de IoU crecientes (0,5 / 0,6 / 0,7). El resultado es un detector de dos etapas clasico, sin mecanismos de atencion ni decodificacion generativa, con 87,9 millones de parametros y un coste de inferencia de 0,09 s por imagen en una RTX 4070 SUPER.

Su relevancia actual es la de un artefacto de referencia: el checkpoint original vivia en un servidor de Berkeley sin documentacion y con un stack (PyTorch 1.6, CUDA 10.2, mmcv 1.1.3) que ya no compila en GPUs modernas. Este espejo fija un entorno funcional (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2), incluye un `infer.py` para imagen, video y webcam, y verifica que las predicciones coinciden caja a caja con las del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN de 3 etapas con backbone ResNeXt-101 32x4d y FPN |
| Parametros totales | 87.938.044 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija a 1333 x 800 con keep ratio) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth` en FP32) |
| Idiomas soportados | no aplica (vision; etiquetas de clase en ingles) |
| Licencia | bdd100k (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (tambien `.pth` original); config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Cascade R-CNN es un detector de dos etapas que encadena tres cabezas de clasificacion y regresion, cada una entrenada con un umbral de IoU distinto, de modo que las propuestas que sobreviven a la primera etapa se refinan con criterios mas estrictos en las siguientes. El backbone es ResNeXt-101 32x4d (convoluciones agrupadas con cardinalidad 32 y cuello de botella de 4d), inicializado desde pesos ImageNet de OpenMMLab, y el cuello FPN aporta piramides de caracteristicas a cinco niveles para detectar objetos de distinto tamano.

El entrenamiento uso el split train de BDD100K (70.000 imagenes) durante 12 epocas (schedule 1x), con SGD a learning rate 0,02, decaimiento en los steps 8 y 11, batch efectivo de 8 (4 GPUs TITAN Xp x 2 imagenes) y 104.796 iteraciones totales, finalizado el 2020-10-11. En test se aplica un umbral de score de 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No hay RLHF ni fine-tuning posterior; es un entrenamiento supervisado estandar sobre las anotaciones de deteccion del dataset.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Salida en formato BDD100K mediante `--json out.json`, con cajas, etiquetas y scores.
- Inferencia sobre imagen suelta, carpeta de imagenes, archivo de video y webcam (`python infer.py 0 --show`).
- Umbral de score configurable (`--score-thr`, por defecto 0,3) y limite de 100 detecciones por fotograma.
- Verificacion de reproducibilidad: mismas 629 cajas y scores que las predicciones de test del autor original en 20 imagenes aleatorias, tanto en GPU (RTX 4070 SUPER, TF32 desactivado) como en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje ni generacion de texto: es exclusivamente un detector.

## Casos de uso

- Auditoria de percepción en pipelines de conduccion autonoma: sirve como detector de referencia para comparar contra modelos mas modernos (DETR, YOLOv8/v11, RT-DETR) sobre el mismo split de validacion de BDD100K, con la ventaja de que sus numeros son los publicados por el equipo del dataset.
- Prototipado rapido de sistemas ADAS: el `infer.py` acepta video y webcam, lo que permite montar una demo de deteccion de coches, peatones y senales en minutos sobre una GPU de consumo.
- Extraccion de anotaciones pseudo-automaticas: con umbral bajo (0,05 en test) y salida JSON en formato BDD100K, se puede usar para pre-etiquetar frames propios y revisarlos a mano, acelerando la creacion de datasets internos.
- Analisis de escenas nocturnas y diurnas: el espejo incluye clips de validacion de dia y de noche en el banner de demo, y el modelo mantiene detecciones en condiciones de iluminacion baja (con la caida de precision esperable en clases pequenas como semaforos).
- Educacion e investigacion en vision por computador: el repo fija un entorno reproducible (Python 3.10, PyTorch 2.0.1, mmcv-full 1.7.2) que permite estudiar la implementacion de Cascade R-CNN en mmdetection sin pelearse con dependencias antiguas.
- Benchmarking de hardware: con latencias medidas de 0,09 s/imagen en RTX 4070 SUPER y 3,2 s/imagen en 8 hilos de CPU, sirve para calibrar expectativas de throughput en despliegues sin GPU.
- Deteccion de infracciones de trafico en video: la clase traffic light y traffic sign permite construir filtros basicos de senalizacion en grabaciones de flotas, siempre que se valide el recall por clase (semaforo tiene AP 24,4).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de BDD100K (10 clases, box AP en %):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 32,0 |
| AP50 | 56,6 |
| AP75 | 30,9 |
| APs (objetos pequenos) | 14,4 |
| APm (objetos medianos) | 37,5 |
| APl (objetos grandes) | 54,3 |

AP por clase:

| Clase | AP |
|---|---|
| person | 35,2 |
| rider | 25,7 |
| car | 49,8 |
| bus | 48,9 |
| truck | 46,9 |
| bike | 26,4 |
| motor | 24,2 |
| traffic light | 24,4 |
| traffic sign | 38,8 |
| train | 0,0 |

El AP de 0,0 en train refleja la escasez extrema de esa clase en el split de validacion, no un fallo de inferencia. La verificacion del espejo confirma que las predicciones coinciden con las del autor original, por lo que estos numeros son reproducibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,9 M de parametros en FP32 el peso ocupa unos 350 MB, y el pico real depende del tamano de entrada (1333 x 800) y del batch, tipicamente por debajo de 4 GB en FP32 con batch 1.
- GPU recomendadas: cualquier GPU con CUDA 11.8 y al menos 6-8 GB de VRAM; el autor verifica en una RTX 4070 SUPER (0,09 s/imagen).
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y equivalentes; tambien funciona en CPU (3,2 s/imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 sobre PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); el repo no ofrece exportacion a ONNX, TensorRT ni integracion con vLLM/llama.cpp/Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,09 s/imagen en RTX 4070 SUPER (TF32 off) y 3,2 s/imagen en 8 hilos de CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN X101-32x4d-FPN 1x (este) | 87,9 M | 1333 x 800 | mAP 32,0 / AP50 56,6 | bdd100k (solo investigacion) | Hugging Face, espejo verificado |
| Faster R-CNN R50-FPN 1x (baseline BDD100K) | no disponible en la informacion | 1333 x 800 | no disponible en la informacion | bdd100k | servidor original de BDD100K |
| Otros baselines de deteccion de BDD100K (RetinaNet, FCOS, etc.) | no disponible | no disponible | no disponible | bdd100k | servidor original de BDD100K |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada; la comparativa con detectores modernos (YOLOv8/v11, RT-DETR) requeriria reevaluarlos sobre el mismo split y protocolo, algo que este espejo no incluye.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K permite solo uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere autorizacion expresa y citar el paper de BDD100K.
- Modelo de 2020: su mAP de 32,0 esta muy por debajo de detectores actuales; no debe usarse como referencia de estado del arte, sino como baseline historico reproducible.
- Clases desbalanceadas: train obtiene AP 0,0 y clases pequenas como motor (24,2), traffic light (24,4) y bike (26,4) tienen precision baja; los objetos pequenos en general caen a APs 14,4.
- Sin cuantizacion documentada: no hay pesos GGUF, ONNX ni INT8 publicados; desplegar en produccion exige exportar y validar por cuenta propia.
- Entorno fragil: aunque el espejo fija versiones modernas, sigue dependiendo de mmcv-full 1.7.2 y mmdetection 2.28.2, que ya no reciben actualizaciones; migrar a mmdetection 3.x requiere reescribir la config.
- Riesgo de falsos positivos y negativos en condiciones fuera de dominio (lluvia intensa, noche cerrada, camaras no automotrices); el autor solo verifica reproducibilidad numerica, no robustez.
- Sin soporte multilingue ni de texto: las etiquetas de clase estan en ingles y no hay capacidad de razonamiento ni de dialogo.
- El espejo excluye la carpeta `original/*` por defecto en la descarga (`--exclude "original/*"`); si se necesita el JSON de metricas y las predicciones de test del autor, hay que descargarla aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdetection-cascade-rcnn-x101-32x4d-fpn-1x
- Modelo en Hugging Face (URL alternativa): https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-x101-32x4d-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-x101-32x4d-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
- Paper Cascade R-CNN: https://arxiv.org/abs/1712.00726
