# berkimren/cytonuke-he-nucleus-cell-yolo11s-seg-640-v1

## Resumen

CytoNuke HE nucleus-cell YOLO11S-SEG 640 v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado para delimitar núcleos y células completas en secciones histológicas de cáncer de cabeza y cuello teñidas con hematoxilina y eosina (H&E). Lo publica el usuario berkimren en Hugging Face como línea base reproducible del conjunto de datos CytoNuke, con dos clases (nucleus y cell) y resolución de entrada de 640 px.

El modelo parte de pesos preentrenados en COCO y se afina hasta 100 épocas sobre 83 parches de 256x256 px con 6.598 polígonos (3.991 de núcleo y 2.607 de célula), divididos por paciente en 13 casos (56/14/13 con semilla 42). Su relevancia práctica radica en que ofrece una referencia abierta y ligera para tareas de patología computacional donde la segmentación de células completas en H&E sigue siendo un cuello de botella, y en que documenta explícitamente sus métricas de validación, tanto de caja como de máscara.

Al ser un modelo YOLO11S de la familia Ultralytics, su huella de parámetros es reducida y su despliegue es sencillo con la librería ultralytics o mediante exportación a formatos como ONNX o TensorRT. La licencia AGPL-3.0 de los pesos condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, detección y segmentación de instancias en una etapa) |
| Parametros totales | no disponible (variante S de YOLO11-SEG) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, exportable a ONNX/TensorRT según Ultralytics) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), archivo best.pt |

## Arquitectura y entrenamiento

Se trata de un detector-segmentador de una etapa de la familia YOLO11 en su variante pequeña (S) con cabeza de segmentación de instancias. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta con la librería Ultralytics a 640 px durante hasta 100 épocas en una sola GPU. La salida son máscaras de instancia por polígono para dos clases: núcleo (nucleus) y célula completa (cell).

Los datos provienen del conjunto CytoNuke (DOI 10.5281/zenodo.15310323, CC BY 4.0), compuesto por 83 parches de 256x256 px con 6.598 polígonos. Como el conjunto original no trae partición, el autor realizó una división por paciente sobre 13 casos con semilla 42, resultando en 56/14/13 parches para entrenamiento, validación y prueba. Los polígonos en formato COCO se convirtieron a formato YOLO y, en 19 máscaras con múltiples partes, se conservó la parte mayor. El entrenamiento se realizó en la plataforma EVREN. No se documenta uso de RLHF, DPO ni técnicas de alineación, al no ser un modelo de lenguaje.

## Capacidades

- Segmentación de instancias de núcleos y células completas en imágenes histológicas H&E.
- Detección con cajas delimitadoras asociadas a cada instancia segmentada.
- Clasificación en dos clases: nucleus y cell.
- Procesamiento de imágenes a resolución de 640 px (redimensionado interno).
- Inferencia por lotes mediante la API de Ultralytics (`model.predict`).
- Exportación a formatos de despliegue compatibles con Ultralytics (ONNX, TensorRT, entre otros) según la documentación de la librería.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Cuantificación de densidad celular en biopsias H&E: el modelo segmenta núcleos y células para contar instancias por área y estimar índices de cellularidad en estudios de patología.
- Análisis de morfología nuclear: las máscaras de la clase nucleus permiten medir área, perímetro y relaciones núcleo-citoplasma, útiles en investigación oncológica.
- Preprocesado para pipelines de patología digital: generar máscaras de instancia como entrada a modelos posteriores de clasificación de tejido o de detección de mitosis.
- Herramienta de anotación asistida: usar las predicciones como propuesta inicial para que patólogos revisen y corrijan, reduciendo el tiempo de etiquetado.
- Línea base en experimentos de segmentación: al ser un YOLO11S con métricas publicadas, sirve como referencia para comparar arquitecturas o estrategias de aumento de datos en el mismo conjunto CytoNuke.
- Despliegue en entornos con recursos limitados: su tamaño reducido (variante S) permite ejecutar inferencia en GPU de consumo o en CPU mediante exportación ONNX para pruebas y prototipos.
- Control de calidad de tinciones: detectar parches con mala segmentación (por ejemplo, ausencia de núcleos detectables) como señal de artefactos de tinción o enfoque.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de validación de CytoNuke (dos clases):

| Metrica | Caja (Box) | Mascara (Mask) |
|---|---|---|
| mAP@50 | 71,2 % | 46,9 % |
| mAP@50-95 | 37,6 % | 25,6 % |
| Precision | 66,1 % | 50,6 % |
| Recall | 71,7 % | 46,6 % |

Resultados por clase (caja):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nucleus | 81,4 % | 73,0 % | 79,6 % |
| cell | 60,9 % | 59,3 % | 63,6 % |

En el model-index oficial del repositorio solo se registran las métricas de caja: mAP@50 = 0,71191 y mAP@50-95 = 0,37603, marcadas como no verificadas. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tratarse de una variante S de YOLO11-SEG a 640 px, se espera un consumo bajo, del orden de pocos GB en FP16 (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en una sola GPU sin detallar el modelo.
- Compatibilidad con GPU de consumo: previsiblemente sí, en tarjetas con varios GB de VRAM (no confirmado en la documentación).
- Opciones de despliegue: librería `ultralytics` (PyTorch); exportación a ONNX, TensorRT u otros formatos soportados por Ultralytics; integración mediante `huggingface_hub` para descargar `best.pt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cytonuke-he-nucleus-cell-yolo11s-seg-640-v1 | Segmentación de instancias (núcleo y célula, H&E) | no disponible (YOLO11S-SEG) | Imagen 640 px | AGPL-3.0 (pesos) | Hugging Face |
| Modelos de la familia Ultralytics YOLO11-SEG (otras variantes) | Segmentación de instancias genérica | no disponible | Configurable | AGPL-3.0 / Enterprise | Repositorio Ultralytics |
| Otros modelos de segmentación celular en H&E | Segmentación de núcleos o células | no disponible | Variable | Variable | no disponible en la información proporcionada |

No se dispone de datos de comparación con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics según indica el autor.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto CytoNuke y a la fuente de imágenes (CPTAC-HNSCC, TCIA).
- Conjunto de entrenamiento muy pequeño (83 parches, 13 casos): riesgo alto de sobreajuste y de escasa generalización a otras tinciones, escáneres o tejidos.
- División de datos por paciente con solo 14 y 13 parches en validación y prueba: las métricas tienen alta varianza y deben interpretarse con cautela.
- El rendimiento en la clase cell es notablemente inferior al de nucleus (AP@50 de 60,9 % frente a 81,4 %), lo que limita su uso en tareas centradas en límites de célula completa.
- Las métricas de máscara son sensiblemente más bajas que las de caja (mAP@50 de 46,9 % frente a 71,2 %), por lo que la calidad de los contornos es limitada.
- Entrenado exclusivamente para H&E de cáncer de cabeza y cuello; no se ha validado en otros tejidos ni en tinciones inmunohistoquímicas.
- No está destinado a diagnóstico clínico; es una línea base de investigación.
- El modelo no ha sido verificado de forma independiente (métricas marcadas como `verified: false`).
- Riesgo de falsos negativos y positivos en zonas con solapamiento celular denso o artefactos de tinción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cytonuke-he-nucleus-cell-yolo11s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/cytonuke-he-nucleus-cell-yoloseg
- DOI del conjunto CytoNuke: https://doi.org/10.5281/zenodo.15310323
- Fuente de imágenes CPTAC-HNSCC: https://doi.org/10.7937/K9/TCIA.2018.UW45NH81
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/h-e-kesitlerinde-cekirdek-ve-tum-hucre-bolutl-yolo11s-seg
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
