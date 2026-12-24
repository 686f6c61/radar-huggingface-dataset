# berkimren/rice-pollen-fertility-yolo11s-640-v1

## Resumen

`rice-pollen-fertility-yolo11s-640-v1` es un detector de objetos YOLO11 en su variante S (small) entrenado por el usuario berkimren para clasificar y localizar granos de polen de arroz en imagenes de microscopia de campo claro, distinguiendo entre polen fertil y tres tipos de polen esteril (`fertile`, `typical_sterile`, `stain_sterile` y `round_sterile`). Se publica a traves de la libreria Ultralytics y esta pensado como linea base para tareas de fenotipado automatico en mejora vegetal.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas en una sola GPU sobre un conjunto de 100 imagenes con 17.804 cajas anotadas. El repositorio incluye las metricas de validacion declaradas por el autor: mAP@50 de 0,875 y mAP@50-95 de 0,602. Es relevante porque automatiza un cuello de botella habitual en los programas de hibridacion del arroz: contar y clasificar polen esteril frente a fertil bajo microscopio, una tarea tradicionalmente manual y costosa.

Al tratarse de un detector especializado y de un repositorio muy pequeno (0,0 GB, 0 descargas y 0 likes en el momento de redactar la ficha), no sustituye a un modelo generalista: su interes esta en su aplicacion concreta en agronomia y en la reproducibilidad del pipeline Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, deteccion de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (deteccion sobre imagenes; no hay etiquetas de idioma) |
| Licencia | AGPL-3.0 para los pesos; el dataset de entrenamiento es CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 en la variante S de Ultralytics, un detector de una sola etapa basado en un backbone convolucional con bloques de atencion, cuello de tipo PAN-FPN y cabeza de deteccion anclada libre. Se parte de pesos preentrenados en COCO y se hace fine-tuning a una resolucion de entrada de 640 px durante hasta 100 epocas en una unica GPU. No se indica si se aplico aumento de datos, early stopping u otras tecnicas de regularizacion.

El conjunto de entrenamiento es `berkimren/rice-pollen-fertility-yolo` (CC BY 4.0, DOI 10.5281/zenodo.21766564), formado por 100 imagenes (81 a 1280x960 y 19 a 5480x3648) con 17.804 cajas en total, repartidas en las cuatro clases mencionadas. Se mantiene la particion fija original del fold0 (80 imagenes para entrenamiento y 20 para validacion). El entrenamiento se ejecuto en la plataforma EVREN. No hay informacion disponible sobre si se emplearon tecnicas de RLHF, DPO u otras preferencias, algo por otra parte ajeno a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de campo claro, con 4 clases: `fertile`, `typical_sterile`, `stain_sterile` y `round_sterile`.
- Localizacion de cajas delimitadoras por instancia, no solo clasificacion a nivel de imagen.
- Inferencia con la API de Ultralytics (carga directa de `best.pt` y metodo `predict`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta razonamiento multi-paso ni modo de pensamiento (etiquetas think no aplicables).
- No tiene capacidades de vision general, audio ni generacion de texto.
- Capacidad multilingue: no aplica; las clases son etiquetas tecnicas, no texto generado.

## Casos de uso

- Fenotipado en programas de mejora del arroz: procesar lotes de imagenes de microscopia para contar automaticamente granos fertiles y esteriles por campo, reduciendo el tiempo de evaluacion manual en programas de hibridacion.
- Control de calidad de lineas esteriles: identificar imagenes con proporcion baja de polen fertil (`fertile` con AP@50 del 97,2 %) para descartar lineas que no cumplen el criterio esperado.
- Cribado de mutagenesis o de poblaciones F2: pasar imagenes de microscopia por el detector para obtener conteos por clase y derivar ratios de fertilidad por individuo.
- Analisis de cabeza-de-flecha o de tratamiento quimico: comparar la proporcion de clases `stain_sterile` y `round_sterile` entre muestras control y tratadas, ya que estas dos clases son las de mayor interes para distinguir tipos de esterilidad.
- Automatizacion de pipelines de investigacion con Ultralytics: integrar el modelo en scripts Python que recorren carpetas de imagenes, guardan las detecciones en CSV y generan resumenes de conteo.
- Prototipado en plataformas de bajo coste: el modelo S a 640 px es ligero y se puede ejecutar en portatiles con GPU modesta para pruebas rapidas antes de entrenar variantes mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,87538 |
| box mAP@50-95 | 0,60175 |

Metricas globales declaradas en la model card:

| Metrica | Box |
|---|---|
| mAP@50 | 87,5 % |
| mAP@50-95 | 60,2 % |
| Precision | 84,0 % |
| Recall | 85,7 % |

Por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fertile | 97,2 % | 93,9 % | 95,9 % |
| typical_sterile | 92,2 % | 86,6 % | 90,0 % |
| stain_sterile | 87,7 % | 78,7 % | 83,2 % |
| round_sterile | 72,9 % | 76,0 % | 73,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; para un YOLO11S a 640 px en FP16 se puede asumir un consumo moderado (del orden de pocos GB), aunque la ficha no proporciona cifras.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se hizo en una sola GPU sin especificar el modelo.
- GPU de consumo: por el tamano de la variante S, es esperable que quepa en GPU de consumo con al menos 4-8 GB de VRAM; no se aportan mediciones.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`), exportacion a ONNX y TensorRT desde la propia libreria Ultralytics; llama.cpp, Ollama, vLLM y TGI no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rice-pollen-fertility-yolo11s-640-v1 | Deteccion en microscopia (4 clases) | no disponible | 640 px | 0,875 | AGPL-3.0 | Hugging Face (Ultralytics) |
| Otras variantes YOLO11 (n/s/m/l/x) de Ultralytics | Deteccion general | no disponible en la informacion | configurable | no disponible | AGPL-3.0 / Enterprise | GitHub y Hugging Face |
| Modelos especializados de polen en microscopia | Deteccion/clasificacion | no disponible | no disponible | no disponible | variable | no disponible |

El autor solo declara como linea base YOLO11S; no se referencian comparativas directas con otros modelos de deteccion de polen en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado. La clase `round_sterile` presenta el rendimiento mas bajo (AP@50 del 72,9 %), por lo que puede infrarrepresentarse en conteos sesgados.
- Riesgo de alucinacion: propio de un detector (falsos positivos y falsos negativos); se reporta precision del 84 % y recall del 85,7 %, suficiente para cribado pero no para conteos absolutos sin revision humana.
- Tamano del dataset: solo 100 imagenes (80 de entrenamiento, 20 de validacion), lo que limita la generalizacion a nuevas condiciones de iluminacion, tinciones, aumentos o especies distintas de arroz.
- Resolucion de entrada fija a 640 px, aunque las imagenes originales tienen resoluciones muy dispares (1280x960 y 5480x3648), lo que puede degradar la deteccion de granos pequenos en imagenes grandes.
- Contexto/idioma: no aplica, es un modelo de vision.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO; para uso comercial es necesaria una licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores del mismo.
- Repositorio sin descargas ni likes en el momento de redactar: no hay evidencia de validacion independiente en produccion.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), que no son aplicables a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/rice-pollen-fertility-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/rice-pollen-fertility-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.21766564
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/pirinc-poleni-fertilite-tespiti-mikroskopi-ge-yolo11s
