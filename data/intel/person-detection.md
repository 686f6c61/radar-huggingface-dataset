# Intel/person-detection

## Resumen

Person Detection es un modelo de deteccion de objetos especializado en la clase `person` (clase 0 de COCO), publicado por Intel en Hugging Face bajo el identificador `Intel/person-detection`. No se trata de un modelo de lenguaje, sino de un detector visual pensado para despliegue en entornos de analitica de video (Metro Analytics): conteo de ocupacion, analisis de flujo de peatones, control de acceso y seguridad en estaciones de transporte. El modelo se distribuye como un pipeline de exportacion y cuantizacion que produce artefactos en formato OpenVINO IR a partir de pesos de YOLO26 (Ultralytics) o, alternativamente, de DETR (facebook/detr-resnet-50).

La implementacion por defecto se basa en YOLO26, un detector en tiempo real entrenado sobre COCO, exportado a OpenVINO y filtrado en tiempo de ejecucion a la clase `person`. Se ofrecen cuatro variantes de YOLO26 (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) y la alternativa transformer DETR-ResNet-50. El modelo se puede ejecutar en CPU, GPU y NPU de Intel, con soporte de precisiones FP32, FP16 e INT8 (cuantizacion mixta mediante NNCF), lo que lo hace adecuado para despliegue en el edge con requisitos de throughput alto.

La relevancia actual del modelo reside en su caracter practico: no es un modelo fundacional nuevo, sino un artefacto de despliegue reproducible que integra exportacion, cuantizacion y ejemplos de inferencia con OpenVINO y DLStreamer. La licencia del repositorio es MIT, aunque conviene tener en cuenta que los pesos subyacentes de YOLO26 se distribuyen bajo AGPL-3.0 y los de DETR bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (CNN, end-to-end sin NMS) por defecto; DETR-ResNet-50 (transformer, sin NMS) como alternativa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640 en YOLO26 y 800x800 en DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento mixta con NNCF) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | MIT (repositorio); pesos YOLO26 bajo AGPL-3.0; pesos DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); exportacion desde PyTorch (Ultralytics o Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo base por defecto es YOLO26 de Ultralytics, un detector de objetos en tiempo real de la familia YOLO, entrenado sobre el dataset COCO. La variante DETR es un detector transformer (DEtection TRansformer) con backbone ResNet-50, tambien entrenado sobre COCO y sin necesidad de supresion de no maximos (NMS). En ambos casos, el script de exportacion integra la normalizacion, la decodificacion de cajas y el remapeo de clases dentro del grafo OpenVINO, de modo que la salida es homogenea: un tensor `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR, con identificadores de clase equivalentes.

El repositorio no documenta el numero de tokens ni la composicion exacta del dataset de entrenamiento, ya que se apoya en pesos preentrenados de terceros. La innovacion tecnica destacable es el pipeline de despliegue: exportacion a OpenVINO IR, cuantizacion INT8 mediante NNCF con calibracion sobre una imagen de muestra (que el autor recomienda sustituir por un conjunto representativo del sitio de despliegue), y compatibilidad con DLStreamer para procesamiento de video. El modelo es end-to-end y no requiere NMS manual en ninguno de los dos backends.

## Capacidades

- Deteccion y localizacion de personas en imagenes y flujos de video.
- Filtrado en tiempo de ejecucion a la clase `person` (clase 0 de COCO), con salida de cajas y puntuaciones de confianza.
- Inferencia end-to-end sin NMS en YOLO26 y DETR.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO Runtime.
- Soporte de precisiones FP32, FP16 e INT8 con cuantizacion post-entrenamiento.
- Integracion con DLStreamer para pipelines de analitica de video.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es exclusivamente un detector visual.
- Capacidades multilingues: no aplica (no procesa lenguaje natural).

## Casos de uso

- Conteo de ocupacion en andenes y vestibulos: el modelo detecta personas en cada fotograma y permite agregar recuentos por zona; las variantes `yolo26n` y `yolo26s` ofrecen el throughput necesario para tiempo real en edge.
- Analisis de flujo de peatones en tornos y pasillos: combinado con seguimiento (tracking) sobre las detecciones, permite medir direccionalidad y densidad de trafico en corredores.
- Control de acceso en zonas restringidas: la deteccion de presencia no autorizada se puede integrar en un pipeline DLStreamer que dispare alertas cuando se detecte una persona en una region de interes.
- Seguridad publica en intercambiadores de transporte: el modelo sirve como componente de conciencia situacional, alimentando paneles de operador con recuentos y mapas de calor.
- Analitica de aforo en comercios y recintos: con las variantes mayores (`yolo26m`, `yolo26l`) se mejora el recall en escenas densas, util para estimar aforo en horas punta.
- Despliegue en dispositivos Intel NUC o equipos con NPU: la compatibilidad con NPU y la cuantizacion INT8 permiten ejecutar el detector en hardware de bajo consumo sin GPU dedicada.
- Procesamiento por lotes de video archivado: el pipeline OpenVINO permite procesar grabaciones para extraer estadisticas de ocupacion a posteriori.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para las variantes YOLO26 ni para DETR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un detector pequeno y cuantizable a INT8, es esperable que quepa en GPUs de gama baja, pero no se confirma con datos.
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte para CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la via principal de despliegue documentada es OpenVINO sobre hardware Intel (CPU, iGPU, NPU).
- Opciones de despliegue: OpenVINO Runtime, DLStreamer; el repositorio incluye `openvino_sample.py` y scripts de exportacion y cuantizacion.
- Latencia y throughput estimados: no disponibles. El autor afirma que la variante INT8 ofrece "alto throughput" en CPU, GPU y NPU de Intel, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/person-detection (YOLO26n/s/m/l) | no disponible | 640x640 | [1, 300, 6] | MIT (repo); AGPL-3.0 (pesos YOLO26) | Hugging Face, OpenVINO IR |
| Intel/person-detection (DETR-ResNet-50) | no disponible | 800x800 | [1, 100, 6] | MIT (repo); Apache-2.0 (pesos DETR) | Hugging Face, OpenVINO IR |
| facebook/detr-resnet-50 | no disponible en la informacion | 800x800 | detecciones COCO | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. El autor indica que YOLO26 ofrece mayor throughput en edge y que DETR es mas pesado y funciona a menor tasa de fotogramas, pero sin cifras.

## Limitaciones y advertencias

- El modelo solo detecta la clase `person`; no reconoce otras clases de COCO ni objetos personalizados.
- La calibracion INT8 incluida usa una unica imagen de muestra; para precision en produccion es necesario recalibrar con fotogramas representativos del sitio de despliegue.
- Los pesos subyacentes de YOLO26 estan bajo AGPL-3.0, lo que puede imponer obligaciones de copyleft en despliegues comerciales aunque el repositorio sea MIT; conviene revisar el caso de uso con atencion.
- No hay datos publicados de mAP, latencia ni throughput, por lo que las afirmaciones de rendimiento del autor no se pueden verificar con la informacion disponible.
- El modelo no procesa texto ni lenguaje natural; las etiquetas de idioma (`en`) del repositorio no implican capacidades multilingues.
- Riesgo de falsos positivos y negativos en escenas densas, con oclusiones o condiciones de iluminacion adversas; las variantes mayores mejoran el recall pero a costa de throughput.
- No se documentan sesgos especificos ni evaluaciones de equidad; al entrenarse sobre COCO, puede heredar los sesgos de representacion de dicho dataset.
- La fecha de creacion del repositorio (2026-05-04) y la referencia a YOLO26 indican que el material puede corresponder a una version no final; el autor menciona que la validacion previa uso un stack de desarrollo RC1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/person-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR-ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Intel (sitio corporativo): https://www.intel.com/content/www/us/en/homepage.html
- Intel Driver & Support Assistant: https://www.intel.com/content/www/us/en/support/detect.html
