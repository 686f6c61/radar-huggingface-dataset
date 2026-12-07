# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-3x` es un detector de objetos de dos etapas (Faster R-CNN con backbone ResNet-50, cuello FPN y convoluciones deformables v2) especializado en escenas de conduccion autonoma sobre el conjunto de datos BDD100K. No es un modelo de lenguaje: es un checkpoint de vision por computador entrenado para localizar y clasificar diez categorias de objetos tipicas de la via (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). Lo publica el usuario `dronefreak` como espejo del zoo de modelos de SysCV (ETH Zurich), cuya infraestructura de descarga original esta caida, y anade un entorno fijado y un script de inferencia (`infer.py`) que aceptan imagen, carpeta, video o webcam.

La relevancia actual del checkpoint es practica: reproduce exactamente los pesos y predicciones del modelo original de SysCV (verificados por MD5 y por igualdad de cajas y puntuaciones en GPU y CPU), pero en un paquete instalable con dependencias fijadas (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y pesos en `safetensors`. Esto lo convierte en una pieza util como linea base reproducible para deteccion en escenas de conduccion, para comparar contra detectores modernos y para prototipos de percepcion en vehiculos.

El modelo tiene 42.028.268 parametros, un tamano de repositorio de 0,4 GB y una licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro. No dispone de informacion declarada sobre idiomas (es un modelo visual) ni sobre cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ResNet-50, FPN y convoluciones deformables v2 (DCNv2) |
| Parametros totales | 42.028.268 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos completos en safetensors y `.pth`) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | BDD100K (`license: other`, `license_name: bdd100k`): uso educativo, de investigacion y sin animo de lucro; la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensor a tensor al `.pth` original; configuracion en `config.json` y `original_config.py` |
| Tarea | Deteccion de objetos (pipeline `object-detection`) |
| Libreria | mmdetection |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Entrada | 1280 x 720 RGB, media y desviacion tipica de ImageNet, sin redimensionado |
| Post-proceso | Umbral de score 0.05, NMS con IoU 0.5, maximo 100 cajas por imagen |

## Arquitectura y entrenamiento

El modelo sigue la familia Faster R-CNN: una red troncal ResNet-50 inicializada con pesos de ImageNet (`torchvision://resnet50`), un cuello Feature Pyramid Network que combina caracteristicas multiescala, y una cabeza de deteccion de dos etapas (RPN mas clasificador y regresor de cajas). La innovacion principal es el uso de Deformable ConvNets v2 (DCNv2), descrito en el paper *Deformable ConvNets v2: More Deformable, Better Results* (CVPR 2019, arXiv:1811.11168), que sustituye las convoluciones estandar por convoluciones con offsets y modulacion aprendidos, mejorando la adaptacion a geometrias no rigidas como peatones y ciclistas.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0.04, weight decay 0.0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 4, segun el README de SysCV) y entrenamiento multiescala con 6 escalas entre (1280, 600) y (1280, 720). La entrada se mantiene a la resolucion nativa de BDD100K (1280 x 720) sin redimensionado. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable al tratarse de un detector de vision y no de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: peatones, riders, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico.
- Localizacion con cajas delimitadoras y puntuacion de confianza por instancia, con umbral de score configurable (por defecto 0.3 en `infer.py`; 0.05 en la evaluacion).
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video o webcam (indices de dispositivo), con salida visual y exportacion en formato BDD100K mediante `--json`.
- Ejecucion en GPU (CUDA 11.8) y en CPU (8 hilos), con resultados identicos verificados en ambos modos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Linea base reproducible para investigacion en deteccion sobre BDD100K: el checkpoint permite replicar los resultados de SysCV sin depender de su host caido, usando el entorno fijado y comparando con las predicciones archivadas en `original/`.
- Prototipado de percepcion en conduccion autonoma: el modelo detecta peatones, vehiculos y senalizacion a 1280 x 720 nativo, lo que encaja en pipelines de percepcion de nivel academicos o pruebas de concepto con camaras de salpicadero.
- Analisis de video de trafico: `infer.py` procesa ficheros de video completos y permite extraer detecciones por fotograma en JSON para estudiar flujos de vehiculos, ocupacion de carril o presencia de peatones.
- Evaluacion comparativa de detectores: sirve como referencia clasica (Faster R-CNN + DCNv2) frente a detectores mas modernos (YOLO, DETR, RT-DETR) midiendo AP por clase y por tamano de objeto en el mismo conjunto de validacion.
- Demostracion en tiempo real con webcam: con 0,08 s/imagen en una RTX 4070 SUPER, el modelo puede ejecutarse a unos 12 FPS en GPU de gama alta para demos interactivas de deteccion en directo.
- Etiquetado asistido y pre-anotacion: las detecciones con score alto pueden usarse para pre-anotar nuevas imagenes de escenas de conduccion y acelerar la creacion de datasets propios, siempre respetando la licencia BDD100K.
- Auditoria de robustez dia/noche: el espejo incluye clips de validacion diurnos y nocturnos con detecciones, utiles para estudiar la degradacion del detector en condiciones de baja iluminacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de las puntuaciones de SysCV; el AP de test proviene de su tabla del zoo, ya que el fichero de scores no fue archivado). El valor de validacion esta marcado como no verificado en el model-index.

| Metrica | Valor |
|---|---|
| Box AP (val) | 33,2 |
| AP50 (val) | 58,6 |
| AP75 (val) | 31,8 |
| APs (val) | 16,1 |
| APm (val) | 38,0 |
| APl (val) | 55,1 |
| Box AP (test) | 32,4 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,0 |
| rider | 27,3 |
| car | 52,2 |
| truck | 48,2 |
| bus | 50,1 |
| train | 0,0 |
| motorcycle | 26,5 |
| bicycle | 27,3 |
| traffic light | 25,0 |
| traffic sign | 39,5 |

No se han publicado en la informacion disponible resultados comparativos con otros detectores sobre el mismo split.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 42 millones de parametros en precision completa y entrada de 1280 x 720, el checkpoint ocupa aproximadamente 0,4 GB en disco y requiere un consumo de memoria moderado, apto para GPUs de consumo.
- GPU verificada por el autor: RTX 4070 SUPER (CUDA 11.8, TF32 desactivado), con 0,08 s/imagen.
- CPU: 2,8 s/imagen con 8 hilos, lo que permite ejecucion sin GPU para pruebas y lotes pequenos.
- Cabe en GPU de consumo: si, incluidas tarjetas con 8 GB o menos de VRAM por el tamano del modelo; no se especifica el minimo exacto.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); el script `infer.py` cubre imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: unas 12,5 imagenes por segundo en RTX 4070 SUPER y unas 0,36 imagenes por segundo en CPU de 8 hilos, segun los tiempos declarados.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores evaluados sobre el mismo split de BDD100K, por lo que no es posible ofrecer una comparativa numerica fiable. A modo de contexto cualitativo, este checkpoint se situa en la familia de detectores de dos etapas con backbone ResNet-50 y FPN, y su alternativa directa es el resto de modelos del zoo de SysCV para BDD100K (por ejemplo, variantes con otros backbones o cabezas), que no se detallan aqui. Frente a detectores de una etapa mas recientes, la comparacion requeriria ejecutar ambos sobre la misma validacion, dato no disponible.

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R50-FPN DCN 3x) | 42,0 M | imagen 1280 x 720 | 33,2 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros modelos del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caido |
| Detectores de una etapa modernos | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos y probablemente no esta permitido sin autorizacion adicional.
- El AP de la clase `train` es 0,0 en validacion, lo que indica que el modelo no detecta trenes de forma util en la practica.
- Rendimiento modesto en objetos pequenos (APs 16,1) y en clases minoritarias como semaforos (25,0), bicicletas (27,3) y motocicletas (26,5); el AP global de 33,2 es bajo frente a detectores modernos.
- Riesgo de falsos negativos y positivos en condiciones adversas (noche, lluvia, deslumbramiento), aunque el espejo incluye demos diurnas y nocturnas; no se aportan metricas desagregadas por condicion.
- El modelo solo detecta las 10 clases de BDD100K; cualquier objeto fuera de ese conjunto se ignorara o clasificara erroneamente.
- No procesa lenguaje ni texto: no debe presentarse como un modelo conversacional ni usarse para tareas de NLP.
- Dependencia de un stack antiguo (mmdetection 2.x, torch 2.0.1) que puede complicar la integracion en entornos modernos; el autor lo fija deliberadamente por compatibilidad.
- El AP de validacion esta marcado como no verificado en el model-index; la verificacion del autor se limita a la igualdad de cajas y scores con las predicciones archivadas de SysCV, no a una reevaluacion independiente del conjunto completo.
- El host original de SysCV (`dl.cv.ethz.ch`) esta offline; la procedencia de los pesos depende de una captura de Wayback Machine del 19 de febrero de 2025, aunque el MD5 coincide con el fichero de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-3x/blob/main/LICENSE.txt
- Zoo de modelos BDD100K de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_dconv_3x_det_bdd100k.py
- Paper de Deformable ConvNets v2: https://arxiv.org/abs/1811.11168
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
