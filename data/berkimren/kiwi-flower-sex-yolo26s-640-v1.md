# berkimren/kiwi-flower-sex-yolo26s-640-v1

## Resumen

kiwi-flower-sex-yolo26s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar flores de kiwi (Actinidia chinensis cv. 'Hayward') y clasificarlas por sexo (femenino o masculino). El modelo parte de pesos preentrenados en COCO y se ha ajustado durante 100 epocas a resolucion de 640 px sobre el dataset Actinidia chinensis cv. 'Hayward' Flower Dataset 2024, publicado en Zenodo con licencia CC BY 4.0.

El problema que resuelve es la identificacion automatizada de flores masculinas y femeninas en plantaciones de kiwi, una tarea relevante para la polinizacion asistida y la gestion agricola de precision. El modelo reporta un mAP@50 del 98,6 % y un mAP@50-95 del 80,5 % sobre el conjunto de validacion, con dos clases: actinidia_female y actinidia_male.

Es relevante ahora porque demuestra la aplicacion de la familia YOLO26 (una generacion reciente de detectores Ultralytics) a un caso de uso agricola concreto, con un pipeline reproducible en la plataforma EVREN y pesos publicados en Hugging Face. No obstante, el propio autor advierte de que todas las imagenes provienen de un unico huerto y un unico dia, por lo que el rendimiento en huertos nuevos puede ser inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (detector de objetos de la familia Ultralytics YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt; se asume compatibilidad con exportaciones de Ultralytics, no confirmado) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa. Se ha entrenado desde pesos preentrenados en COCO, a resolucion de 640 px, durante 100 epocas y en una unica GPU. El objetivo es la deteccion de cajas delimitadoras con dos clases: actinidia_female y actinidia_male.

El conjunto de datos es Actinidia chinensis cv. 'Hayward' Flower Dataset 2024 (CC BY 4.0, DOI 10.5281/zenodo.13692223), con 551 imagenes unicas tras eliminar 5 imagenes duplicadas. El autor aplico una division aleatoria con semilla 70/20/10 (384 / 111 / 56 imagenes), ya que el dataset original no incluia una division fuente. El entrenamiento se preparo y ejecuto en la plataforma EVREN, con la version v1.0 del dataset "Kivi (Actinidia) Çiçeği Cinsiyet Tespiti - Dişi ve Erkek (2 Sınıf, CC BY 4.0)". No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni aumentos de datos especificos.

## Capacidades

- Deteccion de objetos en imagenes: localiza flores de kiwi mediante cajas delimitadoras.
- Clasificacion de sexo de la flor: distingue entre actinidia_female y actinidia_male.
- Inferencia a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Integracion con el ecosistema Ultralytics (exportacion a otros formatos no confirmada en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Polinizacion asistida en kiwi: el modelo puede detectar y contar flores masculinas y femeninas en imagenes de campo para planificar la colocacion de colmenas o la polinizacion manual, gracias a su capacidad de distinguir ambas clases con AP@50 superior al 98 %.
- Monitorizacion fenologica en agricultura de precision: integrado en un pipeline de captura con dron o camara fija, permite estimar la proporcion de flores masculinas y femeninas por parcela a lo largo de la floracion.
- Conteo automatizado de flores: la precision del 94,6 % y el recall del 97,4 % permiten usar el modelo para inventariar flores en imagenes de 640 px, reduciendo el trabajo manual de muestreo.
- Investigacion agronomica: sirve como linea base reproducible (pesos publicados, dataset CC BY 4.0 y script de uso) para experimentos sobre deteccion de flores en Actinidia y comparacion con otros detectores.
- Sistemas de alerta temprana: combinado con un pipeline de vision por computador, puede avisar cuando la proporcion de flores masculinas cae por debajo de un umbral en una parcela concreta.
- Prototipado rapido en entornos Ultralytics: al cargarse con `YOLO(hf_hub_download(...))`, se integra en notebooks y scripts existentes de Ultralytics sin cambios de API, lo que facilita pruebas de concepto en explotaciones o proyectos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 98,6 % (0,98581) |
| mAP@50-95 (box) | 80,5 % (0,80459) |
| Precision | 94,6 % |
| Recall | 97,4 % |
| F1 | 0,960 |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| actinidia_female | 98,9 % | 93,0 % | 98,5 % |
| actinidia_male | 98,3 % | 96,2 % | 96,4 % |

Dataset de evaluacion: Actinidia chinensis cv. 'Hayward' Flower Dataset 2024 (tipo custom). El autor advierte de que todas las imagenes provienen de un unico huerto y un unico dia, con division aleatoria, por lo que los resultados en huertos nuevos pueden ser inferiores. Las flores masculinas representan aproximadamente el 11 % de las cajas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un detector YOLO de tamano "s" a 640 px, el consumo tipico en inferencia es de pocos GB, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano "s" de YOLO26S es plausible que quepa en GPU de consumo, pero no se aporta dato verificado.
- Opciones de despliegue: Ultralytics (via `YOLO(...)` y `model.predict`), con carga de pesos mediante `huggingface_hub.hf_hub_download`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el modelo pertenece a la familia YOLO26 de Ultralytics y comparte categoria con otros detectores YOLO (por ejemplo, versiones YOLOv8/YOLO11 de Ultralytics), pero no se dispone de metricas comparativas verificadas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiwi-flower-sex-yolo26s-640-v1 | no disponible | no aplica | mAP@50 98,6 % / mAP@50-95 80,5 % (dataset propio) | AGPL-3.0 | Hugging Face |
| Alternativas YOLO de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: todas las imagenes de entrenamiento y validacion provienen de un unico huerto y un unico dia, con division aleatoria; el rendimiento en huertos, condiciones de iluminacion o camaras distintas puede degradarse.
- Desequilibrio de clases: las flores masculinas son aproximadamente el 11 % de las cajas, lo que puede afectar la deteccion en escenarios con menor presencia de flores masculinas.
- Riesgo de falsos positivos y negativos en condiciones de campo no vistas (oclusion, iluminacion variable, flores en distintos estadios); no se documentan analisis de robustez.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; su unico dominio es la deteccion de flores de kiwi.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/kiwi-flower-sex-yolo26s-640-v1
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.13692223
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/kiwi-flower-sex-yolo26s-640-v1
- Repositorio Ultralytics (libreria): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible
