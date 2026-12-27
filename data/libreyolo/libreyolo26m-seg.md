# LibreYOLO/LibreYOLO26m-seg

## Resumen

LibreYOLO26m-seg es el modelo de tamano medio de la familia LibreYOLO26 para segmentacion de instancias, desarrollado por el proyecto LibreYOLO. Es una red YOLO de tercera generacion (familia YOLO26) que detecta y segmenta simultaneamente las 80 clases del conjunto COCO, con una resolucion de entrada de 640 x 640 pixeles. La arquitectura emplea un backbone HGNetv2 y un cabezal especifico de mascaras, con 13,41 millones de parametros y 45,7 GFLOPs, lo que lo situa en una franja de coste computacional propia de inferencia a tiempo real.

La relevancia de este modelo radica en su licencia Apache 2.0 y en su publicacion de pesos y metodologia abiertas: el modelo base LibreYOLO26m se entrenó en dos fases (preentrenamiento en Objects365 v2 y ajuste fino en COCO train2017), y este modelo de segmentacion anade un ajuste fino adicional sobre COCO train2017. El proyecto publica tambien resultados verificables con una metodologia documentada en su repositorio de paper, algo poco frecuente en modelos YOLO de nueva generacion.

En la informacion disponible no se detallan la longitud de contexto ni los idiomas, porque se trata de un modelo de vision por computador que no procesa texto; las filas correspondientes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red YOLO de deteccion y segmentacion, backbone HGNetv2 con cabezal de deteccion y rama de mascaras |
| Parametros totales | 13,41 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; clasifica las 80 clases de COCO, sin idioma de entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo `.pt` de PyTorch mediante la libreria `libreyolo` (`LibreYOLO26m-seg.pt`, 54,4 MB) |

## Arquitectura y entrenamiento

La arquitectura es una red YOLO de segmentacion de instancias con backbone HGNetv2 (el mismo que utiliza D-FINE) y 13,41 millones de parametros. Procesa imagenes de 640 x 640 pixeles y produce simultaneamente cajas de deteccion y mascaras de instancia para las 80 clases de COCO. Segun la tabla de resultados del autor, el modelo consume 45,7 GFLOPs por inferencia y tarda 6,08 ms en una GPU T4.

El entrenamiento se describe en cuatro etapas: (1) el backbone HGNetv2 parte del punto de control `dfine_m_obj365.pth` de D-FINE, que a su vez parte de pesos ImageNet de PaddleClas; (2) se entrena el detector completo en Objects365 v2, lo que produce el modelo LibreYOLO26m-obj365; (3) se ajusta fino en COCO train2017, obteniendo LibreYOLO26m; (4) se ajusta fino ese detector para segmentacion de instancias en COCO train2017, dando lugar a este LibreYOLO26m-seg. No se especifica en la informacion proporcionada el numero total de tokens muestreados ni el uso de tecnicas de refuerzo (RLHF/DPO), algo que no aplica de forma directa a un detector.

## Capacidades

- Segmentacion de instancias en tiempo real sobre imagenes de 640 x 640 pixeles, con mascaras para las 80 clases de COCO.
- Deteccion de objetos por cajas delimitadoras como salida conjunta con las mascaras.
- Consulta via libreria `libreyolo` con la API `LibreYOLO("LibreYOLO26m-seg.pt")`, disponible desde la version 1.10.0.
- Ejecucion en GPU (se reporta latencia en T4) y en el formato `.pt` de PyTorch.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades de texto, audio ni vision multimodal generativa.

## Casos de uso

- Segmentacion de instancias en sistemas de control industrial: el modelo genera mascaras precisas de las 80 clases de COCO a 6,08 ms por imagen en T4, lo que permite inspeccionar piezas en cadenas de produccion a velocidad de linea.
- Automocion y conduccion asistida: como detector y segmentador de objetos a bordo, identifica vehiculos, peatones y senalizacion con mascaras para tareas de ocupacion de carril o analisis de escena.
- Analisis de imagenes medicas de investigacion: la segmentacion de instancias permite aislar objetos y estructuras en imagenes de microscopia o radiologia, aunque requiere ajuste fino para dominios especificos.
- Contaje y localizacion en inventarios y retail: la rama de mascaras permite separar objetos solapados (personas, productos, vehiculos) donde la deteccion por cajas es insuficiente.
- Robótica y manipulacion: la mascara de instancia aporta la region exacta de cada objeto, necesaria para calcular puntos de agarre o superficies de contacto.
- Procesamiento de video a tiempo real: los 45,7 GFLOPs y el modelo de 13,41 M de parametros permiten procesar multiples flujos de video en una sola GPU consumer o en una T4.
- Preetiquetado de datos para entrenamiento: como anotador automatico de mascaras de objetos COCO en conjuntos de datos propios, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (`model-index` de la model card; el valor no aparece marcado como verificado):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

Ejecucion sobre COCO val2017 (tarea image-segmentation); el autor indica que la metodologia esta documentada en el repositorio de paper.

## Requisitos de hardware

- Huella de memoria: pesos `.pt` de 54,4 MB, con un repositorio de 0,1 GB en Hugging Face; adicionalmente la memoria intermedia de activaciones a 640 x 640, que en la informacion proporcionada no se cuantifica.
- GPU: los datos del autor reportan 6,08 ms por imagen en una NVIDIA T4, por lo que cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y en GPU de datacenter (A100, H100).
- Despliegue: el modelo se carga con la libreria `libreyolo` (disponible desde 1.10.0) sobre Python; no se documentan en la informacion disponible exportaciones a vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y rendimiento: 6,08 ms/imagen en T4 segun el autor; 45,7 GFLOPs por inferencia.
- No se indican requisitos minimos de VRAM ni latencias en otras GPU.

## Comparativa con modelos similares

La informacion disponible incluye comparativas dentro de la propia familia LibreYOLO26-seg y no aporta datos de modelos externos (no disponibles).

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 | Apache 2.0 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 | Apache 2.0 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 | Apache 2.0 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 | Apache 2.0 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 | Apache 2.0 |

Los modelos comparables de terceros (por ejemplo, de otras familias YOLO de segmentacion) no se incluyen en la informacion proporcionada; no disponibles.

## Limitaciones y advertencias

- Mide 45,4 Mask mAP 50:95 en COCO val2017, 2,6 puntos por debajo de LibreYOLO26l-seg (48,0) y 4,1 por debajo de LibreYOLO26xl-seg (49,5); si la precision es prioritaria, debe considerarse un modelo de mayor tamano.
- Solo cubre las 80 clases de COCO: cualquier aplicacion fuera de ese vocabulario requiere ajuste fino.
- Los resultados se declaran no verificados en el model-index (`verified: false`).
- La model card no documenta sesgos, rendimiento en dominios distintos a COCO ni comportamiento en condiciones de baja iluminacion u oclusion.
- La primera ejecucion descarga los pesos; conviene prealojar los archivos en entornos sin acceso a internet.
- Licencia Apache 2.0 para los pesos, con atribuciones a trabajos previos documentadas en el archivo NOTICE; es necesario conservar esas atribuciones en redistribuciones.
- No hay informacion sobre exportacion a ONNX, TensorRT ni despliegue en movil o edge.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/LibreYOLO/LibreYOLO26m-seg)
- [Repositorio GitHub de LibreYOLO](https://github.com/LibreYOLO/libreyolo)
- [Repositorio GitHub de LibreYOLO26](https://github.com/LibreYOLO/libreyolo26)
- [Documentacion de LibreYOLO26](https://www.libreyolo.com/docs/models/libreyolo26)
- [Notebook quickstart en Colab](https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb)
- [Coleccion de modelos LibreYOLO26](https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80)
- [Modelo base LibreYOLO26m](https://huggingface.co/LibreYOLO/LibreYOLO26m)
- [Modelo preentrenado Objects365 v2: LibreYOLO26m-obj365](https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365)
