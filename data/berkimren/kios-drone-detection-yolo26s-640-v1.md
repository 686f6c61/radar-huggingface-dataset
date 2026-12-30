# berkimren/kios-drone-detection-yolo26s-640-v1

## Resumen

kios-drone-detection-yolo26s-640-v1 es un modelo de deteccion de objetos de una sola clase (dron) desarrollado por el usuario de Hugging Face berkimren sobre la arquitectura Ultralytics YOLO26S. Se ha entrenado especificamente para la deteccion de drones a larga distancia, un problema de vision por computador de "small object" en el que el dron ocupa muy pocos pixeles dentro de la imagen y donde los detectores genericos de COCO rinden de forma pobre.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 epocas a resolucion de 640 px sobre el conjunto KIOS UAV Dataset (1.519 imagenes aereas y de camara en tierra, 1.604 cajas anotadas), con un re-dividido propio (1.182 / 137 / 200) para evitar fugas entre fotogramas contiguos de video. El resultado es un detector ligero y desplegable en tiempo real orientado a aplicaciones de counter-UAS y defensa.

Es relevante ahora porque demuestra que es viable ajustar un detector YOLO moderno a una tarea de deteccion de objetos diminutos con un dataset pequeno realista, y publica las cifras de validacion de forma transparente en su model-index. Las metricas son modestas (mAP@50 de 52,2 % y mAP@50-95 de 29,8 %), lo que lo sitúa como una linea base, no como un sistema de produccion cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de un solo estadio, familia YOLO, salida a 640 px) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch; exportable a GGUF/ONNX/safetensors mediante herramientas externas, aunque no se documenta) |
| Idiomas soportados | no disponibles (modelo de vision; sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (ultralytics) |

Otros datos de la model card: pipeline `object-detection`, libreria `ultralytics`, tamano del repositorio 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26S, un detector de objetos de una etapa de la serie YOLO de Ultralytics, entrenado a 640 px de resolucion de entrada. Se ha inicializado desde pesos preentrenados en COCO y se ha ajustado (fine-tuning) sobre la tarea de deteccion de drones durante hasta 100 epocas en una sola GPU. No se documenta en la informacion disponible si hubo tecnicas adicionales como decodificacion especulativa, attention lineal o augmentations especificos; los datos disponibles solo mencionan el tamano, la resolucion y la duracion del entrenamiento.

El conjunto de entrenamiento es el KIOS UAV Dataset (`berkimren/kios-drone-detection-yolo`, CC BY 4.0, DOI 10.5281/zenodo.7477569), con 1.519 imagenes procedentes de camaras aereas y de tierra y 1.604 cajas de la clase unica `drone`. El autor indica que se eliminaron 16 duplicados exactos, se redujeron 314 imagenes a 2.560 px en el lado mayor y se construyo un nuevo split (1.182 / 137 / 200) porque el split original mezclaba fotogramas vecinos de video entre conjuntos, lo que habria inflado artificialmente las metricas. La model card advierte de que los drones son muy pequenos y recomienda entrenar a alta resolucion. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una unica clase (`drone`) mediante cajas delimitadoras en imagenes, con salida a resolucion de inferencia de 640 px.
- Deteccion de objetos pequenos (drones a larga distancia) en imagenes aereas y de camara en tierra, el caso de uso para el que fue disenado.
- Inferencia en tiempo real orientada a pipelines de video o streaming, al ser un detector de una etapa de tamano "small".
- Integracion con el ecosistema Ultralytics: carga con `YOLO`, `model.predict(..., imgsz=640)`, visualizacion de resultados y exportacion a formatos alternativos mediante las utilidades de la libreria.
- Soporte de evaluacion automatica de metricas de deteccion (mAP@50, mAP@50-95, precision, recall) mediante las herramientas de Ultralytics.
- No dispone de reconocimiento de clases distintas a `drone`: no detecta personas, vehiculos ni otros objetos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni multimodalidad de lenguaje.

## Casos de uso

- **Vigilancia anti-UAS perimetral**: el modelo detecta drones a larga distancia sobre imagenes de camaras fijas o moviles. Su unica clase (`drone`) y su resolución de 640 px lo hacen apto para alertar en tiempo real sobre intrusiones aereas en instalaciones sensibles, aunque con las limitaciones de precision descritas abajo.
- **Integracion en sistemas de contramedidas (counter-UAS)**: se puede usar como etapa de percepcion que alimenta a un sistema de seguimiento o de neutralizacion, extrayendo cajas delimitadoras y confianza por fotograma para posteriores decisiones.
- **Monitorizacion de espacios aereos con camaras de tierra**: al haberse entrenado sobre datos de camaras aereas y de tierra, puede desplegarse en postes de vigilancia o torretas que observen el cielo a distancia, aprovechando la deteccion de objetos pequenos.
- **Aplicaciones sobre plataformas aereas (deteccion desde dron)**: el dataset incluye camaras aereas, por lo que el detector puede embarcarse en un dron para localizar otros drones u objetivos pequenos en vuelo, siempre que la GPU embarcada o el hardware de inferencia lo permita.
- **Linea base para investigacion en deteccion de objetos pequenos**: al ser un ajuste de YOLO26S con split re-hecho y metricas publicadas, sirve como referencia reproducible para comparar tecnicas de superresolucion, tiles o data augmentation en este dominio.
- **Filtrado previo en pipelines de analisis de video de defensa**: el detector puede actuar como primer filtro para descartar fotogramas sin drones y concentrar el computo en los fotogramas relevantes, ahorrando ancho de banda o capacidad de proceso en sistemas con limitaciones de hardware.
- **Prototipado rapido con Ultralytics**: al cargar con `YOLO` y `hf_hub_download`, es facil integrarlo en demos y pruebas de concepto, con exportacion a formatos como ONNX o TensorRT a traves de la propia libreria.

## Benchmarks y rendimiento

Metricas declaradas por el autor en el model-index (dataset de validacion: KIOS UAV, 1 clase). No estan verificadas (`verified: false`).

| Metrica | Valor | Ambito |
|---|---|---|
| box mAP@50 | 0,52226 (52,2 %) | Global, caja |
| box mAP@50-95 | 0,29791 (29,8 %) | Global, caja |

Datos adicionales de la model card (segun el autor):

| Metrica | Valor | Clase |
|---|---|---|
| Precision | 50,4 % | Global |
| Recall | 56,0 % | Global |
| AP@50 | 52,5 % | drone |
| Precision | 48,9 % | drone |
| Recall | 58,7 % | drone |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos (por ejemplo, YOLOv8, YOLO11, RT-DETR o detectores especializados en objetos pequenos) sobre el mismo dataset. No se han publicado tampoco resultados en los benchmarks generales de deteccion (COCO, etc.).

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Al ser un detector YOLO de tamano "small" a 640 px, la inferencia es ligera y cabe en la mayoria de GPUs consumer; el entrenamiento se realizo en 1 GPU, cuyo modelo concreto no se especifica.
- **GPU recomendadas**: no se indican modelos concretos. Por la categoria de modelo (YOLO small, 640 px), es razonable ejecutarlo en GPUs consumer tipo RTX 3060/4060 o superiores, pero esto no esta confirmado por el autor.
- **Capacidad en GPU consumer**: no confirmada para GPUs concretas; el modelo tiene 0,0 GB de tamano de repositorio en Hugging Face, lo que indica un peso de fichero pequeno y compatible con hardware de consumo, sin cifras oficiales.
- **Opciones de despliegue**: integracion principal mediante la libreria `ultralytics` (Python) con `YOLO` y `model.predict`. No se documentan en la informacion disponible otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de deteccion de este tipo. Las utilidades de exportacion de Ultralytics permiten en principio exportar a formatos como ONNX o TensorRT, aunque no se detalla en la model card.
- **Latencia y throughput estimados**: no disponibles. No se publican datos de milisegundos por imagen ni FPS en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de comparacion frente a modelos equivalentes. Los modelos potencialmente comparables serian otras lineas base de deteccion de drones con YOLO (por ejemplo, fine-tunings de YOLOv8 / YOLO11 sobre el mismo KIOS UAV dataset) o detectores dedicados a objetos pequenos, pero no hay datos publicados en la ficha para realizar una comparativa con cifras. Los campos que no se conocen se indican como "no disponible".

| Modelo | Parametros | Contexto | mAP@50 en KIOS UAV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kios-drone-detection-yolo26s-640-v1 (este) | no disponible | no aplica (vision) | 52,2 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Precision y recall moderados**: con mAP@50 de 52,2 % y mAP@50-95 de 29,8 %, el modelo comete falsos positivos y falsos negativos con frecuencia; no debe usarse como unico sistema de alerta en entornos criticos sin validacion adicional y, a ser posible, combinado con otros sensores.
- **Una unica clase**: solo detecta `drone`. Cualquier otro objeto aereo (aves, aviones, otros drones de distinta apariencia) puede generar falsos positivos o negativos.
- **Sesgo de dominio del dataset**: los datos provienen de camaras aereas y de tierra del KIOS UAV Dataset; el rendimiento puede degradarse en escenarios con condiciones meteorologicas, fondos, distancias o tipos de dron distintos a los presentes en el entrenamiento.
- **Resolucion fija**: la model card recomienda entrenar a alta resolucion porque los drones son muy pequenos; en inferencia a 640 px, los objetos muy lejanos pueden quedar por debajo del limite de deteccion.
- **Dataset pequeno**: 1.519 imagenes y 1.604 cajas es un conjunto limitado, lo que aumenta el riesgo de sobreajuste y de baja generalizacion.
- **Licencia AGPL-3.0**: los pesos se publican bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO. El uso comercial requiere una licencia Enterprise de Ultralytics. La licencia de los datos de entrenamiento (CC BY 4.0) obliga a citar a los autores del dataset (Rafael Makrigiorgis, Nicolas Souli y Panayiotis Kolios, 2022, Zenodo, DOI 10.5281/zenodo.7477569).
- **Riesgo en defensa**: se trata de un modelo para aplicaciones counter-UAS y de defensa; conviene revisar las implicaciones legales y de uso responsable antes de desplegarlo.
- **Sin verificacion independiente**: las metricas son declaradas por el autor y estan marcadas como `verified: false`; no han sido replicadas por terceros.
- **No disponible**: no se documentan cuantizaciones oficiales, requisitos de hardware verificados ni latencia/throughput.

## Enlaces

- [Modelo en Hugging Face: berkimren/kios-drone-detection-yolo26s-640-v1](https://huggingface.co/berkimren/kios-drone-detection-yolo26s-640-v1)
- [Dataset KIOS UAV: berkimren/kios-drone-detection-yolo](https://huggingface.co/datasets/berkimren/kios-drone-detection-yolo)
- [Zenodo DOI del dataset original: 10.5281/zenodo.7477569](https://doi.org/10.5281/zenodo.7477569)
- [Pagina de entrenamiento en la plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/havada-uzak-mesafeden-iha-tespiti-kios-yolo26s)
- [Biblioteca Ultralytics](https://github.com/ultralytics/ultralytics) (referencia del framework de carga e inferencia; no enlazada en la model card)
