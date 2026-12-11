# MedMLX/synthseg-mlx

## Resumen

SynthSeg es un modelo de segmentación de imágenes médicas desarrollado originalmente por Benjamin Billot y colaboradores, publicado en *Medical Image Analysis* (2023). Su innovación principal es que segmenta resonancias magnéticas cerebrales y tomografías computarizadas de forma agnóstica al contraste y a la resolución, sin necesidad de reentrenamiento por dominio. El repositorio `MedMLX/synthseg-mlx` no entrena un modelo nuevo: repaqueta los pesos oficiales de FreeSurfer v8.2.0 en formato MLX nativo float32 para su ejecución en Apple Silicon.

La conversión preserva la arquitectura convolucional 3D original (red tipo U-Net con capas de normalización y kernels en layout `(out_channels, depth, height, width, in_channels)`) y ofrece cinco variantes de pesos: segmentación estándar, rápida, robusta en cascada, SynthSeg 1.0 y parcelación cortical, además de un módulo de control de calidad. El paquete incluye una CLI (`medmlx`) y un servidor MCP para integración en flujos de trabajo locales.

Es relevante para investigadores que trabajan con neuroimagen en Macs con chip Apple y necesitan ejecutar segmentación cerebral sin depender de CUDA ni de infraestructura en la nube. El tamaño del repo es de 0,4 GB y la licencia es la FreeSurfer Software License, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 3D (estilo U-Net) para segmentación de imágenes médicas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float32 nativo (MLX); no se documentan otras precisiones |
| Idiomas soportados | no aplica (modelo de imagen); no disponible |
| Licencia | FreeSurfer Software License (freesurfer-software-license) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

SynthSeg emplea una red convolucional 3D con arquitectura tipo U-Net diseñada para segmentar estructuras cerebrales en MRI y CT. El entrenamiento original, obra de Billot et al., se basa en una estrategia de aumento de datos sintéticos: se generan imágenes de entrenamiento a partir de mapas de etiquetas anatómicas mediante modelos generativos, lo que permite que el modelo generalice a contrastes, resoluciones y protocolos no vistos durante el entrenamiento. Esta aproximación elimina la necesidad de reentrenar por cada nuevo dominio de imagen.

Los pesos de este repositorio son una conversión directa de los checkpoints Keras distribuidos con FreeSurfer v8.2.0; no han sido reentrenados ni ajustados. La conversión adapta los kernels convolucionales al layout de MLX y se valida comparando las salidas con los ficheros H5 originales: en una imagen anatómica de prueba, las variantes estándar, rápida, robusta, v1 y v1-rápida produjeron máscaras, rejillas de salida, tablas de volumen y tablas de QC idénticas. Esta validación es una comprobación de conversión de formato, no una validación clínica ni poblacional.

## Capacidades

- Segmentación cerebral en MRI y CT de forma agnóstica al contraste y a la resolución.
- Segmentación estándar y modo rápido (variantes `synthseg_2.0` y fast).
- Cascada robusta para imágenes con artefactos o baja calidad (`synthseg_robust_2.0`).
- Parcelación cortical (`synthseg_parc_2.0`).
- Control de calidad automático de la segmentación (`synthseg_qc_2.0`).
- Compatibilidad con SynthSeg 1.0 (`synthseg_1.0`).
- Ejecución nativa en Apple Silicon mediante MLX, sin CUDA.
- Interfaz CLI (`medmlx run synthseg`) y servidor MCP para integración en agentes.
- API Python (`synthseg_mlx.run`) con salidas de máscara, volúmenes y QC.

## Casos de uso

- Investigación en neuroimagen en equipos con Mac: ejecutar segmentación cerebral localmente en un Mac con chip Apple sin necesidad de GPU NVIDIA ni de subir datos clínicos a la nube, gracias a los pesos MLX float32.
- Preprocesamiento de pipelines de morfometría: generar máscaras de tejido y tablas de volumen que alimenten análisis posteriores de grosor cortical o volumetría, usando la variante de parcelación cortical.
- Control de calidad automatizado: emplear el módulo `synthseg_qc_2.0` para detectar segmentaciones defectuosas antes de incluirlas en un estudio, filtrando casos con artefactos.
- Procesamiento de cohortes heterogéneas: al ser agnóstico al contraste, un mismo modelo procesa imágenes T1, T2, FLAIR o CT sin reentrenar, lo que simplifica estudios multicéntricos con protocolos dispares.
- Docencia y prototipado: la instalación vía `uv` y la CLI permiten a estudiantes reproducir segmentaciones en un portátil Apple en minutos, sin configurar entornos CUDA.
- Integración en agentes clínicos de investigación: el servidor MCP expone la segmentación como herramienta invocable por un agente, útil para flujos automatizados de análisis de imágenes en laboratorio.
- Análisis de imágenes con artefactos: la cascada robusta permite procesar escaneos de baja calidad o con movimiento donde la variante estándar fallaría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comprobación de equivalencia de formato frente a los H5 originales en una única imagen anatómica, sin métricas de Dice, sensibilidad ni comparación poblacional.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible con precisión; el repo completo pesa 0,4 GB y los pesos son float32, por lo que el uso de memoria es moderado y cabe en la memoria unificada de un Mac moderno.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no requiere GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de gama consumer; no está pensado para CUDA.
- Opciones de despliegue: paquete `synthseg-mlx` (pip/uv), CLI `medmlx`, servidor MCP, API Python; descarga de pesos vía `huggingface-hub`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/aplicación | Licencia | Disponibilidad |
|---|---|---|---|---|
| SynthSeg (este repo, MLX) | CNN 3D, segmentación MRI/CT | Segmentación cerebral agnóstica al contraste | FreeSurfer Software License | Hugging Face, MLX |
| SynthSeg original (Keras/TensorFlow) | CNN 3D | Misma tarea | FreeSurfer Software License | GitHub FreeSurfer |
| FastSurfer | CNN 2.5D | Segmentación y morfometría rápida | Apache 2.0 (verificar) | GitHub |
| nnU-Net | U-Net adaptativo | Segmentación médica genérica | Apache 2.0 | GitHub |

La comparativa con FastSurfer y nnU-Net se ofrece como referencia de categoría; los datos concretos de parámetros y rendimiento de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo para uso en investigación; las salidas requieren revisión humana y no están validadas clínicamente.
- La validación documentada es una comprobación de conversión de formato en una sola imagen, no una evaluación poblacional.
- La FreeSurfer Software License impone condiciones: obligación de incluir la licencia en copias y sublicencias, identificar versiones modificadas y no representarlas como originales; revisar los términos completos antes de cualquier uso.
- Orientado exclusivamente a Apple Silicon vía MLX; no hay soporte CUDA ni CPU genérica documentado.
- Modelo de imagen, no de texto: no soporta generación de lenguaje, tool calling conversacional ni multilingüismo.
- Riesgo de segmentaciones erróneas en imágenes con artefactos graves, patología atípica o protocolos muy alejados de la distribución de entrenamiento; usar la cascada robusta y el QC.
- No se documentan sesgos demográficos ni de población en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Página del modelo: https://medmlx.org/models/synthseg-mlx/
- GitHub del repo MLX: https://github.com/MedMLX/synthseg-mlx
- Paquete MedMLX: https://github.com/MedMLX/medmlx
- Repo original SynthSeg: https://github.com/BBillot/SynthSeg
- Pesos originales FreeSurfer v8.2.0: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Paper SynthSeg (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
