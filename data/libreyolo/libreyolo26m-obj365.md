# LibreYOLO/LibreYOLO26m-obj365

## Resumen

LibreYOLO26m-obj365 es un detector de objetos de la familia LibreYOLO26, en su variante de tamano medio ("m"), entrenado sobre el conjunto Objects365 v2 y publicado por el proyecto LibreYOLO (autor de la cita: Xuban Ceccon). El modelo cubre las 365 clases de Objects365 y se distribuye como punto de partida para ajuste fino ("fine-tuning") en dominios propios, no como detector final para las 80 clases de COCO; para ese caso el proyecto ofrece LibreYOLO26m, ajustado a partir de este mismo checkpoint.

Tecnicamente es una red de deteccion en tiempo real que trabaja con entradas de 640 x 640 pixeles y que emplea un backbone HGNetv2 inicializado desde el checkpoint Objects365 de D-FINE (`dfine_m_obj365.pth`), a su vez derivado de pesos ImageNet de PaddleClas. El modelo declara 12,53 millones de parametros y 39,6 GFLOPs, con un Box mAP 50:95 de 32,91 (mAP 50 de 43,1) sobre la validacion de Objects365 v2.

Su relevancia actual reside en que los pesos se liberan bajo licencia Apache 2.0, con un unico fichero de 50,7 MB (`LibreYOLO26m-obj365.pt`) y una API de entrenamiento directa en la libreria `libreyolo` (a partir de la version 1.10.0). Eso lo convierte en una base permisiva para pipelines de vision por computador que necesitan modelos previos densos en categorias antes de especializar en un conjunto propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO de la familia LibreYOLO26 (variante "m"), con backbone HGNetv2 inicializado desde D-FINE Objects365 |
| Parametros totales | 12,53 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 640 x 640 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), 50,7 MB; SHA-256 `261975f7846d5c7c48a7dedd55015351a023f4c461c89a2999869e14ad2586ce` |

Otros datos declarados: 39,6 GFLOPs, 365 clases de salida (Objects365 v2), tarea `object-detection`, libreria `libreyolo`. Tamano del repositorio en Hugging Face: 0,1 GB.

## Arquitectura y entrenamiento

Se trata de un detector de una sola etapa orientado a inferencia en tiempo real, con backbone HGNetv2. El protocolo de entrenamiento declarado en la model card es en dos pasos: el backbone HGNetv2 parte del checkpoint Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez se inicializo con pesos ImageNet de PaddleClas; sobre esa inicializacion se entreno el detector completo sobre Objects365 v2 para producir este modelo.

La model card no detalla el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a deteccion), ni describe innovaciones tecnicas adicionales como decodificacion especulativa. El modelo se posiciona explicitamente como precarga para ajuste fino: el entrenamiento se realiza con `model.train(data="dataset.yaml", epochs=100)` a traves de la libreria `libreyolo`.

## Capacidades

- Deteccion de objetos en tiempo real sobre imagenes de 640 x 640 px, con cajas delimitadoras como salida.
- Reconocimiento de 365 categorias de Objects365 v2 en los pesos preentrenados.
- Precarga ("pretrained") para ajuste fino: el flujo previsto es reentrenar sobre un `dataset.yaml` propio con la API de `libreyolo`.
- Integracion en la libreria `libreyolo` (version 1.10.0 o superior), con descarga de pesos en el primer uso.
- No hay capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision-lenguaje, audio ni modo "thinking".
- No se declaran capacidades multilingues ni etiquetas de idioma en la ficha de Hugging Face ("idiomas: no disponibles").

## Casos de uso

- Ajuste fino para deteccion en dominios propios: partir de las 365 clases de Objects365 reduce la necesidad de datos etiquetados frente a entrenar desde cero; se usaria como inicializacion en `model.train(...)` con el conjunto anotado propio.
- Auditoria de inventario en comercio minorista: detectar productos y elementos de estanteria en imagenes o video; las 365 categorias preentrenadas cubren buena parte de objetos cotidianos y sirven como base antes de especializar en el catalogo real.
- Analisis de escenas urbanas y de trafico: deteccion de vehiculos, senalizacion, mobiliario urbano y personas como paso previo a un ajuste con clases especificas de la via.
- Moderacion y revision de contenido visual: localizar objetos prohibidos o no deseados en una plataforma; el modelo actua como primera etapa de filtrado y la cola de candidatos se revisa o se reclasifica con un modelo especializado.
- Robotica y automatizacion industrial: localizacion de piezas y objetos en camara cenital o de brazo robotico, con un coste de computo de 39,6 GFLOPs por imagen de 640 x 640, compatible con hardware de borde moderado.
- Preetiquetado semiautomatico de datasets: generar cajas iniciales sobre imagenes nuevas para que un anotador humano corrija, reduciendo el tiempo de etiquetado en proyectos de vision.
- Prototipado rapido de productos de vision: al ser un unico fichero `.pt` de 50,7 MB con licencia Apache 2.0, permite montar una demo funcional en inferencia local o en contenedor sin dependencias de licencias restrictivas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (dataset: Objects365 v2 val; `verified: false`). El autor advierte de que estas cifras no son comparables con puntuaciones de COCO.

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | GFLOPs |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 (este modelo) | 32,9 (32,91) | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

Referencia adicional declarada por el autor para el mismo tamano "m" en otras variantes de la familia (no comparables entre si por tarea y dataset): LibreYOLO26m (COCO, deteccion) box mAP 52,4; LibreYOLO26m-seg mask mAP 45,4; LibreYOLO26m-pose keypoint mAP 69,0; LibreYOLO26m-obb rotated mAP 41,2; LibreYOLO26m-cls top-1 79,9.

No se han publicado en la informacion disponible otros benchmarks (por ejemplo latencia, throughput o resultados en COCO) para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 12,53 M de parametros y pesos en punto flotante de 32 bits el modelo ocupa del orden de decenas de MB (el fichero `.pt` pesa 50,7 MB), por lo que la memoria esta dominada por las activaciones de la entrada de 640 x 640 y el tamano de lote.
- GPU recomendadas: no disponibles en la documentacion proporcionada. Por coste de computo (39,6 GFLOPs por imagen a 640 x 640), el modelo es compatible con GPU de consumo como la gama RTX 4090, asi como con aceleradores de datacenter (A100, H100) para entrenamiento y procesamiento por lotes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con varios GB de VRAM; no se publican requisitos minimos exactos.
- Opciones de despliegue: la ruta oficial es la libreria `libreyolo` (`from libreyolo import LibreYOLO; model = LibreYOLO("LibreYOLO26m-obj365.pt")`), con descarga de pesos en el primer uso. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector). Existe un cuaderno de inicio rapido en Google Colab.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26m-obj365 | 12,53 M | 640 x 640 px | 32,9 box mAP 50:95 en Objects365 v2 val (43,1 mAP 50); 39,6 GFLOPs | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26m-obj365`), repo de 0,1 GB |
| LibreYOLO26m | 12,53 M (misma familia y tamano; dato no desglosado en la ficha) | 640 x 640 px | 52,4 box mAP en COCO | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26m`) |
| LibreYOLO26s-obj365 | 9,30 M | 640 x 640 px | 30,8 box mAP 50:95 en Objects365 v2 val (41,0 mAP 50); 28,1 GFLOPs | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26s-obj365`) |
| LibreYOLO26l-obj365 | 31,67 M | 640 x 640 px | 37,5 box mAP 50:95 en Objects365 v2 val (48,4 mAP 50); 96,4 GFLOPs | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26l-obj365`) |

Alternativas de otros proyectos (por ejemplo YOLO de Ultralytics u otros detectores preentrenados en Objects365) no se incluyen porque la informacion proporcionada no aporta sus datos; no disponible.

## Limitaciones y advertencias

- Las metricas declaradas tienen `verified: false`: son resultados del propio autor sin verificacion independiente y no se pueden comparar con puntuaciones de COCO, segun advierte la propia model card.
- El modelo preentrenado responde a las 365 clases de Objects365 v2, no a las 80 clases de COCO; para ese esquema de clases hay que usar el modelo ajustado `LibreYOLO26m`.
- Es un modelo de deteccion sin capacidades de lenguaje, razonamiento ni comprension de prompts; no debe evaluarse como un modelo multimodal conversacional.
- No se documentan sesgos del dataset Objects365 v2, cobertura por clase ni rendimiento desagregado por categoria; el mAP global de 32,9 puede ocultar clases con muy bajo rendimiento.
- No se publican datos de robustez ante dominios fuera de distribucion, condiciones adversas, imagenes de baja resolucion ni entradas distintas de 640 x 640.
- No hay informacion sobre cuantizacion ni sobre formatos distintos de PyTorch `.pt`, lo que limita el despliegue en entornos de borde que requieran ONNX, TensorRT o cuantizacion de enteros sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero exige conservar el aviso de licencia y las atribuciones de trabajos previos indicadas en el fichero `NOTICE` (incluidos D-FINE y PaddleClas).
- El repositorio no registra descargas ni "likes" en el momento de la consulta (0 y 0), y el modelo se creo el 24 de diciembre de 2026: no hay evidencia publica de uso en produccion ni de validacion por terceros.
- Las versiones tempranas de la libreria `libreyolo` (anteriores a 1.10.0) no soportan este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper/codigo LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Cuaderno de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Variante ajustada a COCO: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Checkpoint base de D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Recursos graficos de la familia: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets
