# infra-intelligence/vehicle-rfdetr-small

## Resumen

Vehicle RF-DETR Small es un modelo de deteccion de objetos especializado en vehiculos, desarrollado por infra-intelligence (modelo lab). Parte de los pesos publicos de RF-DETR Small preentrenados en COCO (licencia Apache-2.0) y se afina sobre imagenes de trafico de carreteras japonesas provenientes de Mapillary (CC BY-SA 4.0). El modelo detecta vehiculos y los clasifica en 9 clases disenadas para reflejar las categorias visuales del trafico japones: turismo, furgoneta, kei truck, camion pequeno, camion mediano/grande, trailer, autobus, motocicleta y vehiculo especial.

El modelo resuelve el problema del conteo de trafico a partir de imagenes o video de camaras fijas. La model card incluye codigo de conteo (`counting/`) que permite contar vehiculos que cruzan una linea o entran y salen por puertas definidas en intersecciones, usando los trackers ByteTrack y OC-SORT de Roboflow. La entrada es una imagen RGB de 512x512 que se deforma a cuadrado sin respetar el aspect ratio, y la salida es un tensor `dets6` de forma `[1, 300, 6]` con filas `[x1, y1, x2, y2, score, class_id]` en coordenadas normalizadas 0-1.

Es relevante por su enfoque de dominio especifico: en lugar de un detector generico, ofrece una taxonomia adaptada al censo de trafico japones y una agregacion documentada a las categorias oficiales de 4 y 2 grupos. El repositorio es pequeno (0,4 GB) e incluye pesos PyTorch, ONNX (opset 17) y utilidades de evaluacion y conteo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer basado en DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 512x512) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento CC BY-SA 4.0 con atribucion en NOTICE y ATTRIBUTION.csv |
| Formato de pesos | `.pth` (PyTorch, compatible con rfdetr 1.11.2, `torch.load(weights_only=True)`) y `.onnx` (opset 17, entrada 512x512 fija) |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Small, un detector de la familia DETR (transformer end-to-end con consultas de objetos) que produce directamente un conjunto fijo de 300 detecciones sin necesidad de NMS en inferencia. Se parte de pesos preentrenados en COCO y se afina con `num_classes=9` sobre imagenes de calles japonesas de Mapillary. La entrada se redimensiona a 512x512 deformando el aspect ratio con `cv2.INTER_LINEAR`; la normalizacion se realiza dentro del modelo. La salida `dets6` emite una unica clase por consulta (la de mayor score), lo que simplifica el postprocesado pero reduce el AP por clase frente a la salida multiclase nativa.

El conjunto de validacion se separo por regiones de 200 m x 200 m para evitar fuga de informacion entre train y valid (468 imagenes, 1.488 cajas). El conjunto de test usa imagenes de una region distinta no vista (429 imagenes, 1.369 cajas) y se evaluo una sola vez con el umbral 0.45 fijado en validacion. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF/DPO (no aplica a un detector). La model card advierte que `predict` puede devolver la misma caja con dos clases distintas, por lo que para conteo se recomienda NMS agnostico de clase (`with_nms(threshold=0.7, class_agnostic=True)`).

## Capacidades

- Deteccion de vehiculos en imagenes RGB con 9 clases: `car`, `van`, `kei_truck`, `small_truck`, `large_truck`, `trailer`, `bus`, `motorcycle`, `special_vehicle`.
- Deteccion tanto de vehiculos en movimiento como estacionados.
- Cajas que incluyen el cuerpo completo, espejos, carga sobresaliente y, en motocicletas, al conductor.
- Exclusion explicita de bicicletas, sillas de ruedas, cochecitos, vehiculos en anuncios o reflejos.
- Conteo de trafico en video mediante linea de cruce o puertas por carril, con trackers ByteTrack y OC-SORT.
- Agregacion documentada de las 9 clases a las categorias oficiales de censo de trafico japones (4 grupos y 2 grupos).
- Inferencia en CPU y GPU via ONNX Runtime u `rfdetr`.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o texto generativo.

## Casos de uso

- Censo de trafico urbano: procesar grabaciones de camaras fijas y contar vehiculos por clase usando `counting/count.py --line`, aprovechando la taxonomia adaptada al censo japones y la agregacion a 4 y 2 categorias.
- Analisis de intersecciones: definir puertas (`gates.json`) por carril para medir flujos de entrada y salida y matrices origen-destino entre carriles, con tracking ByteTrack/OC-SORT integrado.
- Monitorizacion de trafico en tiempo real en dispositivos de borde: el modelo es pequeno (repo de 0,4 GB) y exportable a ONNX, lo que permite desplegarlo en CPU o en GPUs de consumo para procesar streams de camaras.
- Estudios de movilidad y planificacion urbana: generar series temporales de conteo por tipo de vehiculo para calibrar modelos de demanda o evaluar el impacto de cambios de infraestructura.
- Deteccion de vehiculos especiales: identificar maquinaria de obra, quitanieves, tractores o vehiculos de mantenimiento en imagenes de carretera para inventarios o alertas operativas.
- Auditoria de aforos: verificar conteos manuales o de otros sistemas comparando la salida del modelo con la clasificacion oficial por matricula, aceptando que la clasificacion es estimada por forma.
- Investigacion en vision para trafico: servir como baseline afinado en dominio japones para experimentos de deteccion y conteo, con pesos y contrato de E/S documentados.

## Benchmarks y rendimiento

Resultados publicados en la model card (validacion: 468 imagenes, 1.488 cajas; test: 429 imagenes, 1.369 cajas; umbral 0.45):

| Metrica | Validacion | Test |
|---|---:|---:|
| AP50 | 0.750 | 0.642 |
| AP50:95 | 0.612 | 0.523 |
| AP50:95 (objetos < 32 px) | 0.218 | 0.134 |
| Precision (umbral 0.45) | 0.803 | 0.843 |
| Recall (umbral 0.45) | 0.749 (1.114/1.488) | 0.752 (1.029/1.369) |
| F1 (umbral 0.45) | 0.775 | 0.795 |
| Precision (agnostica a clase) | 0.900 | 0.920 |
| Recall (agnostica a clase) | 0.839 (1.248/1.488) | 0.820 (1.122/1.369) |

Rendimiento por clase en validacion (AP50 / AP50:95 / recall con clase correcta):

| Clase | Cajas | AP50 | AP50:95 | Recall (clase) |
|---|---:|---:|---:|---:|
| `car` | 818 | 0.881 | 0.710 | 0.819 |
| `van` | 176 | 0.713 | 0.626 | 0.591 |
| `kei_truck` | 37 | 0.733 | 0.608 | 0.649 |
| `small_truck` | 113 | 0.651 | 0.529 | 0.637 |
| `large_truck` | 182 | 0.741 | 0.584 | 0.714 |
| `trailer` | 36 | 0.643 | 0.556 | 0.500 |
| `bus` | 42 | 0.888 | 0.753 | 0.810 |
| `motorcycle` | 72 | 0.823 | 0.559 | 0.736 |
| `special_vehicle` | 12 | 0.679 | 0.579 | 0.750 |

Nota de reproduccion: al ejecutar los pesos en CPU, AP50 = 0.750 (precision 0.803, recall 0.749); con la salida ONNX `dets6` (una clase por caja) AP50 = 0.695 (precision 0.805, recall 0.739), segun `eval/valid_reproduced.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,4 GB) y la arquitectura RF-DETR Small, cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM (RTX 3060/4060 en adelante); A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, incluidas RTX de gama media y baja; tambien funciona en CPU segun la reproduccion documentada.
- Opciones de despliegue: ONNX Runtime (ejemplo `examples/predict_onnx.py`), libreria `rfdetr` 1.11.2 para PyTorch, y el pipeline de conteo con `trackers` y `supervision`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vehicle RF-DETR Small | no disponible | 512x512 fija | AP50 0.642 en test (dominio japones) | Apache-2.0 | Hugging Face |
| RF-DETR Small (base COCO) | no disponible | 512x512 (configurable) | COCO generico, sin clases de trafico japones | Apache-2.0 | GitHub roboflow/rf-detr |
| YOLOv8/YOLO11 (variantes small) | no disponible | configurable | COCO generico | AGPL-3.0 o licencia comercial | Ultralytics |

La comparativa cuantitativa frente a alternativas no esta disponible en la informacion proporcionada; los datos de RF-DETR base y YOLO corresponden a conocimiento general y no a mediciones publicadas en esta ficha.

## Limitaciones y advertencias

- La clasificacion es por apariencia, no por matricula; los conteos por categoria oficial (4 y 2 grupos) son estimaciones, no equivalen al censo real.
- Las furgonetas de registro particular (wagon) se cuentan como vehiculo de carga pequeno; los light van con forma de familiar caen en `car`, sesgando a la baja el conteo de carga pequena y al alza el de turismos.
- Camiones de 2 toneladas anchos pueden estar registrados como carga ordinaria, lo que introduce error en la agregacion.
- Rendimiento bajo en objetos pequenos: AP50:95 de 0.218 en validacion y 0.134 en test para cajas menores de 32 px.
- Menor recall en clases poco representadas: `trailer` (0.500), `van` (0.591), `small_truck` (0.637) y `kei_truck` (0.649).
- `predict` puede devolver la misma caja con dos clases; es obligatorio aplicar NMS agnostico de clase para conteo.
- La salida ONNX `dets6` emite una sola clase por caja, lo que reduce el AP por clase (0.695 frente a 0.750 en AP50).
- Entrenado exclusivamente con imagenes de Japon; el rendimiento en otros paises o tipos de vehiculo no esta validado.
- La entrada se deforma a cuadrado sin respetar el aspect ratio, lo que puede afectar a objetos muy alargados.
- No detecta bicicletas, sillas de ruedas ni cochecitos; tampoco vehiculos en anuncios o reflejos.
- La licencia Apache-2.0 cubre pesos y codigo, pero los datos de entrenamiento son CC BY-SA 4.0 y requieren atribucion segun `NOTICE` y `ATTRIBUTION.csv`.
- Riesgo de alusion a falsos positivos en escenas con oclusiones densas o iluminacion adversa no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/infra-intelligence/vehicle-rfdetr-small
- Repositorio RF-DETR (modelo base): https://github.com/roboflow/rf-detr
- Referencia de categorias de censo (Fukui): https://www.pref.fukui.lg.jp/doc/douken/census/h22census_d/fil/001.pdf
- Paper asociado (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
