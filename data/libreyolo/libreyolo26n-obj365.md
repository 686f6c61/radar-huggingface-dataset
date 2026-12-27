# LibreYOLO/LibreYOLO26n-obj365

## Resumen

LibreYOLO26n-obj365 es el detector de objetos de tamano nano de la familia LibreYOLO26, publicada por LibreYOLO (autor de la ficha: Xuban Ceccon) y entrenado sobre Objects365 v2 con sus 365 clases, a una resolucion de entrada de 640 x 640 pixeles. El modelo se distribuye como punto de partida para ajuste fino (fine-tuning) en datos propios, de modo que un desarrollador puede heredar las representaciones de un detector preentrenado en un corpus amplio de categorias antes de especializarlo en su dominio.

Con 3,46 millones de parametros y 9,1 GFLOPs a 640 x 640, es el escalon mas ligero de la linea Objects365 de LibreYOLO26, que llega hasta la variante XL (55,50 M de parametros, 175,3 GFLOPs). Declara un Box mAP 50:95 de 21,7 y un Box mAP 50 de 30,6 sobre la particion de validacion de Objects365 v2. La importancia practica reside en que cubre el escalon nano de una familia de detectores liberados bajo Apache 2.0, con pesos en formato `.pt` compatibles con la libreria `libreyolo` a partir de la version 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector YOLO; backbone HGNetv2 segun la model card) |
| Parametros totales | 3,46 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje; 365 clases de Objects365) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (`LibreYOLO26n-obj365.pt`, 14,2 MB) |
| Pipeline | object-detection |
| Libreria | libreyolo |
| FLOPs | 9,1 G (a 640 x 640) |
| Resolucion de entrada | 640 x 640 pixeles |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del detector a nivel de bloques; identifica un backbone HGNetv2 y describe el proceso de entrenamiento en dos fases. El backbone parte del checkpoint de Objects365 de D-FINE (`dfine_s_obj365.pth`), que a su vez arranca de pesos de PaddleClas entrenados en ImageNet; las primeras capas del modelo son propias y no provienen de ese fichero. Posteriormente, el detector completo se entrena sobre Objects365 v2 para producir este checkpoint. No se indican en la informacion disponible el numero de tokens equivalentes (no aplica), la composicion exacta del dataset, el numero de imagenes, la duracion del entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de objetos en tiempo real sobre 365 categorias de Objects365 v2 (clases mas alla de las 80 de COCO).
- Entrada de imagen de 640 x 640 pixeles, con salida de cajas delimitadoras anotadas con clase y puntuacion.
- Punto de partida para ajuste fino: la API `model.train(data="dataset.yaml", epochs=100)` permite especializarlo en datos propios.
- Integrado en el ecosistema LibreYOLO26, que cubre detect, segment, pose, orientacion rotada y clasificacion con las mismas variantes de tamano (n, s, m, l, xl).
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso: es un modelo puramente de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Ajuste fino para deteccion de objetos en un dominio sectorial: el modelo parte de 365 clases genericas de Objects365 v2 y de un backbone HGNetv2 preentrenado, lo que reduce el numero de epocas necesarias para especializarlo en inventario de tienda, componentes industriales o utillaje de almacen.
- Deteccion en dispositivos con restricciones de computo: 3,46 M de parametros y 9,1 GFLOPs a 640 x 640 permiten ejecucion en CPU, en ARM embebido o en GPUs de gama de entrada para vigilancia, conteo de personas o control de aforo.
- Preetiquetado (auto-labeling) de datasets propios: sirve como primera pasada para generar cajas candidatas sobre 365 categorias que despues se revisan y corrigen manualmente antes de entrenar un modelo especializado.
- Pipelines de analisis de imagenes en camaras de bajo coste y drones ligeros: el coste de inferencia es bajo y la entrada de 640 x 640 encaja con flujos de video a resolucion moderada, siempre que la precision del escalon nano sea suficiente para las clases objetivo.
- Deteccion de clases no cubiertas por COCO: al preentrenarse con 365 categorias, cubre objetos (herramientas, utensilios, mobiliario especifico, alimentos) que los detectores de 80 clases no etiquetan, y sirve como punto de partida antes de recolocar la cabeza de deteccion.
- Base para comparar escalas dentro de LibreYOLO26: el mismo pipeline y formato `.pt` permiten cambiar de la variante nano a s, m, l o xl (hasta 40,6 mAP en Objects365) segun el presupuesto de computo, con las cifras de la tabla de resultados de la model card como referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, `verified: false`), medidos sobre las imagenes de validacion de Objects365 v2. Segun la advertencia de la model card, no son comparables con resultados de COCO.

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

No se han publicado resultados de HumanEval, GSM8K, MMLU ni otros benchmarks de lenguaje en la informacion disponible: no aplican a un detector de objetos. El valor mAP de 21,67 figura en el model-index como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano de pesos (14,2 MB en `.pt`) y los 3,46 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer, en iGPU y en CPU.
- GPU recomendadas: no se indica ninguna; por tamano es apto para RTX 3060/4060/4090 y superiores, asi que no requiere A100 ni H100 salvo cargas masivas en lote.
- Cabe en consumer GPU: si, y tambien en hardware con muy poca memoria.
- Opciones de despliegue: libreria `libreyolo` (`pip install -U libreyolo`, version 1.10.0 o posterior) con la clase `LibreYOLO`; los pesos se descargan en el primer uso. No se mencionan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, TGI o llama.cpp, que no aplican a un detector.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 0,0 GB segun la ficha de Hugging Face; el fichero de pesos declarado es `LibreYOLO26n-obj365.pt` (14,2 MB, SHA-256 `9e2472c173a4b86d3347eba54c9c87bd34baef4bc3a93555094018383a67c5f5`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26n-obj365 | 3,46 M | Entrada 640 x 640 | Box mAP 50:95 21,7 en Objects365 v2 val | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26n-obj365`) |
| LibreYOLO26s-obj365 | 9,30 M | Entrada 640 x 640 | Box mAP 50:95 30,8 en Objects365 v2 val | No disponible en la informacion provista | Hugging Face (`LibreYOLO/LibreYOLO26s-obj365`) |
| LibreYOLO26n (COCO, 80 clases) | No disponible | Entrada 640 x 640 | Box mAP 41,8 en COCO | No disponible en la informacion provista | Hugging Face (`LibreYOLO/LibreYOLO26n`) |
| D-FINE (`dfine_s_obj365.pth`) | No disponible | No disponible | No disponible | No disponible | Hugging Face (`Peterande/D-FINE`) |

La diferencia de cifras entre LibreYOLO26n (41,8 en COCO) y LibreYOLO26n-obj365 (21,7 en Objects365 v2 val) se explica, segun la model card, porque los conjuntos y protocolos no son comparables.

## Limitaciones y advertencias

- Es un modelo de vision sin capacidades de lenguaje: no admite instrucciones en texto, razonamiento ni generacion; la coherencia de las cajas depende unicamente de la calidad del preentrenamiento y del ajuste fino posterior.
- El escalon nano declara 21,7 de Box mAP 50:95: la precision de las cajas puede ser insuficiente para aplicaciones con requisitos estrictos de localizacion, como inspeccion metrologica o seguimiento fino de objetos pequenos.
- Los resultados del model-index estan marcados como no verificados y proceden del propio autor; conviene reproducirlos antes de depender de ellos.
- La model card advierte de que las cifras de Objects365 no son comparables con las de COCO, por lo que no deben usarse para comparar directamente contra detectores entrenados en 80 clases.
- No se informa de sesgos, desempeno por clase, rendimiento en dominios no cubiertos por Objects365 v2 ni comportamiento ante imagenes con condiciones adversas (poca luz, oclusion, resolucion baja).
- La resolucion de entrada fija de 640 x 640 limita la deteccion de objetos pequenos en imagenes de alta resolucion sin un preprocesado adecuado.
- La licencia de los pesos es Apache 2.0, lo que permite uso comercial; las atribuciones a trabajos previos (D-FINE, PaddleClas, HGNetv2) se recogen en el fichero NOTICE del repositorio.
- La ficha de Hugging Face muestra 0 descargas y 0 likes en la fecha de consulta, por lo que no hay evidencia de uso en produccion ni de terceros que hayan validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (LibreYOLO26): https://github.com/LibreYOLO/libreyolo26
- Documentacion de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo homonimo de 80 clases COCO: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Checkpoint de D-FINE para Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
