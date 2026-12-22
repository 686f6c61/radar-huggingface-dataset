# berkimren/sanskrit-manuscript-word-regions-yolo26s-640-v1

## Resumen

`sanskrit-manuscript-word-regions-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, publicado por el usuario `berkimren`, especializado en la localizacion de regiones de palabra en paginas de manuscritos sánscritos y documentos impresos en escrituras devanagari y sharada. Resuelve el paso previo al OCR: segmentar y delimitar cada palabra en imagenes de documentos historicos antes de pasarlas a un motor de reconocimiento de texto.

El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU. Se entrena con el dataset `berkimren/sanskrit-manuscript-word-regions-yoloseg` (CC BY 4.0), que contiene 69.533 poligonos de region de palabra repartidos en 403/86/86 paginas segun un split agrupado por pagina. Su relevancia radica en que aborda un dominio poco cubierto por los detectores genericos, con una precision reportada del 80,8 % y un recall del 74,2 % en la clase `word`.

La licencia de los pesos es AGPL-3.0, derivada del uso de Ultralytics YOLO, por lo que cualquier uso comercial requiere una licencia Enterprise de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; trabaja con escrituras devanagari y sharada) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa con backbone y cabeza de deteccion. Se inicializa desde pesos preentrenados en COCO y se ajusta fino a 640 px de resolucion de entrada durante hasta 100 epocas en una sola GPU. La tarea es de deteccion de cajas (box) sobre la clase unica `word`, aunque el dataset de origen se describe como segmentacion de regiones de palabra (poligonos).

El entrenamiento se realizo en la plataforma EVREN. El dataset fuente contiene 69.533 poligonos de region de palabra en 403/86/86 paginas (train/val/test) con un split agrupado por pagina para evitar fuga de datos; durante la auditoria del dataset se descartaron 913 anotaciones rechazadas, por lo que algunas palabras quedan sin etiquetar. No se reportan detalles sobre aumento de datos, funcion de perdida especifica ni hiperparametros mas alla de la resolucion y el numero de epocas.

## Capacidades

- Deteccion de regiones de palabra (clase `word`) en paginas de manuscritos sánscritos y documentos impresos.
- Soporte de dos escrituras: devanagari y sharada.
- Salida de cajas delimitadoras por palabra, apta como etapa previa a un pipeline de OCR.
- Inferencia con la libreria Ultralytics (`YOLO.predict`) a 640 px.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No es un modelo multimodal ni de lenguaje; no procesa audio ni texto.

## Casos de uso

- Digitalizacion de manuscritos sánscritos: el modelo localiza cada region de palabra en la pagina escaneada, permitiendo recortar y enviar cada recorte a un OCR especializado en devanagari o sharada.
- Pipelines de OCR para patrimonio cultural: se integra como etapa de deteccion previa al reconocimiento, reduciendo el ruido de fondo y las lineas decorativas antes de la transcripcion.
- Indexacion y busqueda de archivos historicos: al obtener coordenadas de palabra, se pueden alinear transcripciones con la imagen original para busquedas por region.
- Analisis de documentos impresos en devanagari: el modelo tambien se entrena con paginas impresas, por lo que sirve para segmentar palabras en libros y publicaciones digitalizadas.
- Extraccion de metricas de layout: contar y medir regiones de palabra por pagina para estudios de densidad textual o comparativas entre manuscritos.
- Prototipado en investigacion de vision documental: al ser un baseline YOLO26S con pesos abiertos, sirve como punto de partida para ajustes finos en otras escrituras o colecciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,81539 (81,5 %) |
| box mAP@50-95 | 0,51462 (51,5 %) |
| Precision | 80,8 % |
| Recall | 74,2 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| word | 80,9 % | 79,1 % | 74,0 % |

Dataset de evaluacion: `berkimren/sanskrit-manuscript-word-regions-yoloseg` (segmentacion de regiones de palabra en paginas de manuscritos sánscritos y documentos impresos, devanagari y sharada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un YOLO26S a 640 px, es un modelo pequeno apto para GPU consumer, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Cabe en GPU consumer: si, por el tamano reducido de la variante S de YOLO26, aunque no se detalla el modelo minimo.
- Opciones de despliegue: Ultralytics (Python, `YOLO.predict`); exportacion a otros formatos no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, cualquier detector generico de objetos (por ejemplo, variantes de YOLO preentrenadas en COCO) no esta especializado en regiones de palabra en devanagari o sharada, pero no se aportan metricas comparativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores (Rajarapu, Yeturu y Bobade, 2026; DOI 10.5281/zenodo.25291470).
- Se descartaron 913 anotaciones rechazadas en la auditoria del dataset, por lo que algunas palabras quedan sin etiqueta y pueden afectar al recall.
- El recall (74,2 %) es notablemente inferior a la precision (80,8 %), lo que implica palabras no detectadas en produccion.
- El modelo solo detecta la clase `word`; no reconoce caracteres ni transcribe texto.
- No hay informacion sobre sesgos, rendimiento fuera de las escrituras devanagari y sharada, ni sobre robustez ante degradaciones de imagen.
- Los resultados de benchmarks estan declarados por el autor y no verificados.
- No se documentan requisitos de hardware, latencia ni opciones de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sanskrit-manuscript-word-regions-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/sanskrit-manuscript-word-regions-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.25291470
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sanskrit-el-yazmasi-kelime-bolgesi-bolutleme-yolo26s
