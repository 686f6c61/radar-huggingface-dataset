# berkimren/baseball-pitch-ball-yolo26s-640-v1

## Resumen

`baseball-pitch-ball-yolo26s-640-v1` es un detector de objetos de una sola clase (`ball`) desarrollado por el usuario de Hugging Face `berkimren`, orientado a la deteccion de la pelota en videos de lanzamiento de beisbol grabados con una unica camara. Se trata de un baseline basado en Ultralytics YOLO26S, inicializado con pesos preentrenados en COCO y ajustado a 640 px durante un maximo de 100 epocas sobre una unica GPU.

El modelo resuelve un problema de deteccion de objetos pequenos y en movimiento en secuencias de video deportivas, un escenario util para estimar la velocidad del lanzamiento o para analisis automatico de jugadas. Su relevancia es limitada: las metricas declaradas son bajas (mAP@50 del 35,7 % y recall del 25,0 %), y el propio autor lo califica explicitamente como baseline, no como detector finalizado.

Al estar construido con Ultralytics YOLO, los pesos se distribuyen bajo licencia AGPL-3.0, lo que condiciona su uso comercial. El repositorio ocupa 0,0 GB y el formato de pesos es el nativo de Ultralytics (`best.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de deteccion de objetos de una etapa pensada para inferencia en tiempo real. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolucion de 640 px durante hasta 100 epocas en una sola GPU, en la plataforma EVREN (`evren.ssyz.org.tr`). No se documentan innovaciones tecnicas adicionales, tecnicas de aumento de datos, funcion de perdida ni hiperparametros concretos.

El conjunto de entrenamiento es `berkimren/baseball-pitch-ball-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24597201), compuesto por 608 fotogramas de 512x512 con una unica caja por fotograma de la clase `ball`. Solo se incluyen grabaciones propias redistribuibles de los autores; no se comparten emisiones de MLB ni fotogramas de terceros. Se mantiene la particion por secuencias del origen (426 / 91 / 91), de modo que los fotogramas de una misma secuencia permanecen en un unico split. No se indica el numero de tokens ni el volumen de datos equivalente, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de una unica clase: `ball` (pelota de beisbol) en fotogramas o videos de lanzamiento con una sola camara.
- Deteccion de objetos pequenos y en movimiento en secuencias de video.
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", imgsz=640)`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales de lenguaje.
- No soporta tool calling, function calling ni agentes.
- No soporta capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estimacion de la velocidad del lanzamiento: detectando la pelota en fotogramas consecutivos de una camara fija se puede calcular su trayectoria y, con calibracion de la escena, estimar la velocidad; el modelo esta entrenado especificamente para este tipo de video de una sola camara, aunque su recall bajo limita la fiabilidad.
- Analisis automatico de videos de entrenamiento: etiquetado preliminar de fotogramas con la posicion de la pelota para revisar lanzamientos y generar datos anotados que alimenten un detector mejor entrenado.
- Punto de partida para fine-tuning: al ser un baseline con pesos COCO y un pipeline reproducible en Ultralytics, sirve como inicializacion para proyectos que necesiten detectar pelotas u objetos pequenos similares con datos propios.
- Prototipado academico de vision deportiva: validacion rapida de pipelines de deteccion en videos de beisbol antes de invertir en anotacion y entrenamiento a mayor escala.
- Filtrado previo de secuencias: descartar automaticamente clips en los que no se detecta la pelota para reducir el volumen de video a revisar manualmente, asumiendo falsos negativos por el recall del 25,0 %.
- Integracion en herramientas de analisis de jugadas: combinado con seguimiento (tracking) y homografia de la camara para reconstruir la trayectoria de la pelota en un plano del campo, siempre que se acepte la licencia AGPL-3.0 o se disponga de licencia Enterprise de Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,35701 (35,7 %) |
| box mAP@50-95 | 0,16147 (16,1 %) |
| Precision | 61,9 % |
| Recall | 25,0 % |

Resultados por clase (declarados en la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| ball | 34,5 % | 53,0 % | 28,6 % |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (YOLO26S a 640 px) es un detector ligero apto para GPU de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU de consumo: previsiblemente si, al tratarse de una variante "S" de YOLO a 640 px, aunque no se aporta medicion de VRAM.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO`), descarga de `best.pt` via `huggingface_hub.hf_hub_download`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la familia Ultralytics YOLO (variante S a 640 px), pero no se aportan datos de alternativas como YOLOv8, YOLO11 u otros detectores de objetos pequenos para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baseball-pitch-ball-yolo26s-640-v1 | no disponible | no aplica | mAP@50 35,7 %; mAP@50-95 16,1 % | AGPL-3.0 | Hugging Face (7 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: mAP@50 del 35,7 %, mAP@50-95 del 16,1 % y recall del 25,0 %; el autor lo describe como baseline y no como detector finalizado.
- Alto riesgo de falsos negativos: con un recall del 25,0 % se pierde la mayoria de las pelotas presentes en los fotogramas.
- Entrenado con solo 608 fotogramas de 512x512 y una caja por fotograma, lo que limita la generalizacion a otras camaras, iluminaciones, estadios o resoluciones.
- El dataset excluye emisiones de MLB y fotogramas de terceros; el dominio cubierto son grabaciones propias de los autores.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Sumon et al., 2026, DOI 10.5281/zenodo.24597201).
- No se documentan sesgos especificos, pero el conjunto de datos reducido y de origen unico implica sesgo de dominio.
- No se proporcionan datos de cuantizacion, latencia, throughput ni requisitos de VRAM medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/baseball-pitch-ball-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/baseball-pitch-ball-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24597201
- Pagina del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/beyzbol-atisinda-top-tespiti-tek-kamera-hiz-t-yolo26s
