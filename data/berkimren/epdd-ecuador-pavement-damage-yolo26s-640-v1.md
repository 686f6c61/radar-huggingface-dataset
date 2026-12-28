# berkimren/epdd-ecuador-pavement-damage-yolo26s-640-v1

## Resumen

El modelo `epdd-ecuador-pavement-damage-yolo26s-640-v1`, publicado por el usuario berkimren, es un detector de objetos basado en Ultralytics YOLO26S entrenado para identificar daños en el firme de carreteras en siete ciudades de Ecuador. Detecta seis clases: baches (pothole), fisuras transversales, fisuras en malla (alligator crack), fisuras en bloque, fisuras longitudinales y parcheos (patching). Se entrenó a partir de pesos preentrenados en COCO, a resolución de 640 px y durante un máximo de 100 epochs sobre una única GPU.

Se trata de un modelo de línea base (baseline), no de un detector listo para producción: el propio autor advierte que las métricas son bajas (mAP@50 del 15,9 % y mAP@50-95 del 6,1 %). Su interés radica en que aporta un punto de partida reproducible sobre el dataset EPDD (1.276 imágenes de smartphone, 4.503 cajas), útil para investigadores que trabajen en mantenimiento de infraestructura vial y detección de daños con visión por computador. El repositorio de pesos ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de un solo estadio, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (detección de objetos sobre imagen, resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), vía librería Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de un solo estadio especializado en la tarea de *object detection*. Se parte de pesos preentrenados en COCO y se ajusta con la librería Ultralytics a una resolución de entrada de 640 px, con un máximo de 100 epochs y un presupuesto de una sola GPU. El entrenamiento se ejecutó en la plataforma EVREN.

Los datos de entrenamiento provienen del dataset EPDD (Ecuador Pavement Damage Dataset), publicado de forma independiente con DOI 10.5281/zenodo.20454801 y licencia CC BY 4.0. El conjunto contiene 1.276 imágenes de smartphone con 4.503 cajas anotadas, distribuidas en seis clases: pothole (1.425 cajas), longitudinal_crack (1.195), alligator_crack (865), transverse_crack (652), block_crack (261) y patching (105). El autor conservó la partición original de train/val (1.023 / 253, sin conjunto de test) y realizó una limpieza: eliminó 7 imágenes de entrenamiento muy parecidas a una de validación, 6 duplicados, 1 fichero ilegible y 5 PNG de origen incierto, además de recortar las cajas que sobresalían de la imagen. El autor advierte de que fotografías distintas del mismo tramo de carretera pueden seguir apareciendo en ambos splits.

## Capacidades

- Detección de objetos en imágenes de carretera con seis clases de daño: pothole, transverse_crack, alligator_crack, block_crack, longitudinal_crack y patching.
- Inferencia sobre imágenes de entrada a resolución 640 px mediante `model.predict(..., imgsz=640)` de Ultralytics.
- Generación de cajas delimitadoras con clase y, presumiblemente, puntuación de confianza, según la API estándar de Ultralytics (los umbrales concretos no están documentados en la información disponible).
- No se ha documentado soporte de tool calling, capacidades de agente ni razonamiento multi-paso: es un detector de visión, no un modelo de lenguaje.
- No se ha documentado capacidad multilingüe ni multimodal distinta de la visión de entrada.
- No hay modo "thinking" ni etiquetas think asociadas: el modelo no es de razonamiento generativo.

## Casos de uso

- Inventario prefinal de daños en carreteras a partir de fotos de smartphone: el modelo puede asistir en la categorización preliminar de las seis clases de daño sobre las 1.276 imágenes del EPDD, siempre que los resultados se revisen manualmente dado su bajo mAP.
- Preetiquetado (autoetiquetado) para acelerar la anotación de nuevos datasets viales: al ser una línea base entrenada sobre EPDD, sirve para proponer cajas iniciales en imágenes similares que un anotador humano después corrige.
- Línea base de referencia para investigación en detección de daños: los valores mAP@50 = 0,15942 y mAP@50-95 = 0,06099 ofrecen un punto de partida reproducible con el que comparar mejoras astronómicas como augmentation, resolución o cambio de backbone.
- Prototipado de pipelines de mantenimiento vial en entornos académicos o municipales: dada la licencia AGPL-3.0, es adecuado para proyectos de código abierto o investigación, no para integración comercial sin licencia empresarial de Ultralytics.
- Monitorización de firmes en rutas de inspección con cámara embarcada en vehículo: la detección de grietas longitudinales/transversales y baches puede integrarse en un sistema de captura offline, con la advertencia de que la precisión actual (26,7 %) es baja.
- Análisis comparativo por clase: al estar publicadas métricas por clase, el modelo permite estudiar qué clases son más difíciles de detectar (patching con AP@50 = 6,3 %, recall 6,2 %) y priorizar la recolección de más ejemplos.
- Estudios de transferencia geográfica: como el dataset procede de siete ciudades de Ecuador, el modelo puede servir como referencia inicial para evaluar el dominio de aplicación en otras regiones o países.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, no verificados (`verified: false`) sobre el dataset "Pavement damage detection in seven cities of Ecuador (EPDD, 6 classes)".

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,15942 (15,9 %) |
| box mAP@50-95 | 0,06099 (6,1 %) |

Métricas adicionales de validación reportadas en la model card:

| Metrica | Box |
|---|---|
| Precision | 26,7 % |
| Recall | 22,7 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| pothole | 29,5 % | 38,5 % | 36,6 % |
| transverse_crack | 17,8 % | 24,3 % | 26,4 % |
| alligator_crack | 15,5 % | 22,1 % | 23,6 % |
| block_crack | 13,9 % | 26,5 % | 18,5 % |
| longitudinal_crack | 12,5 % | 21,4 % | 23,7 % |
| patching | 6,3 % | 26,5 % | 6,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia arquitectónica, un YOLO de la talla "S" a 640 px suele operar en un rango de 1-4 GB de VRAM en FP16, pero este dato no está confirmado para el modelo concreto.
- GPU recomendadas: no disponibles. El autor indica que el entrenamiento se hizo en una sola GPU y en la plataforma EVREN, sin especificar modelo ni memoria.
- Cabe en GPU de consumo: no disponible como dato confirmado; la familia YOLO26S suele caber en tarjetas de consumo tipo RTX, pero no hay confirmación explícita en la información.
- Opciones de despliegue: Ultralytics (despliegue recomendado en la model card, con `YOLO` + `hf_hub_download`), y presumiblemente exportación a formatos soportados por Ultralytics (ONNX, TensorRT, etc.), aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmark de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A título de referencia estructural, el modelo es comparable, en categoría, a otras variantes de la familia YOLO26 (n, m, l, x) y a modelos YOLO previos (v8, v11) entrenados sobre datasets similares de detección de daños en carretera, pero no hay datos de estos últimos incluidos en la búsqueda.

| Modelo | Parametros | Contexto / entrada | mAP@50 (EPDD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epdd-ecuador-pavement-damage-yolo26s-640-v1 | no disponible | 640 px, imagen | 15,9 % | AGPL-3.0 | Hugging Face (0 descargas) |
| Alternativas YOLO26 (otras tallas) | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| Otros detectores de daños viales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas bajas: mAP@50 de 15,9 %, mAP@50-95 de 6,1 %, precisión 26,7 % y recall 22,7 %. El propio autor pide tratarlo como línea base y no como detector terminado.
- Clase "patching" especialmente débil: AP@50 del 6,3 % y recall del 6,2 %, con solo 105 cajas en el dataset, lo que sugiere un desequilibrio de clases y poco soporte de ejemplo.
- Riesgo de fuga entre splits: el autor advierte que imágenes distintas del mismo tramo de carretera pueden aparecer en train y val, lo que puede inflar ligeramente las métricas reales en campo.
- Sin conjunto de test independiente: no hay evaluación held-out limpia, por lo que el rendimiento en datos nuevos no está medido.
- Sesgo geográfico y de dominio: entrenado sobre imágenes de smartphone de siete ciudades de Ecuador, con cámara, iluminación y condiciones de firme específicas; cabe esperar degradación en otros países o con cámaras distintas.
- Licencia AGPL-3.0 sobre los pesos: cualquier uso comercial requiere licencia Enterprise de Ultralytics; el dataset subyacente es CC BY 4.0 y obliga a citar a Zambrano, L. (2026), doi 10.5281/zenodo.20454801.
- No se documenta el procedimiento de cuantización ni la calibración de umbrales de confianza, lo que dificulta reproducir un punto de operación en producción.
- Riesgo de alucinación en detección: con recall bajo, el modelo tenderá a omitir daños (falsos negativos) más que a confundir clases; debe complementarse con revisión humana en cualquier flujo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/epdd-ecuador-pavement-damage-yolo26s-640-v1
- Dataset EPDD en Hugging Face: https://huggingface.co/datasets/berkimren/epdd-ecuador-pavement-damage-yolo
- DOI del dataset en Zenodo (CC BY 4.0): https://doi.org/10.5281/zenodo.20454801
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yol-kaplamasi-hasari-tespiti-yedi-sehir-epdd-yolo26s
