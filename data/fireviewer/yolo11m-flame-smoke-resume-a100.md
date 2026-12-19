# fireviewer/yolo11m-flame-smoke-resume-a100

## Resumen

El modelo `fireviewer/yolo11m-flame-smoke-resume-a100` es un detector de objetos basado en la arquitectura YOLO11 en su variante media (M), desarrollado por el usuario `fireviewer` y publicado en Hugging Face. Su proposito es localizar visualmente llamas y humo en imagenes RGB a una resolucion de entrada de 928 px, devolviendo cajas delimitadoras con dos clases: `0 = flame` y `1 = smoke`. Forma parte de un catalogo mas amplio de modelos de deteccion de incendios del mismo autor.

El modelo se presenta como un checkpoint reentrenado sobre el conjunto de datos `fireviewer/fireviewer_fire_smoke_flame_v3_native` y esta orientado a investigacion offline en el ambito de la deteccion temprana de incendios forestales. La model card reporta metricas sobre un subconjunto del benchmark FASDD_CV V9 (13.789 imagenes tras excluir 2.095 identificadores con solapamientos conocidos): 47,03 % de mAP50-95, 70,82 % de recall de cajas a confianza 0,25 / IoU 0,50 y un 7,38 % de imagenes negativas con al menos una deteccion a confianza 0,25.

Su relevancia radica en que ofrece un detector especializado y ligero (3,2 GB de repositorio, formato Ultralytics) para una tarea de vision por computador con aplicaciones en vigilancia medioambiental, con pesos publicados y un procedimiento de evaluacion reproducible. La licencia es AGPL-3.0, lo que condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante M, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 928 px) |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en FP32; el repo contiene pesos `best.pt`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Ultralytics `.pt` (checkpoint `best.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO11 en su variante M, implementado con la libreria Ultralytics (version declarada en la evaluacion: `8.4.210`). La entrada es una imagen RGB procesada con el letterbox de Ultralytics a `imgsz=928`, y la salida son cajas delimitadoras con dos clases (`0 = flame`, `1 = smoke`). El modelo se entreno sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, segun declara la model card.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, el numero de epocas, el esquema de aumento de datos ni si se aplicaron tecnicas de ajuste fino adicionales. La model card indica que el checkpoint evaluado es un reentrenamiento (`resume-2.5-retrain-v3`) y que la evaluacion se realizo en una NVIDIA L4 en FP32, con NMS consciente de clase (IoU 0,70), sin aumento de datos, suelo de confianza 0,001 y hasta 300 detecciones por imagen. No se mencionan innovaciones tecnicas especificas mas alla de las propias de YOLO11.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama (`0`) y humo (`1`).
- Localizacion mediante cajas delimitadoras con puntuaciones de confianza por deteccion.
- Entrada a resolucion nativa de 928 px con preprocesado letterbox de Ultralytics.
- Inferencia offline mediante la libreria Ultralytics (`YOLO(weights).predict(...)`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling.
- No es un modelo multimodal ni soporta conversacion multi-turno.
- No se declaran capacidades multilingues (no aplica).

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas RGB de torres de vigilancia o camaras de montana para generar alertas tempranas de llama o humo, aprovechando su entrada a 928 px para detectar columnas de humo lejanas. Requiere validacion local por el 7,38 % de imagenes negativas con deteccion a confianza 0,25.
- Analisis retrospectivo de imagenes de satelite o aeronaves no tripuladas: permite etiquetar automaticamente conjuntos de imagenes historicas para estudios de propagacion de incendios, siempre que las imagenes esten autorizadas para su procesamiento.
- Investigacion academica en deteccion de incendios: sirve como linea base reproducible frente al benchmark FASDD_CV V9, con un procedimiento de evaluacion documentado (Ultralytics 8.4.210, NMS IoU 0,70, sin aumento).
- Etiquetado asistido de datasets: las detecciones a confianza baja pueden emplearse como propuestas iniciales para anotadores humanos, reduciendo el tiempo de etiquetado en proyectos de vision.
- Sistemas de alerta en entornos controlados (quemadas prescritas, poligonos de entrenamiento): el modelo puede monitorizar presencia de llama y humo en condiciones de iluminacion y encuadre conocidos.
- Integracion en pipelines de analisis de imagenes con Ultralytics: al ser un `.pt` estandar de Ultralytics, puede cargarse directamente en scripts de Python y combinarse con otros detectores del catalogo FireViewer para comparar rendimiento.

## Benchmarks y rendimiento

Evaluacion sobre el subconjunto FASDD_CV V9 (13.789 imagenes tras excluir 2.095 identificadores con solapamientos conocidos), publicada el 9 de diciembre de 2026:

| Metrica | Valor |
|---|---:|
| mAP50-95 | 47,03 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 70,82 % |
| Imagenes negativas con deteccion (conf. 0,25) | 359 / 4.863 (7,38 %) |

Condiciones de evaluacion: Ultralytics 8.4.210, NVIDIA L4, FP32, NMS consciente de clase (IoU 0,70), sin aumento de datos, suelo de confianza 0,001 y hasta 300 detecciones por imagen. La model card advierte que la tasa de disparo en imagenes negativas no equivale a una tasa de falsas alarmas de emergencia y que pueden persistir solapamientos no excluidos en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La evaluacion se realizo en una NVIDIA L4 en FP32; por el tamano del modelo (variante M de YOLO11) y la entrada a 928 px, se espera que quepa en GPUs de consumo con al menos 8 GB de VRAM, aunque este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: NVIDIA L4 (utilizada en la evaluacion). No se especifican otras.
- Compatibilidad con GPU de consumo: no confirmada en la model card; por la familia YOLO11M es plausible en RTX 3060/4060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria Ultralytics (`ultralytics==8.4.210`) y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector YOLO).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de deteccion de llama y humo. La model card enlaza a una pagina de comparacion del catalogo FireViewer, pero no se incluyen en la informacion proporcionada los datos de esos modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-flame-smoke-resume-a100 | no disponible | no aplica (vision) | 47,03 % mAP50-95 en FASDD_CV V9 filtrado | AGPL-3.0 | Hugging Face |
| Alternativas del catalogo FireViewer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso declarado: la model card indica explicitamente "for offline research, not for emergency decisions". No debe emplearse para tomar decisiones de emergencia en produccion.
- Tasa de disparo en imagenes negativas: 7,38 % (359 de 4.863) a confianza 0,25, lo que implica un riesgo relevante de falsos positivos en escenarios con predominio de imagenes sin incendio.
- Solapamientos en el test: el conjunto de evaluacion excluye 2.095 identificadores con solapamientos conocidos, pero la model card advierte de que pueden persistir otros solapamientos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede condicionar el uso en productos o servicios comerciales. Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo se entrena sobre un dataset concreto (FireViewer V3) y su generalizacion a otras condiciones de iluminacion, sensores o geografias no esta garantizada.
- Resolucion de entrada fija: el rendimiento reportado corresponde a `imgsz=928`; usar otras resoluciones puede alterar las metricas.
- Umbral de confianza: la model card senala que el umbral 0,25 del ejemplo es ilustrativo y no una recomendacion de despliegue.
- Idiomas: no aplica (modelo de vision sin componente linguistico).
- No se dispone de informacion sobre cuantizacion, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Checkpoint evaluado `best.pt`: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3/blob/62a7114bd6db0438801c222821abe723cf1d434f/best.pt
- Catalogo FireViewer (RESOURCE_INDEX): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparativa de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Benchmark FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen de ejemplo Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
