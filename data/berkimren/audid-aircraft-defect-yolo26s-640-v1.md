# berkimren/audid-aircraft-defect-yolo26s-640-v1

## Resumen

`audid-aircraft-defect-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado para identificar defectos en la superficie del fuselaje de aeronaves. Lo publica el usuario `berkimren` en Hugging Face y cubre tres clases: abolladuras (dent), grietas (crack) y remaches oxidados o ausentes (rusted_missed_rivet).

El modelo parte de pesos preentrenados en COCO y se ha afinado durante 100 epocas a una resolucion de entrada de 640 px sobre el conjunto AUDID-Public v1.0, un dataset anonimizado de 431 imagenes tras eliminar duplicados. El propio autor lo presenta explicitamente como una linea base de comparacion, no como un modelo listo para inspeccion real: los resultados de validacion (mAP@50 del 41,0 % y mAP@50-95 del 17,7 %) son bajos debido al escaso volumen de datos y al tamano reducido de los defectos.

Su relevancia actual es acotada: sirve como referencia reproducible de un pipeline de deteccion de defectos industriales con YOLO26 y como punto de partida para quien quiera mejorar el rendimiento con mas datos o tecnicas de aumento. La licencia AGPL-3.0 impuesta por Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Resolucion de entrada | 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Clases detectadas | dent, crack, rusted_missed_rivet |
| Libreria | ultralytics |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

YOLO26S es un detector de objetos de una sola etapa de la familia Ultralytics YOLO26, con backbone y cabeza de deteccion convolucionales disenados para inferencia en tiempo real. El modelo se inicializa desde pesos preentrenados en COCO y se afina a 640 px durante 100 epocas en una unica GPU.

Los datos provienen de AUDID-Public: An Anonymized Aircraft Surface Defect Dataset (v1.0), publicado por Yu (2026) en Zenodo bajo licencia CC BY 4.0. El autor elimino 19 imagenes duplicadas exactas, dejando 431 imagenes, y aplico una particion aleatoria 70/20/10 con semilla 42 (no existe split oficial en el dataset). El entrenamiento se realizo en la plataforma EVREN. No se documentan tecnicas de aumento, funciones de perdida personalizadas ni estrategias de regularizacion especificas.

## Capacidades

- Deteccion de objetos en imagenes de superficie de fuselaje de aeronaves en tres clases: abolladura, grieta y remache oxidado o ausente.
- Salida con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia a 640 px compatible con la API estandar de Ultralytics (`model.predict(..., imgsz=640)`).
- Integracion con el ecosistema Ultralytics para validacion, exportacion y despliegue.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No incluye modo de razonamiento ni procesamiento de audio o texto.

## Casos de uso

- Linea base para investigacion en deteccion de defectos aeronauticos: sirve para medir la mejora de modelos posteriores sobre el mismo dataset AUDID-Public y el mismo split con semilla 42, permitiendo comparaciones reproducibles.
- Prototipado de pipelines de inspeccion visual: util para validar la integracion de Ultralytics con camaras industriales y sistemas de captura antes de invertir en modelos mas precisos.
- Generacion de datos sinteticos y aumento: el modelo puede usarse para etiquetado asistido o preanotacion de nuevas imagenes de fuselaje, que luego se revisan manualmente.
- Docencia y formacion en vision por computador aplicada: ejemplo completo de fine-tuning de YOLO con un dataset pequeno y metricas por clase.
- Evaluacion comparativa de tecnicas de aumento y resolucion: al ser un baseline sencillo, permite aislar el efecto de cambios en el preprocesado o en el entrenamiento.
- Deteccion preliminar en entornos de laboratorio: con la advertencia del autor de no usar sus salidas para decisiones reales de inspeccion, puede emplearse para pruebas internas de concepto.
- Analisis de rendimiento por clase: los resultados por clase (remache oxidado 51,4 % AP@50 frente a grieta 35,6 %) permiten identificar que clases requieren mas datos o mejor anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion de AUDID-Public v1.0 (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,40998 (41,0 %) |
| box mAP@50-95 | 0,17713 (17,7 %) |
| Precision | 47,4 % |
| Recall | 41,8 % |
| F1 | 43,9 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rusted_missed_rivet | 51,4 % | 69,9 % | 41,8 % |
| dent | 37,4 % | 59,3 % | 37,8 % |
| crack | 35,6 % | 35,1 % | 31,3 % |

No se han publicado resultados de benchmarks adicionales (COCO, otros datasets) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano de la variante S de YOLO26 y la resolucion de 640 px, es esperable que quepa en GPU consumer, aunque el dato no esta confirmado.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una unica GPU de la plataforma EVREN sin detallar el modelo.
- Compatibilidad con GPU consumer: no confirmada explicitamente; no hay datos de consumo de memoria publicados.
- Opciones de despliegue: API de Ultralytics en Python; exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia contextual, el propio autor indica que este modelo debe usarse como linea base frente a futuros modelos entrenados sobre el mismo dataset AUDID-Public v1.0; no se proporcionan resultados de alternativas como YOLOv8, YOLO11 u otros detectores en la model card.

## Limitaciones y advertencias

- Precision baja: mAP@50 del 41,0 % y mAP@50-95 del 17,7 %; el autor advierte explicitamente de que no debe usarse para decisiones reales de inspeccion.
- Dataset muy pequeno: 431 imagenes tras eliminar duplicados, lo que limita la generalizacion.
- Defectos de tamano reducido: la deteccion de grietas y abolladuras pequenas es debil (AP@50 del 35,6 % y 37,4 % respectivamente).
- Particion no oficial: el split 70/20/10 con semilla 42 es una eleccion del autor, no un estandar del dataset, lo que dificulta comparaciones externas.
- Sesgos desconocidos: no se documenta la composicion del dataset (tipos de aeronave, condiciones de iluminacion, angulos de captura), por lo que no se puede evaluar el sesgo.
- Riesgo de alucinacion: como detector, puede producir falsos positivos y falsos negativos; con recall del 41,8 % se esperan muchos defectos no detectados.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO26; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Obligacion de atribucion: los datos de entrenamiento son CC BY 4.0 y exigen citar a Yu (2026) y el DOI de Zenodo.
- Sin informacion sobre cuantizacion ni despliegue en produccion: no hay datos de latencia, throughput ni consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/audid-aircraft-defect-yolo26s-640-v1
- Dataset AUDID-Public v1.0 (Zenodo): https://doi.org/10.5281/zenodo.24829138
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/audid-aircraft-defect-yolo26s-640-v1
- Repositorio Ultralytics YOLO: no disponible en la informacion proporcionada
