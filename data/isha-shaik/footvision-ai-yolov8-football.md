# isha-shaik/FootVision-AI-YOLOv8-Football

## Resumen

FootVision AI es un modelo de deteccion de objetos basado en YOLOv8n, desarrollado por Isha Shaik y publicado en Hugging Face bajo el identificador `isha-shaik/FootVision-AI-YOLOv8-Football`. Su proposito es identificar tres clases relacionadas con el futbol —jugadores, balon y arbitro— en imagenes y videos de partidos. El modelo se entrena sobre el dataset Soccana Player Ball Detection V1 y se distribuye con pesos en formato `best.pt` para su uso con la libreria Ultralytics.

Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje: la arquitectura es una red neuronal convolucional YOLOv8n con entrada de 640 x 640 pixeles, entrenada durante 20 epocas en una GPU NVIDIA Tesla T4. Su relevancia radica en que ofrece una base ligera y de licencia MIT para prototipos de analitica deportiva, aunque sus metricas de validacion (mAP@50 de 0.748) muestran un margen de mejora, especialmente en la deteccion del balon (mAP@50 de 0.513).

El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto incipiente o de caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (red convolucional de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 640 x 640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics, disenada para deteccion de objetos en tiempo real con bajo coste computacional. La entrada es una imagen de 640 x 640 pixeles y la salida son cajas delimitadoras con clase y puntuacion de confianza para tres clases: Player, Ball y Referee.

El entrenamiento se realizo durante 20 epocas sobre una GPU NVIDIA Tesla T4, utilizando el dataset Soccana Player Ball Detection V1, compuesto por 8,677 imagenes de entrenamiento y 2,996 de validacion. No se dispone de informacion sobre tecnicas de aumento de datos, funciones de perdida especificas ni estrategias de ajuste fino mas alla de las proporcionadas por el framework Ultralytics. Tampoco se indica si se aplico decodificacion especulativa u otras optimizaciones de inferencia, algo que en cualquier caso no aplica a un detector convolucional de este tipo.

## Capacidades

- Deteccion de objetos en imagenes y videos de futbol para tres clases: jugador, balon y arbitro.
- Procesamiento de video mediante la funcion `predict` de Ultralytics, con opcion de guardado de resultados (`save=True`).
- Ajuste del umbral de confianza en inferencia (por ejemplo, `conf=0.25`).
- Integracion con el ecosistema Ultralytics (entrenamiento, validacion y exportacion a otros formatos compatibles con la libreria).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa ni modos de pensamiento: es exclusivamente un detector de objetos.

## Casos de uso

- Analitica de partidos en prototipos: el modelo permite localizar jugadores, balon y arbitro en fotogramas de video para construir metricas basicas como densidad de jugadores por zona o seguimiento del balon, aprovechando su bajo coste computacional al ser YOLOv8n.
- Investigacion en vision deportiva: sirve como linea base para experimentos academicos sobre deteccion en escenas de futbol, comparando su mAP@50 de 0.748 frente a modelos mas grandes o ajustes posteriores.
- Etiquetado asistido de datasets: las detecciones pueden preanotar imagenes de futbol para acelerar la creacion de nuevos conjuntos de datos, revisando manualmente las clases con menor precision (especialmente el balon).
- Seguimiento de jugadores en transmisiones: combinado con un tracker (por ejemplo, ByteTrack o BoT-SORT del ecosistema Ultralytics), permite generar trayectorias de jugadores y arbitros a partir de las detecciones por fotograma.
- Deteccion de balon en clips de entrenamiento: util para extraer momentos de contacto o trayectorias del balon en sesiones grabadas, siempre que la calidad de imagen y el tamano del balon sean adecuados.
- Educacion y demostraciones de YOLOv8: el modelo y su codigo de ejemplo sirven para ensenar el flujo completo de Ultralytics (instalacion, inferencia y visualizacion) en cursos de vision por computador.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card:

| Metrica | Valor |
|---|---:|
| Precision | 0.829 |
| Recall | 0.691 |
| mAP@50 | 0.748 |
| mAP@50-95 | 0.426 |

mAP@50 por clase:

| Clase | mAP@50 |
|---|---:|
| Player | 0.933 |
| Ball | 0.513 |
| Referee | 0.799 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor senala que la deteccion del balon tiene margen de mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de YOLOv8n con entrada de 640 x 640, el consumo es bajo y cabe holgadamente en GPUs de consumo, aunque no se proporciona una cifra concreta.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4; para inferencia cualquier GPU moderna es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, YOLOv8n esta disenado para hardware modesto; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FootVision AI (este modelo) | YOLOv8n | Player, Ball, Referee | 0.748 | MIT | Hugging Face (`best.pt`) |
| YOLOv8n preentrenado en COCO | YOLOv8n | 80 clases COCO (incluye persona y balon deportivo) | no disponible en esta ficha | AGPL-3.0 / comercial Ultralytics | Ultralytics |
| YOLOv8s / YOLOv8m preentrenados | YOLOv8 (variantes mayores) | 80 clases COCO | no disponible en esta ficha | AGPL-3.0 / comercial Ultralytics | Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a arquitectura, clases y licencia.

## Limitaciones y advertencias

- El modelo solo detecta tres clases (Player, Ball, Referee); cualquier otro objeto del partido (porteria, lineas, entrenadores) no sera reconocido.
- La deteccion del balon es debil (mAP@50 de 0.513), con riesgo alto de falsos negativos en balones pequenos, lejanos o con oclusion.
- El rendimiento puede degradarse con angulos de camara inusuales, iluminacion adversa, oclusiones, baja calidad de video y variaciones en el tamano del balon, segun advierte el propio autor.
- Las metricas reportadas son de validacion y no garantizan el rendimiento en produccion ni en dominios distintos al dataset de entrenamiento.
- Sesgos conocidos: no disponibles; el dataset Soccana puede no representar ligas, condiciones de camara o estilos de juego diversos.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las condiciones de la libreria Ultralytics, que tiene su propia licencia (AGPL-3.0 o licencia comercial) independiente de la del modelo.
- El repositorio no registra descargas ni likes y tiene un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el proyecto es experimental; verificar la presencia real de `best.pt` antes de usarlo.
- No hay informacion sobre cuantizacion, latencia ni soporte multiidioma (irrelevante en un detector de objetos).

## Enlaces

- Hugging Face: https://huggingface.co/isha-shaik/FootVision-AI-YOLOv8-Football
- GitHub del proyecto: https://github.com/IshaShaik/FootVision-AI
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
