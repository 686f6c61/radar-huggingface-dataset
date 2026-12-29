# berkimren/pestnu-yellow-sticky-traps-yolo11s-640-v1

## Resumen

pestnu-yellow-sticky-traps-yolo11s-640-v1 es un detector de objetos basado en Ultralytics YOLO11S, publicado por el usuario berkimren, entrenado para localizar pulgones (aphid) y mosca blanca (whitefly) sobre trampas cromáticas adhesivas amarillas. El modelo resuelve una tarea concreta de agricultura de precisión: automatizar el conteo y la monitorización de plagas a partir de fotografías de trampas, sustituyendo la inspección visual manual. El autor lo presenta explícitamente como una línea base, no como un detector terminado, dado que sus métricas son bajas.

Técnicamente se trata de un YOLO11 de escala "s" (small), entrenado a 640 px durante hasta 100 épocas a partir de pesos preentrenados en COCO, sobre un único GPU. El conjunto de datos empleado contiene 225 fotografías de 3840x2160 px con 5.850 cajas etiquetadas por una entomóloga experimentada, repartidas en dos clases: aphid (3.449 cajas) y whitefly (2.401 cajas). El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero clara: proporciona un punto de partida reproducible para pipelines de visión artificial en invernadero y campo, con licencia AGPL-3.0 derivada del uso de Ultralytics YOLO, lo que condiciona su uso comercial. Los resultados publicados (mAP@50 de 0.37475) indican que el modelo requiere fine-tuning adicional o entrenamiento a mayor resolución para ser útil en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics YOLO11, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo de Ultralytics en PyTorch; exportaciones a otros formatos no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), archivo best.pt; librería ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11S de una etapa, con backbone y cabeza de detección propias de la familia YOLO11 de Ultralytics. Se inició el entrenamiento desde pesos preentrenados en COCO y se ajustó a la tarea durante hasta 100 épocas en un único GPU, con imágenes de entrada de 640 px. No se documentan innovaciones técnicas adicionales, mecanismos de atención específicos ni estrategias de aumento de datos.

Los datos de entrenamiento proceden del dataset berkimren/pestnu-yellow-sticky-traps-yolo (licencia CC BY 4.0, DOI 10.5281/zenodo.7139220), compuesto por 225 fotografías de 3840x2160 px con 5.850 cajas: 3.449 de aphid y 2.401 de whitefly. El split original train/val se sustituyó por un reparto sobre bloques de fotografías consecutivas (160 / 33 / 32). El autor advierte de que no se dispone de identificadores de trampa, por lo que una misma trampa puede aparecer en varios splits, y de que el texto fuente menciona 5.904 instancias frente a las 5.850 de los ficheros de etiquetas. Dado el reducido tamaño de los insectos, se recomienda entrenar a alta resolución. El entrenamiento se ejecutó en la plataforma EVREN.

## Capacidades

- Detección de objetos en imágenes de trampas adhesivas amarillas, con dos clases: aphid y whitefly.
- Inferencia mediante la librería Ultralytics, cargando best.pt y ejecutando model.predict con imgsz=640.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase (formato estándar de Ultralytics).
- Procesamiento de fotografías de alta resolución de origen (3840x2160 px), aunque la inferencia por defecto redimensiona a 640 px.
- No soporta generación de texto, razonamiento, código, matemáticas ni capacidades multilingües, por ser un modelo puramente de visión.
- No documenta tool calling, function calling ni uso como agente.
- No dispone de capacidades de audio o de modo de razonamiento extendido.

## Casos de uso

- Monitorización de plagas en invernadero: el modelo detecta y cuenta pulgones y moscas blancas en fotografías de trampas adhesivas capturadas periódicamente, permitiendo estimar la evolución de la población sin inspección manual.
- Agricultura de precisión con cámaras fijas: integración de la inferencia Ultralytics en un pipeline que procese imágenes programadas de trampas instaladas en campo y dispare alertas cuando el conteo supere umbrales.
- Línea base para investigación entomológica: el modelo sirve como referencia reproducible para comparar arquitecturas y técnicas de entrenamiento posteriores sobre el mismo dataset (DOI 10.5281/zenodo.7139220).
- Prototipado de sistemas de conteo automático: con 5.850 cajas etiquetadas y un pipeline Ultralytics, permite validar rápidamente la viabilidad de un sistema de conteo en un entorno nuevo.
- Generación de conjuntos de pseudoetiquetas para reentrenamiento: las detecciones con alta confianza pueden usarse para ampliar el dataset, aunque las métricas actuales aconsejan revisión humana.
- Educación y demostraciones de visión artificial aplicada: el modelo permite mostrar un caso real de detección de objetos en un dominio agrícola con dos clases y licencia AGPL-3.0.
- Fine-tuning sobre cultivos o trampas concretas: al partir de pesos COCO, es un punto de inicio razonable para reentrenar a 640 px o superior sobre datasets propios, siempre que la licencia lo permita.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica | Valor |
|---|---|
| mAP@50 | 0.37475 (37.5%) |
| mAP@50-95 | 0.11164 (11.2%) |
| Precisión | 48.5% |
| Recall | 44.8% |

Resultados por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| whitefly | 41.1% | 52.1% | 45.6% |
| aphid | 38.7% | 48.7% | 44.5% |

Dataset de evaluación: Aphid and whitefly detection on yellow sticky traps (PestNu, 2 classes), tipo berkimren/pestnu-yellow-sticky-traps-yolo.

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; por la escala YOLO11S y la entrada de 640 px, el consumo esperado es reducido, pero no se aporta cifra.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en un único GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; la escala "s" de YOLO11 sugiere que cabe en GPU de consumo habituales, pero no hay datos que lo verifiquen en la información disponible.
- Opciones de despliegue: librería Ultralytics mediante model.predict; no se documentan exportaciones a motores alternativos (ONNX, TensorRT, OpenVINO) ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pestnu-yellow-sticky-traps-yolo11s-640-v1 | YOLO11S | no disponible | no aplica | mAP@50 0.37475; mAP@50-95 0.11164 | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| YOLO11S preentrenado en COCO (Ultralytics) | YOLO11S | no disponible | no aplica | orientado a 80 clases genéricas, no evaluado en este dataset | AGPL-3.0 / enterprise | Ultralytics |
| Detectores específicos de plagas en trampas adhesivas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de otros modelos evaluados sobre el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Métricas bajas: el propio autor advierte de que el modelo debe tratarse como línea base y no como detector acabado; mAP@50 de 0.37475 y mAP@50-95 de 0.11164 implican un número elevado de detecciones fallidas y falsas.
- Riesgo de alucinación visual: con precision y recall por debajo del 50%, son esperables falsos positivos y falsos negativos en escenarios reales, especialmente con insectos pequeños.
- Limitación de resolución: el entrenamiento e inferencia por defecto a 640 px sobre fotografías originales de 3840x2160 px reduce el tamaño aparente de los insectos; el propio autor recomienda alta resolución.
- Sesgo del dataset: 225 fotografías y 5.850 cajas son un conjunto pequeño; no se garantiza generalización a otras trampas, cultivos, iluminaciones o especies.
- Fuga potencial de datos: el split se hizo por bloques de fotografías consecutivas y una misma trampa puede aparecer en varios splits, lo que podría inflar ligeramente las métricas.
- Discrepancia en el conteo: el texto fuente menciona 5.904 instancias frente a las 5.850 cajas en los ficheros de etiquetas.
- Licencia AGPL-3.0: los pesos derivan de Ultralytics YOLO, por lo que el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos con licencia CC BY 4.0: es obligatorio citar a los autores (Giakoumoglou, Pechlivani, Katsoulas y Tzovaras, 2022, DOI 10.5281/zenodo.7139220).
- Sin idiomas ni texto: el modelo no ofrece capacidades lingüísticas, de razonamiento o de tool calling.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/pestnu-yellow-sticky-traps-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/pestnu-yellow-sticky-traps-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.7139220
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sari-yapiskan-tuzakta-yaprak-biti-ve-beyazsin-yolo11s
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
