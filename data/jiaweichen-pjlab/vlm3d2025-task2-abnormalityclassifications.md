# jiaweichen-pjlab/VLM3D2025-Task2-AbnormalityClassifications

## Resumen

VLM3D2025-Task2-AbnormalityClassifications (denominado CT_CLS8 en la documentación del autor) es un ensemble de tres checkpoints de clasificación de anomalías en TC de tórax 3D, presentado por el equipo Medical Image Insights junto con la Universidad Jiaotong de Shanghái, la Universidad Jiaotong de Xi'an y la Universidad de Tsinghua al track VLM3D@MICCAI 2025, tarea 2 (clasificación multi-anomalía). El modelo ocupa el puesto número 3 de la clasificación oficial del reto.

El pipeline no es un modelo único de extremo a extremo: ejecuta TotalSegmentator para segmentar la anatomía, recorta siete regiones de interés (ROI) y aplica tres clasificadores específicos por ROI con sus máscaras de clase, promediando las salidas sigmoideas de los tres checkpoints. Está entrenado y evaluado sobre el conjunto CT-RATE, un corpus de TC torácicos con informes radiológicos asociados.

Su relevancia radica en que proporciona una línea base reproducible y con pesos abiertos para clasificación multi-etiqueta de hallazgos torácicos en volúmenes 3D, un problema donde la mayoría de los modelos públicos se limitan a imagen 2D o a texto. La licencia CC BY-NC 4.0 restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 clasificadores por ROI sobre segmentación anatómica previa (TotalSegmentator); arquitectura de red concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imagen) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | checkpoints PyTorch (`.ckpt`); incluye checkpoint de TotalSegmentator en `total_segmentator/Dataset665_Totalsegmentator_v201_Anatomy/` |
| Tamano del repositorio | 3,1 GB |
| Tarea (pipeline) | image-classification |
| Dataset de entrenamiento/evaluación | CT-RATE (`ibrahimhamamci/CT-RATE`) |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres checkpoints denominados `epoch=263-crop_resume-val_F1=0.00.ckpt`, `epoch=371-crop_cls_head-val_F1=0.00.ckpt` y `epoch=92-crop_cls_head-f-val_F1=0.00.ckpt`. En inferencia se ejecuta primero TotalSegmentator sobre el volumen de TC, se recortan siete ROIs anatómicas, se aplican los tres clasificadores de ROI con sus máscaras de clase correspondientes y se promedian las salidas sigmoideas para obtener la predicción multi-etiqueta final.

El entrenamiento y la evaluación utilizan el dataset CT-RATE. La model card no detalla el número de tokens, la composición exacta del dataset, el esquema de aumentación de datos ni si se empleó algún tipo de ajuste fino supervisado o refuerzo. El contexto metodológico del trabajo asociado (arXiv:2612.21761, "Diagnose Before Reporting: Anatomy-Guided Diagnostic Priors for 3D Chest CT Report Generation") sugiere que los clasificadores de anomalías actúan como priors diagnósticos guiados por anatomía para la generación de informes, pero los detalles de esa integración no están disponibles en la información proporcionada.

## Capacidades

- Clasificación multi-etiqueta de anomalías en volúmenes de TC de tórax 3D.
- Segmentación anatómica previa mediante TotalSegmentator para localizar siete ROIs.
- Predicción por ROI con máscaras de clase específicas y agregación por promedio de sigmoides de tres checkpoints.
- Salida probabilística por clase (sigmoid), apta para umbralización ajustable.
- No es un modelo generativo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni conversación.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ensemble de tres checkpoints para reducir varianza en la predicción.

## Casos de uso

- Triaje automatizado de estudios de TC torácico: el modelo clasifica anomalías multi-etiqueta sobre volúmenes 3D, lo que permite priorizar en una cola de lectura aquellos estudios con mayor probabilidad de hallazgos relevantes.
- Segunda lectura en radiología: al producir probabilidades por clase, puede señalizar hallazgos que el radiólogo podría pasar por alto, siempre como apoyo y no como diagnóstico autónomo.
- Generación de informes asistida: los priors diagnósticos del clasificador pueden alimentar un modelo de generación de informes (el trabajo asociado incluye la tarea 1 de generación de informes) para condicionar el texto a los hallazgos detectados.
- Investigación en imagen médica 3D: línea base reproducible con pesos abiertos para comparar métodos de clasificación multi-anomalía sobre CT-RATE.
- Construcción de datasets etiquetados: uso del modelo para pre-etiquetar volúmenes y acelerar la anotación humana en estudios retrospectivos.
- Control de calidad de pipelines de segmentación: al depender de TotalSegmentator, permite detectar volúmenes con segmentaciones anómalas antes de la clasificación.
- Evaluación de robustez de ensembles: los tres checkpoints permiten estudiar la variabilidad entre modelos y el efecto del promediado en F1 macro y micro.

## Benchmarks y rendimiento

Evaluación local sobre CT-RATE `valid_fixed` (3.039 volúmenes de TC):

| Metrica | Valor |
|---|---:|
| Macro F1 | 0,6129 |
| Micro F1 | 0,6363 |
| Macro precision | 0,5774 |
| Macro recall | 0,6578 |

Puesto oficial en el leaderboard del reto: número 3 en VLM3D 2025 CT Abnormality Classification. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,1 GB, lo que da una cota inferior del espacio en disco necesario para pesos y checkpoint de TotalSegmentator.
- GPU recomendadas: no disponibles. La inferencia sobre volúmenes de TC 3D con segmentación previa (TotalSegmentator) y tres clasificadores suele requerir GPU con memoria suficiente para procesar volúmenes completos o parcheados; no se especifica el mínimo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: código de inferencia en `code/classification/inference/` del repositorio GitHub; se debe definir `CT_CLS_CKPT_DIR` apuntando a `ct_cls8/` y configurar `nnUNet_results` hacia el directorio de TotalSegmentator incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio reto VLM3D@MICCAI 2025 tarea 2 define la categoría (clasificación multi-anomalía en TC torácico 3D), y el modelo ocupa el puesto 3 del leaderboard oficial, pero no se detallan los modelos rivales ni sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM3D2025-Task2-AbnormalityClassifications | no disponible | no aplica | Macro F1 0,6129; Micro F1 0,6363 (valid_fixed) | CC BY-NC 4.0 | Pesos en Hugging Face |
| Alternativas del reto VLM3D 2025 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial. TotalSegmentator y las dependencias upstream conservan sus propias licencias, que deben revisarse por separado.
- El repositorio no incluye imágenes de CT-RATE, informes, identificadores de pacientes ni CSVs de etiquetas; el usuario debe obtener CT-RATE por su cuenta y respetar sus términos.
- Los nombres de checkpoint muestran `val_F1=0.00`, lo que sugiere que el F1 registrado durante el entrenamiento no reflejaba la métrica final del reto; conviene validar el rendimiento en el propio conjunto antes de usarlo en producción.
- El rendimiento reportado (Macro F1 0,6129) es una evaluación local sobre `valid_fixed`, no una validación externa; la generalización a otros escáneres, protocolos o poblaciones no está demostrada.
- La clasificación es multi-etiqueta y probabilística: requiere umbralización y no sustituye el juicio de un radiólogo. Riesgo de falsos positivos y falsos negativos en un contexto clínico.
- Dependencia fuerte de TotalSegmentator: errores de segmentación anatómica degradan directamente la clasificación.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgos derivados de la distribución de CT-RATE.

## Enlaces

- Hugging Face: https://huggingface.co/jiaweichen-pjlab/VLM3D2025-Task2-AbnormalityClassifications
- Paper (arXiv): https://arxiv.org/abs/2612.21761
- Repositorio de código: https://github.com/yinghemedical/VLM3D-2025
- Pesos de la tarea 1 (generación de informes): https://huggingface.co/yinghemedical/VLM3D2025-Task1-ReportGeneration
- Leaderboard oficial del reto: https://research.forithmus.com/challenges/ct-abnormality-classification#leaderboard
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
