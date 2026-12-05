# Intel/loitering-detection

## Resumen

Loitering Detection es un caso de uso de analitica de videovigilancia (metro analytics) publicado por Intel en Hugging Face. No es un modelo de lenguaje, sino un paquete de deteccion de personas combinado con seguimiento multiobjeto y analitica de zonas, empaquetado como modelo OpenVINO listo para desplegar sobre DLStreamer. Su funcion es marcar a las personas que permanecen dentro de una region de interes configurable durante mas tiempo que un umbral de permanencia (dwell time).

El componente de deteccion se basa en YOLO26 (Ultralytics) como opcion por defecto, con variantes yolo26n, yolo26s, yolo26m y yolo26l, y ofrece DETR (detr-resnet-50) como alternativa basada en transformer y sin NMS. La deteccion se limita a la clase person (clase 0 de COCO). El seguimiento asigna identificadores persistentes entre fotogramas y el elemento gvaanalytics de DLStreamer adjunta metadatos GstAnalyticsZoneMtd a cada persona rastreada cuyo centro cae dentro del poligono definido.

La relevancia practica esta en que Intel entrega el pipeline completo: script de exportacion a OpenVINO IR, cuantizacion INT8 con NNCF, video de ejemplo y compatibilidad con CPU, GPU y NPU. El repositorio es pequeno (0,0 GB) y tiene 142 descargas y 4 likes en el momento de la consulta, lo que indica un uso incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (por defecto) o DETR (detr-resnet-50) + tracker multiobjeto + analitica de zonas GstAnalytics (DLStreamer) |
| Parametros totales | No disponible (depende de la variante: yolo26n, yolo26s, yolo26m, yolo26l o detr-resnet-50) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | Ingles (metadatos de la model card); el modelo no procesa lenguaje |
| Licencia | MIT (repositorio); los pesos YOLO26 subyacentes son AGPL-3.0 y DETR es Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml / .bin); pesos originales en PyTorch |
| Entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Salida | [1, 300, 6] (YOLO26); [1, 100, 6] (DETR) |
| Clase detectada | person (clase 0 de COCO) |
| Hardware soportado | CPU, GPU, NPU |
| Motor de inferencia | OpenVINO |

## Arquitectura y entrenamiento

El paquete combina tres capas. La primera es un detector de objetos: YOLO26 de Ultralytics, disponible en cuatro tamanos, o DETR con backbone ResNet-50 como alternativa transformer sin supresion de no maximos. El script de exportacion embebe en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que DETR produce el mismo esquema de salida y los mismos identificadores de clase que YOLO26; por eso el mismo ejemplo de DLStreamer puede ejecutar cualquiera de los dos modelos seleccionando una constante MODEL.

La segunda capa es un tracker multiobjeto que asigna identificadores persistentes entre fotogramas. La tercera es la analitica de zonas: el elemento gvaanalytics de DLStreamer define el poligono de vigilancia y adjunta automaticamente metadatos GstAnalyticsZoneMtd a cada persona cuyo centro cae dentro. Una sonda en Python lee esos metadatos, acumula el tiempo de permanencia por persona y emite un evento de loitering al superar el umbral.

No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento de los detectores, ni si hubo ajuste fino especifico para este caso de uso. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF usando fotogramas del video de ejemplo incluido (VIRAT_S_000101.mp4), y la propia model card advierte que para produccion conviene sustituir esa calibracion por fotogramas representativos del sitio de despliegue.

## Capacidades

- Deteccion de personas en video, limitada a la clase person de COCO.
- Seguimiento multiobjeto con identificadores persistentes entre fotogramas.
- Analitica de zonas: definicion de poligonos de interes en JSON y evaluacion automatica de permanencia mediante metadatos GstAnalytics.
- Acumulacion de dwell time por persona y emision de eventos de loitering al superar un umbral configurable.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Compatibilidad con DLStreamer y el elemento gvaanalytics para pipelines GStreamer.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion de areas restringidas: alertar cuando una persona permanece cerca de vias, salas de equipos o zonas fuera de horario; el detector de personas y el tracker acumulan el tiempo dentro del poligono y disparan el evento al superar el umbral.
- Seguridad en el borde del anden: detectar presencia prolongada dentro de una franja de linea amarilla, usando las variantes yolo26n o yolo26s para mantener alta tasa de fotogramas en dispositivos de borde.
- Seguridad en cajeros automaticos y taquillas: identificar permanencia sospechosa ante kioscos desatendidos, con el poligono ajustado a la zona del kiosco y un umbral de dwell time bajo.
- Control de zonas de evacuacion: vigilar salidas de emergencia y pasillos que deben permanecer despejados, emitiendo alertas cuando alguien se detiene en el poligono.
- Despliegue en infraestructura Intel existente: ejecutar el pipeline en CPU, GPU o NPU con OpenVINO y DLStreamer, aprovechando la cuantizacion INT8 para reducir coste computacional.
- Sustitucion por licencia permisiva: emplear la variante DETR (Apache-2.0) cuando la licencia AGPL-3.0 de YOLO26 no sea aceptable, aceptando un menor rendimiento y un input de 800 x 800.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la variante (yolo26n a yolo26l) y de la precision (FP32, FP16, INT8).
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica soporte de GPU mediante OpenVINO.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; las variantes yolo26n y yolo26s estan pensadas para despliegue de borde de alta tasa de fotogramas.
- Opciones de despliegue: OpenVINO Runtime con DLStreamer y el elemento gvaanalytics sobre pipelines GStreamer; exportacion mediante el script export_and_quantize.sh.
- Compatibilidad precision/dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (opcion por defecto) | Detector CNN | 640 x 640 | [1, 300, 6] | AGPL-3.0 | Maximo throughput en borde |
| DETR (detr-resnet-50) | Detector transformer sin NMS | 800 x 800 | [1, 100, 6] | Apache-2.0 | Mas pesado y menor tasa de fotogramas; licencia permisiva |

No se dispone de datos de rendimiento comparativo (mAP, latencia, FPS) entre ambas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la clase person; no reconoce otros objetos ni actividades.
- La licencia MIT del repositorio no cubre los pesos de YOLO26, que son AGPL-3.0; el uso comercial de esa variante queda sujeto a dicha licencia. DETR es Apache-2.0.
- La calibracion INT8 usa fotogramas del video de ejemplo; para produccion debe sustituirse por un conjunto representativo del sitio de despliegue.
- FP32 no esta soportado en NPU.
- DETR es mas pesado y funciona a menor tasa de fotogramas que YOLO26.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto por tratarse de un modelo de vision; no aplica el riesgo de alucinacion textual.
- El rendimiento real depende de la calidad del poligono, del umbral de dwell time y de las condiciones de la escena (oclusiones, iluminacion), no detalladas en la informacion disponible.

## Enlaces

- [Hugging Face: Intel/loitering-detection](https://huggingface.co/Intel/loitering-detection)
- [Documentacion de YOLO26 (Ultralytics)](https://docs.ultralytics.com/models/yolo26/)
- [DETR resnet-50 en Hugging Face](https://huggingface.co/facebook/detr-resnet-50)
- [Paper de DETR (arXiv:2005.12872)](https://arxiv.org/abs/2005.12872)
