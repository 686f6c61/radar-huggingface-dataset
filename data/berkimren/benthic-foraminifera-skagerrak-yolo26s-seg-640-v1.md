# berkimren/benthic-foraminifera-skagerrak-yolo26s-seg-640-v1

## Resumen

`benthic-foraminifera-skagerrak-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario berkimren, para identificar y segmentar 26 clases de foraminiferos bentonicos procedentes de fiordos suecos (Skagerrak). El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante hasta 100 epocas en una unica GPU sobre el conjunto de datos `berkimren/benthic-foraminifera-skagerrak-yoloseg`.

La relevancia del modelo radica en que automatiza una tarea de taxonomia microscopica que tradicionalmente se realiza de forma manual y experta: contar e identificar foraminiferos en muestras bentonicas. Con 2.937 imagenes y 20.894 poligonos de entrenamiento, el modelo alcanza un mAP@50 de caja del 86,7 % y de mascara del 86,5 %, lo que lo convierte en una linea base reproducible para investigacion marina y monitorizacion ambiental.

Se trata de un modelo de vision por computador, no de un modelo de lenguaje: no tiene parametros activos de tipo MoE ni contexto textual, y su licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics YOLO26, segmentacion de instancias), preentrenado en COCO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics, `best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, orientada a segmentacion de instancias, partiendo de pesos preentrenados en COCO. Se entreno a resolucion de 640 px durante un maximo de 100 epocas en una sola GPU sobre la plataforma EVREN. La tarea combina deteccion con mascaras por instancia, de modo que la salida incluye cajas y poligonos por cada foraminifero detectado.

Los datos de entrenamiento provienen del conjunto `berkimren/benthic-foraminifera-skagerrak-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.17608881), con 2.937 imagenes, 20.894 poligonos y 26 clases (25 taxones mas la clase IOL). El autor indica que la exportacion original contenia entre 2 y 6 copias recodificadas de cada imagen repartidas por los splits (7.089 ficheros); se conservo una copia por imagen (la de mas etiquetas cuando diferian) y se volvio a dividir aleatoriamente por imagen en proporcion 70/15/15 (2.056 / 441 / 440, semilla 42). Por este motivo, los resultados no son directamente comparables con los del articulo original.

## Capacidades

- Segmentacion de instancias y deteccion de cajas para 26 clases de foraminiferos bentonicos en imagenes de microscopia.
- Inferencia a 640 px mediante la API de Ultralytics (`YOLO.predict`).
- Salida con cajas y mascaras por objeto, util para conteo y extraccion de areas.
- Identificacion de taxones concretos: Ammodiscus sp., Reophax sp., Hyalinea balthica, Globobulimina sp., Ammonia sp., Nonionella sp. T1, Bulimina marginata, Eggerelloides scaber, Spiroplectammina biformis, Cibicides lobatulus, Stainforthia fusiformis, Elphidium excavatum, IOL, Cassidulina laevigata, Textularia earlandi, Liebusella goesi, Nonionellina labradorica, Quinqueloculina seminula, Bolivina pseudopunctata, Leptohalysis catella, Ammoscalaria pseudospiralis, Adercotryma glomerata, Quinqueloculina stalkeri, Nonionella turgida, Brizallina skagerrakensis y Uvigerina peregrina.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto: es un modelo puramente de vision.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Monitorizacion ambiental de fiordos: procesar lotes de imagenes de muestras bentonicas para contar e identificar taxones de forma automatica, reduciendo el trabajo manual de taxonomia experta.
- Estudios paleoceanograficos y de cambio climatico: cuantificar la abundancia relativa de especies indicadoras por muestra, usando las mascaras para estimar areas y porcentajes de cobertura.
- Control de calidad en laboratorio: generar una primera clasificacion automatica que el especialista revisa, acelerando el flujo de analisis de grandes volumenes de imagenes.
- Investigacion reproducible: servir como linea base (baseline) YOLO26S-SEG documentada para comparar variantes de arquitectura, resolucion o datos en tareas de taxonomia marina.
- Pipelines de vision integrados: cargar `best.pt` desde Hugging Face con `huggingface_hub` y Ultralytics dentro de un script o servicio para inferencia por lotes sobre miles de imagenes.
- Extraccion de rasgos morfologicos: exportar las mascaras por instancia para medir tamano, forma o relaciones de abundancia entre especies en estudios de biodiversidad.
- Docencia y prototipado: demostrar un flujo completo de deteccion-segmentacion aplicado a microscopia con un unico fichero de pesos y codigo minimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados por un tercero). Tarea: segmentacion de imagenes; conjunto: Benthic foraminifera species segmentation from Swedish fjords, 26 clases.

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 86,7 % (0,86706) | 86,5 % |
| mAP@50-95 | 65,7 % (0,65716) | 59,9 % |
| Precision | 78,2 % | 78,1 % |
| Recall | 81,6 % | 81,1 % |

Rendimiento por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Ammodiscus sp. | 97,8 % | 87,5 % | 96,2 % |
| Reophax sp. | 97,2 % | 98,1 % | 86,0 % |
| Hyalinea balthica | 96,1 % | 87,7 % | 93,8 % |
| Globobulimina sp. | 94,0 % | 79,5 % | 91,1 % |
| Ammonia sp. | 93,8 % | 82,2 % | 90,8 % |
| Nonionella sp. T1 | 93,5 % | 77,5 % | 91,8 % |
| Bulimina marginata | 92,5 % | 88,1 % | 84,9 % |
| Eggerelloides scaber | 92,5 % | 77,6 % | 95,0 % |
| Spiroplectammina biformis | 91,5 % | 81,4 % | 93,0 % |
| Cibicides lobatulus | 89,7 % | 76,9 % | 93,8 % |
| Stainforthia fusiformis | 88,3 % | 81,5 % | 79,1 % |
| Elphidium excavatum | 87,8 % | 82,4 % | 80,3 % |
| IOL | 87,5 % | 80,8 % | 89,3 % |
| Cassidulina laevigata | 86,2 % | 71,5 % | 85,7 % |
| Textularia earlandi | 86,1 % | 70,8 % | 83,7 % |
| Liebusella goesi | 86,1 % | 74,7 % | 81,8 % |
| Nonionellina labradorica | 82,4 % | 69,0 % | 76,8 % |
| Quinqueloculina seminula | 81,3 % | 66,9 % | 53,9 % |
| Bolivina pseudopunctata | 80,6 % | 77,4 % | 73,1 % |
| Leptohalysis catella | 80,4 % | 67,7 % | 91,7 % |
| Ammoscalaria pseudospiralis | 79,7 % | 71,2 % | 80,0 % |
| Adercotryma glomerata | 78,6 % | 80,9 % | 61,4 % |
| Quinqueloculina stalkeri | 76,2 % | 70,6 % | 68,6 % |
| Nonionella turgida | 73,2 % | 69,5 % | 67,1 % |
| Brizallina skagerrakensis | 70,2 % | 65,2 % | 67,9 % |
| Uvigerina peregrina | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un YOLO26S-SEG a 640 px, es un modelo pequeno compatibles con GPU de gama media, pero no hay cifras oficiales.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU sin especificar modelo en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente en la informacion; por tamano de la variante S, es esperable que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: Ultralytics (`YOLO(hf_hub_download(..., "best.pt"))` con `model.predict`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento (mAP@50 caja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benthic-foraminifera-skagerrak-yolo26s-seg-640-v1 | no disponible | no disponible (vision, 640 px) | 86,7 % | AGPL-3.0 | Hugging Face, Ultralytics (`best.pt`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase `Uvigerina peregrina` obtiene 0,0 % en AP@50, precision y recall: el modelo no la detecta de forma fiable.
- Varias clases presentan recalls bajos, como `Quinqueloculina seminula` (53,9 %) o `Adercotryma glomerata` (61,4 %), lo que puede infracountar ejemplares en produccion.
- El re-splitting aleatorio por imagen (70/15/15, semilla 42) tras eliminar copias recodificadas implica que los resultados no son directamente comparables con el articulo de origen; los datos pueden contener imagenes similares entre splits.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores si se usan.
- Los resultados de los benchmarks han sido declarados por el autor y figuran como no verificados.
- Riesgo de alucinacion en vision: falsos positivos en imagenes fuera de dominio (otras especies, otras condiciones de microscopia, otras regiones geograficas) no cuantificado.
- No hay informacion sobre sesgos por tipo de muestra, iluminacion, aumento del microscopio o sesgo geografico limitado a fiordos suecos.
- No se especifican requisitos de hardware, latencia ni throughput; deben medirse en el entorno de despliegue antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/benthic-foraminifera-skagerrak-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/benthic-foraminifera-skagerrak-yoloseg
- DOI del conjunto de datos (Zenodo): https://doi.org/10.5281/zenodo.17608881
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/isvec-fiyortlarinda-bentik-foraminifer-tur-bo-yolo26s-seg
