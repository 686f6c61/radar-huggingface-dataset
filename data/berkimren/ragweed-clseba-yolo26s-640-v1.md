# berkimren/ragweed-clseba-yolo26s-640-v1

## Resumen

ragweed-clseba-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, especializado en la detección de ambrosía común (Ambrosia artemisiifolia), una planta invasora, en imágenes de campo de Chile central. El modelo se entrenó a partir de pesos preentrenados en COCO durante 100 épocas a una resolución de 640 píxeles sobre una única GPU, con una sola clase objetivo (AMBEL).

Se trata de un modelo de visión por computador de propósito específico, orientado a agricultura de precisión y gestión de especies invasoras. Su relevancia radica en que ofrece métricas de validación sólidas (mAP@50 de 91,3 % y mAP@50-95 de 73,4 %) sobre un conjunto de datos público con licencia CC BY 4.0, lo que facilita su reproducibilidad y su uso como línea base en tareas de detección de malas hierbas.

El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta. La arquitectura concreta de YOLO26S (número de parámetros, capas, etc.) no está detallada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26S de Ultralytics, una arquitectura de detección en una sola etapa. Se inicializó desde pesos preentrenados en COCO y se ajustó durante 100 épocas con imágenes de 640 píxeles, empleando una única GPU. No se especifican en la información disponible detalles sobre la composición exacta del dataset de preentrenamiento ni sobre técnicas de aumento de datos, función de pérdida o hiperparámetros de entrenamiento.

El conjunto de entrenamiento es el subconjunto CL_Seba del dataset "Ragweed (Ambrosia artemisiifolia) image datasets from central Chile for YOLO detection", con licencia CC BY 4.0 y DOI 10.5281/zenodo.23082720. La partición de origen consta de 1.450 imágenes de entrenamiento, 411 de validación y 204 de prueba, con 17.182 cajas anotadas y una única clase (AMBEL). El entrenamiento se realizó en la plataforma EVREN con la versión 1.0 del dataset "Ragweed (Ambrosia) Yabani Ot Tespiti - Şili CL_Seba (1 Sınıf, CC BY 4.0)".

## Capacidades

- Detección de objetos en imágenes: localización y clasificación de instancias de ambrosía común (clase AMBEL) mediante cajas delimitadoras.
- Inferencia sobre imágenes de campo a resolución de 640 píxeles.
- Integración con la librería Ultralytics YOLO para predicción, visualización y despliegue.
- Salida de cajas con puntuaciones de confianza (formato estándar de Ultralytics).
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multimodales más allá de la visión.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no aplica (modelo exclusivamente visual).

## Casos de uso

- Monitorización de campos agrícolas: el modelo puede procesar imágenes capturadas por drones o cámaras de campo para detectar focos de ambrosía común y generar mapas de infestación que guíen el tratamiento localizado.
- Agricultura de precisión con pulverización selectiva: al localizar las cajas de ambrosía con precisión del 94,4 %, puede integrarse en sistemas de aplicación variable de herbicidas para reducir el consumo químico.
- Sistemas de alerta temprana de especies invasoras: en programas de vigilancia medioambiental, el modelo permite revisar automáticamente lotes de imágenes de campo y priorizar las zonas con detecciones para inspección humana.
- Investigación agronómica: como línea base reproducible (con dataset y métricas públicas) para comparar nuevos detectores o estrategias de aumento de datos en la tarea de detección de malas hierbas.
- Automatización de inventarios de flora invasora: integrado en pipelines de procesamiento por lotes con Ultralytics, permite contar y georreferenciar detecciones en grandes volúmenes de imágenes.
- Robótica agrícola: el modelo puede embeberse en plataformas móviles (robots o vehículos) que necesiten identificar ambrosía en tiempo real a 640 px, siempre que se valide el rendimiento en el hardware objetivo.
- Control de calidad en herbarios o imágenes de campo: como filtro previo para clasificar imágenes que contienen ambrosía antes de un análisis más detallado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,91254 (91,3 %) |
| box mAP@50-95 | 0,73387 (73,4 %) |
| Precision | 94,4 % |
| Recall | 84,7 % |
| F1 | 89,3 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| AMBEL | 91,2 % | 94,4 % | 84,8 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un YOLO26S a 640 px, es previsible que quepa en GPU de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado explícitamente; por el tamaño de la arquitectura YOLO26S es plausible, pero no hay datos en la ficha.
- Opciones de despliegue: librería Ultralytics (YOLO) mediante `best.pt`; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el propio autor lo describe como una línea base YOLO26S preentrenada en COCO y ajustada al dataset CL_Seba, pero no se ofrecen métricas de otros detectores para comparar.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ragweed-clseba-yolo26s-640-v1 | no disponible | 640 px | mAP@50 91,3 %; mAP@50-95 73,4 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset proviene de un único sitio y una única temporada en Chile central; el propio autor advierte que debe revalidarse en otros campos y etapas de crecimiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en condiciones de iluminación, fondo o etapas fenológicas distintas a las del entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada es una imagen a 640 px y no se documenta el comportamiento con resoluciones muy distintas.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0). El uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveats para producción: las métricas del model-index están marcadas como no verificadas; el modelo tiene una sola clase y no se ha evaluado en dominios distintos al de entrenamiento. Se recomienda validación local antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/ragweed-clseba-yolo26s-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.23082720
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ragweed-clseba-yolo26s-640-v1
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
