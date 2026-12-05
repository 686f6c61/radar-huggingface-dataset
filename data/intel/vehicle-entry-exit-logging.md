# Intel/vehicle-entry-exit-logging

## Resumen

Vehicle Entry/Exit Logging es un paquete de inferencia publicado por Intel en Hugging Face que implementa un caso de uso de analitica para metro (transporte urbano): deteccion de vehiculos, seguimiento entre fotogramas y registro de eventos de entrada y salida cuando un vehiculo cruza una linea virtual configurable. No es un modelo entrenado desde cero por Intel, sino un pipeline empaquetado sobre un detector base: por defecto YOLO26 de Ultralytics (variantes yolo26n, yolo26s, yolo26m, yolo26l), con DETR (detr-resnet-50 de Facebook) como alternativa. La deteccion se exporta a OpenVINO IR y se puede cuantizar a INT8 con NNCF, mientras que la logica de tracking (BoT-SORT) y de cruce de linea se ejecuta como una capa fina de post-proceso.

El interes practico del paquete es que combina un detector de vehiculos en tiempo real con la infraestructura de despliegue de Intel (OpenVINO Runtime y DLStreamer) y ofrece un script de exportacion y cuantizacion reproducible. Las clases detectadas se limitan a las categorias de vehiculos de COCO: car (2), motorcycle (3), bus (5) y truck (7). El repositorio incluye un ejemplo OpenVINO que filtra la clase car, aplica un tracking de centroides simple y registra un evento de entrada o salida con marca de tiempo cuando el centroide cruza una linea horizontal situada al 60 % de la altura del fotograma.

El modelo esta pensado para despliegue en el borde sobre hardware Intel (CPU, GPU integrada o NPU), con variantes ligeras recomendadas para alta tasa de fotogramas y variantes mayores para mejorar el recall de vehiculos lejanos. La licencia del repositorio es MIT, aunque conviene tener en cuenta que los pesos de YOLO26 se distribuyen bajo AGPL-3.0 y los de DETR bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de deteccion + tracking: YOLO26 (detector CNN en tiempo real, por defecto) o DETR (transformer sin NMS, alternativa); tracking BoT-SORT y cruce de linea como post-proceso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF, mixed-precision) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | MIT (repositorio); pesos base: AGPL-3.0 (YOLO26) y Apache-2.0 (DETR) |
| Formato de pesos | OpenVINO IR (.xml/.bin); exportacion desde PyTorch (Ultralytics / Hugging Face Transformers) |
| Entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Salida | [1, 300, 6] (YOLO26); [1, 100, 6] (DETR) |
| Clases detectadas | car (2), motorcycle (3), bus (5), truck (7) |
| Hardware soportado | CPU, GPU, NPU (Intel) |
| Variantes | yolo26n, yolo26s, yolo26m, yolo26l; detr-resnet-50 |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: reutiliza detectores preentrenados sobre COCO. YOLO26 es un detector en tiempo real de Ultralytics orientado a despliegue en el borde; DETR es un detector basado en transformer, sin supresion de no maximos (NMS), entrenado sobre COCO y publicado por Facebook. El script de exportacion embebe en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo esquema de salida y los mismos identificadores de clase, lo que permite intercambiarlos sin cambiar el codigo de la aplicacion.

Sobre la deteccion se aplica seguimiento multiobjeto con BoT-SORT y una capa de post-proceso de cruce de linea que genera eventos direccionales de entrada y salida. La cuantizacion INT8 se realiza con NNCF en modo post-entrenamiento, con precision mixta. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento de los detectores base, ni si hubo etapas de ajuste adicionales por parte de Intel.

## Capacidades

- Deteccion de vehiculos en imagenes y video para las clases car, motorcycle, bus y truck.
- Seguimiento multiobjeto entre fotogramas con BoT-SORT, asignando identificadores persistentes a cada vehiculo.
- Registro de eventos direccionales de entrada y salida al cruzar una linea virtual configurable, con marca de tiempo del video.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO Runtime, con seleccion de dispositivo por cadena de configuracion.
- Cuantizacion INT8 para reducir latencia y huella de memoria en el borde.
- Integracion con DLStreamer para construir grafos de video analitico.
- Intercambio de detector (YOLO26 o DETR) sin cambios en el codigo de la aplicacion, gracias al esquema de salida unificado.
- No incluye capacidades de lenguaje natural, tool calling, agentes ni modos de razonamiento: es un componente de vision por computador.

## Casos de uso

- Gestion de aparcamientos: contar entradas y salidas de vehiculos en un garage colocando una linea virtual en el carril de acceso; las variantes yolo26n y yolo26s permiten procesar varias camaras a alta tasa de fotogramas en una sola CPU.
- Analitica de peajes: registrar cada vehiculo que cruza el punto de peaje con su marca de tiempo y direccion, generando un log util para conciliacion y auditoria de trafico.
- Monitorizacion de flotas y cocheras: seguir la entrada y salida de autobuses y camiones en depositos, usando las variantes mayores (yolo26m, yolo26l) cuando los vehiculos aparecen lejos de la camara.
- Analisis de flujo de trafico: medir el flujo direccional en intersecciones mediante varias lineas virtuales, aprovechando el tracking para evitar doble conteo del mismo vehiculo.
- Despliegue en el borde sin GPU dedicada: ejecutar la inferencia INT8 en la NPU o GPU integrada de un equipo Intel, manteniendo el video en local y reduciendo el ancho de banda hacia el centro de datos.
- Integracion en pipelines de videovigilancia existentes: insertar el componente en un grafo de DLStreamer junto con otras etapas de analitica, sustituyendo el detector por DETR cuando se requiera una licencia permisiva en el detector.
- Prototipado rapido de analitica de accesos: usar el script de exportacion y cuantizacion para generar el IR en minutos y validar el caso de uso sobre el video de ejemplo incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de detectores ligeros exportados a OpenVINO IR, la huella es reducida, especialmente en INT8, pero no se proporcionan cifras.
- GPU recomendadas: GPU integradas de Intel (se soportan GPU y NPU en la matriz de compatibilidad); no se especifican modelos discretos concretos.
- Compatibilidad por precision: FP32 en CPU y GPU (no en NPU); FP16 en CPU, GPU y NPU; INT8 en CPU, GPU y NPU.
- Cabe en hardware de consumo: si, sobre equipos Intel con CPU, GPU integrada o NPU, al ser un detector de tiempo real cuantizable a INT8.
- Opciones de despliegue: OpenVINO Runtime (muestra openvino_sample.py) y DLStreamer; exportacion desde Ultralytics o Hugging Face Transformers; cuantizacion con NNCF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que YOLO26 ofrece el maximo throughput en el borde y que DETR es mas pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia de pesos | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | Detector CNN en tiempo real | 640 x 640 | [1, 300, 6] | AGPL-3.0 | Maximo throughput en el borde; cuatro variantes de tamano |
| DETR (detr-resnet-50) | Detector transformer sin NMS | 800 x 800 | [1, 100, 6] | Apache-2.0 | Mas pesado y menor tasa de fotogramas; licencia permisiva |
| BoT-SORT (componente de tracking) | Seguimiento multiobjeto | no aplica | IDs de pista | no disponible | Se usa como capa de post-proceso sobre la deteccion |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo detecta cuatro clases de vehiculos de COCO; no cubre peatones, bicicletas ni otros objetos.
- El ejemplo OpenVINO incluido usa un tracking de centroides simple y una linea horizontal fija al 60 % de la altura del fotograma; para produccion hay que adaptar la logica de cruce y el tracking (la descripcion del caso de uso menciona BoT-SORT, pero el ejemplo simplifica).
- La salida de video del ejemplo muestra solo las cajas de deteccion, sin superponer el contador ni la linea, lo que limita su uso directo para inspeccion visual.
- Riesgo de falsos positivos y de doble conteo en escenas con oclusiones, vehiculos muy cercanos o cambios bruscos de iluminacion; no se documentan metricas de precision o recall.
- No se documentan sesgos especificos del detector base; al derivar de COCO, hereda los sesgos de dicho dataset en cuanto a tipos de vehiculo, angulos y condiciones de captura.
- Restricciones de licencia: el repositorio es MIT, pero los pesos de YOLO26 son AGPL-3.0, lo que condiciona el uso comercial y la distribucion; DETR (Apache-2.0) es la alternativa si se necesita una licencia permisiva en el detector.
- Requiere Python 3.11 o superior y un entorno con OpenVINO y DLStreamer instalados a nivel de sistema (el entorno virtual debe crearse con --system-site-packages).
- La validacion previa se realizo con el stack de desarrollo RC1; conviene revisar la matriz de soporte de dispositivos antes de elegir runtime.
- La documentacion y las etiquetas estan en ingles; no hay soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/vehicle-entry-exit-logging
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR: https://arxiv.org/abs/2005.12872
- Paper de BoT-SORT: https://arxiv.org/abs/2206.14651
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/vehicle-entry-exit-logging/resolve/main/export_and_quantize.sh
- Muestra OpenVINO: https://huggingface.co/Intel/vehicle-entry-exit-logging/blob/main/openvino_sample.py
- OpenVINO: https://docs.openvino.ai/
- DLStreamer: https://docs.openedgeplatform.intel.com/edge-ai-libraries/dlstreamer/
