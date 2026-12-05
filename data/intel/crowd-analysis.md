# Intel/crowd-analysis

## Resumen

Crowd Analysis es un caso de uso de analitica de multitudes (Metro Analytics) publicado por Intel que estima la densidad de personas y los patrones de movimiento en flujos de video. No se trata de un modelo de lenguaje, sino de un pipeline de deteccion de objetos empaquetado en formato OpenVINO IR: detecta personas fotograma a fotograma sobre la clase `person` de COCO, asigna un nivel de densidad simple (`LOW`, `MEDIUM`, `HIGH`) en funcion de umbrales de conteo y realiza seguimiento entre fotogramas para estimar la direccion dominante del flujo de la multitud.

El modelo base por defecto es YOLO26 de Ultralytics, un detector en tiempo real entrenado sobre COCO, exportado a OpenVINO IR y filtrado en tiempo de ejecucion a la clase persona. Como alternativa se ofrece DETR (detr-resnet-50 de Facebook), un detector transformer sin NMS y con licencia Apache-2.0; el script de exportacion integra la normalizacion, la decodificacion de cajas y el remapeo de clases en el IR, de modo que ambos modelos producen el mismo formato de salida y los mismos identificadores de clase.

Su relevancia practica esta en el despliegue en el borde: el repositorio ocupa unos 0,1 GB, se distribuye bajo licencia MIT y esta pensado para ejecutarse sobre CPU, GPU y NPU de Intel mediante OpenVINO y DLStreamer. Las variantes pequenas (yolo26n, yolo26s) priorizan FPS altos en dispositivos de borde, mientras que las mayores (yolo26m, yolo26l) mejoran el recall en multitudes densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (por defecto) o DETR (detr-resnet-50, alternativa); exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision, cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT (repositorio); YOLO26 subyacente AGPL-3.0; DETR subyacente Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); exportado desde PyTorch (Ultralytics para YOLO26, Transformers para DETR) |

## Arquitectura y entrenamiento

El pipeline se apoya en dos detectores alternativos. YOLO26 es un detector en tiempo real de la familia Ultralytics entrenado sobre el dataset COCO; se ofrece en cuatro variantes de tamano (n, s, m, l) con entrada de 640 x 640 y salida `[1, 300, 6]`. DETR es un detector basado en transformer, sin supresion no maxima (NMS), entrenado tambien sobre COCO, con entrada de 800 x 800 y salida `[1, 100, 6]`. En ambos casos el script de exportacion genera el IR de OpenVINO y, opcionalmente, aplica cuantizacion INT8 mediante NNCF usando una imagen de calibracion incluida en el paquete.

La capa de analitica de multitudes anade dos componentes sobre la deteccion: un conteo por fotograma con clasificacion de densidad segun dos umbrales configurables (por defecto, `LOW` con menos de 10 personas, `MEDIUM` entre 10 y 25, `HIGH` con mas de 25) y un seguimiento de cada persona entre fotogramas para estimar la direccion dominante del flujo. El modelo DETR se integra con la misma interfaz que YOLO26 porque el IR embebe la normalizacion, la decodificacion de cajas y el remapeo de clases. No se detallan en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de COCO, ni si hubo etapas de ajuste adicionales.

## Capacidades

- Deteccion de personas fotograma a fotograma sobre la clase `person` (clase 0 de COCO).
- Conteo de personas por fotograma con nivel de densidad (`LOW`, `MEDIUM`, `HIGH`) segun umbrales configurables.
- Seguimiento de personas entre fotogramas para estimar la direccion dominante del flujo de la multitud.
- Ejecucion sobre CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con DLStreamer para integracion en pipelines de video.
- Cuantizacion INT8 con NNCF para reducir coste computacional en el borde.
- Soporte de precisiones FP32, FP16 e INT8 con distinta compatibilidad por dispositivo (FP32 no soportado en NPU).
- No incluye generacion de texto, razonamiento, codigo ni capacidades multimodales mas alla de la vision.

## Casos de uso

- Densidad en andenes y vestibulos de metro: el pipeline cuenta personas por fotograma y marca niveles de densidad para detectar acumulaciones antes de que resulten inseguras, aprovechando la inferencia en tiempo real sobre CPU o NPU de Intel.
- Analisis de flujo peatonal en pasillos y tornos: el seguimiento entre fotogramas permite estimar la direccion dominante del transito y detectar cuellos de botella en corredores y cruces.
- Ocupacion en recintos publicos: estadios, intercambiadores de transporte y entradas de eventos pueden monitorizar la densidad con las variantes mayores (yolo26m, yolo26l) para mejorar el recall en aglomeraciones.
- Conciencia situacional para operadores: la combinacion de nivel de densidad y direccion de flujo sirve de apoyo a la toma de decisiones en instalaciones publicas y hubs de transporte.
- Despliegue en el borde con altas tasas de fotogramas: las variantes yolo26n y yolo26s, cuantizadas en INT8, permiten procesar video a FPS elevados en dispositivos con recursos limitados.
- Integracion en pipelines de videovigilancia existentes: mediante DLStreamer y OpenVINO, el modelo se puede encadenar con otras etapas de analitica de video en infraestructura Intel ya desplegada.
- Prototipado con licencia permisiva: la variante DETR (Apache-2.0) permite construir productos sobre un detector transformer cuando la licencia AGPL-3.0 de YOLO26 no es aceptable, a costa de un rendimiento menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y el modelo se ejecuta tambien en CPU y NPU, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para GPU de Intel a traves de OpenVINO.
- Cabe en GPU de consumo: si, siempre que OpenVINO soporte la GPU objetivo; no se detallan modelos concretos.
- Opciones de despliegue: OpenVINO (runtime principal), DLStreamer para pipelines de video, exportacion desde Ultralytics (YOLO26) o Hugging Face Transformers (DETR), cuantizacion con NNCF.
- Latencia y throughput estimados: no disponibles; la model card solo indica que las variantes yolo26n y yolo26s estan recomendadas para despliegue de borde con FPS altos y que DETR es mas pesado y funciona a una tasa de fotogramas menor.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | yolo26n, yolo26s, yolo26m, yolo26l | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en el borde |
| DETR (detr-resnet-50) | detr-resnet-50 | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y menor tasa de fotogramas |

No se dispone de datos de rendimiento comparado (mAP, latencia) entre ambas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la clase `person`; no reconoce otros objetos ni atributos de las personas.
- Los umbrales de densidad son fijos por defecto (menos de 10, entre 10 y 25, mas de 25) y deben ajustarse al campo de vision y la ocupacion esperada del emplazamiento.
- La calibracion INT8 usa la imagen de ejemplo incluida; para precision en produccion es necesario sustituirla por datos representativos del despliegue.
- FP32 no esta soportado en NPU; FP16 e INT8 si.
- La licencia MIT del repositorio no cubre el modelo base YOLO26, que es AGPL-3.0; para uso comercial con requisitos de licencia permisiva debe elegirse la variante DETR (Apache-2.0).
- DETR es mas pesado y funciona a menor tasa de fotogramas que YOLO26.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a deteccion) ni evaluacion en dominios distintos de COCO.
- La documentacion y las etiquetas estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/crowd-analysis
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR (facebook/detr-resnet-50): https://huggingface.co/facebook/detr-resnet-50
- Video de ejemplo (Pexels): https://www.pexels.com/video/pedestrians-crossing-the-street-27700659/
- Paper de DETR (referencia arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- OpenVINO: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Intel: https://www.intel.com/content/www/us/en/homepage.html
