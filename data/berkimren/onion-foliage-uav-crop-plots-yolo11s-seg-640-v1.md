# berkimren/onion-foliage-uav-crop-plots-yolo11s-seg-640-v1

## Resumen

`onion-foliage-uav-crop-plots-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11s-seg, publicado por el usuario `berkimren`. Se ha entrenado para segmentar parcelas de cultivo en imagenes aereas captadas con vehiculos aereos no tripulados (UAV) en Colombia, distinguiendo tres clases: cebolla verde (`green_onion`), zona sin cultivo o parcela preparada (`no_crop`) y flor de follaje (`foliage_flower`). Es, por tanto, un modelo de vision por computador especializado en cartografiado agricola, no un modelo de lenguaje.

El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante un maximo de 100 epocas con una unica GPU. El repositorio pesa 0.0 GB y no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un baseline experimental orientado a validar la viabilidad del enfoque sobre el conjunto de datos `berkimren/onion-foliage-uav-crop-plots-yoloseg`.

Su relevancia practica reside en que ofrece una linea base reproducible para segmentacion de parcelas en imagenes UAV, con metricas declaradas tanto para cajas como para mascaras, y con un aviso claro de licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (Ultralytics), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch), archivo `best.pt` |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador de la familia YOLO11 en su variante pequena con cabeza de segmentacion (`YOLO11S-SEG`). Se entrena con la libreria Ultralytics y produce simultaneamente cajas delimitadoras y mascaras poligonales por instancia. La resolucion de entrada durante el entrenamiento y la inferencia indicada en el ejemplo es de 640 px. El autor no detalla la composicion interna de la red, el numero de parametros ni la estrategia de aumento de datos.

El ajuste parte de pesos preentrenados en COCO durante un maximo de 100 epocas en una sola GPU, sobre la plataforma EVREN. El conjunto de datos contiene 245 imagenes y 3.952 poligonos anotados: 1.434 de `green_onion`, 1.072 de `foliage_flower` y 1.446 de `no_crop`. Las imagenes originales (4000x3000 px) se reescalaron a 2048x1536 px y se convirtieron de COCO a formato YOLO. El autor indica que 14 imagenes listadas en las anotaciones originales faltan en el archivo, que algunas parcelas no estan etiquetadas y que se genero una nueva particion por bloques de fotos consecutivas (173 / 42 / 30) para evitar que fotos solapadas cayeran en conjuntos distintos. No se menciona uso de RLHF ni tecnicas de alineacion, algo que no aplica a este tipo de modelo.

## Capacidades

- Segmentacion de instancias en imagenes aereas de UAV con tres clases: `green_onion`, `no_crop` y `foliage_flower`.
- Prediccion conjunta de cajas delimitadoras y mascaras poligonales por instancia.
- Inferencia estandar via `ultralytics.YOLO` con `model.predict("image.jpg", imgsz=640)`.
- Capacidad de servir como linea base para reentrenamiento o fine-tuning sobre otros cultivos o regiones.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, de audio ni de modo de razonamiento extendido.

## Casos de uso

- Cartografiado de parcelas agricolas con dron: a partir de ortofotos o imagenes cenitales se segmentan automaticamente las zonas de cebolla verde, las parcelas sin cultivo y las de flor de follaje, lo que permite estimar superficies cultivadas y superficies preparadas para siembra sin anotacion manual.
- Seguimiento temporal de la superficie cultivada: procesando vuelos periodicos con el mismo pipeline se puede comparar la evolucion de la cobertura entre campanas o fechas y detectar cambios en la asignacion de parcelas.
- Inventario y control de rotacion de cultivos: la clase `no_crop`, descrita como parcelas desnudas preparadas para plantar, permite distinguir parcelas activas de parcelas en barbecho o en preparacion.
- Punto de partida para fine-tuning regional: el modelo se ha entrenado con datos de Colombia y puede reutilizarse como inicializacion para adaptarlo a otros cultivos, resoluciones o condiciones de vuelo con un coste de entrenamiento bajo.
- Integracion en pipelines de teledeteccion agricola: la salida en formato Ultralytics (cajas y mascaras) es facil de volcar a GeoJSON o shapefile para alimentar sistemas de informacion geografica.
- Prototipado academico y tesis sobre segmentacion UAV: al publicarse con codigo de ejemplo, dataset enlazado y metricas por clase, sirve como referencia reproducible para validar nuevas arquitecturas o estrategias de particion de datos.

## Benchmarks y rendimiento

Metricas declaradas por el autor (no verificadas) sobre el conjunto de validacion de `berkimren/onion-foliage-uav-crop-plots-yoloseg`:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 73.9 % | 75.2 % |
| mAP@50-95 | 58.7 % | 55.2 % |
| Precision | 65.8 % | 66.9 % |
| Recall | 72.3 % | 73.4 % |

Desglose por clase (AP@50, precision y recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| green_onion | 79.0 % | 68.1 % | 79.1 % |
| no_crop | 76.1 % | 76.7 % | 68.8 % |
| foliage_flower | 64.0 % | 51.1 % | 72.6 % |

El `model-index` de la model card reporta unicamente las metricas de caja: mAP50 = 0.73945 y mAP50-95 = 0.58668, ambas marcadas como no verificadas. La clase con peor rendimiento es `foliage_flower`, con una precision de 51.1 % que sugiere confusion con otras clases o con fondo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante `s` de YOLO11-seg a 640 px, cabe presumiblemente en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU en la plataforma EVREN sin especificar modelo.
- Encaje en GPU de consumo: no confirmado documentalmente; el ejemplo de inferencia no requiere GPU explicita.
- Opciones de despliegue: la libreria de referencia es Ultralytics (Python, PyTorch). No se documentan exportaciones a ONNX, TensorRT, TFLite, así como tampoco integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onion-foliage-uav-crop-plots-yolo11s-seg-640-v1 | Segmentacion de instancias UAV, 3 clases | no disponible | 640 px | AGPL-3.0 | Hugging Face (repo `berkimren`) |
| YOLO11s-seg preentrenado en COCO (Ultralytics) | Segmentacion de instancias generica (80 clases) | no disponible | 640 px | AGPL-3.0 / Enterprise | Ultralytics |
| Otros baselines YOLO sobre el mismo dataset | Segmentacion de instancias UAV | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados publicados para otros baselines comparables sobre el mismo conjunto de datos, ni de metricas de YOLO11s-seg en COCO en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial exige licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y obliga a citar a los autores originales (Restrepo-Arias, Branch Bedoya y Arregocés-Guerra, 2024, Zenodo).
- Tamano de datos limitado: 245 imagenes y 3.952 poligonos, con particion 173 / 42 / 30, lo que implica un conjunto de validacion y test pequeno y alta varianza en las metricas.
- Faltan 14 imagenes listadas en las anotaciones originales y algunas parcelas no estan etiquetadas, por lo que el modelo puede aprender etiquetas incompletas.
- Precision baja en la clase `foliage_flower` (51.1 %), con riesgo de confusion con otras clases o con el fondo.
- Entrenado con datos de Colombia y a resolucion reducida (2048x1536 desde 4000x3000); su generalizacion a otras regiones, camaras o altitudes no esta demostrada.
- Modelo de vision: no procesa texto, no tiene capacidades conversacionales ni de razonamiento, y no debe confundirse con un LLM.
- Repositorio sin descargas ni likes registrados en la fecha de consulta; ausencia de validacion externa de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/onion-foliage-uav-crop-plots-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/onion-foliage-uav-crop-plots-yoloseg
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.10995125
- Ficha en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-yesil-sogan-ve-sus-yapragi-yolo11s-seg
- Libreria Ultralytics: se asume disponible como paquete Python `ultralytics`; no se proporciona URL concreta en la informacion.
