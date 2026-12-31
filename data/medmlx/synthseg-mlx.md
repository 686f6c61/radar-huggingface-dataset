# MedMLX/synthseg-mlx

## Resumen

SynthSeg es un modelo de segmentación y parcellation cortical de imágenes cerebrales de resonancia magnética (MRI) y tomografía computarizada (CT), desarrollado originalmente por Benjamin Billot y coautores. El repositorio `MedMLX/synthseg-mlx` no es un modelo nuevo, sino una conversión de los pesos originales de Keras (distribuidos por FreeSurfer v8.2.0) a formato MLX nativo en float32 para ejecución en Apple Silicon, sin reentrenamiento.

El modelo resuelve la segmentación cerebral independiente del contraste y de la resolución, lo que permite procesar escáneres con protocolos heterogéneos sin realizar preprocessing específico por dominio. Se distribuye en cinco variantes de pesos: segmentación estándar o rápida (`synthseg_2.0`), cascada robusta (`synthseg_robust_2.0`), SynthSeg 1.0 (`synthseg_1.0`), parcellation cortical (`synthseg_parc_2.0`) y control de calidad (`synthseg_qc_2.0`).

La relevancia de esta ficha radica en que permite ejecutar SynthSeg localmente en Mac con chip Apple Silicon mediante la librería MLX, sin depender de TensorFlow ni de infraestructura GPU en la nube. El repositorio ocupa 0,4 GB y acumula 221 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D (checkpoints Keras originales convertidos a MLX; tipo exacto no detallado en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 nativo |
| Idiomas soportados | No disponible (modelo de imaging) |
| Licencia | FreeSurfer Software License (otra, con términos de sublicencia MGH) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo original SynthSeg emplea una red convolucional 3D entrenada con generación sintética de imágenes: los datos de entrenamiento se construyen a partir de segmentaciones etiquetadas y se sintetizan apariencias variables, lo que le permite generalizar entre secuencias y contrastes sin fine-tuning. Esta ficha se centra en la redistribución de esos pesos ya entrenados, no en el reentrenamiento.

La conversión a MLX reordena los kernels convolucionales al layout `(out_channels, depth, height, width, in_channels)` y agrupa cinco archivos safetensors correspondientes a los cinco variantes de pesos. Según la model card, la validación realizada consiste en comparar los pesos convertidos contra los archivos H5 originales sobre una única imagen anatómica de prueba: las ejecuciones estándar, rápida, robusta, v1 y v1-rápida produjeron máscaras, grids de salida, tablas de volúmenes y tablas de QC idénticos. El propio autor aclara que se trata de una comprobación de conversión de formato, no de una validación clínica ni poblacional.

## Capacidades

- Segmentación cerebral en MRI y CT sobre imágenes volumétricas (formato NIfTI, salida `mask.nii.gz`).
- Parcellation cortical mediante el archivo `synthseg_parc_2.0.safetensors`.
- Control de calidad (QC) de las segmentaciones mediante `synthseg_qc_2.0.safetensors`.
- Cálculo de volúmenes regionales con salida a CSV (`volumes.csv`).
- Modos de segmentación: estándar, rápido, cascada robusta (`robust=True`) y SynthSeg 1.0 (`v1=True`, con opción rápida).
- Ejecución local en Apple Silicon mediante MLX, sin dependencias de TensorFlow.
- Integración con CLI de MedMLX (`medmlx run synthseg ...`) y con servidor MCP para clientes compatibles.
- Uso programático desde Python mediante el paquete `synthseg-mlx`.

## Casos de uso

- **Investigación en neuroimagen con Mac:** ejecutar segmentación cerebral localmente en equipos con chip Apple Silicon usando MLX, evitando infraestructura GPU dedicada o servicios en la nube, con cinco variantes de pesos seleccionables según el compromiso entre precisión y velocidad.
- **Pipelines de análisis volumétrico:** extraer tablas de volúmenes regionales (`volumes.csv`) para estudios longitudinales o cohortes, manteniendo la salida consistente con los pesos Keras originales como demostró la comprobación de conversión.
- **Preprocesamiento heterogéneo de escáneres:** aplicar segmentación a MRI con contrastes y resoluciones variadas sin reentrenamiento, aprovechando la aproximación de generación sintética de datos del modelo original.
- **Control de calidad automatizado:** usar `synthseg_qc_2.0.safetensors` para puntuar segmentaciones y filtrar adquisiciones problemáticas antes de análisis posteriores.
- **Integración en agentes y asistentes:** conectar el modelo a un cliente MCP para que un asistente automatice tareas de segmentación sobre lotes de imágenes descritas por el usuario.
- **Prototipado de parcellation cortical:** usar `synthseg_parc_2.0.safetensors` para obtener etiquetas corticales en estudios exploratorios con hardware de escritorio, validando posteriormente los resultados con revisión humana.
- **Evaluación comparativa de variantes:** comparar los modos estándar, rápido, robusto y v1 sobre las mismas imágenes para elegir la configuración adecuada en términos de tiempo y estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente una comprobación de conversión de formato sobre una imagen anatómica de prueba, con resultados idénticos entre variantes, pero sin métricas numéricas de precisión, Dice, tiempos ni throughput.

## Requisitos de hardware

- **VRAM/RAM:** no disponible de forma explícita; el repositorio de pesos ocupa 0,4 GB en float32, por lo que la inferencia se realiza en memoria unificada de Apple Silicon (el pico real depende del volumen de la imagen y del modo, no especificado).
- **GPU recomendadas:** Apple Silicon con soporte MLX (M-series); no requiere NVIDIA.
- **Cabe en consumer GPU:** sí, en equipos Apple Silicon de gama consumer, al ejecutarse sobre MLX y memoria unificada.
- **Opciones de despliegue:** paquete Python `synthseg-mlx`, CLI `medmlx`, y servidor MCP de MedMLX; también descarga manual vía `huggingface-hub` con la revisión `107699f8aa8d069640bff56ff92de022636e2cb6`.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Plataforma | Licencia | Estado en este repositorio |
|---|---|---|---|---|
| SynthSeg original (Keras, FreeSurfer v8.2.0) | H5 / TensorFlow | Linux/CPU/GPU NVIDIA | FreeSurfer Software License | Es la fuente de los pesos convertidos |
| MedMLX/synthseg-mlx (este) | safetensors (MLX) | Apple Silicon | FreeSurfer Software License | Conversión float32 sin reentrenamiento |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar métricas de rendimiento frente a otros modelos de segmentación cerebral; la única referencia cualitativa es la equivalencia de salida entre los pesos convertidos y los originales.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación:** la model card declara explícitamente "Research use only; outputs require human review"; no es un dispositivo médico ni está validado clínicamente.
- **Validación limitada:** la comprobación de conversión se hizo sobre una única imagen anatómica; no hay validación poblacional ni clínica de esta redistribución.
- **Licencia restrictiva:** la FreeSurfer Software License impone condiciones de atribución, redistribución de términos y sublicencia desde The General Hospital Corporation; revisar antes de uso comercial o distribución.
- **Dependencia de plataforma:** los pesos están en formato MLX, orientado a Apple Silicon; no son directamente usables en TensorFlow/PyTorch sin convertir de vuelta.
- **Uso redundante de archivos:** la model card advierte que todas las variantes requieren los archivos de parcellation y QC incluso si la parcellation está desactivada.
- **Formatos de entrada:** ejemplos y documentación apuntan a NIfTI (`.nii.gz`); otros formatos no están detallados en la información disponible.
- **Sin datos de sesgo, alucinación ni comportamiento fuera de distribución:** no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/synthseg-mlx/
- GitHub de MedMLX/synthseg-mlx: https://github.com/MedMLX/synthseg-mlx
- Repositorio original de SynthSeg: https://github.com/BBillot/SynthSeg
- Paper original (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Pesos fuente FreeSurfer v8.2.0: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- CLI de MedMLX: https://medmlx.org/cli/
- Documentación MCP de MedMLX: https://medmlx.org/mcp/
- Getting started: https://medmlx.org/get-started/
