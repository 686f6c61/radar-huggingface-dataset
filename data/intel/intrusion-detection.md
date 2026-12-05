# Intel/intrusion-detection

## Resumen

Intel/intrusion-detection es un paquete de inferencia publicado por Intel en Hugging Face que implementa un caso de uso de analitica de metrovia (Metro Analytics): la deteccion de intrusiones de personas en una zona restringida definida como poligono. No es un modelo de lenguaje ni un detector entrenado desde cero, sino un artefacto que combina un detector de objetos (YOLO26 de Ultralytics por defecto, con DETR de Facebook como alternativa) con un tracker multiobjeto y el elemento `gvaanalytics` de DLStreamer, que asigna identificadores persistentes y metadatos de zona (`GstAnalyticsZoneMtd`) a cada persona rastreada. La deteccion se limita a la clase `person` (clase 0 de COCO).

El repositorio se distribuye como codigo de exportacion y cuantizacion (`export_and_quantize.sh`) que descarga los pesos PyTorch, los convierte a OpenVINO IR en FP32/FP16 y, opcionalmente, los cuantiza a INT8 con NNCF. El resultado se ejecuta sobre CPU, GPU e NPU de Intel mediante OpenVINO, con variantes YOLO26 de distinto tamano (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) y entrada de 640x640, o DETR ResNet-50 con entrada de 800x800. El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que no aloja pesos pesados y que el contenido es principalmente scripts y documentacion.

Su relevancia es practica: ofrece un pipeline completo y reproducible de videovigilancia perimetral que cabe en hardware de borde Intel, con soporte de cuantizacion INT8 y metadatos de analitica estandarizados. La licencia del repositorio es MIT, pero el detector por defecto (YOLO26) es AGPL-3.0, lo que condiciona el uso comercial si se elige esa variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (Ultralytics) o DETR ResNet-50 (Facebook) + tracker multiobjeto + analitica de zona DLStreamer (`gvaanalytics`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16, INT8 (post-training quantization con NNCF) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT (repositorio); YOLO26 AGPL-3.0; DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); pesos origen PyTorch |
| Entrada | 640x640 (YOLO26), 800x800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26), `[1, 100, 6]` (DETR) |
| Clase detectada | `person` (COCO clase 0) |
| Runtime | OpenVINO; DLStreamer para el pipeline de video |
| Hardware | CPU, GPU, NPU (FP32 no soportado en NPU) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: reutiliza detectores preentrenados en COCO. La ruta por defecto emplea YOLO26, un detector de la familia YOLO de Ultralytics, exportado a OpenVINO IR con entrada fija de 640x640 y salida `[1, 300, 6]`. La ruta alternativa usa DETR ResNet-50, un detector transformer sin NMS (non-maximum suppression) entrenado en COCO; el script de exportacion embebe en el IR la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo layout de salida y los mismos identificadores de clase. Esto permite intercambiar el detector sin modificar el pipeline de DLStreamer.

Sobre el detector se apila un tracker multiobjeto que asigna IDs persistentes entre fotogramas, y el elemento `gvaanalytics` de DLStreamer define la zona protegida como poligono en JSON y adjunta metadatos `GstAnalyticsZoneMtd` a cada persona cuyo centro cae dentro. Una sonda en Python lee esos metadatos y emite un evento de intrusion cuando una persona rastreada cruza por primera vez al interior de la zona. La cuantizacion INT8 se realiza con NNCF sobre fotogramas del video de muestra incluido (`VIRAT_S_000101.mp4`), por lo que la calibracion debe sustituirse por imagenes representativas del emplazamiento real para mantener la precision en produccion. No se documentan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento de los detectores base, ni si hubo RLHF/DPO (no aplica a deteccion de objetos).

## Capacidades

- Deteccion de personas en video, limitada a la clase `person` de COCO.
- Seguimiento multiobjeto con IDs persistentes entre fotogramas.
- Analitica de zona: definicion de poligonos restringidos y marcado automatico de objetos dentro de la zona mediante metadatos GstAnalytics.
- Generacion de eventos de intrusion al primer cruce de una persona rastreada hacia la zona restringida.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Variantes de distinto coste computacional (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) y alternativa transformer (DETR ResNet-50) con licencia permisiva.
- Integracion con pipelines de video GStreamer/DLStreamer.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un componente de vision por computador.

## Casos de uso

- Monitorizacion de areas restringidas en metro: detectar la entrada de personas en vias, salas de equipos o zonas fuera de horario, con alerta en el primer cruce del poligono configurado.
- Proteccion de instalaciones de servicios publicos: vigilar subestaciones, casas de bombas e infraestructura vallada donde una intrusion debe generar un evento inmediato.
- Control de perimetro de seguridad: disparar alertas cuando alguien cruza una linea de valla o un limite de separacion definido como poligono.
- Cumplimiento de zonas prohibidas: monitorizar salidas de emergencia, tuneles y corredores de mantenimiento que deben permanecer despejados.
- Despliegue en borde con hardware Intel: usar `yolo26n` o `yolo26s` en INT8 sobre CPU/NPU para obtener altas tasas de fotogramas sin GPU dedicada.
- Sustitucion de detector por requisitos de licencia: emplear DETR ResNet-50 (Apache-2.0) en lugar de YOLO26 (AGPL-3.0) cuando el producto no pueda asumir copyleft, aceptando menor tasa de fotogramas.
- Prototipado rapido de analitica de video: el script `export_and_quantize.sh` descarga pesos, exporta a IR y cuantiza, lo que permite validar el pipeline con el video de muestra antes de adaptarlo al emplazamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP), latencia ni throughput para ninguna de las variantes ni precisiones.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; al ser detectores ligeros exportados a OpenVINO IR, el consumo es bajo, pero no se documentan cifras.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de CPU, GPU y NPU de Intel a traves de OpenVINO.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware de consumo: no confirmado con datos; las variantes `yolo26n` y `yolo26s` estan recomendadas para despliegue de borde a altas tasas de fotogramas, pero no se detallan modelos de GPU consumer.
- Opciones de despliegue: OpenVINO Runtime y DLStreamer (elemento `gvaanalytics`) sobre pipelines GStreamer. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26 (variantes n/s/m/l) | Detector CNN | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Incluido como opcion por defecto |
| DETR ResNet-50 | Detector transformer sin NMS | 800x800 | `[1, 100, 6]` | Apache-2.0 | Incluido como alternativa |
| Intel/intrusion-detection | Pipeline deteccion + tracking + zona | segun detector | eventos de intrusion | MIT (repo) | Hugging Face, 133 descargas |

La model card solo compara las dos opciones de detector internas: YOLO26 se recomienda para maximo throughput en borde y DETR cuando se prefiere un detector transformer con licencia permisiva, a costa de ser mas pesado y de menor tasa de fotogramas. No se aportan comparaciones con otros pipelines de analitica de intrusion ni con otros modelos de deteccion de personas.

## Limitaciones y advertencias

- Solo detecta la clase `person`; no reconoce vehiculos, animales ni otros objetos.
- La calibracion INT8 usa fotogramas del video de muestra incluido; para produccion debe sustituirse por imagenes representativas del emplazamiento, o la precision puede degradarse.
- El repositorio tiene un tamano declarado de 0.0 GB y no aloja pesos: requiere descargar los pesos PyTorch de terceros durante la exportacion, lo que anade dependencia de red y de los repositorios de Ultralytics o Hugging Face Transformers.
- Licencia mixta: el repositorio es MIT, pero YOLO26 es AGPL-3.0, lo que puede obligar a liberar el codigo de productos que lo integren; DETR (Apache-2.0) evita esa restriccion.
- La documentacion esta en ingles y las etiquetas de clase tambien; no hay soporte multilingue.
- No se publican benchmarks de precision ni de latencia, por lo que no es posible evaluar la tasa de falsos positivos o negativos sin pruebas propias.
- La deteccion de intrusion depende de la calidad del poligono y del tracker; oclusiones, cambios de iluminacion o aglomeraciones pueden provocar perdidas de ID o cruces mal detectados.
- Requiere Python 3.11+ y un entorno virtual con `--system-site-packages` para acceder a OpenVINO y DLStreamer instalados en el sistema.
- No es un modelo de lenguaje: no admite texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/intrusion-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/intrusion-detection/resolve/main/export_and_quantize.sh
- Documentacion de OpenVINO: no disponible en la informacion proporcionada
- Documentacion de DLStreamer: no disponible en la informacion proporcionada
