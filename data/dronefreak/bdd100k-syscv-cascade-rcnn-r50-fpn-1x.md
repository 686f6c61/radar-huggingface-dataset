# dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-1x

## Resumen

Cascade R-CNN R50-FPN 1x sobre BDD100K es un detector de objetos de dos etapas entrenado para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original alojado en `dl.cv.ethz.ch` ya no esta disponible, por lo que este repositorio recupera los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) y los empaqueta con un entorno fijado y un script de inferencia. El modelo detecta diez clases de BDD100K: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico.

Tecnicamente es una implementacion clasica de Cascade R-CNN con backbone ResNet-50 e FPN, entrenada durante 12 epochs (el calendario "1x" de mmdetection) sobre las 70.000 imagenes del split de entrenamiento de BDD100K. No es un modelo generativo ni un LLM: es un detector puro de vision por computador con 69,2 millones de parametros, pensado para evaluacion y reproduccion de resultados academicos en deteccion de escenas de conduccion.

Su relevancia actual es fundamentalmente de reproducibilidad: permite verificar resultados publicados (32,4 AP en validacion) sin depender de un host caido, con pesos cuyo MD5 coincide con el original y con inferencia validada tanto en GPU como en CPU. Es una pieza util para investigacion en conduccion autonoma y para comparar contra detectores mas modernos con un baseline solido y bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ResNet-50 e FPN (dos etapas, tres cabezas en cascada) |
| Parametros totales | 69.232.636 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; incluye `config.json` y `original_config.py` |
| Tamano del repositorio | 0,7 GB |
| Entrada | RGB 1280 x 720 (resolucion nativa de BDD100K, sin redimensionado), normalizacion ImageNet |
| Post-proceso | Umbral de score 0,05, NMS con IoU 0,5, maximo 100 cajas por imagen |
| Framework | mmdetection 2.28.2, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |

## Arquitectura y entrenamiento

Cascade R-CNN es una arquitectura de deteccion en dos etapas que encadena varias cabezas de clasificacion y regresion con umbrales de IoU crecientes, de forma que cada etapa refina las propuestas de la anterior con un criterio de calidad mas estricto. El backbone es un ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), sobre el que se anade una Feature Pyramid Network para detectar objetos a distintas escalas. La cabeza final produce cajas y puntuaciones para las diez clases de BDD100K.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epochs con SGD (learning rate 0,04, weight decay 0,0001, decaimiento en los epochs 8 y 11) y batch de 32 en 8 GPUs (4 imagenes por GPU), segun el README de SysCV. No se documenta RLHF, DPO ni tecnicas de alineacion, logicamente por tratarse de un detector. La innovacion practica del repositorio no esta en el modelo sino en el empaquetado: entorno reproducible con `uv`, script `infer.py` para imagen, carpeta, video o webcam, salida en formato BDD100K via `--json`, y verificacion estricta de que los tensores cargados coinciden con los del checkpoint original.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para diez clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Deteccion sobre video: `infer.py` acepta archivos de video y webcam, procesando fotograma a fotograma.
- Salida estructurada en formato BDD100K mediante la opcion `--json`, util para pipelines de evaluacion.
- Umbral de confianza configurable (`--score-thr`, por defecto 0,3) y limite de 100 cajas por imagen.
- Inferencia en GPU y en CPU con resultados identicos (verificado por el autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion.

## Casos de uso

- Reproduccion de resultados academicos: cargar el checkpoint con la config de SysCV y comparar las predicciones de validacion contra los ficheros de scores archivados, gracias a que el MD5 de los pesos coincide con el original.
- Baseline para investigacion en deteccion en conduccion: punto de partida solido (32,4 AP en val) contra el que medir detectores mas modernos sobre el mismo split de BDD100K.
- Prototipado de sistemas ADAS: el detector identifica peatones, vehiculos y senales en fotogramas de camara frontal, adecuado para experimentos de percepcion en entornos controlados.
- Analisis de escenas diurnas y nocturnas: el autor incluye una demo sobre dos clips de validacion (uno de dia y otro de noche), lo que permite evaluar el comportamiento en condiciones de iluminacion distintas.
- Anotacion asistida: generar pre-anotaciones en formato BDD100K con `--json` para acelerar el etiquetado manual de nuevos clips de conduccion.
- Educacion y docencia: ejemplo completo y reproducible de un pipeline mmdetection 2.x con entorno fijado, util para ensenar deteccion en dos etapas con cascada.
- Verificacion de infraestructura: al funcionar igual en GPU y CPU y con tiempos medidos (0,07 s/imagen en RTX 4070 SUPER, 2,5 s/imagen en 8 hilos de CPU), sirve para validar entornos de inferencia antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de scores de SysCV; no verificados de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,4 | 56,3 | 31,6 | 15,1 | 37,3 | 54,3 |
| test | 31,2 | 53,5 | 31,0 | 15,6 | 37,8 | 48,4 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 35,3 |
| rider | 25,8 |
| car | 52,7 |
| truck | 46,3 |
| bus | 48,3 |
| train | 0,0 |
| motorcycle | 24,4 |
| bicycle | 25,0 |
| traffic light | 25,9 |
| traffic sign | 40,4 |

Rendimiento de inferencia medido por el autor: 0,07 s/imagen en una RTX 4070 SUPER y 2,5 s/imagen en 8 hilos de CPU. La clase train obtiene 0,0 AP, lo que refleja su escasisima presencia en el split de validacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 69,2 M de parametros en fp32 (unos 277 MB de pesos) y entrada de 1280 x 720, la huella es modesta y cabe holgadamente en GPUs de consumo con 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8 compatible; el autor verifica en una RTX 4070 SUPER. Para lotes grandes o entrenamiento, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 4-8 GB de VRAM.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno CUDA 11.8 o CPU proporcionado en el repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (aproximadamente 14 imagenes por segundo por GPU) y 2,5 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN R50-FPN 1x (este) | 69,2 M | 1280 x 720 | 32,4 | bdd100k (investigacion) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) | Host original caido; accesible via Wayback |
| Detectores YOLO contemporaneos | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de resultados comparables de otros modelos sobre el mismo split de BDD100K, por lo que no es posible establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos y probablemente licenciar el dataset por separado.
- Modelo antiguo: el calendario 1x y la ausencia de aumentos o tecnicas modernas implican un rendimiento claramente inferior al de detectores actuales; no debe tomarse como referencia de estado del arte.
- Clase train sin detecciones utiles (0,0 AP) y clases minoritarias (rider, motorcycle, bicycle) con AP bajo, lo que limita su uso en escenarios con esos objetos.
- Riesgo de falsos negativos y positivos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la informacion disponible.
- Sesgos del dataset BDD100K: geografia (predominantemente Estados Unidos), condiciones de captura y distribucion de clases; el modelo hereda esos sesgos.
- Dependencia de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1), lo que complica la integracion en entornos modernos y puede requerir contenedores o entornos virtuales aislados.
- Procedencia de los pesos: recuperados de la Wayback Machine; aunque el MD5 coincide con el original, conviene verificar la integridad en cualquier despliegue en produccion.
- Sin garantias de soporte ni mantenimiento por parte del autor original (SysCV); el espejo es de un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Zoo de modelos SysCV BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_r50_fpn_1x_det_bdd100k.py
- Paper de Cascade R-CNN: https://arxiv.org/abs/1712.00726
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
