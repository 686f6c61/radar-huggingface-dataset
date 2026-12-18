# berkimren/tudgv-litter-yolo26s-1280-v1

## Resumen

`tudgv-litter-yolo26s-1280-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado para localizar basura flotante (litter) en canales de agua dulce. Lo publica el usuario `berkimren` en Hugging Face y se ha entrenado sobre el subconjunto TUD-GV de basura flotante (CC BY 4.0), partiendo de pesos preentrenados en COCO y ajustando a resolucion de 1280 px durante 200 epocas en una unica GPU.

El modelo resuelve una tarea de vision por computador muy concreta: la deteccion de residuos flotantes en imagenes de camaras fijas instaladas en canales de agua dulce, con una unica clase (`litter`). Su relevancia practica radica en que permite monitorizar automaticamente la contaminacion de masas de agua con un detector ligero (variante `s`, ~10-12 M de parametros en la familia YOLO) y con un rendimiento reportado muy alto sobre el conjunto de validacion (mAP@50 de 0,993 y mAP@50-95 de 0,854).

Es un modelo de nicho, no un LLM: no procesa texto ni tiene ventana de contexto. Su utilidad depende de la calidad y representatividad de los datos de camaras fijas con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO de deteccion de objetos en una etapa) |
| Parametros totales | No disponible (variante `s` de YOLO26; no se indica cifra exacta en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, cargado via Ultralytics) |

## Arquitectura y entrenamiento

El modelo es una variante `s` (small) de la familia YOLO26 de Ultralytics, una arquitectura de deteccion de objetos en una sola etapa (single-stage detector) que predice cajas delimitadoras y clases directamente a partir de la imagen. Se entrena con la libreria `ultralytics` y se carga como un objeto `YOLO` estandar.

El entrenamiento parte de pesos preentrenados en COCO y se ajusta durante 200 epocas a resolucion de 1280 px en una sola GPU sobre el subconjunto TUD-GV de basura flotante. El conjunto se dividio de forma aleatoria 70/20/10 (1.051 / 300 / 150 imagenes). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje. Tampoco se detallan aumentos de datos, funcion de perdida ni hiperparametros mas alla de las epocas y la resolucion.

Una innovacion destacable es simplemente el ajuste a alta resolucion (1280 px), que permite detectar objetos pequenos flotando en la superficie del agua, y el uso de la plataforma EVREN para preparar y entrenar el modelo.

## Capacidades

- Deteccion de objetos en imagenes: localiza basura flotante con una unica clase (`litter`).
- Salida de cajas delimitadoras con puntuacion de confianza por deteccion.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Funciona a resolucion de 1280 px, adecuada para objetos pequenos en escenas de camaras fijas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Monitorizacion de contaminacion en canales: el modelo se integra en un pipeline que procesa periodicamente fotos de camaras fijas instaladas en canales de agua dulce y genera alertas cuando detecta basura flotante, aprovechando su entrenamiento especifico sobre escenas de camaras fijas.
- Vigilancia ambiental automatizada: despliegue en un servidor o dispositivo edge que analiza frames de video y cuenta detecciones de `litter` por franja horaria para estudiar patrones de vertido.
- Sistemas de alerta temprana en plantas de tratamiento o bocas de riego: deteccion de residuos antes de que lleguen a infraestructuras criticas, con umbral de confianza ajustable.
- Analisis retrospectivo de archivos de imagenes: procesamiento por lotes de un historico de capturas para cuantificar la evolucion de la basura flotante en un tramo de canal.
- Investigacion en ciencias ambientales: generacion automatica de anotaciones sobre nuevos conjuntos de imagenes de agua dulce para acelerar el etiquetado manual.
- Prototipado de sistemas de limpieza autonoma: el detector puede servir como modulo de percepcion en un vehiculo o dron de recogida de residuos, siempre que las condiciones de camara se parezcan a las del entrenamiento.
- Demostraciones y educacion: ejemplo reproducible de fine-tuning de YOLO26 sobre un dataset ambiental con licencia abierta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion TUD-GV floating litter subset (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,99318 (99,3 %) |
| mAP@50-95 (box) | 0,85351 (85,4 %) |
| Precision (global) | 97,8 % |
| Recall (global) | 98,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| litter | 99,3 % | 98,0 % | 97,5 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano de la variante `s` de YOLO y la resolucion de 1280 px, es esperable un consumo moderado (del orden de pocos GB), pero no se aporta cifra concreta.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en 1 GPU, sin indicar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tipo de modelo es plausible en GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: la model card muestra uso con `ultralytics` y `huggingface_hub` (`best.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector YOLO).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros detectores en la informacion disponible. Como referencia cualitativa, el modelo pertenece a la familia YOLO26 de Ultralytics y podria compararse con otras variantes de la misma familia (n, m, l, x) o con detectores como YOLOv8/YOLO11, pero no hay cifras en la model card para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tudgv-litter-yolo26s-1280-v1 | No disponible (variante `s` YOLO26) | No aplica | mAP@50 0,993; mAP@50-95 0,854 (validacion propia) | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26 | No disponible | No aplica | No disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| Detectores genericos COCO | No disponible | No aplica | No disponible | Variable | Variable |

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con imagenes de camaras fijas en canales de agua dulce; el rendimiento puede caer en escenas con otra iluminacion, angulo, tipo de agua o camaras nuevas.
- Fuga entre particiones: la division 70/20/10 fue aleatoria sobre frames de camaras fijas, por lo que fotogramas muy similares pueden aparecer a la vez en entrenamiento y validacion. Las metricas reportadas pueden estar sobreestimadas respecto a un escenario real con camaras no vistas.
- Una unica clase (`litter`): no distingue tipos de residuo ni materiales.
- Riesgo de falsos positivos en objetos flotantes naturales (hojas, espuma, reflejos) no representados en el dataset.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Jia et al., 2024).
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion sin pruebas propias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/tudgv-litter-yolo26s-1280-v1
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/tudgv-litter-yolo26s-1280-v1
- Dataset TUD-GV (Zenodo): https://doi.org/10.5281/zenodo.13730228
- Paper del dataset: https://doi.org/10.1016/j.watres.2024.122405
- Ultralytics: https://github.com/ultralytics/ultralytics
