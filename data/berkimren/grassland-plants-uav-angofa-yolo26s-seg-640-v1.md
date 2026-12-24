# berkimren/grassland-plants-uav-angofa-yolo26s-seg-640-v1

## Resumen

`grassland-plants-uav-angofa-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario de Hugging Face berkimren. Su objetivo es identificar y segmentar generos y especies de plantas de pradera en imagenes aereas capturadas por drones (UAV) en la localidad de Angofa, Transilvania (Rumania), en un conjunto de 13 clases.

El modelo se ha entrenado a partir de pesos preentrenados en COCO, a una resolucion de 640 px, durante un maximo de 100 epocas y en una unica GPU, usando el dataset `berkimren/grassland-plants-uav-angofa-yoloseg` (54 fotografias de dron de alta resolucion, 5.296 poligonos, licencia CC BY 4.0). El propio autor lo describe explicitamente como una linea base (baseline) y no como un detector terminado: los resultados de validacion son muy bajos.

Su relevancia es fundamentalmente metodologica y de investigacion: sirve como punto de partida reproducible para tareas de segmentacion de vegetacion con YOLO26 en imagenes UAV, y como referencia para comparar futuras iteraciones sobre el mismo dataset. No es un modelo apto para produccion en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (red de segmentacion de instancias de la familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante S-SEG, orientada a segmentacion de instancias (prediccion simultanea de cajas y mascaras). Se inicializo desde pesos preentrenados en COCO y se ajusto (fine-tuning) sobre el dataset de Angofa a 640 px durante hasta 100 epocas, en una sola GPU, en la plataforma EVREN.

Los datos provienen de 54 fotografias de dron de alta resolucion con 5.296 poligonos anotados sobre 13 clases taxonomicas (generos y especies como *Pimpinella* sp., *Centaurea* sp., *Achillea* sp., *Pastinaca sativa*, *Mentha* sp., *Cirsium* sp., *Equisetum* sp., *Lythrum salicaria*, entre otras). El dataset original no incluia particion, por lo que se dividio en bloques contiguos segun el momento de captura: 43 imagenes para entrenamiento y 11 para validacion. El sitio de Gheorghieni se publica por separado porque su lista de clases difiere. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un entrenamiento supervisado estandar de deteccion/segmentacion.

## Capacidades

- Segmentacion de instancias de vegetacion en imagenes aereas de dron: devuelve cajas delimitadoras y mascaras por instancia.
- Clasificacion en 13 clases de generos y especies de plantas de pradera del sitio de Angofa (Transilvania).
- Inferencia sobre imagenes individuales a 640 px mediante la libreria `ultralytics` (`model.predict`).
- Integracion sencilla con el ecosistema Ultralytics (carga via `hf_hub_download` y objeto `YOLO`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Linea base de investigacion en segmentacion de vegetacion UAV: permite reproducir y comparar experimentos posteriores sobre el mismo dataset de Angofa con una configuracion conocida (640 px, 100 epocas, YOLO26S-SEG).
- Punto de partida para fine-tuning con datos adicionales: al estar inicializado desde COCO y entrenado sobre 13 clases de plantas, puede servir como preentrenamiento intermedio para nuevos sitios o taxones.
- Monitorizacion ecologica exploratoria: en estudios preliminares de biodiversidad en praderas, sirve para detectar automaticamente las clases mejor representadas (*Pimpinella* sp., *Centaurea* sp., *Achillea* sp.) y priorizar la anotacion manual.
- Generacion de mascaras para etiquetado asistido: las segmentaciones, aunque imprecisas, pueden usarse como propuesta inicial que un anotador humano corrija, acelerando la creacion de nuevos conjuntos de datos.
- Evaluacion de pipelines UAV completos: integrar el modelo en una cadena de vuelo, captura e inferencia para validar latencias, resoluciones y formatos de datos de extremo a extremo.
- Benchmark interno de YOLO26 en imagenes de dron: medir el comportamiento de la variante S-SEG a 640 px frente a otras variantes (N, M, L, X) o resoluciones superiores en el mismo dominio de aplicacion.
- Docencia y formacion: ejemplo practico de fine-tuning de un modelo de segmentacion con ultralytics sobre un dataset cientifico real y licencia abierta.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 8,7 % | 7,0 % |
| mAP@50-95 | 4,8 % | 2,8 % |
| Precision | 19,0 % | 17,7 % |
| Recall | 20,7 % | 18,5 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pimpinella_sp. | 30,6 % | 13,2 % | 54,6 % |
| Centaurea_sp. | 14,3 % | 17,4 % | 25,0 % |
| Achillea_sp. | 12,7 % | 13,0 % | 63,6 % |
| Pastinaca_sativa | 5,7 % | 2,7 % | 33,3 % |
| Mentha_sp. | 0,0 % | 0,0 % | 0,0 % |
| Cirsium_sp. | 0,0 % | 0,0 % | 0,0 % |
| Equisetum_sp. | 0,0 % | 0,0 % | 0,0 % |
| Lythrum_salicaria | 0,0 % | 0,0 % | 0,0 % |
| Tanacetum_vulgare | 0,0 % | 0,0 % | 0,0 % |
| Jacobea_erucifolia | 0,0 % | 0,0 % | 0,0 % |
| Dipsacus_laciniatus | 0,0 % | 0,0 % | 0,0 % |
| Solidago_canadensis | 0,0 % | 0,0 % | 0,0 % |
| Pulicaria_dysenterica | 0,0 % | 0,0 % | 0,0 % |

El autor marca estos valores como no verificados y advierte explicitamente que son bajos y que el modelo debe tratarse como una linea base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por ser un YOLO26S-SEG a 640 px, cabe previsiblemente en GPUs consumer de gama media (el dato exacto no figura en la model card).
- GPU recomendadas: no figuran recomendaciones explicitas; el entrenamiento se realizo en 1 GPU y en la plataforma EVREN.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano de la variante S y la resolucion de 640 px, aunque no se aportan cifras de VRAM.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria `ultralytics` (`YOLO(...).predict("image.jpg", imgsz=640)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.
- Tamano del repositorio en Hugging Face: 0.0 GB segun los metadatos (dato llamativo; ver limitaciones).

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas en la informacion proporcionada. Como referencia generica de la familia, el modelo puede contrastarse con otras variantes de YOLO26-SEG o con modelos de segmentacion de instancias como Mask R-CNN o las familias YOLOv8/v11-SEG, pero no se aportan datos numericos comparativos en la model card.

| Modelo | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grassland-plants-uav-angofa-yolo26s-seg-640-v1 | no disponible | no disponible (640 px) | mAP@50 box 8,7 % / mask 7,0 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26-SEG | no disponible | no disponible | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Mask R-CNN u otros | no disponible | no disponible | no disponible | variable | variada |

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP@50 en cajas del 8,7 % y en mascaras del 7,0 %; el propio autor recomienda no usarlo como detector final.
- Nueve de las trece clases tienen AP@50, precision y recall de 0,0 %, por lo que el modelo es practicamente incapaz de reconocer la mayoria de taxones.
- Fuerte desequilibrio de clases y sobreajuste a las clases mas frecuentes: solo cuatro clases muestran algun resultado no nulo.
- Riesgo alto de falsos positivos y falsos negativos; inadecuado para decisiones ecologicas o agricolas sin supervision humana.
- Rendimiento dependiente del dominio: entrenado unicamente en imagenes UAV de Angofa (Transilvania) con 54 fotos; no se garantiza su generalizacion a otros sitios, camaras, alturas de vuelo o iluminacion.
- El sitio de Gheorghieni queda fuera del alcance porque su lista de clases es distinta.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Martinovici, 2026, DOI 10.5281/zenodo.25230909).
- Los resultados de benchmarks estan marcados como no verificados (verified: false).
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos completos o que el dato de metadatos es incorrecto; conviene comprobarlo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/grassland-plants-uav-angofa-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/grassland-plants-uav-angofa-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.25230909
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-cayir-bitki-cinsleri-bolut-yolo26s-seg
