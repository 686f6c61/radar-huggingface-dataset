# berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo11s-640-v1

## Resumen

deepbacs-ecoli-antibiotic-phenotypes-yolo11s-640-v1 es un detector de objetos basado en Ultralytics YOLO11S, entrenado por el usuario berkimren para identificar fenotipos de resistencia a antibioticos en celulas de *Escherichia coli* a partir de imagenes de microscopia de fluorescencia confocal. El modelo distingue ocho clases: control, chloramphenicol, mecillinam, MP265, nalidixate, rifampicin, oblique y vesicle.

Se trata de un baseline de vision por computador especializado en bioimagen, no de un modelo de lenguaje. Se entrena desde pesos preentrenados en COCO a una resolucion de 640 px durante hasta 100 epocas en una sola GPU, y se distribuye en formato Ultralytics (`best.pt`) con licencia AGPL-3.0. Su relevancia radica en que automatiza la anotacion y clasificacion fenotipica de bacterias en ensayos de sensibilidad a antibioticos, una tarea tradicionalmente manual y costosa en laboratorio.

El modelo reporta un mAP@50 de 0,90083 y un mAP@50-95 de 0,69494 sobre el conjunto de validacion del dataset DeepBacs, con un rendimiento desigual entre clases (rifampicin 99,1 % AP@50 frente a mecillinam 70,1 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; exportacion a otros formatos via Ultralytics no documentada en la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una etapa con backbone y cabeza de deteccion basados en convoluciones y mecanismos de atencion propios de la familia YOLO11 de Ultralytics. El modelo se inicializa desde pesos preentrenados en COCO y se ajusta fino a 640 px durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN.

El conjunto de entrenamiento procede del dataset DeepBacs (DOI 10.5281/zenodo.5551057, CC BY 4.0) y contiene 203 imagenes confocal de fluorescencia de 400x400 px con 2.954 cajas anotadas en ocho clases: control (242), chloramphenicol (329), mecillinam (393), MP265 (332), nalidixate (151), rifampicin (485), oblique (696) y vesicle (326). La particion es 129/24/50 (entrenamiento/validacion/test), manteniendo las 50 imagenes de test de tratamiento unico del dataset original y excluyendo las 32 imagenes sinteticas cosidas. Las anotaciones se convirtieron de Pascal VOC a formato YOLO. Algunas celulas cortadas por el borde o con baja intensidad no estan etiquetadas.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de fluorescencia confocal de *E. coli*.
- Clasificacion de fenotipos de respuesta a antibioticos en ocho clases (control, chloramphenicol, mecillinam, MP265, nalidixate, rifampicin, oblique, vesicle).
- Localizacion mediante cajas delimitadoras (bounding boxes) a resolucion de entrada de 640 px.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de vision generativo ni descripcion textual de la imagen; solo devuelve cajas y etiquetas de clase.

## Casos de uso

- Analisis automatizado de ensayos de sensibilidad a antibioticos: el modelo detecta y clasifica celulas de *E. coli* segun su fenotipo morfologico tras exposicion a distintos farmacos, sustituyendo el recuento manual en imagenes confocal.
- Cribado de alto rendimiento en microbiologia: permite procesar lotes de imagenes de 400x400 px y obtener conteos por clase (por ejemplo, cuantas celulas muestran fenotipo `vesicle` o `oblique`) para cuantificar la respuesta a un tratamiento.
- Control de calidad en laboratorio: la clase `control` (98,0 % AP@50) sirve para verificar que las muestras no tratadas se clasifican correctamente antes de comparar con condiciones experimentales.
- Investigacion en mecanismos de accion de antibioticos: la distincion entre fenotipos como `mecillinam` (inhibicion de la sintesis de pared) o `rifampicin` (inhibicion de la transcripcion) permite agrupar celulas por su respuesta morfologica.
- Anotacion asistida de nuevos datasets: las detecciones del modelo pueden usarse como preanotaciones para acelerar el etiquetado manual de imagenes de microscopia similares.
- Docencia y formacion en bioimagen: el modelo sirve como ejemplo reproducible de pipeline YOLO aplicado a datos biologicos, con codigo de inferencia de tres lineas y dataset publico asociado.
- Integracion en pipelines de analisis de imagen en Python: al cargarse con `ultralytics.YOLO`, puede encadenarse con librerias de procesamiento de imagen (OpenCV, scikit-image) para calcular areas, densidades o mapas de calor por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion del dataset DeepBacs (8 clases):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,90083 |
| box mAP@50-95 | 0,69494 |
| Precision | 81,9 % |
| Recall | 86,1 % |

Rendimiento por clase (declarado por el autor):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rifampicin | 99,1 % | 93,9 % | 98,6 % |
| control | 98,0 % | 90,4 % | 91,2 % |
| chloramphenicol | 91,1 % | 98,3 % | 86,5 % |
| nalidixate | 90,2 % | 73,0 % | 85,7 % |
| oblique | 88,7 % | 82,7 % | 88,6 % |
| vesicle | 77,5 % | 73,8 % | 93,8 % |
| MP265 | 75,0 % | 100,0 % | 10,1 % |
| mecillinam | 70,1 % | 38,8 % | 89,5 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros detectores (por ejemplo, YOLOv8 o Faster R-CNN) sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; YOLO11S a 640 px es un modelo pequeno que en la practica cabe en GPUs consumer de gama media (8-12 GB) y tambien puede ejecutarse en CPU, aunque la model card no aporta cifras concretas.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en una sola GPU de la plataforma EVREN sin detallar el modelo.
- Compatibilidad con GPU consumer: si, por el tamano reducido de YOLO11S, aunque no hay medicion publicada en la model card.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO`), con carga de pesos via `huggingface_hub.hf_hub_download`; exportacion a ONNX, TensorRT u otros formatos no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deepbacs-ecoli-antibiotic-phenotypes-yolo11s-640-v1 | YOLO11S (deteccion) | no disponible | 640 px | mAP@50 0,90083; mAP@50-95 0,69494 | AGPL-3.0 | Hugging Face |
| YOLOv2 original de DeepBacs (Spahn & Heilemann, 2021) | YOLOv2 (deteccion) | no disponible | no disponible | no disponible en la informacion proporcionada | CC BY 4.0 (dataset) | Zenodo (DOI 10.5281/zenodo.5551057) |
| Otros detectores YOLO11 (n/s/m/l/x) | YOLO11 | no disponible | 640 px | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas sobre el mismo conjunto de validacion.

## Limitaciones y advertencias

- Rendimiento muy desigual entre clases: `mecillinam` obtiene 38,8 % de precision y `MP265` solo 10,1 % de recall, con 100 % de precision, lo que indica que el modelo apenas detecta instancias de MP265.
- El dataset es pequeno (203 imagenes, 2.954 cajas) y procede de una unica fuente de microscopia confocal; la generalizacion a otros microscopios, tinciones o condiciones de imagen no esta validada.
- Algunas celulas cortadas por el borde o con baja intensidad no estan etiquetadas en el dataset, lo que puede introducir falsos negativos o ruido en la evaluacion.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y exige citar a Spahn & Heilemann (2021).
- El autor indica explicitamente "research use only"; no esta destinado a diagnostico clinico ni a decisiones terapeuticas.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks de NLP.
- No se documentan cuantizaciones ni formatos de exportacion alternativos, lo que limita el despliegue en entornos sin PyTorch/Ultralytics.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/deepbacs-ecoli-antibiotic-phenotypes-yolo
- Dataset original DeepBacs (Zenodo, DOI): https://doi.org/10.5281/zenodo.5551057
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/antibiyotik-etkisindeki-e-coli-hucrelerinin-t-yolo11s
- Ultralytics (libreria y licencia): https://github.com/ultralytics/ultralytics
