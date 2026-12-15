# MedMLX/synthseg-mlx

## Resumen

SynthSeg es un modelo de segmentación de imágenes médicas desarrollado originalmente por Benjamin Billot y coautores, publicado en *Medical Image Analysis* (2023). Este repositorio, MedMLX/synthseg-mlx, no es un modelo nuevo: es una conversión de los pesos oficiales de SynthSeg (distribuidos con FreeSurfer v8.2.0) al formato nativo de MLX para su ejecución en Apple Silicon. El modelo resuelve la segmentación y parcellation cortical de resonancias magnéticas cerebrales y tomografías computarizadas, además de tareas de control de calidad (QC).

La relevancia de esta conversión radica en que permite ejecutar SynthSeg de forma local en hardware Apple (chips de la serie M) sin depender de TensorFlow/Keras ni de GPUs NVIDIA. El repositorio incluye cinco variantes de pesos en formato safetensors (segmentación estándar, rápida, robusta, v1.0, parcellation y QC) con un tamaño total de 0,4 GB, lo que facilita su distribución y despliegue en entornos de investigación con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D (arquitectura original de SynthSeg, basada en U-Net; no se especifica en detalle en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float32 nativo (pesos MLX en safetensors); no se mencionan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | FreeSurfer Software License (licencia "other" en HF) |
| Formato de pesos | safetensors (MLX, layout de convolución `(out_channels, depth, height, width, in_channels)`) |

## Arquitectura y entrenamiento

SynthSeg es una red convolucional 3D entrenada para segmentar imágenes cerebrales de MRI y CT. La innovación principal del trabajo original (Billot et al., 2023) es el entrenamiento con datos sintéticos generados a partir de un modelo generativo, lo que permite generalizar a escáneres y protocolos no vistos durante el entrenamiento sin necesidad de reentrenamiento. El modelo produce etiquetas de regiones cerebrales y, en su variante de parcellation, subdivisiones corticales.

Esta conversión a MLX **no reentrena** el modelo: los pesos se convierten directamente desde los checkpoints Keras oficiales de FreeSurfer v8.2.0, adaptando únicamente el layout de los kernels convolucionales al formato de MLX. La validación realizada por el autor de la conversión consistió en comparar los pesos convertidos con los H5 originales sobre una única imagen anatómica de prueba, obteniendo máscaras, tablas de volumen y tablas de QC idénticas en las variantes estándar, rápida, robusta y v1. Se trata de una comprobación de conversión de formato, no de una validación clínica o poblacional.

## Capacidades

- Segmentación cerebral en imágenes de MRI y CT.
- Parcellation cortical (subdivisión de regiones corticales).
- Control de calidad (QC) de las segmentaciones.
- Variantes de inferencia: estándar, rápida (fast), robusta (cascade) y SynthSeg 1.0.
- Procesamiento local en Apple Silicon mediante MLX.
- Integración con CLI de MedMLX y servidor MCP.
- Ejecución como paquete Python independiente (`synthseg-mlx`).
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, tool calling ni razonamiento.

## Casos de uso

- **Investigación en neuroimagen con hardware Apple**: un investigador con un MacBook con chip M puede segmentar volúmenes cerebrales de MRI sin acceso a GPUs NVIDIA, usando los pesos MLX directamente en local.
- **Preprocesamiento en pipelines de neurociencia**: integración del paquete `synthseg-mlx` en scripts de Python para generar máscaras y tablas de volumen de forma reproducible antes de análisis estadísticos.
- **Parcellation cortical para estudios de morfometría**: uso de `synthseg_parc_2.0.safetensors` para obtener subdivisiones corticales en estudios de estructura cerebral.
- **Control de calidad automatizado**: aplicación de la variante QC (`synthseg_qc_2.0.safetensors`) para detectar segmentaciones problemáticas antes de análisis posteriores.
- **Prototipado rápido con el servidor MCP**: uso del servidor MCP de MedMLX para exponer la segmentación como herramienta a agentes o asistentes en flujos de trabajo de investigación.
- **Docencia y formación**: ejecución local en aulas o laboratorios con equipos Apple para demostrar segmentación cerebral sin infraestructura de servidor.
- **Segmentación robusta en escáneres heterogéneos**: uso de la variante robusta (`synthseg_robust_2.0.safetensors`) para datos con protocolos variados, aprovechando la generalización del entrenamiento sintético original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es una comprobación de conversión de formato sobre una imagen anatómica de prueba, que confirma identidad de máscaras, tablas de volumen y tablas de QC frente a los checkpoints H5 originales.

## Requisitos de hardware

- **VRAM/RAM**: el repositorio pesa 0,4 GB en float32; el consumo de memoria en inferencia no está especificado en la información disponible, pero al ser pesos float32 de ese tamaño cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon.
- **GPU recomendadas**: Apple Silicon (serie M) con soporte MLX; no se mencionan GPUs NVIDIA o AMD.
- **Consumer GPU**: sí, en equipos Apple Silicon; no hay indicación de soporte en GPUs de consumo convencionales.
- **Opciones de despliegue**: MLX (nativo), CLI de MedMLX (`medmlx run synthseg ...`), paquete Python `synthseg-mlx`, servidor MCP de MedMLX.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| SynthSeg (original, Keras/TF) | Segmentación MRI/CT 3D | H5 (Keras) | FreeSurfer Software License | FreeSurfer v8.2.0 / BBillot/SynthSeg |
| MedMLX/synthseg-mlx | Conversión MLX de SynthSeg | safetensors (MLX) | FreeSurfer Software License | Hugging Face (este repo) |
| Otras herramientas de segmentación (p. ej. FreeSurfer completo) | Pipeline de neuroimagen | Binarios | FreeSurfer Software License | FreeSurfer |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: la model card indica explícitamente "Research use only; outputs require human review". No es un dispositivo médico ni está validado clínicamente.
- **Validación limitada**: la comprobación realizada es de conversión de formato sobre una sola imagen, no una validación poblacional ni clínica.
- **Licencia restrictiva**: FreeSurfer Software License impone condiciones de atribución, identificación de versiones modificadas y obligaciones de sublicencia; revisar el texto completo antes de uso comercial o redistribución.
- **Dependencia de Apple Silicon**: los pesos están en formato MLX y el layout de convolución es específico de MLX; no son directamente utilizables en PyTorch, TensorFlow u otros frameworks sin reconversión.
- **Sesgos**: no se reportan sesgos específicos en la información disponible, pero el entrenamiento sintético original puede no cubrir todas las poblaciones o patologías.
- **Riesgo de errores en segmentación**: al ser un modelo de imagen médica, los errores de segmentación pueden tener consecuencias en investigación si no se revisan manualmente.
- **Idiomas**: no aplica (modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/synthseg-mlx/
- GitHub del runtime MLX: https://github.com/MedMLX/synthseg-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original SynthSeg: https://github.com/BBillot/SynthSeg
- FreeSurfer v8.2.0 mri_synthseg: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Paper original (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
