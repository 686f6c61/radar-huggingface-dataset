# LibreYOLO/LibreYOLO26n-seg

## Resumen

LibreYOLO26n-seg es el modelo nano de la familia LibreYOLO26 para segmentacion de instancias, desarrollado por LibreYOLO. Se trata de un detector YOLO de tercera generacion entrenado para localizar y segmentar las 80 clases de COCO sobre entradas de 640 x 640 pixeles. El modelo parte del detector LibreYOLO26n y se afina sobre COCO train2017 para la tarea de segmentacion por mascaras.

Con 3,61 millones de parametros y 9,8 GFLOPs, ocupa la posicion mas ligera de la gama seg, que se extiende hasta LibreYOLO26xl-seg (57,46 M de parametros, 49,5 mask mAP). Su relevancia radica en la combinacion de licencia Apache 2.0 —a diferencia de otros YOLO de referencia con licencias mas restrictivas— y una latencia de 2,34 ms en GPU T4, lo que lo hace adecuado para inferencia en tiempo real en hardware modesto.

El modelo se distribuye como un fichero de pesos de 14,8 MB (`LibreYOLO26n-seg.pt`, SHA-256 `24fa819b...`) y se utiliza a traves de la libreria `libreyolo` (a partir de la version 1.10.0). La model card no aporta informacion sobre longitud de contexto ni idiomas, al tratarse de un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (detector de una etapa con rama de segmentacion por mascaras), backbone HGNetv2 |
| Parametros totales | 3,61 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de imagen de 640 x 640 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `LibreYOLO26n-seg.pt`, 14,8 MB |

Otros datos tecnicos disponibles: 9,8 GFLOPs, latencia de 2,34 ms en GPU T4 y 80 clases de COCO.

## Arquitectura y entrenamiento

Se trata de un modelo YOLO de una etapa para segmentacion de instancias, con backbone HGNetv2 y entrada fija de 640 x 640 pixeles. La model card no detalla la cabeza de segmentacion ni el esquema de asignacion de etiquetas; la metodologia completa se remite al repositorio del paper.

El entrenamiento sigue una cadena de cuatro etapas documentada por el autor:
1. El backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_s_obj365.pth`), que a su vez se inicio con pesos ImageNet de PaddleClas (las primeras capas son propias).
2. Entrenamiento completo del detector sobre Objects365 v2, que produce LibreYOLO26n-obj365.
3. Ajuste fino sobre COCO train2017, que produce LibreYOLO26n.
4. Ajuste fino de ese detector para segmentacion de instancias sobre COCO train2017, que produce este modelo.

No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto para las 80 clases de COCO a partir de imagenes de 640 x 640 pixeles.
- Deteccion implicita: al ser un modelo de segmentacion derivado de un detector, produce tambien cajas delimitadoras junto con las mascaras.
- Inferencia en tiempo real: 2,34 ms por imagen en GPU T4 y 9,8 GFLOPs.
- Uso programatico sencillo: carga y prediccion mediante `LibreYOLO("LibreYOLO26n-seg.pt")` con salida de imagen guardada opcional.
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingues: no disponible (modelo de vision sin componentes de texto).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Trazado de objetos en cinta transportadora: el modelo segmenta cada pieza para contar, clasificar y detectar oclusiones con actualizacion en tiempo real a 2,34 ms por imagen en T4.
- Analisis de trafico y conteo de vehiculos: las mascaras permiten separar vehiculos solapados en imagenes de camara fija y calcular ocupacion por carril con la latencia del nano.
- Automatizacion de inspeccion visual en linea de produccion: al ser un modelo de 3,61 M de parametros puede ejecutarse en dispositivos de borde o en CPU con cuantizacion si se aplica, dentro de un ciclo de control por debajo de los 10 ms.
- Preprocesado para pipelines de IA generativa: las mascaras de instancias sirven para recortar sujetos o aplicar inpainting selectivo antes de pasar la imagen a un modelo de difusion o a un VLM.
- Robótica movil y drones: la combinacion de bajo coste computacional y segmentacion por instancias permite delimitar obstaculos y objetos manipulables en plataformas con GPU integrada o SoC.
- Etiquetado asistido y aumentacion de datos: el modelo puede generar pseudo-mascaras sobre conjuntos propios para arrancar un ciclo de entrenamiento supervisado, reduciendo el trabajo manual de anotacion.
- Analisis de imagenes medicas o cientificas de dominio general: segmentacion generica de objetos para conteo y medicion de areas cuando no se dispone de un modelo especifico del dominio, con la advertencia de que las 80 clases de COCO limitan su alcance.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (mask mAP 50:95 sobre COCO val2017, `verified: false`):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

No hay en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros modelos externos de segmentacion; solo se comparan los cinco tamanos de la propia familia LibreYOLO26-seg.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamanio de pesos (14,8 MB en precisión de entrenamiento) y el coste de activaciones a 640 x 640 con 3,61 M de parametros, el modelo cabe con holgura por debajo de 1 GB en la mayoria de GPUs modernas.
- GPU recomendadas: T4 (2,34 ms por imagen medido por el autor); cualquier GPU NVIDIA posterior con al menos 4 GB de VRAM; equipos A100, H100 o RTX 4090 ejecutaran la inferencia muy por debajo del milisegundo por imagen, aunque no se aportan cifras medidas.
- Cabe en GPU consumer: si; el modelo esta disenado para inferencia en tiempo real en GPU de gama de entrada y media.
- Opciones de despliegue: libreria `libreyolo` (version 1.10.0 o superior), que descarga los pesos en el primer uso. vLLM, llama.cpp, Ollama y TGI estan orientados a modelos de lenguaje y no aplican aqui; no se documentan otros runtimes en la informacion disponible.
- Latencia y throughput: 2,34 ms por imagen en GPU T4 segun el autor. No hay cifras de throughput agregado ni de latencia en CPU.

## Comparativa con modelos similares

Se compara con los tamanos adyacentes de la propia familia; no se dispone de datos de terceros (por ejemplo, YOLOv8n-seg, YOLO11n-seg o YOLO26n-seg) en la informacion proporcionada.

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 | Apache 2.0 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 | Apache 2.0 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 | Apache 2.0 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 | Apache 2.0 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 | Apache 2.0 |

Alternativas de terceros: no disponible.

## Limitaciones y advertencias

- Marco de clases cerrado: solo reconoce las 80 clases de COCO; cualquier objeto fuera de ese conjunto se ignorara o se etiquetara de forma incorrecta.
- Resolucion fija de 640 x 640: objetos muy pequenos o escenas de alta resolucion requieren recorte o escalado previo.
- Metrica no verificada: el valor de mask mAP 50:95 (36,32) figura en el model-index con `verified: false`; ha sido declarado por el autor y no esta auditado por un tercero.
- Sesgos: no se documentan sesgos en la model card, pero el entrenamiento con COCO y Objects365 hereda las distribuciones y desbalanceos de esas fuentes.
- Riesgo de alucinacion: en segmentacion se traduce en mascaras falsas o fusion de instancias proximas; la confianza baja debe gestionarse con umbrales de score.
- Licencia Apache 2.0: permite uso comercial y modificaciones; las atribuciones a trabajos previos estan en el fichero NOTICE del repositorio, que conviene revisar.
- Documentacion incompleta: no hay informacion sobre cuantizacion, latencia en CPU, rendimiento en dispositivos de borde ni sobre el funcionamiento interno de la cabeza de segmentacion.
- Versiones: el uso requiere `libreyolo` 1.10.0 o superior; versiones anteriores no cargaran este modelo.
- Fecha reciente: creado el 24 de diciembre de 2026, con solo 140 descargas y 1 like en el momento de la consulta; el ecosistema de terceros (convertidores, integraciones) es aun reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper y resultados: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint base del backbone (D-FINE Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
- Modelo base del detector: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Resto de la gama seg: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg , https://huggingface.co/LibreYOLO/LibreYOLO26m-seg , https://huggingface.co/LibreYOLO/LibreYOLO26l-seg , https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
- Otros tamanos nano de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose , https://huggingface.co/LibreYOLO/LibreYOLO26n-obb , https://huggingface.co/LibreYOLO/LibreYOLO26n-cls , https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
