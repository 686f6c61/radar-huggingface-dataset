# enazif/mayaku-m-det-street

## Resumen

mayaku-m-det-street es un modelo de deteccion de objetos orientado a escenas de calle, desarrollado por enazif dentro del proyecto Mayaku. Resuelve la deteccion en tiempo real de 22 clases relevantes para entornos viarios (personas, vehiculos, micromovilidad, senaletica, matricula y rostro) sin necesidad de datos ni entrenamiento adicional: se usa tal cual viene. Es relevante porque cubre un nicho concreto, la vision para dashcam, drones y vistas aereas, con un modelo de peso medio que prioriza la precision en objetos pequenos y lejanos.

El modelo es la variante medium de la familia street de Mayaku, con 32,4 millones de parametros y salida de cajas (no mascaras). Alcanza un Box AP de 56,8 en COCO AP@[.50:.95] sobre un conjunto de validacion propio de 17.712 imagenes, y se distribuye con exportaciones listas para ONNX, TensorRT, OpenVINO y Core ML, incluida cuantizacion int8, lo que lo hace desplegable en CPU, GPU y NPU.

Su interes practico esta en el rendimiento end-to-end: 6,42 ms por fotograma 1920x1080 en fp16 y 3,94 ms en int8 sobre una RTX 3060, 34,8 ms en int8 sobre un Intel i9-10900X y 26,4 ms en un Apple M1 Max usando el Neural Engine. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; grafo de cinco operaciones tras exportacion) |
| Parametros totales | 32,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch), ONNX, TensorRT, OpenVINO IR (fp16 e int8), Core ML .mlpackage (fp16) |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del backbone ni del cabezal de deteccion. La model card indica que, tras la exportacion, el modelo se reduce a un grafo de cinco operaciones planas que puede ejecutarse en cualquier runtime y NPU, lo que sugiere un diseno deliberadamente simple y portable. La salida son mapas crudos de la red que el predictor de Mayaku decodifica a cajas.

El conjunto de validacion empleado para medir precision consta de 17.712 imagenes procedentes de Objects365, COCO, Wikimedia Commons y fuentes de dron y aereas, con 22 clases y metrica COCO AP@[.50:.95]. No se especifican en la informacion proporcionada el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes y fotogramas de video con salida de cajas, puntuaciones y etiquetas de clase.
- 22 clases agrupadas en personas (person, face, helmet), micromovilidad y asistencia (bicycle, e-scooter, motorcycle, wheelchair, stroller), vehiculos (car, truck, bus, emergency vehicle, train, three-wheeler, construction vehicle, trailer), objetos de via (license plate, traffic light, safety sign, stop sign, traffic cone) y otros (animal).
- Deteccion especifica de matricula y rostro, pensada para anonimizar material antes de almacenarlo o compartirlo.
- Funcionamiento en escenas de dashcam, dron y vistas aereas, con especial atencion a objetos pequenos y lejanos.
- Exportacion a ONNX, TensorRT, OpenVINO y Core ML, con cuantizacion int8 incluida.
- Ejecucion en CPU Intel, GPU NVIDIA, Apple Neural Engine y NPU a traves de los formatos exportados.
- Inferencia en tiempo real: apto para procesamiento de video a alta frecuencia de fotogramas.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje; es exclusivamente un modelo de vision.

## Casos de uso

- Analisis de trafico en directo desde camaras de vigilancia: el modelo procesa fotogramas 1920x1080 en 3,94 ms con int8 en una RTX 3060, lo que permite analizar varias camaras simultaneamente en una sola GPU y contar vehiculos, peatones y bicicletas por carril.
- Anonimizacion de grabaciones de dashcam: al detectar rostros y matriculas como clases propias, se puede aplicar desenfoque automatico antes de almacenar o publicar el material, cumpliendo requisitos de privacidad.
- Procesamiento de video aereo con drones: la variante medium esta pensada para objetos pequenos y lejanos, lo que la hace adecuada para inventario de vehiculos en aparcamientos, inspeccion de infraestructuras o conteo de peatones en eventos multitudinarios.
- Sistemas de asistencia a la conduccion en vehiculos embebidos: la exportacion a Core ML fp16 permite ejecutar el modelo en el Neural Engine de un M1 Max a 26,4 ms por fotograma, y la version int8 en OpenVINO corre a 34,8 ms en un i9-10900X, viable para prototipos de ADAS en hardware de consumo.
- Deteccion de senaletica y elementos de via para mantenimiento: las clases safety sign, stop sign, traffic light y traffic cone permiten inventariar el estado de la senaletica en imagenes capturadas por vehiculos de flota.
- Analisis de micromovilidad urbana: las clases e-scooter, bicycle, wheelchair y stroller permiten estudiar flujos de usuarios vulnerables en cruces y aceras, con la distincion entre patinetes de pie y sentados incluida en la taxonomia.
- Control de acceso o seguridad perimetral: la deteccion de persona, face y helmet permite filtrar presencia humana y verificar el uso de casco en entornos industriales o de obra.
- Procesamiento por lotes de archivos historicos: con la API de Python y el predictor de Mayaku se puede recorrer un directorio de imagenes y extraer cajas y etiquetas sin necesidad de entrenar ni ajustar nada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion street (17.712 imagenes, 22 clases, COCO AP@[.50:.95]):

| Modelo | Box AP | AP50 | AP small | AP large | Mask AP |
|---|---:|---:|---:|---:|---:|
| street nano | 43,9 | 60,0 | 23,7 | 62,8 | 35,2 |
| street medium | 56,8 | 72,1 | 34,3 | 73,2 | 45,5 |

Tiempos end-to-end por fotograma 1920x1080, lote 1, mediana de 1.000 fotogramas en RTX 3060:

| Precision | Tiempo |
|---|---:|
| fp16 | 6,42 ms |
| int8 | 3,94 ms |

Rendimiento en otras plataformas (mediana de 60 fotogramas, 1920x1080):

| Plataforma | Precision | Tiempo |
|---|---|---:|
| Intel i9-10900X (OpenVINO) | int8 | 34,8 ms |
| Apple M1 Max (Core ML, Neural Engine) | fp16 | 26,4 ms |

En las 1.500 imagenes de validacion street, la version OpenVINO int8 mantiene un Box AP dentro de 0,3 puntos del fp32. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo de deteccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 32,4 M de parametros, el peso en fp16 ronda los 65 MB y en int8 unos 33 MB, por lo que la memoria necesaria es minima y el cuello de botella esta en el procesamiento de imagenes de alta resolucion.
- GPU recomendadas: RTX 3060 o superior para tiempo real en fp16 e int8; A100 y H100 para despliegues de alta concurrencia con multiples flujos de video.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA con soporte TensorRT, incluidas las gamas RTX 30 y 40.
- CPU: funciona en Intel con OpenVINO int8 a 34,8 ms por fotograma en un i9-10900X.
- Apple Silicon: ejecutable en el Neural Engine via Core ML fp16, con 26,4 ms por fotograma en M1 Max; requiere macOS 13 o iOS 16 o superior.
- Opciones de despliegue: runtime propio de Mayaku (pip install mayaku), ONNX Runtime, TensorRT, OpenVINO, Core ML. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,42 ms fp16 y 3,94 ms int8 por fotograma en RTX 3060, lo que equivale a mas de 150 y 250 fotogramas por segundo respectivamente en lote 1.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Box AP | Mask AP | Licencia | Formatos |
|---|---|---:|---:|---:|---|---|
| mayaku-m-det-street | 32,4 M | cajas | 56,8 | no aplica | Apache 2.0 | pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-m-seg-street | 32,7 M | cajas y mascaras | 56,8 | 45,5 | Apache 2.0 | pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-n-det-street | 5,2 M | cajas | 43,9 | no aplica | Apache 2.0 | pth, ONNX, TensorRT, OpenVINO, Core ML |
| mayaku-n-seg-street | 5,3 M | cajas y mascaras | 43,9 | 35,2 | Apache 2.0 | pth, ONNX, TensorRT, OpenVINO, Core ML |

La comparativa con detectores genericos como YOLO no esta disponible en la informacion proporcionada, ya que las metricas de Mayaku se calculan sobre su propio conjunto de validacion street y no son directamente comparables con COCO estandar.

## Limitaciones y advertencias

- La taxonomia de clases difiere de COCO: car agrupa turismos, furgonetas, SUV y pickups; truck solo vehiculos pesados; train incluye tranvias; animal agrupa perros, gatos, caballos, ganado, ovejas, aves y ciervos en una sola clase.
- No detecta senaletica de nombres de calle, direccion ni carteles de comercio: solo senaletica reglamentaria y de advertencia, mas stop sign como clase propia.
- El modelo entrega cajas, no mascaras; para segmentacion es necesario usar la variante mayaku-m-seg-street.
- Los resultados de precision se han medido sobre un conjunto de validacion propio, no sobre benchmarks estandar, por lo que la comparacion con otros detectores requiere cautela.
- Al ser un detector puro, no tiene capacidad de razonamiento, lenguaje ni tool calling; su uso queda limitado a percepcion visual.
- No se documentan sesgos conocidos en la informacion disponible; como cualquier detector entrenado con datos de calle, puede presentar menor rendimiento en condiciones de iluminacion, clima o geografia poco representadas.
- La exportacion a Core ML entrega los mapas crudos de la red: en Swift es necesario decodificar las cajas manualmente, ya que el predictor de Mayaku solo esta disponible en Python.
- La version Core ML requiere macOS 13 o iOS 16 o superior.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enazif/mayaku-m-det-street
- Repositorio del proyecto Mayaku: https://github.com/emrahnazif/mayaku
- Documentacion de exportacion: https://emrah.fr/mayaku/deployment/export/
- Modelo nano det street: https://huggingface.co/enazif/mayaku-n-det-street
- Modelo nano seg street: https://huggingface.co/enazif/mayaku-n-seg-street
- Modelo medium seg street: https://huggingface.co/enazif/mayaku-m-seg-street
- Imagen de ejemplo del proyecto: https://raw.githubusercontent.com/emrahnazif/mayaku/main/docs/assets/mayaku-street.webp
