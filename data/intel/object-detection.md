# Intel/object-detection

## Resumen

Intel/object-detection es un paquete de modelos de deteccion de objetos publicado por Intel en Hugging Face, orientado a despliegue en hardware Intel (CPU, GPU y NPU) mediante el runtime OpenVINO. No es un unico modelo entrenado por Intel, sino una envoltura de exportacion y cuantizacion sobre detectores preexistentes: por defecto YOLO26 de Ultralytics (en variantes n, s, m y l) y, como alternativa, DETR con backbone ResNet-50 de Facebook. El modelo cubre las 80 clases del taxonomia COCO y esta pensado para casos de analitica de video (Metro Analytics), como comprension de escena, monitorizacion de inventario o deteccion de anomalias.

La relevancia actual del repositorio reside en su caracter operativo: ofrece un script (`export_and_quantize.sh`) que descarga los pesos PyTorch originales, los exporta a OpenVINO IR y, opcionalmente, aplica cuantizacion INT8 de posentrenamiento con NNCF. Ademas, normaliza la salida de ambos detectores (YOLO26 y DETR) a un mismo layout `[1, N, 6]` con identificadores de clase equivalentes, de modo que las mismas muestras de OpenVINO y DLStreamer funcionan con cualquiera de los dos modelos. Esto simplifica la integracion en pipelines de vision por computador en produccion.

El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que no aloja los pesos en si, sino los scripts y artefactos auxiliares; los pesos se descargan durante la exportacion. La licencia del repositorio es MIT, aunque conviene tener en cuenta que el modelo base YOLO26 se distribuye bajo AGPL-3.0 y DETR bajo Apache-2.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (por defecto) o DETR con ResNet-50 (alternativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | MIT (repositorio); YOLO26: AGPL-3.0; DETR: Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); exportacion desde PyTorch (Ultralytics / Transformers) |

Otros datos tecnicos: tamano de entrada 640 x 640 para YOLO26 y 800 x 800 para DETR; salida `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR; variantes YOLO26 disponibles: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`.

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: exporta detectores ya entrenados sobre COCO. YOLO26 es un detector en tiempo real de Ultralytics, descrito en la model card como end-to-end y libre de NMS (supresion de no maximos), lo que elimina el paso de postprocesado manual. DETR es un detector transformer sin NMS, entrenado sobre COCO y publicado por Facebook bajo Apache-2.0. El script de exportacion embebe en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de forma que su salida coincide en layout e identificadores con la de YOLO26.

No se proporcionan en la informacion disponible datos sobre el numero de tokens, composicion del dataset de entrenamiento ni tecnicas de alineacion (RLHF/DPO), ya que se trata de modelos de vision y el repositorio se limita a la conversion y cuantizacion. La innovacion tecnica destacable es la cuantizacion INT8 de posentrenamiento con NNCF y la compatibilidad declarada con CPU, GPU y NPU de Intel segun la precision: FP32 solo en CPU y GPU; FP16 e INT8 en CPU, GPU y NPU.

## Capacidades

- Deteccion y clasificacion de objetos en las 80 clases COCO (persona, vehiculo, animal, objetos cotidianos).
- Inferencia en tiempo real con variantes ligeras (`yolo26n`, `yolo26s`) para despliegue en el borde a alto FPS.
- Mayor recall en objetos pequenos con las variantes mayores (`yolo26m`, `yolo26l`).
- Deteccion end-to-end sin NMS en YOLO26; DETR como alternativa transformer sin NMS.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO.
- Integracion con DLStreamer para pipelines de analitica de video.
- Cuantizacion INT8 con NNCF para reducir latencia y huella de memoria.
- Soporte de entrada de imagen y video (la muestra incluye `test.jpg` y `test_video.mp4`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de vision.

## Casos de uso

- Comprension de escena en camaras de vigilancia: el modelo clasifica todos los objetos visibles de la taxonomia COCO en un fotograma, lo que permite generar descripciones estructuradas del entorno para paneles de monitorizacion.
- Monitorizacion de inventario en plataformas: deteccion de articulos concretos (bolsas, maletas, botellas) sobre el feed de video, adecuada por la cobertura de las 80 clases y la inferencia en tiempo real de las variantes ligeras.
- Deteccion de anomalias en areas restringidas: identificacion de objetos inesperados comparando las clases detectadas con una lista permitida, con despliegue en NPU para bajo consumo.
- Analitica multiclase de aforo y trafico: conteo de personas y vehiculos por clase para estadisticas agregadas, usando `yolo26s` o `yolo26m` segun la densidad de escena.
- Procesamiento en el borde con recursos limitados: exportacion INT8 y ejecucion en CPU o NPU de Intel para camaras inteligentes o dispositivos sin GPU dedicada.
- Integracion en pipelines DLStreamer: sustitucion de un detector por otro (YOLO26 o DETR) cambiando una constante `MODEL` en las muestras, util para comparar latencia y precision sin reescribir el pipeline.
- Preprocesado para sistemas de analitica posterior: generar detecciones como entrada de modulos de seguimiento, conteo o clasificacion de eventos en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para ninguna variante ni precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la variante (n/s/m/l) y de la precision.
- Hardware soportado: CPU, GPU y NPU de Intel mediante OpenVINO. FP32 solo en CPU y GPU; FP16 e INT8 en CPU, GPU y NPU.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible; el enfoque del repositorio es hardware Intel.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime objetivo es OpenVINO sobre hardware Intel.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer; exportacion desde Ultralytics (YOLO26) o Hugging Face Transformers (DETR); cuantizacion con NNCF.
- Latencia y throughput estimados: no disponibles. La model card solo indica cualitativamente que las variantes `yolo26n` y `yolo26s` estan recomendadas para despliegue en el borde a alto FPS y que DETR es mas pesado y corre a menor tasa de fotogramas.
- Requisitos de software: Python 3.11 o superior; entorno virtual con `--system-site-packages` para acceder a los paquetes OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto en este repo) | Detector en tiempo real, end-to-end sin NMS | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Variantes n, s, m, l; maxima velocidad en el borde |
| DETR ResNet-50 (alternativa en este repo) | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado y menor FPS; licencia permisiva |
| Otros detectores COCO | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos adicionales |

La comparativa se limita a las dos opciones incluidas en el propio repositorio, ya que la informacion disponible no aporta datos de otros detectores ni cifras de precision que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no entrena modelos; la calidad final depende de los pesos originales de YOLO26 o DETR y de su entrenamiento sobre COCO.
- La calibracion INT8 incluida usa una unica imagen de muestra; para precision en produccion debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue.
- YOLO26 se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red; para uso comercial con licencia permisiva debe elegirse DETR (Apache-2.0) o revisar la licencia de Ultralytics.
- La licencia MIT del repositorio cubre los scripts y artefactos propios, no necesariamente los pesos de los modelos base.
- El modelo solo maneja las 80 clases COCO; objetos fuera de esa taxonomia no se detectan.
- Las etiquetas de clase estan en ingles (`language: en`).
- No se han publicado cifras de precision (mAP) ni de latencia, por lo que no es posible estimar el rendimiento real sin medirlo en el hardware objetivo.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos, especialmente en objetos pequenos u ocluidos; las variantes mayores mejoran el recall a costa de velocidad.
- La validacion previa se realizo con un stack de desarrollo RC1, segun la model card; conviene verificar la compatibilidad con la version de runtime en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/object-detection
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/object-detection/resolve/main/export_and_quantize.sh
- Muestra de OpenVINO: https://huggingface.co/Intel/object-detection/blob/main/openvino_sample.py
- Intel (sitio corporativo): https://www.intel.com/content/www/us/en/homepage.html
