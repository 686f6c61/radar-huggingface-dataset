# berkimren/tud-gv-floating-litter-yolo26s-640-v1

## Resumen

El modelo `tud-gv-floating-litter-yolo26s-640-v1`, publicado por el usuario berkimren, es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, especializado en la detección de basura flotante en canales de agua dulce. Se trata de un baseline entrenado desde pesos preentrenados en COCO, con resolución de entrada de 640 px y hasta 100 épocas de entrenamiento sobre una única GPU, utilizando el subconjunto TUD-GV del conjunto de datos `berkimren/tud-gv-floating-litter-yolo`.

El modelo resuelve una tarea de visión por computador muy concreta: localizar y delimitar con cajas delimitadoras la clase única `litter` (basura) sobre imágenes de canales de agua dulce. Es relevante para aplicaciones de monitorización medioambiental, vigilancia de recursos hídricos y proyectos de investigación en contaminación de aguas superficiales, donde la detección automática permite sustituir o complementar la inspección manual.

Con apenas 14 descargas y 0 likes en el momento de redactar esta ficha, se trata de un modelo de nicho, orientado a investigación aplicada y a la reproducibilidad de experimentos sobre el dataset citado, más que a un despliegue comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (el repo contiene `best.pt` en formato PyTorch/Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (formato nativo de Ultralytics) |

## Arquitectura y entrenamiento

YOLO26S es un detector de objetos de una etapa perteneciente a la familia YOLO de Ultralytics, con pipeline de detección en una sola pasada y salida de cajas delimitadoras y puntuaciones de confianza por clase. El modelo se entrenó a partir de pesos preentrenados en COCO, con imágenes redimensionadas a 640 px, durante un máximo de 100 épocas y sobre una única GPU. El autor no detalla en la model card hiperparámetros adicionales como tamaño de lote, optimizador, aumento de datos ni estrategia de validación.

El conjunto de entrenamiento es el subconjunto TUD-GV de `berkimren/tud-gv-floating-litter-yolo`, con una única clase (`litter`) y licencia CC BY 4.0. El dataset original procede del trabajo de Jia et al. (2024) sobre detección de basura flotante en cuerpos de agua dulce mediante aprendizaje profundo semi-supervisado, publicado en *Water Research* y depositado en Zenodo con DOI 10.5281/zenodo.13730228. El entrenamiento se realizó en la plataforma EVREN (evren.ssyz.org.tr). No se especifica en la información disponible si hubo validación cruzada, ni el número exacto de imágenes de entrenamiento, validación o test.

## Capacidades

- Detección de objetos de una sola clase (`litter`) sobre imágenes de canales de agua dulce.
- Localización mediante cajas delimitadoras con puntuaciones de confianza.
- Inferencia a resolución de 640 px, adecuada para imágenes de vigilancia y fotografía ambiental.
- Integración directa con la librería `ultralytics` mediante `YOLO(...).predict(...)`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión generalista, audio ni otras capacidades fuera de la detección de objetos.

## Casos de uso

- Monitorización de basura flotante en canales y ríos: el modelo permite procesar imágenes captadas por cámaras fijas o drones y generar alertas cuando la confianza de detección supera un umbral configurable, facilitando la planificación de limpiezas.
- Investigación en contaminación de aguas dulces: sirve como baseline reproducible para comparar métodos de detección de basura flotante sobre el dataset TUD-GV, con métricas declaradas de mAP@50 de 98,9 % y mAP@50-95 de 81,7 %.
- Sistemas de vigilancia ambiental con drones: al ser un modelo YOLO de una etapa, su coste computacional es bajo y puede ejecutarse a bordo de plataformas con GPU moderada para detectar residuos en tiempo casi real.
- Automatización de inventarios de residuos: combinando la detección con un conteo por fotograma o por transecto, se pueden estimar densidades de basura flotante en campañas de muestreo.
- Integración en pipelines de visión por computador con Ultralytics: el formato `.pt` y la API de la librería permiten incorporar el modelo en scripts de entrenamiento, validación o exportación a otros formatos compatibles.
- Prototipado de sistemas de limpieza automatizada: el modelo puede actuar como módulo de percepción en un vehículo acuático no tripulado que necesite localizar residuos antes de aproximarse a ellos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el revisor):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.98892 |
| box mAP@50-95 | 0.81684 |
| Precision (clase litter) | 98,1 % |
| Recall (clase litter) | 97,2 % |
| AP@50 (clase litter) | 98,9 % |

No se han publicado en la información disponible resultados de benchmarks frente a otros modelos en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo YOLO de tamaño "s" a 640 px, la inferencia suele requerir del orden de 1-2 GB de VRAM, aunque el dato exacto no está confirmado.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizó en una única GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño del modelo (variante "s"), es previsible que quepa en GPUs de consumo tipo RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: la librería `ultralytics` (formato `.pt`); no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos sobre el mismo dataset o tarea. Como referencia estructural, el modelo pertenece a la familia YOLO26 de Ultralytics, pero no se han aportado datos de otros detectores (por ejemplo, variantes YOLOv8, YOLO11 u otros modelos de detección de basura flotante) que permitan una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tud-gv-floating-litter-yolo26s-640-v1 | no disponible | no aplica (visión) | mAP@50 98,9 %; mAP@50-95 81,7 % (dataset TUD-GV) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con una única clase (`litter`) sobre imágenes de canales de agua dulce; es previsible que su rendimiento caiga fuera de ese dominio (aguas saladas, condiciones de iluminación extremas, otros tipos de residuos).
- Riesgo de alucinación: como todo detector, puede producir falsos positivos y falsos negativos; las métricas declaradas (precisión 98,1 %, recall 97,2 %) corresponden al conjunto de validación del autor y no están verificadas externamente.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; la limitación relevante es la resolución de entrada fija de 640 px y la ausencia de datos sobre el número de imágenes de entrenamiento y validación.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 debido a que se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset.
- Caveats para producción: no hay resultados de benchmarks frente a alternativas, no se especifican requisitos de hardware ni latencias, y el modelo tiene un uso muy limitado (14 descargas, 0 likes), por lo que conviene validarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tud-gv-floating-litter-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/tud-gv-floating-litter-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.13730228
- Paper asociado: https://doi.org/10.1016/j.watres.2024.122405
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/tatli-suda-yuzen-atik-tespiti-tud-gv-alt-kume-yolo26s
