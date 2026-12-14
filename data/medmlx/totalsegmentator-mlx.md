# MedMLX/totalsegmentator-mlx

## Resumen

TotalSegmentator v2 en formato MLX es un modelo de segmentación de imágenes médicas que etiqueta 117 estructuras anatómicas en tomografías computarizadas (TC) de cuerpo completo. El modelo original fue desarrollado por Jakob Wasserthal y colegas, y esta versión ha sido repaquetizada por MedMLX para su ejecución nativa en Apple Silicon mediante el framework MLX. No se trata de un modelo de lenguaje, sino de una red de segmentación basada en nnU-Net entrenada específicamente para imágenes volumétricas de TC.

La relevancia de esta versión radica en que permite ejecutar un modelo médico de segmentación de referencia en hardware de consumo Apple, sin necesidad de GPU dedicadas ni de infraestructura en la nube. El repositorio ocupa 0,8 GB e incluye los pesos convertidos desde los archivos oficiales de TotalSegmentator v2.0.0, con cambios únicamente en nombres y disposición de tensores para adaptarlos a MLX; los modelos no han sido reentrenados.

El modelo ofrece tres modos de ejecución según la resolución espacial (Standard a 1,5 mm, Fast a 3 mm y Coarse a 6 mm), lo que permite ajustar el equilibrio entre precisión y coste computacional. Está orientado a investigación y educación, y no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional de segmentación volumétrica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 (tareas `total` y `body`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net, un framework de segmentación automática que configura de forma adaptativa una red U-Net en función de las características del dataset (espaciado de vóxeles, tamaño de parche, normalización y aumentación de datos). La segmentación se realiza sobre volúmenes de TC, produciendo máscaras para 117 estructuras anatómicas. El modelo se distribuye en varios conjuntos de pesos organizados por carpetas: las carpetas `291`–`295` corresponden al modo Standard (1,5 mm), la carpeta `297` al modo Fast (3 mm), la carpeta `298` al modo Coarse (6 mm) y la carpeta `300` al recorte corporal opcional. Cada carpeta incluye los planes de nnU-Net y los metadatos del modelo.

Los pesos proceden de los archivos oficiales de TotalSegmentator v2.0.0 publicados por el autor original. La conversión realizada por MedMLX solo modifica nombres y layouts de tensores para que MLX pueda cargarlos; no hay reentrenamiento ni ajuste fino. El entrenamiento original se documenta en el paper de Wasserthal et al. (2023) publicado en Radiology: Artificial Intelligence, que describe la segmentación robusta de 104 estructuras anatómicas en TC. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, que además no aplican a este tipo de modelo.

## Capacidades

- Segmentación automática de 117 estructuras anatómicas en TC de cuerpo completo.
- Tres modos de resolución: Standard (1,5 mm), Fast (3 mm) y Coarse (6 mm), que permiten priorizar precisión o velocidad.
- Recorte corporal opcional mediante la carpeta `300`.
- Procesamiento de volúmenes en formato NIfTI (`.nii.gz`) como entrada.
- Salida de máscaras de segmentación por estructura.
- Ejecución nativa en Apple Silicon mediante MLX.
- Integración con la CLI de MedMLX y su servidor MCP.
- Uso mediante API de Python (`totalsegmentator_mlx.run`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en imagen médica: segmentación automática de órganos y estructuras en cohortes de TC para estudios anatómicos o epidemiológicos, aprovechando la ejecución local en Apple Silicon.
- Preprocesamiento de pipelines de radiómica: generación de máscaras por órgano que alimenten extracción de características y modelos posteriores, con los tres modos de resolución para ajustar el coste.
- Docencia y formación: uso en entornos educativos para ilustrar anatomía seccional y validar segmentaciones manuales de estudiantes sin depender de infraestructura en la nube.
- Prototipado rápido en portátiles Mac: desarrollo y prueba de algoritmos downstream (registro, volumetría, visualización 3D) con un modelo de referencia ejecutándose en local.
- Análisis volumétrico de órganos: cálculo de volúmenes por estructura a partir de las máscaras generadas, útil en estudios longitudinales de investigación.
- Integración en herramientas de anotación: generación de segmentaciones preliminares que aceleren el etiquetado manual en proyectos de investigación.
- Automatización de flujos con MCP: uso del servidor MCP de MedMLX para encadenar la segmentación con otras herramientas dentro de un asistente o pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo está diseñado para ejecutarse en memoria unificada de Apple Silicon.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está optimizado para chips Apple Silicon (familias M1, M2, M3, M4 y posteriores).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; el repositorio de pesos ocupa 0,8 GB, aunque el consumo en ejecución depende del volumen de entrada y del modo.
- Opciones de despliegue: MLX, CLI de MedMLX (`medmlx run totalsegmentator`), paquete independiente `totalsegmentator-mlx` (Python 3.13) y servidor MCP de MedMLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Estructuras | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/totalsegmentator-mlx | nnU-Net (MLX) | 117 | Modos 1,5 / 3 / 6 mm | Apache-2.0 | Hugging Face, GitHub |
| TotalSegmentator original (wasserth) | nnU-Net (PyTorch) | 104+ | Configurable | Apache-2.0 (pesos v2) | GitHub, releases |
| Otros modelos de segmentación médica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el TotalSegmentator original, del que esta versión deriva directamente: comparten pesos y arquitectura, y difieren en el runtime (MLX frente a PyTorch) y en el número de estructuras etiquetadas según la documentación (117 en esta versión frente a las 104 del paper original). No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- Riesgo de segmentación incorrecta en anatomías atípicas, artefactos de imagen o protocolos de TC distintos a los del entrenamiento.
- La licencia Apache-2.0 aplica a las tareas `total` y `body`; deben consultarse el NOTICE y el repositorio upstream para la atribución completa.
- El modelo solo procesa imágenes de TC; no admite otras modalidades (RM, PET, ecografía) ni entradas de texto.
- La conversión a MLX no incluye reentrenamiento, por lo que hereda los sesgos y limitaciones del modelo original.
- Dependencia del ecosistema Apple Silicon y MLX; no está pensado para GPUs NVIDIA ni para despliegue en servidores convencionales.
- El rendimiento puede variar según el modo elegido y el tamaño del volumen de entrada.
- No se dispone de información sobre sesgos demográficos específicos ni sobre validación en poblaciones diversas en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/totalsegmentator-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/totalsegmentator-mlx/
- Repositorio GitHub de totalsegmentator-mlx: https://github.com/MedMLX/totalsegmentator-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/totalsegmentator-mlx/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original de TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Pesos originales v2.0.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v2.0.0-weights
- Paper original (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Licencia: https://huggingface.co/MedMLX/totalsegmentator-mlx/blob/main/LICENSE
- NOTICE: https://huggingface.co/MedMLX/totalsegmentator-mlx/blob/main/NOTICE
- Dataset autoPET-III-Lite (ejemplo de uso): https://huggingface.co/datasets/YongchengYAO/autoPET-III-Lite
