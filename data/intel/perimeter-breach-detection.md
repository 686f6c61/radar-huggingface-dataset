# Intel/perimeter-breach-detection

## Resumen

Perimeter Breach Detection es un caso de uso de analitica de video publicado por Intel en Hugging Face, no un modelo fundacional entrenado desde cero. Se apoya en un detector de personas YOLO26 (Ultralytics, variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`) o, como alternativa, en DETR ResNet-50 de Facebook, y anade un rastreador multiobjeto con identificadores persistentes entre fotogramas junto con analitica de zonas basada en GstAnalytics. El objetivo es marcar a las personas cuyo centro cae dentro de un poligono restringido delimitado por cinta de seguridad amarilla y negra.

El paquete se distribuye como IR de OpenVINO con precisiones FP32, FP16 e INT8 (cuantizacion mixta mediante NNCF), y esta pensado para ejecutarse en CPU, GPU y NPU de Intel. Incluye scripts de exportacion y cuantizacion, un video de muestra y ejemplos para OpenVINO y DLStreamer. Las variantes pequenas (`yolo26n`, `yolo26s`) estan recomendadas para despliegue en el borde a alto FPS.

Es relevante porque ejemplifica el patron de "caso de uso empaquetado" de Intel: un pipeline completo de deteccion, seguimiento y reglas de zona listo para integrarse en entornos de videovigilancia industrial (depositos, subestaciones, andenes, zonas de obra), con licencia MIT para el artefacto publicado y dependencias con licencias distintas segun el detector elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, por defecto) o DETR ResNet-50 (transformer, alternativa), mas rastreador multiobjeto y analitica de zonas GstAnalytics |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento mixta con NNCF) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT para el repositorio; YOLO26 bajo AGPL-3.0; DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`), exportado desde PyTorch/Ultralytics/Transformers |

Otros datos tecnicos: entrada de 640 x 640 para YOLO26 y 800 x 800 para DETR; salida `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR; clase detectada `person` (clase 0 de COCO); motores de inferencia OpenVINO y DLStreamer; hardware soportado CPU, GPU y NPU.

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: compone un pipeline. La deteccion la realiza YOLO26, un detector de la familia Ultralytics preentrenado sobre COCO, o DETR ResNet-50, un detector transformer sin NMS tambien preentrenado en COCO y publicado bajo Apache-2.0. El script de exportacion embebe en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de modo que ambos detectores producen el mismo esquema de salida y los mismos identificadores de clase, lo que permite intercambiarlos sin cambiar el codigo de la aplicacion.

Sobre la deteccion se anade un rastreador multiobjeto que asigna identificadores persistentes entre fotogramas y una capa de analitica de zonas: un poligono que traza la cinta de seguridad y una regla que marca infraccion cuando el centro de la persona cae dentro del poligono. La cuantizacion INT8 se hace con NNCF en modo post-entrenamiento usando fotogramas del video de muestra incluido (`worker-zone-detection.mp4`); la model card advierte explicitamente de que para produccion hay que recalibrar con fotogramas representativos del emplazamiento real. No se documentan en la informacion disponible detalles sobre volumen de datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO, ya que se heredan del modelo base.

## Capacidades

- Deteccion de personas (clase `person` de COCO) en video, con variantes de distinto coste computacional.
- Seguimiento multiobjeto con identificadores persistentes entre fotogramas.
- Analitica de zona poligonal: alerta cuando el centro de una persona entra en la region restringida.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Integracion con DLStreamer para pipelines GStreamer de video.
- Intercambio de detector (YOLO26 o DETR) sin cambios en el codigo de la aplicacion gracias al esquema de salida comun.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente vision por computador.
- Capacidades multilingues: no disponibles; la documentacion y las etiquetas estan en ingles.

## Casos de uso

- Proteccion de perimetro en depositos y subestaciones: el pipeline detecta personas y comprueba si su centro entra en el poligono que traza la valla o la cinta; con `yolo26n` o `yolo26s` en INT8 se puede ejecutar a alto FPS sobre CPU o NPU de un dispositivo de borde.
- Vigilancia de andenes y muelles de carga precintados: se define un poligono sobre la zona acotada con cinta y se generan alertas cuando alguien entra, usando el rastreador para no duplicar avisos por la misma persona.
- Seguridad en zonas de obra: se marca el area de peligro junto a maquinaria o via y se alerta si un trabajador o un transeunte cruza el limite; la variante `yolo26s` equilibra precision y velocidad en equipos sin GPU dedicada.
- Cumplimiento de zonas de exclusion en instalaciones industriales: integracion con DLStreamer para reutilizar camaras IP existentes y emitir eventos a un sistema de gestion de alarmas.
- Despliegue en dispositivos de borde sin acelerador: la compatibilidad con NPU en FP16 e INT8 permite ejecutar el detector en equipos Intel de bajo consumo, con el modelo exportado a IR.
- Prototipado rapido de analitica de zona: el script `export_and_quantize.sh` descarga pesos, exporta a OpenVINO y cuantiza en un solo paso, lo que facilita validar el caso de uso sobre el video de muestra antes de adaptarlo a un emplazamiento concreto.
- Sustitucion por un detector con licencia permisiva: si el uso comercial no admite AGPL-3.0, se puede seleccionar `detr-resnet-50` (Apache-2.0) manteniendo el mismo pipeline, a costa de menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para las distintas variantes y precisiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un detector de una sola etapa con entrada de 640 x 640, el consumo de memoria es moderado, pero no se publican cifras.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para GPU y NPU de Intel, ademas de CPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el enfasis esta en CPU, GPU integrada y NPU de plataformas Intel.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, NPU) y DLStreamer sobre GStreamer; el flujo de exportacion usa Ultralytics o Hugging Face Transformers y NNCF para INT8.
- Latencia y throughput: no disponibles. La model card solo afirma que las variantes `yolo26n` y `yolo26s` estan pensadas para despliegue en el borde a alto FPS, sin cifras.
- Requisitos de software: Python 3.11 o superior, entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (en este paquete) | Detector CNN de una etapa | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Mayor throughput en el borde |
| DETR ResNet-50 (en este paquete) | Detector transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado y menor tasa de fotogramas; licencia permisiva |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento (mAP, latencia) frente a otros detectores como YOLOv8, YOLOv11 o RT-DETR, por lo que la comparacion se limita a las dos opciones incluidas en el propio repositorio.

## Limitaciones y advertencias

- Solo detecta la clase `person`; no reconoce vehiculos, animales ni objetos personalizados sin reentrenar el detector base.
- La calibracion INT8 incluida usa fotogramas del video de muestra; para produccion hay que recalibrar con imagenes representativas del emplazamiento, tal como advierte la model card.
- La regla de infraccion se basa en el centro de la caja de la persona dentro de un poligono; personas parcialmente ocluidas o en el borde de la zona pueden generar falsos positivos o falsos negativos.
- Riesgo de alucinacion en el sentido de detecciones espurias o identidades de seguimiento erroneas tras oclusiones prolongadas; no se documentan metricas de MOTA/IDF1 para cuantificarlo.
- La licencia MIT del repositorio no cubre los pesos del detector por defecto: YOLO26 se distribuye bajo AGPL-3.0, lo que impone obligaciones copyleft en uso comercial y en red; para evitarlo hay que optar por DETR (Apache-2.0).
- La documentacion y las etiquetas estan solo en ingles.
- Dependencia de la pila de software de Intel (OpenVINO, DLStreamer, NNCF); el soporte de NPU excluye FP32, y la validacion previa se hizo con una version RC del stack de ejecucion, lo que puede implicar inestabilidades.
- El repositorio tiene un tamano de 0.0 GB y pocas descargas (182) y likes (4), lo que sugiere un ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/perimeter-breach-detection
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de Intel: https://www.intel.com/content/www/us/en/download-center/home.html
- Intel Driver & Support Assistant: https://www.intel.com/content/www/us/en/support/detect.html
