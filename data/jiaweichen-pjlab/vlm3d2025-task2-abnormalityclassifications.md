# jiaweichen-pjlab/VLM3D2025-Task2-AbnormalityClassifications

## Resumen

VLM3D2025-Task2-AbnormalityClassifications (denominado CT_CLS8 en la documentación del autor) es un sistema de clasificación de anomalías en volúmenes de tomografía computarizada (TC) desarrollado por el equipo Medical Image Insights para la pista de Multi-Abnormality Classification del reto VLM3D@MICCAI 2025. No se trata de un modelo de lenguaje: es un pipeline de clasificación de imagen médica 3D que combina segmentación anatómica con un ensemble de tres clasificadores de región de interés (ROI) entrenados sobre el dataset CT-RATE.

El sistema obtiene el puesto número 3 en la clasificación oficial del reto. Su funcionamiento consiste en ejecutar TotalSegmentator sobre el volumen de TC, recortar siete ROIs anatómicas, aplicar tres checkpoints clasificadores con sus máscaras de clase y promediar las salidas sigmoideas. El repositorio ocupa 3,1 GB e incluye el checkpoint de TotalSegmentator necesario para la inferencia.

Es relevante para investigadores en imagen médica que necesiten un baseline reproducible y con resultados publicados en un benchmark de clasificación multietiqueta de TC torácico/abdominal, aunque su licencia CC BY-NC 4.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de segmentación (TotalSegmentator) + ensemble de 3 clasificadores de ROI con cabezas de clasificación y máscaras de clase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin salida textual) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | checkpoints PyTorch (.ckpt); segmentador en formato nnU-Net/TotalSegmentator |
| Tamano del repositorio | 3,1 GB |
| Dataset de entrenamiento | CT-RATE (ibrahimhamamci/CT-RATE) |
| Tarea | Clasificación multietiqueta de anomalías en TC |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres checkpoints (`epoch=263-crop_resume`, `epoch=371-crop_cls_head` y `epoch=92-crop_cls_head-f`) que operan sobre recortes de siete ROIs anatómicas. La inferencia encadena primero TotalSegmentator (versión v2.0.1, dataset 665) para localizar las regiones, recorta cada ROI, aplica cada clasificador con su máscara de clase correspondiente y promedia las probabilidades sigmoideas de los tres modelos para producir la predicción final multietiqueta.

El entrenamiento se realizó sobre el dataset CT-RATE, un corpus multimodal de TC 3D con informes asociados. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino específicas más allá de las indicadas en los nombres de checkpoint (crop, resume, cls_head). No se documentan innovaciones como decodificación especulativa ni atención lineal, dado que no es un modelo generativo de texto.

## Capacidades

- Clasificación multietiqueta de anomalías en volúmenes de TC 3D.
- Segmentación anatómica previa mediante TotalSegmentator para localizar siete ROIs.
- Ensemble de tres clasificadores con promediado de salidas sigmoideas.
- Procesamiento de volúmenes CT-RATE en formato compatible con el pipeline oficial.
- Soporte de inferencia por lotes sobre el conjunto `valid_fixed` de CT-RATE.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión 2D genérica ni procesamiento de audio.

## Casos de uso

- Investigación en clasificación de anomalías torácicas: sirve como baseline reproducible para comparar nuevos métodos sobre CT-RATE, ya que el pipeline y los checkpoints están publicados y el resultado local (Macro F1 0.6129) es verificable.
- Evaluación comparativa en retos MICCAI: útil para equipos que participen en ediciones futuras del reto VLM3D o en benchmarks similares y necesiten una referencia con ranking oficial (puesto 3).
- Prototipado de sistemas de triaje radiológico: el ensemble puede integrarse en un flujo de prelectura que marque volúmenes con posibles anomalías para revisión prioritaria por radiólogos, siempre en contexto de investigación no comercial.
- Generación de etiquetas débiles para curación de datasets: las predicciones multietiqueta pueden usarse para preanotar volúmenes de TC y acelerar la revisión manual en proyectos de anotación.
- Estudio de ensembles en imagen médica 3D: permite analizar el efecto del promediado de tres checkpoints y de las máscaras de clase sobre el rendimiento final.
- Desarrollo de pipelines de segmentación + clasificación: el código de inferencia en `code/classification/inference/` sirve de plantilla para encadenar TotalSegmentator con clasificadores posteriores en otras tareas anatómicas.

## Benchmarks y rendimiento

Evaluación local sobre CT-RATE `valid_fixed` (3.039 volúmenes de TC), según la model card:

| Metrica | Valor |
|---|---:|
| Macro F1 | 0.6129 |
| Micro F1 | 0.6363 |
| Macro precision | 0.5774 |
| Macro recall | 0.6578 |

Ranking oficial del reto VLM3D 2025 (CT Abnormality Classification): puesto 3. No se han publicado en la información disponible resultados comparativos con otros modelos en la tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 3,1 GB, lo que sugiere que el conjunto de pesos cabe en GPUs de consumo, pero el procesamiento de volúmenes TC 3D y la ejecución de TotalSegmentator elevan los requisitos de memoria.
- GPU recomendadas: no especificadas por el autor; por el tipo de carga (segmentación 3D + clasificación) se recomienda al menos una GPU con 16-24 GB de VRAM, aunque no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos es reducido, pero la segmentación 3D de volúmenes completos puede requerir más memoria de la disponible en GPUs de gama media.
- Opciones de despliegue: inferencia mediante el código oficial en `code/classification/inference/` con PyTorch y nnU-Net/TotalSegmentator; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (clasificación de anomalías en TC 3D sobre CT-RATE) con parámetros, contexto o licencia verificables. La model card únicamente referencia el modelo hermano del mismo equipo para generación de informes (VLM3D2025-Task1-ReportGeneration), que resuelve una tarea distinta.

| Modelo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|
| VLM3D2025-Task2-AbnormalityClassifications | Clasificación de anomalías en TC | CC BY-NC 4.0 | Hugging Face |
| VLM3D2025-Task1-ReportGeneration | Generación de informes | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización; TotalSegmentator y dependencias upstream conservan sus propias licencias, que deben revisarse por separado.
- Los resultados publicados (Macro F1 0.6129) son de evaluación local sobre `valid_fixed`, no de un conjunto de test independiente; pueden no generalizar a otras cohortes.
- El sistema depende de la calidad de la segmentación de TotalSegmentator; errores en la localización de ROIs degradan la clasificación posterior.
- No se incluyen imágenes, informes, identificadores de pacientes ni CSVs de etiquetas de CT-RATE en el repositorio; es necesario obtener el dataset por separado y cumplir sus términos.
- No es un modelo de propósito general: solo clasifica anomalías en TC dentro del esquema de etiquetas de CT-RATE.
- No se documentan sesgos demográficos ni análisis de subgrupos; en imagen médica esto es un riesgo relevante para cualquier uso clínico.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación multietiqueta.
- No apto para uso clínico directo sin validación externa, regulatoria y supervisión médica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task2-AbnormalityClassifications
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Código: https://github.com/yinghemedical/VLM3D-2025
- Leaderboard oficial del reto: https://research.forithmus.com/challenges/ct-abnormality-classification#leaderboard
- Modelo hermano (generación de informes): https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task1-ReportGeneration
