# Intel/intrusion-detection

## Resumen

Intel/intrusion-detection es un paquete de despliegue para deteccion de intrusiones basado en vision por computador, publicado por Intel en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un pipeline de deteccion de objetos y analitica de zonas que combina un detector de personas (YOLO26 de Ultralytics por defecto, con DETR de Facebook como alternativa) con un tracker multiobjeto y el elemento `gvaanalytics` de DLStreamer para definir zonas restringidas mediante poligonos.

El sistema detecta la clase `person` (clase 0 de COCO) y asigna identificadores persistentes entre fotogramas; cuando el centro de una persona rastreada entra en la zona protegida, un probe en Python lee los metadatos `GstAnalyticsZoneMtd` y dispara un evento de intrusion. El modelo se distribuye como OpenVINO IR con soporte para FP32, FP16 e INT8 (cuantizacion mixta con NNCF), y se ejecuta en CPU, GPU y NPU de Intel.

Es relevante porque ofrece una receta completa y reproducible (script de exportacion y cuantizacion incluido) para casos de analitica metropolitana y seguridad perimetral en el borde, sin depender de servicios en la nube. Las variantes YOLO26n y YOLO26s estan pensadas para despliegues de alto FPS en hardware de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, Ultralytics) o DETR ResNet-50 (transformer, sin NMS) + tracker multiobjeto + analitica de zonas DLStreamer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640 en YOLO26 y 800x800 en DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo no procesa texto) |
| Licencia | MIT (repo); los pesos base tienen licencia propia: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); exportado desde PyTorch (Ultralytics o Hugging Face Transformers) |

## Arquitectura y entrenamiento

El componente de deteccion es YOLO26 en sus variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, con entrada de 640x640 y salida `[1, 300, 6]`. Como alternativa se ofrece DETR (`detr-resnet-50`), un detector transformer sin NMS entrenado sobre COCO, con entrada de 800x800 y salida `[1, 100, 6]`; el script de exportacion incrusta la normalizacion, la decodificacion de cajas y el remapeo de clases en el IR de OpenVINO para que ambos modelos produzcan el mismo formato de salida y los mismos identificadores de clase.

Sobre la deteccion se anade un tracker multiobjeto que asigna IDs persistentes entre fotogramas y el elemento `gvaanalytics` de DLStreamer, que define la zona protegida y adjunta metadatos `GstAnalyticsZoneMtd` a cada persona rastreada cuyo centro cae dentro del poligono. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF usando fotogramas del video de ejemplo incluido (`VIRAT_S_000101.mp4`). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste fino como RLHF o DPO, algo esperable al tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos de la clase `person` (clase 0 de COCO) en video e imagen.
- Tracking multiobjeto con identificadores persistentes entre fotogramas.
- Analitica de zonas: definicion de regiones de interes poligonales y generacion de metadatos de zona para cada objeto rastreado.
- Disparo de eventos de intrusion cuando una persona rastreada cruza por primera vez hacia la zona restringida.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO.
- Precisones FP32, FP16 e INT8 con cuantizacion mixta.
- Integracion con DLStreamer (`gvaanalytics`) y con el ecosistema OpenVINO GenAI.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues de texto.

## Casos de uso

- Monitorizacion de areas restringidas: alertar cuando una persona entra en vias de tren, salas de equipos o zonas fuera de horario. El tracker asigna IDs persistentes y la analitica de zonas dispara el evento en el primer cruce del poligono.
- Proteccion de instalaciones de servicios publicos: deteccion de entradas en subestaciones electricas, casetas de bombeo e infraestructura vallada, con despliegue en hardware de borde con NPU o GPU Intel.
- Cumplimiento de perimetro de seguridad: activar alertas cuando alguien cruza una linea de vallado o un limite de distancia de seguridad, usando la misma logica de zona poligonal.
- Control de zonas prohibidas: vigilar salidas de emergencia, tuneles y pasillos de mantenimiento que deben permanecer despejados, con alertas en tiempo real.
- Analitica metropolitana de video: procesar flujos de camaras urbanas con DLStreamer y el elemento `gvaanalytics` para generar eventos de intrusion sin enviar video a la nube.
- Despliegue en borde de alto FPS: usar `yolo26n` o `yolo26s` en INT8 sobre CPU, GPU o NPU Intel para vigilancia continua con baja latencia.
- Evaluacion de alternativas con licencia permisiva: seleccionar DETR cuando se prefiera un detector transformer con licencia Apache-2.0, aceptando un mayor coste computacional y menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware soportado: CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad de precision: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el modelo esta orientado a hardware Intel (CPU, GPU integrada o dedicada, NPU).
- Cabe en GPU de consumo: no disponible; las variantes `yolo26n` y `yolo26s` estan recomendadas para despliegue de alto FPS en hardware de borde.
- Opciones de despliegue: OpenVINO (IR), DLStreamer con `gvaanalytics`, OpenVINO GenAI; exportacion desde Ultralytics o Hugging Face Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en borde |
| DETR ResNet-50 | `detr-resnet-50` | 800x800 | `[1, 100, 6]` | Apache-2.0 | Transformer sin NMS, mas pesado y menor FPS |

No se dispone de comparativas con otros pipelines de deteccion de intrusiones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la clase `person` (clase 0 de COCO); no cubre otros objetos o vehiculos.
- La calibracion INT8 usa fotogramas del video de ejemplo incluido; para precision en produccion debe sustituirse por un conjunto representativo del sitio de despliegue.
- La licencia MIT del repositorio no cubre los pesos base: YOLO26 es AGPL-3.0 y DETR es Apache-2.0, lo que condiciona el uso comercial segun la variante elegida.
- Requiere Python 3.11+ y el entorno de OpenVINO y DLStreamer instalado en el sistema (el entorno virtual debe crearse con `--system-site-packages`).
- La validacion previa se realizo con la pila de desarrollo RC1; pueden existir diferencias con versiones estables.
- Riesgo de falsos positivos y negativos inherente a la deteccion de personas en video; no se documentan tasas de error ni sesgos conocidos en la informacion disponible.
- El modelo no procesa texto ni tiene capacidades de lenguaje; las etiquetas de idioma de la model card no implican soporte multilingue de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/intrusion-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
