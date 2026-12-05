# MIC-DKFZ/nnUNet_nih-pancreas-ct

## Resumen

nnU-Net para segmentación de páncreas en TC abdominal con contraste es un modelo de segmentación semántica 3D publicado por MIC-DKFZ (División de Computación Médica Aplicada, DKFZ Heidelberg) dentro del ecosistema nnU-Net. Se distribuye como un repositorio de pesos entrenados sobre el dataset `Dataset062_NIHPancreas`, derivado de la colección Pancreas-CT del NIH Clinical Center alojada en TCIA. El modelo resuelve una única tarea: delimitar el páncreas en volúmenes de tomografía computarizada abdominal, una tarea clásicamente difícil por la variabilidad anatómica del órgano y su bajo contraste frente a tejidos vecinos.

El modelo no es un LLM ni un modelo generativo: es una red neuronal convolucional 3D completamente supervisada, configurada automáticamente por el framework nnU-Net, que fija la arquitectura, el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset. El repositorio ocupa 3,3 GB y contiene los pesos del modelo `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` entrenado con fold_all y test-time mirroring, junto con las predicciones de validación cruzada de los cinco folds y los splits.

Su relevancia es doble: por un lado, ofrece un modelo de referencia reproducible y listo para usar sobre un dataset público clásico (82 TC, licencia CC-BY-3.0); por otro, ejemplifica el flujo de distribución de modelos nnU-Net mediante `nnUNetv2_hub`, que permite cargar y ejecutar el modelo con dos líneas de código. No se dispone de información sobre parámetros totales, longitud de contexto (concepto no aplicable) ni benchmarks externos más allá del Dice de validación cruzada reportado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo U-Net con bloques residuales (nnU-Net ResEnc, `nnUNetResEncUNetLPlans`), configuración `3d_fullres` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (entrada de imagen médica; sin capacidades lingüísticas) |
| Licencia | CC-BY-3.0 (pesos y datos de entrenamiento) |
| Formato de pesos | pesos nnU-Net (checkpoint del framework nnU-Net v2); entrada/salida en `.nii.gz` |
| Modalidad de entrada | TC abdominal con contraste, 1 canal |
| Etiquetas de salida | 0 = background, 1 = páncreas |
| Dataset de entrenamiento | NIH Pancreas-CT (TCIA), 82 volúmenes, reorientados a orientación canónica |
| Estrategia de validación | Validación cruzada de 5 folds; fold_all para el modelo publicado |
| Tamaño del repositorio | 3,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, un sistema auto-configurable que deriva la arquitectura, el preprocesado (normalización, reorientación, remuestreo a resolución objetivo), la estrategia de parcheo y el esquema de aumento de datos a partir de las propiedades estadísticas del dataset. En esta variante concreta se emplea el plan `nnUNetResEncUNetLPlans` con configuración `3d_fullres`, es decir, una U-Net 3D con bloques residuales en el encoder y decoder, que procesa volúmenes completos a resolución nativa mediante parches 3D. El modelo publicado se entrena con `fold_all` (todos los casos disponibles como entrenamiento) y aplica test-time mirroring en inferencia para estabilizar la predicción.

Los datos de entrenamiento son los 82 volúmenes de la colección NIH Pancreas-CT en su versión original, con segmentaciones manuales del páncreas. Se incluyen los casos 25 y 70, que TCIA retiró posteriormente por ser duplicados del caso 2; los splits mantienen los casos 2, 25 y 70 en el mismo fold para evitar fuga de información entre entrenamiento y validación. Las imágenes y etiquetas se reorientaron a la orientación canónica más cercana. No se documenta en la información disponible el número de épocas, el tamaño de parche exacto, la composición detallada de aumentos de datos ni si hubo entrenamiento adicional con datos externos. La innovación técnica destacable es la integración con `nnUNetv2_hub`, que empaqueta pesos, splits y predicciones de validación en un único repositorio reproducible.

## Capacidades

- Segmentación semántica 3D de páncreas en TC abdominal con contraste, con salida de máscara binaria (fondo/páncreas) en formato NIfTI.
- Procesamiento de volúmenes completos con parches 3D y agregación de predicciones, sin necesidad de recortes manuales.
- Inferencia vía CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`), con salida como array NumPy.
- Test-time mirroring activado por defecto en el modelo publicado.
- Reproducibilidad: el repositorio incluye predicciones de validación de los cinco folds, `summary.json` por fold y los splits de datos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.
- No soporta otras modalidades (RM, PET) ni otras etiquetas anatómicas fuera del páncreas.

## Casos de uso

- Segmentación preoperatoria de páncreas: el modelo genera la máscara del órgano en TC con contraste para planificación quirúrgica o radioterápica, aprovechando que procesa el volumen 3D completo sin intervención manual.
- Cuantificación de volumen pancreático: a partir de la máscara se calcula el volumen del órgano y se compara con valores de referencia, útil en seguimiento de atrofia o pancreatitis crónica.
- Preprocesado para pipelines de radiómica: la máscara sirve para extraer características de textura e intensidad restringidas al páncreas, reduciendo el ruido de regiones adyacentes.
- Docencia y validación de algoritmos: al incluir predicciones de validación cruzada y splits, se usa como referencia reproducible para comparar nuevos métodos de segmentación en el mismo dataset.
- Investigación en detección de lesiones pancreáticas: la máscara del órgano actúa como región de interés para modelos posteriores de detección de tumores o quistes.
- Control de calidad en anotación: las predicciones del modelo pueden compararse con segmentaciones manuales para detectar errores de etiquetado en nuevos datasets.
- Despliegue en entornos de investigación clínica: la licencia CC-BY-3.0 permite uso y adaptación con atribución, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los resultados de validación cruzada del propio framework nnU-Net, con Dice calculado por caso y promediado (los casos sin la etiqueta en referencia ni predicción se excluyen; los casos predichos pero ausentes en referencia cuentan como 0). No son comparables con métricas de reto tipo Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto, publicado) | 0,8686 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8684 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8679 | sí |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos benchmarks no son aplicables a un modelo de segmentación de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia cualitativa, los modelos nnU-Net `3d_fullres` procesan parches 3D y requieren GPUs con memoria suficiente para el parche configurado; el repositorio pesa 3,3 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponibles de forma explícita. Por la naturaleza del framework, se espera compatibilidad con GPUs NVIDIA con CUDA (A100, H100, RTX 4090, RTX 3090, etc.), pero no se documentan requisitos mínimos.
- Cabe en GPU de consumo: no confirmado en la información disponible; depende del tamaño de parche y de la memoria del modelo, no especificados.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), framework nnU-Net v2; entrada y salida en `.nii.gz`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto/entrada | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnU-Net nih-pancreas-ct (este modelo) | Segmentación de páncreas en TC | CNN 3D ResEnc U-Net | Volumen TC `.nii.gz` | 0,8686 | CC-BY-3.0 | Hugging Face (MIC-DKFZ) |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (mismo dataset) | Segmentación de páncreas en TC | CNN 3D U-Net estándar | Volumen TC `.nii.gz` | 0,8679 | CC-BY-3.0 | Incluido en el mismo repo como variante |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (mismo dataset) | Segmentación de páncreas en TC | CNN 3D ResEnc U-Net (plan M) | Volumen TC `.nii.gz` | 0,8684 | CC-BY-3.0 | Incluido en el mismo repo como variante |

No se dispone en la información proporcionada de comparaciones con modelos de terceros (por ejemplo, otras arquitecturas de segmentación pancreática) ni de métricas externas que permitan una comparativa más amplia.

## Limitaciones y advertencias

- Modelo de una sola etiqueta (páncreas); no segmenta otras estructuras abdominales ni detecta lesiones de forma explícita.
- Entrenado exclusivamente con TC abdominal con contraste de una cohorte concreta (donantes renales sanos y pacientes sin patología abdominal mayor ni cáncer de páncreas); el rendimiento en pacientes con patología pancreática grave, artefactos metálicos o protocolos de adquisición distintos no está validado.
- El CV Dice de 0,8686 no es comparable con métricas de reto (por ejemplo, Dice por lesión) y no debe interpretarse como rendimiento clínico.
- Riesgo de alucinación en el sentido de predicciones anatómicamente implausibles en regiones de bajo contraste o fuera de la distribución de entrenamiento; requiere revisión por personal cualificado.
- Sesgos potenciales derivados de la cohorte de entrenamiento (predominantemente adultos, donantes sanos) y de la resolución y protocolo de adquisición del dataset original.
- Uso clínico: el modelo no está certificado como dispositivo médico; su uso en decisiones clínicas requiere validación local y supervisión profesional.
- Licencia CC-BY-3.0: permite uso comercial con atribución, pero impone condiciones de atribución a nnU-Net, al dataset Pancreas-CT y a los autores citados; conviene revisar los términos exactos antes de un despliegue en producción.
- Los casos 25 y 70 son duplicados del caso 2 según TCIA; aunque los splits los agrupan en el mismo fold, pueden inflar ligeramente la representación de esa anatomía.
- No se documentan requisitos de hardware ni latencias, lo que dificulta estimar costes de despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_nih-pancreas-ct
- Dataset NIH Pancreas-CT (TCIA): https://www.cancerimagingarchive.net/collection/pancreas-ct/
- DOI del dataset Pancreas-CT v2: https://doi.org/10.7937/K9/TCIA.2016.tNB1kqBU
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Repositorio del framework nnU-Net: no disponible en la información proporcionada.
