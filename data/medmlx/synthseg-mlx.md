# MedMLX/synthseg-mlx

## Resumen

SynthSeg MLX es una conversión nativa a MLX de los pesos de SynthSeg, un modelo de segmentación y parcellation cerebral para resonancia magnética (MRI) y tomografía computarizada (CT). El modelo original fue desarrollado por Benjamin Billot y coautores (publicado en Medical Image Analysis, 2023), y esta versión ha sido empaquetada por MedMLX para ejecutarse en Apple Silicon mediante el framework MLX. Los pesos proceden de los checkpoints de Keras distribuidos con FreeSurfer v8.2.0 y no han sido reentrenados: se trata de una conversión de formato a float32 con kernels convolucionales en layout `(out_channels, depth, height, width, in_channels)`.

El modelo resuelve la segmentación automática de estructuras cerebrales en imágenes volumétricas, incluyendo segmentación estándar, rápida, robusta (cascada) y parcellation cortical, además de un módulo de control de calidad (QC). Su relevancia radica en que permite ejecutar un pipeline de neuroimagen clásicamente dependiente de GPU NVIDIA o CPU en hardware Apple Silicon de forma nativa, con un tamaño de repositorio de 0,4 GB y cinco variantes de pesos en formato safetensors.

La ficha describe un modelo de visión por computador médico, no un modelo de lenguaje: no dispone de ventana de contexto, parámetros en el sentido de LLM ni capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D (arquitectura original de SynthSeg, basada en U-Net; detalles exactos no disponibles en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 nativo MLX |
| Idiomas soportados | No aplica (procesa imágenes médicas, no texto) |
| Licencia | FreeSurfer Software License (license: other) |
| Formato de pesos | safetensors (float32, layout MLX) |

Variantes incluidas en el repositorio:

| Archivo | Proposito |
|---|---|
| `synthseg_2.0.safetensors` | Segmentación estándar o rápida |
| `synthseg_robust_2.0.safetensors` | Cascada de segmentación robusta |
| `synthseg_1.0.safetensors` | Segmentación SynthSeg 1.0 |
| `synthseg_parc_2.0.safetensors` | Parcellation cortical |
| `synthseg_qc_2.0.safetensors` | Control de calidad |

## Arquitectura y entrenamiento

SynthSeg es una red convolucional 3D entrenada para segmentar imágenes cerebrales de MRI y CT. El método original de Billot et al. (Medical Image Analysis, 2023) se basa en entrenamiento con datos sintéticos generados a partir de un modelo generativo de apariencia, lo que permite generalizar entre dominios de imagen (distintos contrastes de MRI y CT) sin necesidad de reentrenamiento por dominio. La información proporcionada no detalla el número de capas, canales ni el volumen exacto de datos de entrenamiento.

Esta versión de MedMLX no ha sido reentrenada: los pesos son una conversión directa de los checkpoints H5 de Keras distribuidos con FreeSurfer v8.2.0 a safetensors en float32 para MLX. Los kernels convolucionales se reorganizan al layout `(out_channels, depth, height, width, in_channels)` que espera MLX. La validación realizada por el autor consistió en comparar los pesos convertidos con los H5 originales sobre una única imagen anatómica de test, obteniendo máscaras, grids de salida, tablas de volumen y tablas de QC idénticas en las variantes estándar, rápida, robusta, v1 y v1-rápida. El propio autor advierte que se trata de una comprobación de conversión de formato, no de una validación clínica ni poblacional.

## Capacidades

- Segmentación cerebral 3D en MRI y CT con salida de máscaras etiquetadas por región.
- Variante rápida y variante estándar de segmentación.
- Cascada robusta (`robust=True`) para imágenes con peor calidad o dominios difíciles.
- Parcellation cortical (subdivisión de la corteza en regiones).
- Control de calidad (QC) automático de la segmentación.
- Compatibilidad con imágenes en formato NIfTI (`.nii.gz`) como entrada.
- Ejecución nativa en Apple Silicon mediante MLX.
- Interfaz de línea de comandos (CLI) y servidor MCP a través del paquete MedMLX.
- Paquete Python independiente (`synthseg-mlx`) con descarga automática de pesos.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en neuroimagen con Apple Silicon: ejecutar segmentación cerebral completa en un Mac con chip M-series sin depender de CUDA, usando MLX como backend y el paquete `synthseg-mlx` para integrar el pipeline en scripts de análisis.
- Pipeline de parcellation cortical en estudios longitudinales: usar `synthseg_parc_2.0.safetensors` para subdividir la corteza en regiones y comparar volúmenes entre exploraciones de un mismo sujeto a lo largo del tiempo.
- Control de calidad automatizado de segmentaciones: emplear `synthseg_qc_2.0.safetensors` para generar tablas de QC que permitan descartar automáticamente imágenes mal segmentadas antes de análisis posteriores.
- Segmentación robusta de imágenes de baja calidad: activar `robust=True` para procesar MRI con artefactos, bajo contraste o dominios poco habituales mediante la cascada robusta.
- Integración en servidores MCP para asistentes de investigación: exponer la segmentación como herramienta invocable desde un asistente que gestione flujos de análisis de imágenes médicas en local.
- Procesamiento por lotes en estaciones de trabajo macOS: automatizar la segmentación de cohortes de NIfTI mediante la CLI de MedMLX, aprovechando la descarga automática de pesos en el primer uso.
- Prototipado y docencia: usar la variante v1 o la rápida para experimentar con segmentación cerebral en entornos de aprendizaje sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación aportado por el autor es la comparación de los pesos convertidos frente a los H5 originales sobre una imagen anatómica de test, con resultados idénticos en máscaras, grids de salida, tablas de volumen y tablas de QC para las variantes estándar, rápida, robusta, v1 y v1-rápida. El autor indica explícitamente que esta comprobación no constituye una validación clínica ni poblacional.

## Requisitos de hardware

- VRAM/RAM unificada estimada: no disponible en la información proporcionada; el repositorio de pesos ocupa 0,4 GB en float32, por lo que el consumo en inferencia será mayor que el tamaño de los pesos.
- GPU recomendadas: no disponible; el modelo está diseñado para Apple Silicon mediante MLX, no para GPU NVIDIA.
- Compatibilidad con GPU consumer: orientado a chips Apple M-series (memoria unificada); no se indica compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run synthseg`), servidor MCP de MedMLX, paquete Python `synthseg-mlx` (requiere Python 3.13 en los ejemplos), descarga manual con `huggingface-hub` fijando la revisión `107699f8aa8d069640bff56ff92de022636e2cb6`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/synthseg-mlx | No disponible | No aplica | Validación de conversión sobre 1 imagen; sin benchmarks publicados | FreeSurfer Software License | Hugging Face, MLX (Apple Silicon) |
| SynthSeg original (BBillot/SynthSeg) | No disponible | No aplica | Resultados publicados en Medical Image Analysis, 2023 | FreeSurfer Software License | Keras/TensorFlow, checkpoints FreeSurfer |
| SynthSeg en FreeSurfer v8.2.0 | No disponible | No aplica | Integrado en el pipeline de FreeSurfer | FreeSurfer Software License | Distribución FreeSurfer |

La comparativa se limita a las variantes del propio SynthSeg, ya que la información proporcionada no incluye otros modelos de segmentación cerebral comparables.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica "research use only; outputs require human review". No está validado para uso clínico.
- La validación de la conversión se realizó sobre una única imagen anatómica de test; no hay validación poblacional ni clínica de esta versión MLX.
- Los pesos son una modificación de los originales y se redistribuyen bajo la FreeSurfer Software License, que exige que los términos de la licencia acompañen a cualquier copia o sublicencia y que se cite a The General Hospital Corporation.
- No se han publicado benchmarks de rendimiento en la información disponible.
- El modelo está orientado a Apple Silicon (MLX); no se indica soporte para CUDA u otras plataformas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo.
- Riesgo de sesgo y alucinación: no aplica en el sentido de LLM, pero la segmentación puede fallar en dominios de imagen no representados en el entrenamiento original; el autor recomienda revisión humana.
- Restricciones de licencia para uso comercial: la FreeSurfer Software License es royalty-free y no exclusiva, pero impone obligaciones de atribución y propagación de términos; debe revisarse antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/synthseg-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/synthseg-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX synthseg-mlx: https://github.com/MedMLX/synthseg-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/synthseg-mlx/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original de SynthSeg: https://github.com/BBillot/SynthSeg
- Paper original de SynthSeg (Medical Image Analysis, 2023): https://doi.org/10.1016/j.media.2023.102789
- Checkpoints en FreeSurfer v8.2.0: https://github.com/freesurfer/freesurfer/tree/v8.2.0/mri_synthseg
- Licencia FreeSurfer: https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense
