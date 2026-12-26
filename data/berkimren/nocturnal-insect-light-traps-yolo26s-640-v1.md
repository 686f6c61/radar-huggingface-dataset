# berkimren/nocturnal-insect-light-traps-yolo26s-640-v1

## Resumen

El modelo `nocturnal-insect-light-traps-yolo26s-640-v1`, publicado por el usuario berkimren, es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, entrenado especificamente para detectar insectos nocturnos en trampas de luz con camara. Resuelve un problema concreto de monitorizacion de biodiversidad: la identificacion automatica de la presencia de insectos (clase unica generica "insect") en imagenes capturadas por trampas de luz nocturnas.

Se trata de un modelo de una sola clase, entrenado a una resolucion de 640 px durante hasta 100 epocas a partir de pesos preentrenados en COCO, sobre un conjunto de 777 imagenes y 5.817 cajas. La relevancia actual radica en su aplicacion como linea base para proyectos de entomologia y biodiversidad que requieren contar o localizar insectos en pilas de imagenes de camaras trampa sin intervencion humana.

El modelo se distribuye en formato Ultralytics (`best.pt`) y esta publicado bajo licencia AGPL-3.0, por lo que su uso comercial requiere una licencia enterprise de Ultralytics. El repositorio tiene un tamano registrado de 0.0 GB, y las descargas y likes registrados en Hugging Face son 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, escala S, detector de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision sin soporte linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `best.pt` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26 en escala S, construido sobre la libreria Ultralytics y entrenado en una unica GPU con pesos inicializados desde COCO. Se entreno a una resolucion de 640 px durante hasta 100 epocas. El modelo predice una sola clase generica, "insect", con cajas de deteccion.

El conjunto de datos de entrenamiento es `berkimren/nocturnal-insect-light-traps-yolo`, derivado del registro de Zenodo con DOI 10.5281/zenodo.15105293 (CC BY 4.0). Contiene 777 imagenes y 5.817 cajas; 86 imagenes no tienen insectos etiquetados. Se mantuvo la particion de origen: 700 imagenes de entrenamiento y 77 imagenes de test usadas como val, con la advertencia de que imagenes de una misma trampa pueden aparecer en ambos conjuntos. Los insectos muy pequenos no se etiquetaron, ni siquiera en imagenes sin etiquetas. Solo se empleo la parte `insectDetector` del registro de origen. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una sola clase ("insect") en imagenes de trampas de luz nocturnas a 640 px.
- Localizacion de insectos mediante cajas delimitadoras (bounding boxes).
- Funcionamiento como linea base de entrenamiento (baseline) para futuros modelos mas grandes o ajustados finamente.
- Inferencia en lote mediante la API `ultralytics` (`model.predict` con `imgsz=640`).
- Entrada de imagenes estaticas; no se documentan capacidades de seguimiento, segmentacion ni clasificacion taxonomica.
- No dispone de ventana de contexto textual, tool calling, razonamiento multimodales ni agentes, al ser un modelo de vision especializado.

## Casos de uso

- Monitorizacion de biodiversidad en trampas de luz: procesar de forma automatica lotes de imagenes nocturnas y contar detecciones de insectos para estimar actividad, util por su mAP@50 del 95,5 % en la clase insecto.
- Ecologia de poblaciones: analizar series temporales de imagenes por trampa para detectar cambios en la frecuencia de aparicion de insectos; el modelo permite reducir el esfuerzo manual de revision.
- Biomonitorizacion ambiental en estudios de impacto: procesar imagenes de camaras en campo para documentar la comunidad de insectos nocturnos sin etiquetado manual previo.
- Linea base (baseline) de nuevos modelos: usar este modelo como punto de partida para ajuste fino en conjuntos de datos mas amplios o con clasificacion taxonomica adicional.
- Pipelines de ciencia ciudadana: servir como primer filtro para seleccionar imagenes candidatas con insectos que luego revisaran expertos, dado su recall del 93,2 %.
- Automatizacion de inventarios entomologicos: ejecutar inferencia por lotes sobre archivos de camaras trampa y registrar detecciones con sus coordenadas para posterior analisis geoespacial o temporal.
- Investigacion academica sobre deteccion de insectos nocturnos: reproducir o comparar resultados con la arquitectura YOLO26S y el dataset publico de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo para la tarea de deteccion de objetos en el conjunto "Nocturnal insect detection in light-based camera traps (1 class)":

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.95493 (95,5 %) |
| box mAP@50-95 | 0.67872 (67,9 %) |

Metricas adicionales reportadas en la model card:

| Metrica | Box |
|---|---|
| Precisión | 85,1 % |
| Recall | 93,2 % |

Desglose por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| insect | 95,8 % | 88,5 % | 91,1 % |

No se han publicado resultados de benchmarks en la informacion disponible comparando con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un modelo YOLO26S a 640 px, detecciones en GPU consumer son presuntamente viables, pero no hay medidas concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explicita; el tamano del repositorio (0.0 GB) sugiere un modelo pequeno, pero no se confirma.
- Opciones de despliegue: Ultralytics (Python), mediante `YOLO` y `model.predict`; exportacion a otros formatos no documentada en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado resultados ni especificaciones de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y cobertura de datos: entrenado solo con 777 imagenes y 5.817 cajas; los insectos muy pequenos no estan etiquetados, ni siquiera en imagenes sin etiquetas, lo que limita la deteccion de individuos pequenos.
- Fuga de datos en la validacion: las imagenes de una misma trampa pueden aparecer tanto en entrenamiento como en validacion, lo que puede sobreestimar las metricas.
- Clase unica: no distingue especies ni taxones; solo detecta la clase generica "insect".
- Riesgo de falsos positivos y negativos en imagenes con condiciones de iluminacion, oclusion o ruido no representadas en el conjunto de entrenamiento.
- Licencia: los pesos estan bajo AGPL-3.0; el uso comercial requiere una licencia enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0, por lo que se requiere citar a los autores del dataset.
- Rendimiento verificado: las metricas del model-index llevan el indicador `verified: false`, es decir, no estan verificadas externamente.
- No es un modelo de lenguaje: no tiene capacidades linguisticas ni de contexto textual; su uso se limita a vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nocturnal-insect-light-traps-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/nocturnal-insect-light-traps-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.15105293
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/isikli-kamera-tuzaklarinda-gece-bocegi-tespit-yolo26s
