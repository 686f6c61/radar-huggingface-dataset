# berkimren/rice-pollen-fertility-yolo26s-640-v1

## Resumen

`rice-pollen-fertility-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, especializado en la deteccion y clasificacion de la fertilidad del polen de arroz en imagenes de microscopia de campo claro. El modelo distingue cuatro clases: polen fertil, esteril tipico, esteril por tincion y esteril redondo, una tarea clave en programas de mejora genetica vegetal donde la evaluacion manual de la fertilidad del polen es lenta y subjetiva.

Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje: parte de pesos preentrenados en COCO y se entrena hasta 100 epocas a una resolucion de 640 px sobre el conjunto de datos GeoPollen-YOLO (100 imagenes, 17.804 cajas anotadas). Su relevancia radica en que automatiza una tarea de fenotipado de alto valor agronomico con un rendimiento razonable (mAP@50 de 83,6%), aunque con un conjunto de validacion muy pequeno que limita la generalizacion.

El modelo se publica bajo licencia AGPL-3.0, con implicaciones importantes para uso comercial, y esta pensado para integrarse en pipelines de analisis de imagenes de microscopia mediante la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; Ultralytics soporta exportacion a otros formatos, no especificados en la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`), archivo `best.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa que predice cajas delimitadoras y clases directamente sobre la imagen. Se inicializa desde pesos preentrenados en COCO y se ajusta fino (fine-tuning) durante hasta 100 epocas en una unica GPU, con imagenes redimensionadas a 640 px.

El entrenamiento se realizo sobre el conjunto de datos GeoPollen-YOLO (DOI 10.5281/zenodo.21766564), compuesto por 100 imagenes de microscopia de campo claro (81 a 1280x960 y 19 a 5480x3648) con 17.804 cajas anotadas en cuatro clases. Se mantuvo la particion fija original fold0 (80 imagenes de entrenamiento y 20 de validacion). No se documentan en la model card detalles sobre funciones de perdida, aumentos de datos, hiperparametros de optimizacion ni tecnicas de regularizacion mas alla de los valores por defecto de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de campo claro, con localizacion (cajas delimitadoras) y clasificacion en cuatro categorias de polen de arroz.
- Clasificacion de fertilidad del polen: fertil, esteril tipico, esteril por tincion y esteril redondo.
- Inferencia sobre imagenes de resolucion variable, redimensionadas a 640 px en el pipeline de prediccion.
- Integracion con la libreria Ultralytics (`YOLO.predict`) y descarga de pesos via `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al ser un modelo puramente de vision.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Fenotipado automatizado en mejora genetica de arroz: el modelo permite contar y clasificar granos de polen en imagenes de microscopia, sustituyendo la evaluacion manual y reduciendo el tiempo de analisis de cada muestra.
- Control de calidad en bancos de germoplasma: se puede procesar lotes de imagenes de campo claro para estimar la proporcion de polen fertil frente a esteril en lineas candidatas antes de su seleccion.
- Analisis de esterilidad inducida: las clases `stain_sterile` y `round_sterile` permiten cuantificar distintos tipos de esterilidad asociados a tratamientos o mutaciones, con datos por clase (AP@50 de 81,0% y 62,6% respectivamente).
- Integracion en pipelines de investigacion agricola: mediante Ultralytics se puede encadenar la deteccion con scripts de conteo, calculo de ratios y exportacion de resultados a informes.
- Prototipado rapido de herramientas de microscopia asistida: al cargar los pesos con `hf_hub_download` y `YOLO.predict`, un laboratorio puede desplegar un cuaderno de analisis en Python en pocas lineas.
- Docencia y formacion en vision por computador aplicada: el modelo sirve como ejemplo real de fine-tuning de YOLO sobre un dataset cientifico pequeno con metricas por clase documentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 83,6% (0,83609) |
| mAP@50-95 (box) | 55,5% (0,55511) |
| Precision (global) | 80,4% |
| Recall (global) | 81,1% |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fertile | 97,3% | 86,0% | 98,3% |
| typical_sterile | 87,8% | 75,7% | 92,6% |
| stain_sterile | 81,0% | 72,7% | 80,8% |
| round_sterile | 62,6% | 76,7% | 57,9% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de un YOLO26S a 640 px, la inferencia es ligera y cabe en GPU de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en 1 GPU sin detallar el modelo.
- Cabe en GPU de consumo: previsiblemente si (modelo de la familia YOLO "S"), aunque no se confirma con datos de la model card.
- Opciones de despliegue: libreria Ultralytics (Python) como via principal; exportacion a otros formatos no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa. Como referencia cualitativa, el modelo pertenece a la familia Ultralytics YOLO (variante S) y comparte arquitectura con otros detectores YOLO de proposito general, pero no se aportan cifras de esos modelos en la model card.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rice-pollen-fertility-yolo26s-640-v1 | no disponible | no aplica | 83,6% | AGPL-3.0 | Hugging Face |
| Alternativas YOLO de proposito general | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | no disponible |

## Limitaciones y advertencias

- Conjunto de datos muy pequeno: 100 imagenes en total y solo 20 de validacion, lo que implica alta varianza en las metricas y riesgo de sobreajuste; la generalizacion a nuevas condiciones de microscopia no esta garantizada.
- Rendimiento desigual por clase: `round_sterile` obtiene un AP@50 de 62,6% y un recall de 57,9%, notablemente inferior al resto, por lo que puede infradetectar esa categoria.
- Sesgos conocidos: no documentados en la model card; al entrenarse con un unico dataset y una unica fuente de imagenes, el modelo puede degradarse ante cambios de iluminacion, tincion, aumento o resolucion.
- Riesgo de falsos positivos y negativos en imagenes fuera de dominio; no se aportan estudios de robustez.
- Restriccion de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Viking, 2026, GeoPollen-YOLO, Zenodo) si se usa el modelo.
- No se documentan parametros totales, requisitos de hardware ni opciones de cuantizacion, lo que dificulta la planificacion de despliegue en produccion.
- Al ser un modelo de vision de proposito especifico, no debe esperarse ninguna capacidad de lenguaje, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/rice-pollen-fertility-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/rice-pollen-fertility-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.21766564
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/pirinc-poleni-fertilite-tespiti-mikroskopi-ge-yolo26s
