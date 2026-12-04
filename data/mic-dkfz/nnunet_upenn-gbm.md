# MIC-DKFZ/nnUNet_upenn-gbm

## Resumen

nnU-Net upenn-gbm es un modelo de segmentación de imágenes médicas entrenado con el framework nnU-Net v2 sobre el conjunto de datos UPENN-GBM (colección TCIA), que contiene resonancias magnéticas multiparamétricas de pacientes con glioblastoma de novo del sistema de salud de la Universidad de Pensilvania. El modelo segmenta automáticamente tres regiones tumorales: núcleo necrótico, edema peritumoral (tejido infiltrado) y tumor con realce, a partir de cuatro canales de RM (FLAIR, T1, T1GD, T2).

Lo desarrolla el equipo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, DKFZ), autores originales de nnU-Net. La relevancia actual radica en que se distribuye a través del nuevo mecanismo nnU-Net Hub, que permite cargar el modelo con una sola llamada (`load('upenn-gbm')`) sin necesidad de configurar manualmente el pipeline de preprocesado y entrenamiento que tradicionalmente exige nnU-Net.

El modelo es un U-Net 3D completo (3d_fullres) con configuración autoderivada por nnU-Net, entrenado con validación cruzada de 5 folds y un modelo final con fold_all. El repositorio ocupa 2,9 GB e incluye pesos, predicciones de validación y ficheros de resumen de métricas. La licencia es CC-BY-4.0 tanto para pesos como para datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante `nnUNetTrainer__nnUNetPlans__3d_fullres` (U-Net 3D completa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de entrenamiento) |
| Idiomas soportados | no aplica (entrada de imágenes, no texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (checkpoint nativo de nnU-Net; el repo incluye pesos y predicciones de validación) |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, que configura automáticamente la arquitectura, el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset. En este caso se emplea el plan `nnUNetPlans` con configuración `3d_fullres`: una U-Net 3D que procesa volúmenes completos a resolución de 1 mm (240×240×155 vóxeles) con cuatro canales de entrada correspondientes a FLAIR, T1, T1GD y T2, en ese orden.

El entrenamiento utiliza 147 sujetos con segmentaciones tumorales corregidas por expertos, procedentes de la colección UPENN-GBM versión 2 (TCIA, 2022/10/24). Las imágenes estructurales son las versiones «unstripped» (descaradas, con cráneo visible) co-registradas al atlas SRI. El único cambio respecto al dataset original es la reetiquetación del tumor con realce del valor 4 al valor 3. Se descartan las derivadas de DTI y perfusión DSC. El modelo final se entrena con fold_all y aplica test-time mirroring en inferencia. El repositorio incluye las predicciones de validación de los 5 folds y los ficheros `summary.json` con métricas por etiqueta y por caso.

## Capacidades

- Segmentación automática de glioblastoma en RM multiparamétrica de 4 canales (FLAIR, T1, T1GD, T2).
- Segmentación en tres clases tumorales: núcleo necrótico (1), edema peritumoral (2) y tumor con realce (3), más fondo (0).
- Procesamiento de volúmenes 3D completos a resolución de 1 mm.
- Inferencia con test-time mirroring para mejorar la robustez de la predicción.
- Carga directa mediante nnU-Net Hub (`load('upenn-gbm')`) y CLI (`nnUNetv2_hub predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Segmentación preoperatoria de glioblastoma: dado un estudio de RM con los cuatro canales requeridos, el modelo genera una máscara con las tres regiones tumorales para apoyar la planificación quirúrgica y la delimitación de volúmenes.
- Cuantificación de volumen tumoral en seguimiento: al ser determinista y reproducible, permite medir la evolución del núcleo necrótico, el edema y el realce entre estudios sucesivos.
- Preprocesado para pipelines de radiómica: las máscaras generadas sirven como entrada para la extracción de características radiómicas en estudios de investigación sobre glioblastoma.
- Anotación asistida en investigación clínica: el modelo puede generar una segmentación inicial que el experto revisa y corrige, reduciendo el tiempo de anotación manual en cohortes grandes.
- Docencia y validación de metodologías: al incluir predicciones de validación de los 5 folds y métricas por caso, sirve como referencia reproducible para comparar nuevos métodos de segmentación.
- Integración en entornos de investigación con nnU-Net Hub: la API `load('upenn-gbm')` permite incorporar la segmentación en scripts de Python sin gestionar manualmente el pipeline de nnU-Net.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice, métrica propia de nnU-Net; media de Dice por etiqueta con folds agrupados):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.8039 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.8009 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.7963 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (por ejemplo, Dice por lesión de retos como BraTS) comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el procesamiento de volúmenes 3D de 240×240×155 con U-Net completa requiere GPUs con memoria suficiente para el parche de inferencia de nnU-Net (habitualmente 8-16 GB según configuración).
- GPU recomendadas: no disponible en la información proporcionada; por la naturaleza del modelo, se esperan GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 3090/4090) para inferencia cómoda.
- Cabe en GPU consumer: probablemente sí en GPUs con 8 GB o más, aunque no se confirma en la documentación.
- Opciones de despliegue: nnU-Net Hub (CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`), así como el pipeline estándar de nnU-Net v2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto/entrada | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net upenn-gbm (este) | Segmentación GBM en RM 4 canales | Volumen 3D 240×240×155, 4 canales | 0.8039 | CC-BY-4.0 | Hugging Face (nnU-Net Hub) |
| nnU-Net ResEncUNetM upenn-gbm | Segmentación GBM en RM 4 canales | Igual | 0.8009 | CC-BY-4.0 | Incluido en el mismo repo |
| nnU-Net ResEncUNetL upenn-gbm | Segmentación GBM en RM 4 canales | Igual | 0.7963 | CC-BY-4.0 | Incluido en el mismo repo |
| Otros modelos de segmentación GBM (BraTS) | Segmentación GBM | no disponible | no disponible | no disponible | no disponible |

Las tres variantes comparadas pertenecen al mismo repositorio y comparten datos y licencia; no se dispone de información sobre alternativas externas en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con glioblastoma de novo del UPENN-GBM; su generalización a otros tumores, otras instituciones o protocolos de adquisición distintos no está validada.
- Requiere exactamente cuatro canales en el orden FLAIR, T1, T1GD, T2; un orden incorrecto o la ausencia de un canal invalida la predicción.
- El CV Dice reportado (0.8039) no es comparable con métricas de retos como Dice por lesión; la propia model card advierte de esta diferencia.
- Riesgo de falsos positivos y negativos en tumores pequeños o de morfología atípica; se recomienda revisión experta antes de cualquier uso clínico.
- No es un dispositivo médico: no dispone de marcado CE ni aprobación regulatoria para uso clínico diagnóstico.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero los datos de entrenamiento (TCIA UPENN-GBM) también están sujetos a CC-BY-4.0 y a las condiciones de TCIA.
- No se han publicado análisis de sesgos demográficos ni de equidad en la información disponible.
- El modelo no procesa texto ni lenguaje natural; no debe evaluarse con métricas de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_upenn-gbm
- Colección UPENN-GBM en TCIA: https://www.cancerimagingarchive.net/collection/upenn-gbm/
- DOI del dataset UPENN-GBM v2: https://doi.org/10.7937/TCIA.709X-DN49
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
- Repositorio nnU-Net: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible
