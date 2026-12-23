# berkimren/ytu-crackis-masonry-crack-yolo26s-seg-640-v1

## Resumen

El modelo `ytu-crackis-masonry-crack-yolo26s-seg-640-v1` es un detector y segmentador de instancias basado en Ultralytics YOLO26S-SEG, entrenado específicamente para identificar grietas en muros de mampostería histórica. Lo publica el usuario de Hugging Face `berkimren` como línea base (baseline) para el dataset YTU-CrackIS, desarrollado en la Universidad Técnica de Yıldız (YTU) con imágenes de los muros de la iglesia de San Teodoro en Capadocia.

Se entrenó a partir de pesos preentrenados en COCO, a una resolución de 640 píxeles y durante hasta 100 épocas en una única GPU, sobre 2.373 parches de 640x640 extraídos de fotografías UAV y de mano. El modelo resuelve una tarea de segmentación de instancias con una única clase (`crack`) y está orientado a monitorización de salud estructural y patrimonio cultural.

Su relevancia radica en que proporciona una referencia reproducible y abierta para segmentación de grietas en mampostería histórica, con métricas publicadas y un dataset asociado bajo licencia CC BY 4.0. No obstante, sus métricas son moderadas (mAP@50 de caja del 57,3 %) y la licencia AGPL-3.0 impuesta por Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector de instancias con rama de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; sin etiquetas de texto) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `best.pt` (formato Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa que produce simultáneamente cajas delimitadoras y máscaras por instancia. Se partió de pesos preentrenados en COCO y se afinó a 640 píxeles de resolución durante hasta 100 épocas en una sola GPU, en la plataforma EVREN.

El conjunto de entrenamiento es el dataset `berkimren/ytu-crackis-masonry-crack-yoloseg`, compuesto por 2.373 parches de 640x640 recortados de fotografías de alta resolución tomadas con UAV y cámara de mano de los muros de la iglesia de San Teodoro (Capadocia), con 3.124 polígonos de grieta anotados. La partición original se mantiene: 1.904 parches de entrenamiento y 469 de validación, sin conjunto de test. Una advertencia importante es que los parches proceden de las mismas fotografías grandes, por lo que parches vecinos comparten texturas similares, lo que puede inflar las métricas de validación respecto a una evaluación sobre imágenes independientes.

## Capacidades

- Segmentación de instancias de grietas en imágenes de muros de mampostería, con una única clase (`crack`).
- Detección de cajas delimitadoras y máscaras por instancia para cada grieta.
- Inferencia sobre imágenes a 640 píxeles mediante la API de Ultralytics (`YOLO.predict`).
- Integración directa con el ecosistema Ultralytics para entrenamiento, validación y exportación.
- No dispone de capacidades de generación de texto, razonamiento, código, visión general, tool calling ni agentes.
- No es multilingüe ni maneja entradas de texto.

## Casos de uso

- Inspección de patrimonio arquitectónico: análisis automatizado de fotografías de muros históricos para localizar y cuantificar grietas, útil en campañas de monitorización de iglesias y edificios protegidos como la iglesia de San Teodoro en Capadocia.
- Monitorización de salud estructural con drones: procesado de ortomosaicos o parches UAV de 640x640 para generar mapas de grietas sobre fachadas y muros de mampostería.
- Priorización de intervenciones de restauración: las máscaras segmentadas permiten medir la longitud y el área aproximada de las grietas para ordenar actuaciones de reparación.
- Línea base de investigación: referencia reproducible para comparar nuevos modelos de segmentación de grietas sobre el dataset YTU-CrackIS, dado que el autor publica métricas de caja y máscara.
- Etiquetado asistido (pre-anotación): generar máscaras preliminares que un anotador humano revise, acelerando la creación de nuevos datasets de grietas.
- Seguimiento temporal de daños: comparar segmentaciones de la misma zona en distintas fechas para detectar el crecimiento de grietas existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 57,3 % | 44,2 % |
| mAP@50-95 | 28,6 % | 12,5 % |
| Precision | 61,0 % | 54,9 % |
| Recall | 56,2 % | 48,4 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| crack | 57,4 % | 61,0 % | 56,7 % |

El model-index oficial solo registra las métricas de caja (mAP50 = 0,57319 y mAP50-95 = 0,2865). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo YOLO de tamaño S a 640 px suele requerir menos de 2 GB en FP16, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería Ultralytics (PyTorch); exportación a otros formatos (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, este modelo pertenece a la familia Ultralytics YOLO26-SEG y puede compararse con otros modelos de segmentación de grietas, pero no hay datos en la información suministrada para construir una comparativa con cifras.

## Limitaciones y advertencias

- Métricas moderadas: mAP@50-95 de máscara del 12,5 %, lo que indica una localización de contornos poco precisa.
- Fuga potencial entre particiones: los parches de entrenamiento y validación proceden de las mismas fotografías grandes, por lo que las métricas pueden sobreestimar el rendimiento real sobre imágenes nuevas.
- Sin conjunto de test independiente: solo hay particiones de entrenamiento y validación.
- Entrenado para una única clase (`crack`) y para un dominio muy concreto (mampostería histórica de Capadocia); la generalización a otros materiales, condiciones de iluminación o tipos de grieta no está garantizada.
- Licencia AGPL-3.0 en los pesos: el uso comercial exige una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y requieren citar a los autores del dataset (Kilic y Bakirman, 2026).
- Riesgo de falsos positivos y negativos en texturas de mampostería similares a grietas; precisión y recall en torno al 55-61 %.
- No se documentan sesgos específicos ni comportamiento multilingüe (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/ytu-crackis-masonry-crack-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/ytu-crackis-masonry-crack-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.19051849
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/tarihi-yigma-duvarda-catlak-bolutleme-ytu-cra-yolo26s-seg
