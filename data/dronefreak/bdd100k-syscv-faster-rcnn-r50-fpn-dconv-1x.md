# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-1x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-1x` es un detector de objetos de dos etapas (Faster R-CNN) con backbone ResNet-50, cuello FPN y convoluciones deformables v2, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases propias de escenas de conduccion. No es un modelo de lenguaje: es un checkpoint de vision por computador empaquetado para la libreria MMDetection, publicado por el usuario `dronefreak` como espejo del zoo de modelos oficial de SysCV (ETH Zurich), cuyo servidor de descargas original esta caido.

El checkpoint se recupero desde la Wayback Machine (captura de 2025-02-19), se verifico contra el MD5 original de SysCV y se reempaqueto en formato safetensors, con un entorno de dependencias fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py` para inferencia sobre imagen, video o webcam. El modelo contiene 42.028.268 parametros y ocupa 0.5 GB en el repositorio.

Su relevancia practica es doble: por un lado, preserva un artefacto de investigacion que ya no estaba accesible desde su origen; por otro, ofrece un detector de referencia reproducible y ligero (0,08 s por imagen en una RTX 4070 SUPER) para tareas de deteccion en escenas de trafico, con una licencia restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50, FPN y convoluciones deformables v2 (DCNv2) |
| Parametros totales | 42.028.268 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), compatible con `.pth` de MMDetection |
| Clases detectadas | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Resolucion de entrada | 1280 x 720 (tamano nativo de BDD100K, sin redimensionado) |
| Libreria | MMDetection 2.28.2 |
| Entorno fijado | Python 3.10, torch 2.0.1, mmcv-full 1.7.2, CUDA 11.8 o CPU |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de Faster R-CNN de dos etapas: una red troncal ResNet-50 inicializada con pesos de ImageNet (`torchvision://resnet50`) extrae caracteristicas, un FPN construye una piramide multiescala y la cabeza RPN propone regiones que una segunda cabeza refina y clasifica. La innovacion principal son las convoluciones deformables v2 (DCNv2, CVPR 2019), que aprenden offsets espaciales y modulaciones por muestra, lo que mejora la adaptacion geometrica a objetos con deformaciones o escalas variables tipicas de escenas de trafico.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 12 epocas (esquema 1x), con SGD de tasa de aprendizaje 0,04, weight decay 0,0001, reducciones de learning rate en las epocas 8 y 11, y batch de 32 (8 GPU x 4), siguiendo el README de SysCV. En inferencia se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. La verificacion reportada por el autor confirma identidad bit a bit con las predicciones originales de SysCV en 20 imagenes de validacion, tanto en GPU (RTX 4070 SUPER, TF32 desactivado) como en CPU.

## Capacidades

- Deteccion de objetos en imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam.
- Deteccion de 10 clases de escenas de conduccion: peaton, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Salida en formato BDD100K mediante la opcion `--json`, pensada para evaluacion y pipelines posteriores.
- Umbral de score configurable (`--score-thr`, por defecto 0,3) para ajustar el equilibrio entre precision y recall.
- Ejecucion en GPU CUDA 11.8 o en CPU, con el mismo resultado numerico verificado en ambos casos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni capacidades de agente. Es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de peatones y vehiculos en video de trafico: el modelo procesa fotogramas a 1280 x 720 nativos y puede usarse para analitica de aforo o seguridad vial en grabaciones de camara fija.
- Preetiquetado de datos para nuevos datasets de conduccion: al ser un detector de referencia de BDD100K, sirve para generar cajas candidatas que despues se revisan manualmente, reduciendo el coste de anotacion.
- Validacion de pipelines de vision en produccion: su verificacion bit a bit contra las predicciones originales de SysCV lo convierte en una linea base fiable para comprobar que una instalacion de MMDetection reproduce resultados.
- Investigacion academica en deteccion de objetos: punto de partida reproducible para comparar variantes de backbone, FPN o DCNv2 sin depender de servidores caidos.
- Demos y prototipos de conduccion autonoma: el script `infer.py` permite probar el modelo sobre webcam en tiempo real (0,08 s por imagen en RTX 4070 SUPER) para validar ideas rapidamente.
- Analisis de escenas nocturnas y diurnas: el modelo se entreno sobre BDD100K, que incluye condiciones variadas de iluminacion, y la model card muestra detecciones en clips de dia y de noche.
- Extraccion de estadisticas de trafico: combinando la salida JSON con un contador de cajas por clase se pueden derivar metricas de flujo vehicular o presencia de peatones por franja horaria.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV) sobre BDD100K, en Box AP (%):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,1 | 57,5 | 30,5 | 15,3 | 36,8 | 53,4 |
| test | 30,9 | 54,7 | 30,2 | 15,4 | 37,5 | 48,1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 34,6 |
| rider | 25,9 |
| car | 51,6 |
| truck | 46,3 |
| bus | 48,1 |
| train | 0,0 |
| motorcycle | 24,4 |
| bicycle | 26,0 |
| traffic light | 24,9 |
| traffic sign | 38,9 |

Rendimiento de inferencia declarado: 0,08 s por imagen en una RTX 4070 SUPER y 2,8 s por imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 42 M de parametros y entrada 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor a 0,08 s por imagen; cualquier GPU con CUDA 11.8 y al menos 4-6 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, incluidas gamas medias con suficiente memoria para el tamano de entrada.
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; el repositorio incluye `infer.py` para imagen, video y webcam, y ficheros de requisitos para CUDA 11.8 y CPU.
- Latencia y throughput: 0,08 s por imagen en RTX 4070 SUPER (aproximadamente 12,5 imagenes por segundo en esa GPU); 2,8 s por imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | Faster R-CNN R50-FPN DCNv2 1x | 42,0 M | 1280 x 720 | 32,1 (val) | BDD100K (solo investigacion) | Hugging Face, espejo verificado |
| Otros detectores del zoo SysCV BDD100K | Varios (p. ej. Cascade R-CNN, FCOS) | no disponible | 1280 x 720 | no disponible en la informacion proporcionada | BDD100K / Apache-2.0 segun config | Servidor original caido; espejos no confirmados |
| Detectores genericos COCO (p. ej. Faster R-CNN R50-FPN) | Faster R-CNN R50-FPN | ~41 M | variable | no evaluado en BDD100K | Apache-2.0 / MIT segun implementacion | Amplia disponibilidad |

No se dispone de datos de benchmarks de los modelos alternativos sobre BDD100K en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre BDD100K: puede generalizar mal a dominios distintos (camaras aereas, interiores, otros paises con senalizacion diferente).
- La clase `train` obtiene AP 0,0 en validacion, lo que indica que el modelo practicamente no detecta trenes.
- Riesgo de falsos positivos y negativos en objetos pequenos (APs de 15,3) y en condiciones de baja visibilidad no representadas en el conjunto.
- Sesgos derivados del dataset: la composicion de BDD100K (ciudades de EE. UU., condiciones climaticas y horarias concretas) condiciona las clases y escenas que el modelo reconoce bien.
- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos y probablemente obtener permiso adicional.
- El checkpoint original de SysCV ya no esta disponible en su servidor; este espejo depende de una captura de Wayback Machine, aunque su integridad se verifico por MD5.
- Entorno de dependencias antiguo (torch 2.0.1, mmcv-full 1.7.2): puede requerir contenedores o entornos aislados para reproducirse en sistemas modernos.
- No es un modelo multimodal ni de lenguaje: no admite prompts en texto ni razonamiento; su unica salida son cajas y scores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-1x
- Repositorio de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_dconv_1x_det_bdd100k.py
- Paper de Deformable ConvNets v2 (CVPR 2019): https://arxiv.org/abs/1811.11168
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-dconv-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
