# berkimren/cattle-pasture-behavior-yolo26s-640-v1

## Resumen

`cattle-pasture-behavior-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para identificar comportamientos de ganado vacuno en pastoreo a partir de camaras fijas. El modelo distingue tres clases: vaca de pie (`cow_standing`), vaca tumbada (`cow_lying`) y vaca pastando (`cow_grazing`), con entrada de imagenes a 640 px.

Se trata de un baseline de 150 epocas entrenado en una sola GPU a partir de pesos preentrenados en COCO, sobre un conjunto de datos derivado del dataset publico "Computer Vision Dataset for Detecting Cattle Behaviors in Pasture Environments" (ILVO, Zenodo). El modelo se distribuye en formato `.pt` de Ultralytics y esta pensado para monitorizacion automatizada de ganado en explotaciones agricolas.

Su relevancia es limitada pero especifica: ocupa un nicho de vision por computador aplicada a ganaderia de precision, con metricas moderadas (mAP@50 de 0,819) y una licencia AGPL-3.0 heredada de Ultralytics que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics / PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa que produce cajas delimitadoras y etiquetas de clase directamente sobre la imagen de entrada a 640 px. Se inicializo desde pesos preentrenados en COCO y se ajusto durante 150 epocas en una unica GPU sobre la plataforma EVREN.

El conjunto de entrenamiento procede del dataset "Computer Vision Dataset for Detecting Cattle Behaviors in Pasture Environments" (CC BY 4.0, DOI 10.5281/zenodo.15688349). La particion se realizo por sesion de camara para evitar fuga de informacion entre fotogramas consecutivos de video, con 1.047 imagenes de entrenamiento, 362 de validacion y 178 de test, 7.381 cajas anotadas en total y 70 duplicados exactos eliminados. No se documenta el uso de tecnicas de refuerzo, DPO ni aumentacion especifica mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes fijas de pastoreo con tres clases de comportamiento: `cow_standing`, `cow_lying` y `cow_grazing`.
- Localizacion mediante cajas delimitadoras con puntuaciones de confianza por clase.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de capacidades multilingues, de generacion de texto ni multimodales mas alla de la vision.
- No se documenta modo de pensamiento, audio ni video nativo; el procesamiento de video requiere extraer fotogramas externamente.

## Casos de uso

- Monitorizacion de bienestar animal en establos y pastos: el modelo permite contar cuantas vacas estan de pie, tumbadas o pastando en cada fotograma, lo que sirve para detectar cambios de patron de actividad asociados a estres o enfermedad.
- Ganaderia de precision con camaras fijas: integrado en un pipeline que captura imagenes periodicamente, el detector genera series temporales de comportamiento por animal o por zona del pasto.
- Investigacion etologica: los datos de deteccion alimentan estudios sobre tiempo de pastoreo, descanso y actividad, sustituyendo anotacion manual con un mAP@50 de 0,819.
- Alertas de inactividad: si una vaca permanece en clase `cow_lying` durante un periodo anormalmente largo, un sistema aguas arriba puede disparar una alerta para revision veterinaria.
- Estimacion de carga ganadera y uso del pasto: la proporcion de `cow_grazing` frente a `cow_standing` en una parcela aporta indicadores de aprovechamiento del pasto.
- Prototipado academico y docencia: al ser un baseline reproducible con codigo de inferencia de tres lineas, sirve como punto de partida para experimentos de vision aplicada a agricultura.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del dataset (metricas no verificadas externamente):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,81885 (81,9 %) |
| mAP@50-95 (box) | 0,55728 (55,7 %) |
| Precision | 77,7 % |
| Recall | 78,3 % |

Desglose por clase en validacion:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `cow_standing` | 89,8 % | 66,6 % | 88,4 % |
| `cow_lying` | 74,7 % | 75,1 % | 50,0 % |
| `cow_grazing` | 62,0 % | 50,0 % | 70,4 % |

El autor senala que la clase `cow_grazing` se confunde visualmente con `cow_standing`, lo que explica su AP@50 mas bajo (62,0 %). No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano "S" de YOLO26 y la entrada de 640 px, es previsible que quede por debajo de 2 GB en FP16, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en una unica GPU (modelo no identificado) durante 150 epocas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con al menos 4 GB de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`) es el unico metodo documentado; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integracion con vLLM, llama.cpp, Ollama o TGI (estos ultimos no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia YOLO de Ultralytics (YOLOv8, YOLO11, YOLO26), todos con licencia AGPL-3.0 y formatos `.pt` compatibles, pero no se aportan metricas de esos modelos sobre este dataset concreto.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cattle-pasture-behavior-yolo26s-640-v1 | no disponible | 640x640 px | AGPL-3.0 | Hugging Face |
| YOLO26S base (COCO) | no disponible | 640x640 px | AGPL-3.0 | Ultralytics |
| Alternativas especializadas en ganado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia de los pesos es AGPL-3.0 (heredada de Ultralytics YOLO26); el uso comercial requiere una licencia Enterprise de Ultralytics.
- Existe una discrepancia de licencia en el dataset de origen: el registro Zenodo indica CC BY 4.0, pero el README del dataset indica CC BY-NC. El autor marca el modelo como CC BY-NC 4.0 "por seguridad", lo que anade incertidumbre juridica adicional al uso comercial.
- La clase `cow_grazing` tiene un AP@50 de solo 62,0 % y un recall de precision bajo (50,0 % de precision), con confusion documentada frente a `cow_standing`.
- El recall de `cow_lying` es del 50,0 %, lo que implica que la mitad de las vacas tumbadas pueden no detectarse.
- El modelo se entreno con datos de una unica fuente (ILVO, camaras fijas en pasto); no hay evidencia de generalizacion a otras condiciones de iluminacion, razas, densidades de ganado o angulos de camara.
- No hay informacion sobre sesgos demograficos, de iluminacion ni de dominio; el riesgo de alucinacion en sentido estricto no aplica a un detector, pero si el riesgo de falsos positivos y falsos negativos en condiciones fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente ni de uso en produccion.
- No se documentan cuantizaciones ni exportaciones a formatos de despliegue en produccion (ONNX, TensorRT), lo que limita su integracion en edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cattle-pasture-behavior-yolo26s-640-v1
- Dataset de origen (Zenodo): https://doi.org/10.5281/zenodo.15688349
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cattle-pasture-behavior-yolo26s-640-v1
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
