# MedMLX/synthseg-mlx

## Resumen

SynthSeg MLX es un repositorio de pesos convertidos a MLX del modelo SynthSeg, desarrollado originalmente por Benjamin Billot y coautores para segmentación automática de resonancia magnética cerebral y TC, así como parcelación cortical y control de calidad. El repositorio, mantenido por MedMLX, no reentrena el modelo: convierte los checkpoints Keras originales distribuidos por FreeSurfer v8.2.0 a formato MLX nativo en float32 para su ejecución en Apple Silicon.

El modelo resuelve un problema clásico en neuroimagen: la segmentación y parcelación cerebral robusta frente a variaciones de contraste, resolución y protocolo de adquisición, sin necesidad de preprocesamiento específico por dominio. Su relevancia actual radica en que permite ejecutar SynthSeg localmente en hardware Apple Silicon mediante MLX, sin depender de GPU NVIDIA ni de entornos Python con TensorFlow/Keras.

El repositorio ocupa 0,4 GB e incluye cinco variantes de pesos: segmentación estándar/rápida (2.0), cascada robusta, SynthSeg 1.0, parcelación cortical y control de calidad. La licencia es FreeSurfer Software License, de uso gratuito con obligaciones de atribución y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 3D tipo U-Net (arquitectura original de SynthSeg; no se detalla en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | float32 nativo en MLX; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | FreeSurfer Software License (other) |
| Formato de pesos | safetensors (MLX), cinco ficheros: `synthseg_2.0.safetensors`, `synthseg_robust_2.0.safetensors`, `synthseg_1.0.safetensors`, `synthseg_parc_2.0.safetensors`, `synthseg_qc_2.0.safetensors` |

## Arquitectura y entrenamiento

SynthSeg es una red convolucional 3D entrenada para segmentar estructuras cerebrales en imágenes de resonancia magnética y TC. El método original, publicado en Medical Image Analysis (2023), se basa en entrenamiento con datos sintéticos generados a partir de etiquetas anatómicas, lo que le permite generalizar entre dominios de contraste y resolución sin reentrenamiento específico. La arquitectura concreta, el número de parámetros y los detalles del dataset de entrenamiento no se detallan en la información proporcionada.

Este repositorio no reentrena el modelo: convierte los checkpoints Keras originales de FreeSurfer v8.2.0 a MLX. Las convoluciones usan el layout de MLX `(out_channels, depth, height, width, in_channels)`. Se ofrecen variantes estándar, rápida, robusta (cascada) y SynthSeg 1.0, además de los modelos auxiliares de parcelación cortical y control de calidad, que se emplean en todas las variantes aunque la parcelación esté desactivada.

## Capacidades

- Segmentación automática de estructuras cerebrales en resonancia magnética y TC.
- Parcelación cortical mediante el fichero `synthseg_parc_2.0.safetensors`.
- Control de calidad de la segmentación mediante `synthseg_qc_2.0.safetensors`.
- Modo robusto (cascada) para imágenes con contraste o resolución atípicos.
- Modo rápido y compatibilidad con SynthSeg 1.0.
- Ejecución nativa en Apple Silicon mediante MLX, sin GPU NVIDIA.
- Integración con CLI y servidor MCP de MedMLX, y con el paquete independiente `synthseg-mlx`.
- Entrada en formato NIfTI (`.nii.gz`) y salida de máscaras, tablas de volumen y tablas de QC.

## Casos de uso

- Investigación en neuroimagen: segmentación de volúmenes cerebrales en estudios de cohorte ejecutada localmente en un Mac con Apple Silicon, evitando el envío de datos clínicos a servicios externos.
- Pipeline de parcelación cortical: uso de `synthseg_parc_2.0.safetensors` para obtener regiones corticales etiquetadas a partir de RM estructural, integrable en flujos de análisis morfométrico.
- Control de calidad automatizado: aplicación del modelo QC para detectar segmentaciones defectuosas antes de análisis posteriores, filtrando volúmenes problemáticos en lotes grandes.
- Segmentación robusta en datos heterogéneos: uso de la cascada robusta cuando los estudios provienen de escáneres y protocolos diversos con contrastes variables.
- Prototipado y docencia: ejecución de SynthSeg en un portátil Apple Silicon mediante el paquete `synthseg-mlx`, sin infraestructura GPU, para demostraciones y validación de pipelines.
- Integración en agentes o asistentes: exposición del modelo como herramienta MCP para que un agente solicite segmentaciones bajo demanda dentro de un flujo de trabajo clínico o de investigación.
- Procesamiento por lotes en local: conversión de pesos a MLX permite procesar series de NIfTI en un único equipo con memoria unificada, sin dependencias de TensorFlow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es una comprobación de conversión de formato: en una imagen anatómica de prueba, las ejecuciones estándar, rápida, robusta, v1 y v1-rápida produjeron máscaras, rejillas de salida, tablas de volumen y tablas de QC idénticas a las de los ficheros H5 originales. El autor indica explícitamente que esta comprobación no constituye una validación clínica ni de población completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible con precisión; el repositorio de pesos ocupa 0,4 GB y los pesos están en float32, por lo que la inferencia requiere memoria adicional para el volumen de entrada y los mapas de activación.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el volumen NIfTI de entrada y las activaciones; no se especifica el mínimo exacto.
- Opciones de despliegue: paquete `synthseg-mlx` (Python), CLI de MedMLX, servidor MCP de MedMLX, o descarga manual de pesos con `huggingface-hub` y ejecución con `weights_path`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SynthSeg MLX (este repo) | Segmentación cerebral 3D | Volumen NIfTI | FreeSurfer Software License | Hugging Face, MLX |
| SynthSeg original (BBillot/SynthSeg) | Segmentación cerebral 3D | Volumen NIfTI | FreeSurfer Software License | GitHub, Keras/TensorFlow |
| FreeSurfer mri_synthseg v8.2.0 | Segmentación cerebral 3D | Volumen NIfTI | FreeSurfer Software License | FreeSurfer, C++/Python |

Los tres comparten pesos y método; la diferencia principal es el formato y el entorno de ejecución (MLX/Apple Silicon frente a Keras/TensorFlow o la implementación de FreeSurfer). No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica "Research use only; outputs require human review".
- La validación realizada es una comprobación de conversión de formato en una única imagen, no una validación clínica ni poblacional.
- Licencia FreeSurfer Software License: permite uso, reproducción, modificación y distribución con obligaciones de atribución y de inclusión de los términos de licencia; no es una licencia permisiva tipo MIT o Apache.
- Los ficheros convertidos son formas modificadas de los pesos originales; cualquier redistribución debe mantener la licencia y las atribuciones.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- La arquitectura, el número de parámetros y los datos de entrenamiento no están detallados en la información disponible; para esos datos debe consultarse el paper original.
- No se especifican requisitos mínimos de memoria ni latencias, por lo que el dimensionamiento debe hacerse empíricamente.
- El repositorio no incluye cuantizaciones distintas de float32.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/synthseg-mlx/
- Repositorio GitHub del runtime: https://github.com/MedMLX/synthseg-mlx
- Paquete MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original SynthSeg: https://github.com/BBillot/SynthSeg
- Pesos originales en FreeSurfer v8.2.0: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Paper SynthSeg (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
