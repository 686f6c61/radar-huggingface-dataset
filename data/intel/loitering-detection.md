# Intel/loitering-detection

## Resumen

Loitering Detection es un caso de uso de analitica metropolitana publicado por Intel que detecta a personas que permanecen dentro de una region de interes configurable durante mas tiempo que un umbral de permanencia (dwell time). Se construye sobre un detector de personas YOLO26 (con DETR ResNet-50 como alternativa) combinado con un tracker multiobjeto que asigna identificadores persistentes entre fotogramas, y se empaqueta como modelo OpenVINO IR listo para ejecutarse sobre DLStreamer.

El componente `gvaanalytics` de DLStreamer define la zona de monitorizacion como un poligono y adjunta metadatos `GstAnalyticsZoneMtd` a cada persona rastreada cuyo centro cae dentro de la zona; una sonda en Python acumula el tiempo de permanencia por persona y dispara un evento de loitering cuando se supera el umbral. El modelo se distribuye en variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, con precisiones FP32, FP16 e INT8, y soporte de ejecucion en CPU, GPU y NPU de Intel.

Su relevancia radica en que empaqueta un pipeline completo de deteccion, seguimiento y analitica de zonas en formato OpenVINO, lo que permite desplegarlo en hardware de borde sin depender de servicios en la nube y con licencias permisivas en el caso de la variante DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (por defecto) o DETR ResNet-50 (alternativa), exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 para YOLO26 y 800x800 para DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | MIT (repositorio); el modelo base YOLO26 es AGPL-3.0 y DETR es Apache-2.0 |
| Formato de pesos | OpenVINO IR (`_openvino_model/` para FP32/FP16; `.xml`/`.bin` para INT8) |

## Arquitectura y entrenamiento

El pipeline combina tres etapas: deteccion de personas con YOLO26 (familia de detectores de Ultralytics, variantes `n`, `s`, `m`, `l` con entrada de 640x640 y salida `[1, 300, 6]`) o DETR ResNet-50 (detector transformer sin NMS, entrenado sobre COCO, entrada 800x800 y salida `[1, 100, 6]`), seguimiento multiobjeto con identificadores persistentes y analitica de zonas mediante el elemento `gvaanalytics` de DLStreamer. El script de exportacion incrusta en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de modo que ambos detectores producen el mismo formato de salida y los mismos identificadores de clase.

La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF usando fotogramas del video de muestra `VIRAT_S_000101.mp4`; la model card advierte que para produccion conviene sustituir ese conjunto de calibracion por fotogramas representativos del emplazamiento real. No se proporcionan datos sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo RLHF/DPO, ya que se trata de un modelo de vision derivado de detectores preentrenados.

## Capacidades

- Deteccion de personas (clase COCO 0, `person`) en imagenes y video.
- Seguimiento multiobjeto con identificadores persistentes entre fotogramas.
- Analitica de zonas: definicion de poligonos de interes en JSON y asignacion de metadatos `GstAnalyticsZoneMtd` a las personas cuyo centro cae dentro de la zona.
- Acumulacion de tiempo de permanencia por persona y disparo de eventos de loitering al superar un umbral configurable.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con DLStreamer para integrar el modelo en pipelines GStreamer.
- Seleccion entre YOLO26 (mayor rendimiento en borde) y DETR (detector transformer con licencia permisiva).

## Casos de uso

- Monitorizacion de areas restringidas: el pipeline detecta y rastrea personas y dispara alertas cuando alguien permanece cerca de vias, salas de equipos o zonas fuera de horario mas alla del umbral configurado.
- Seguridad en el borde de andenes: permite detectar presencia prolongada dentro de una franja de linea amarilla en estaciones de metro, ejecutandose en hardware de borde con OpenVINO.
- Seguridad en cajeros y taquillas: identifica permanencias sospechosas en kioscos desatendidos acumulando el dwell time por identificador de persona.
- Control de zonas de evacuacion: vigila salidas de emergencia y pasillos que deben permanecer libres, generando eventos cuando una persona se detiene en la zona.
- Analitica de afluencia en entornos metropolitanos: combinando deteccion, tracking y zonas se pueden medir tiempos de permanencia agregados por region para estudios de flujo de pasajeros.
- Integracion en pipelines de videovigilancia existentes: al exportarse a OpenVINO IR y usar DLStreamer, el modelo se inserta en cadenas GStreamer ya desplegadas sin reescribir la infraestructura.
- Despliegue en dispositivos de borde sin nube: las variantes `yolo26n` y `yolo26s` en FP16 o INT8 estan pensadas para despliegues de alto FPS en CPU, GPU o NPU de Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de detectores YOLO26 en variantes `n` a `l` y DETR ResNet-50, el consumo es moderado y cabe en GPU de consumo, aunque la model card no cifra la memoria.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Opciones de despliegue: OpenVINO (runtime principal), DLStreamer sobre GStreamer con el elemento `gvaanalytics`, y exportacion desde PyTorch con Ultralytics o Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles; la model card recomienda `yolo26n` y `yolo26s` para despliegues de alto FPS en borde y senala que DETR es mas pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Mayor throughput en dispositivos de borde |
| DETR ResNet-50 | `detr-resnet-50` | 800x800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y menor FPS |
| Otros detectores de personas | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparativas con alternativas externas |

## Limitaciones y advertencias

- Solo detecta la clase `person` (clase COCO 0); no cubre otros objetos.
- La cuantizacion INT8 se calibra con fotogramas de un video de muestra; para produccion debe recalibrarse con imagenes representativas del emplazamiento.
- La licencia del repositorio es MIT, pero el modelo base YOLO26 se distribuye bajo AGPL-3.0, lo que puede afectar al uso comercial; DETR (Apache-2.0) es la alternativa permisiva.
- El modelo esta orientado a ingles en las etiquetas de clase; no hay soporte multilingue documentado.
- No se publican metricas de precision, recall ni benchmarks, por lo que el rendimiento real debe validarse en el escenario de despliegue.
- La deteccion de loitering depende de la calidad del tracking y de la definicion del poligono; oclusiones o cambios de identidad pueden generar falsos positivos o negativos.
- Requiere Python 3.11+ y el stack de OpenVINO y DLStreamer con sus dependencias de sistema; la validacion previa se realizo con la pila de desarrollo RC1.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/loitering-detection
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/loitering-detection/resolve/main/export_and_quantize.sh
