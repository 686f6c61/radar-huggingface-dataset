# MedMLX/synthseg-mlx

## Resumen

SynthSeg en formato MLX es una conversión de los pesos oficiales de SynthSeg (FreeSurfer v8.2.0, `mri_synthseg`) a MLX, el framework de Apple para ejecutar modelos en Apple Silicon. SynthSeg es un método de segmentación y parcellation de resonancia magnética cerebral (y TC) desarrollado por Benjamin Billot y coautores, publicado en Medical Image Analysis en 2023. Esta variante no reentrena el modelo: únicamente repaqueta los checkpoints Keras originales como tensores float32 nativos de MLX en formato safetensors.

El modelo resuelve la segmentación automática de estructuras cerebrales y la parcellation cortical, además de incluir una variante de control de calidad (QC) y un modo robusto en cascada. El paquete incluye cinco ficheros de pesos (`synthseg_2.0`, `synthseg_robust_2.0`, `synthseg_1.0`, `synthseg_parc_2.0`, `synthseg_qc_2.0`) que cubren segmentación estándar, rápida, robusta, versión 1.0, parcellation y QC.

Es relevante porque permite ejecutar SynthSeg de forma nativa en equipos Apple Silicon (portátiles y estaciones Mac) sin depender de TensorFlow/Keras ni de GPUs NVIDIA, lo que facilita su uso en entornos de investigación con hardware de consumo. El repo ocupa 0,4 GB y se distribuye bajo licencia FreeSurfer Software License, de uso en investigación y con obligación de citar el trabajo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de segmentación 3D (arquitectura original SynthSeg, checkpoints Keras convertidos; layout de kernels `(out_channels, depth, height, width, in_channels)` en MLX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos en float32 (MLX nativo); no se documentan cuantizaciones alternativas |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | FreeSurfer Software License (uso en investigación; restricciones comerciales) |
| Formato de pesos | safetensors (MLX); cinco ficheros de variantes |

## Arquitectura y entrenamiento

Se trata de la arquitectura original de SynthSeg, una red convolucional 3D para segmentación cerebral entrenada por Benjamin Billot y coautores sobre imágenes sintéticas generadas con un modelo generativo a partir de etiquetas anatómicas. El modelo original se entrenó para ser robusto frente a variaciones de contraste, resolución y patología, y dispone de variantes para parcellation cortical y control de calidad.

Esta ficha no modifica el entrenamiento: los pesos se han convertido de los checkpoints Keras oficiales (H5) distribuidos en FreeSurfer v8.2.0 `mri_synthseg` a MLX, en float32, adaptando la disposición de los kernels convolucionales al layout `(out_channels, depth, height, width, in_channels)`. La validación realizada por el autor de la conversión consistió en comparar las salidas de los pesos convertidos frente a los H5 originales en una única imagen anatómica de test: los modos standard, fast, robust, v1 y v1-fast produjeron máscaras, grids de salida, tablas de volumen y tablas de QC idénticas. Se trata de una comprobación de conversión de formato, no de una validación clínica ni poblacional completa. No se documentan datos sobre número de tokens, composición del dataset ni fases de RLHF/DPO (no aplican a un modelo de segmentación).

## Capacidades

- Segmentación automática 3D de estructuras cerebrales en RM y TC.
- Parcellation cortical mediante el fichero `synthseg_parc_2.0.safetensors`.
- Control de calidad de segmentaciones (`synthseg_qc_2.0.safetensors`), usado también internamente por las demás variantes.
- Modos de ejecución: estándar, rápido (fast), robusto en cascada (`robust=True`) y versión 1.0 (`v1=True`, con variante v1-fast).
- Salidas que incluyen máscara segmentada, grid de salida, tabla de volúmenes y tabla de QC.
- Ejecución nativa en Apple Silicon vía MLX; sin dependencia de TensorFlow/Keras ni de CUDA.
- Integración mediante CLI de MedMLX, servidor MCP y paquete Python `synthseg-mlx`.
- No dispone de capacidades de lenguaje, tool calling, agentes ni procesamiento de audio; no aplica.

## Casos de uso

- Investigación neuroimagen en portátiles Mac: segmentar y parcelar volúmenes cerebrales directamente en un Mac con Apple Silicon sin GPU NVIDIA, usando los pesos MLX y los modos standard o fast.
- Preprocesamiento de pipelines de neuroimagen: generar máscaras y tablas de volumen y QC para cohortes de estudio antes de análisis morfométricos posteriores, aprovechando los ficheros separados de parcellation y QC.
- Control de calidad automatizado de adquisiciones: usar `synthseg_qc_2.0` para detectar volúmenes problemáticos antes de pasarlos a etapas de análisis más costosas.
- Segmentación de casos con contraste heterogéneo (RM T1/T2, TC): el modo robusto en cascada (`synthseg_robust_2.0`) está pensado para imágenes con peor calidad o patología.
- Integración en herramientas de escritorio y flujos MCP: la CLI de MedMLX y el servidor MCP permiten invocar la segmentación desde scripts locales o agentes de automatización.
- Reproducibilidad de experimentos: fijar una revisión concreta (`--revision 107699f8aa8d069640bff56ff92de022636e2cb6`) y descargar los pesos con `hf download` para garantizar que la conversión MLX se ejecuta de forma determinista en diferentes máquinas Apple Silicon.
- Docencia y prototipado: con 0,4 GB de pesos y soporte MLX nativo, es viable ejecutar demostraciones en aula o laboratorio sobre equipos de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la comparación de los pesos convertidos frente a los originales H5 en una imagen anatómica de test, con salidas idénticas en los modos standard, fast, robust, v1 y v1-fast. No se proporcionan métricas cuantitativas (Dice, ASSD, volúmenes de error) ni tiempos de ejecución.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte CUDA ni CPU x86 en el repo de esta conversión.
- VRAM/memoria unificada: no disponible cifra oficial; el repo pesa 0,4 GB en disco y los pesos son float32, pero el consumo en ejecución depende del tamaño del volumen de entrada y de la variante escogida.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra); el tamaño de la memoria unificada condiciona el tamaño de volumen procesable.
- Sin GPU Apple Silicon: no hay ruta oficial en este repo para ejecutarlo; el modelo original funciona con TensorFlow/Keras y CUDA en GPUs NVIDIA.
- Opciones de despliegue: paquete Python `synthseg-mlx` (>=0.6.1), CLI `medmlx` con extra `segment` y servidor MCP (`medmlx[segment,mcp]`), o descarga manual de pesos y paso de `weights_path`.
- Latencia y throughput: no disponibles. El modo fast está concebido para reducir el tiempo de inferencia respecto al standard, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Frameworks | Variantes | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/synthseg-mlx (esta ficha) | MLX (Apple Silicon) | standard, fast, robust, v1, v1-fast, parcellation, QC | FreeSurfer Software License | Hugging Face, PyPI, GitHub |
| SynthSeg original (BBillot/SynthSeg) | TensorFlow/Keras | según repo original | FreeSurfer Software License | GitHub |
| FreeSurfer mri_synthseg v8.2.0 | FreeSurfer | standard, robust, parcellation, QC | FreeSurfer Software License | FreeSurfer |
| Otras herramientas de segmentación cerebral (por ejemplo, FastSurfer) | PyTorch / FreeSurfer | no disponible en esta información | distinta | no disponible |

El elemento diferencial de esta conversión es el soporte nativo de Apple Silicon mediante MLX; el modelo subyacente (pesos) es el mismo que el de FreeSurfer v8.2.0. No se dispone de comparativas cuantitativas de rendimiento en esta información.

## Limitaciones y advertencias

- Pesos convertidos, no reentrenados: la validez clínica y de rendimiento depende íntegramente del trabajo original de SynthSeg y de los pesos de FreeSurfer v8.2.0.
- Validación limitada: la comprobación publicada se basa en una única imagen de test, no en una cohorte. No hay métricas de Dice ni de error volumétrico en esta ficha.
- Uso en investigación: la licencia FreeSurfer Software License impone condiciones (atribución obligatoria al General Hospital Corporation y a los autores originales, reproducción del aviso de licencia en copias y redifusiones). Revisar el texto completo antes de cualquier uso comercial o clínico.
- El resultado no es apto para diagnóstico clínico sin revisión humana; el propio autor indica "research use only; outputs require human review".
- Requiere hardware Apple Silicon: no hay un camino documentado en este repo para GPUs NVIDIA o CPU x86.
- El repo siempre requiere los ficheros de parcellation y QC, incluso cuando la parcellation está desactivada; esto implica descargar y cargar más pesos de los que aparenta el modo simple.
- No aplican sesgos lingüísticos ni riesgo de alucinación en sentido estricto, pero sí existe riesgo de fallos de segmentación en volúmenes con artefactos, contraste extremo o anatomía alterada, especialmente fuera del modo robusto.
- No se documentan cuantizaciones (GGUF, int8, etc.), ni cifras de memoria, ni tiempos de ejecución; quienes necesiten optimización de memoria deberán medir en su propio hardware.

## Enlaces

- Repo Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Ficheros del repo: https://huggingface.co/MedMLX/synthseg-mlx/tree/main
- Página del modelo: https://medmlx.org/models/synthseg-mlx/
- Página general de modelos MedMLX: https://medmlx.org/models/
- Getting started MedMLX: https://medmlx.org/get-started/
- GitHub de la conversión: https://github.com/MedMLX/synthseg-mlx
- GitHub MedMLX: https://github.com/MedMLX/medmlx
- SynthSeg original (BBillot): https://github.com/BBillot/SynthSeg
- FreeSurfer mri_synthseg v8.2.0: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Artículo original (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
