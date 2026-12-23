# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet renal CECT MLX es un checkpoint de segmentación de imágenes médicas que identifica cinco estructuras renales a partir de tomografía computarizada (CT) con contraste en tres fases (arterial, venosa y excretora). El modelo original procede del bundle `renalStructures_CECT_segmentation` del consorcio MONAI, construido sobre la arquitectura SegResNet de Andriy Myronenko, y esta versión lo reempaqueta para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX.

El problema que resuelve es la delineación automática de estructuras renales en estudios de TC multifase, una tarea relevante en radiología cuantitativa, planificación quirúrgica y flujos de investigación oncológica (el ejemplo de la model card usa el dataset CPTAC-CCRCC). Su relevancia actual radica en que permite inferencia local en hardware de consumo Apple (Metal), sin depender de GPU dedicadas ni de servicios en la nube, lo que facilita prototipado e investigación reproducible en portátiles y equipos de sobremesa con chip Apple.

La arquitectura es una red neuronal convolucional 3D de tipo encoder-decoder con regularización por autoencoder (SegResNet), orientada a segmentación volumétrica. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache-2.0, con la advertencia explícita de que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet (CNN 3D encoder-decoder con regularización por autoencoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX; el repo ocupa 0,1 GB) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la tarea es de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (nativo para Apple Silicon); checkpoint derivado de MONAI |
| Entrada | TC trifásico (arterial, venosa, excretora) en NIfTI (`.nii.gz`) con la misma rejilla de vóxeles |
| Salida | Máscara con cinco etiquetas de estructuras renales |
| Librería | mlx |
| Pipeline | image-segmentation |
| Modelo base | MONAI/renalStructures_CECT_segmentation |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SegResNet es una red convolucional 3D con estructura encoder-decoder y conexiones de salto, propuesta por Andriy Myronenko en "3D MRI Brain Tumor Segmentation Using Autoencoder Regularization" (arXiv:1810.11654). Su innovación principal es el uso de un autoencoder auxiliar que regulariza el entrenamiento de la rama de segmentación, mejorando la generalización en volúmenes médicos con pocos datos etiquetados. El modelo procesa volúmenes 3D completos y produce una segmentación densa por vóxel.

Este repositorio no entrena un modelo nuevo: reempaqueta los pesos publicados por el consorcio MONAI en el bundle `renalStructures_CECT_segmentation` para ejecutarlos con MLX en Apple Silicon (Metal). La tarea concreta es la segmentación de estructuras renales en TC con contraste trifásico, tomando como entrada las fases arterial, venosa y excretora simultáneamente, que deben compartir la misma rejilla de vóxeles. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación).

## Capacidades

- Segmentación volumétrica 3D de estructuras renales en TC con contraste.
- Procesamiento conjunto de tres fases de contraste (arterial, venosa y excretora) como entrada multimodal.
- Producción de cinco etiquetas de estructuras renales por vóxel.
- Inferencia nativa en Apple Silicon mediante MLX y Metal, sin GPU dedicada.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- Uso programático mediante la API de Python del paquete `segresnet-mlx`.
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades de agentes: es un modelo exclusivamente de segmentación de imagen.

## Casos de uso

- Investigación en imagen renal oncológica: segmentar estructuras renales en cohortes de TC trifásico (por ejemplo, CPTAC-CCRCC) para extraer volúmenes y métricas cuantitativas por paciente, aprovechando que el modelo procesa las tres fases de forma conjunta.
- Prototipado en portátil Apple: desarrollar y validar pipelines de segmentación directamente en un Mac con chip Apple mediante MLX, sin necesidad de infraestructura con GPU NVIDIA.
- Radiómica y extracción de características: generar máscaras de estructuras renales como paso previo al cálculo de características radiómicas o al análisis de textura en estudios de investigación.
- Planificación quirúrgica asistida en investigación: obtener superficies 3D de estructuras renales (como muestra la model card con superficies renales predichas) para visualización y estudio de casos.
- Automatización de flujos con MCP: integrar la segmentación en un servidor MCP de MedMLX para encadenar descarga de pesos, inferencia y exportación de máscaras en un pipeline reproducible.
- Evaluación comparativa de métodos: usar el checkpoint como línea base reproducible en estudios que comparen algoritmos de segmentación renal sobre TC multifase.
- Docencia y formación: ilustrar conceptos de segmentación 3D y arquitecturas encoder-decoder con regularización por autoencoder en entornos de educación con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con Metal (requisito del runtime MLX). No se indica compatibilidad con GPU NVIDIA, AMD ni con CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon (Mac con chip M-series); no se especifican modelos mínimos concretos.
- Opciones de despliegue: paquete Python `segresnet-mlx` (>=0.7.0), CLI de MedMLX (`medmlx run segresnet-renal-cect`), servidor MCP de MedMLX y descarga de pesos con `huggingface-hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Entorno: Python 3.13, Apple Silicon, Metal.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | SegResNet 3D en MLX | TC trifásico (arterial, venosa, excretora) | Apache-2.0 | Hugging Face (MLX, Apple Silicon) | Reempaquetado para MLX; no validado para uso clínico |
| MONAI/renalStructures_CECT_segmentation | SegResNet 3D (bundle MONAI) | TC trifásico | no disponible en la información proporcionada | Hugging Face / MONAI model-zoo | Modelo original del que deriva este checkpoint; runtime MONAI/PyTorch |
| Otros modelos de segmentación renal en TC | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- Requiere que las tres fases de TC compartan la misma rejilla de vóxeles; entradas desalineadas o con metadatos inconsistentes pueden producir resultados incorrectos.
- Dependencia de plataforma: el runtime es MLX, por lo que la inferencia nativa está restringida a Apple Silicon con Metal; no hay soporte documentado para CUDA u otras GPU.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un dataset concreto (el bundle MONAI y, en el ejemplo, CPTAC-CCRCC), el rendimiento puede degradarse en poblaciones, protocolos de adquisición o equipos de TC distintos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas o incompletas en casos fuera de distribución; se recomienda revisión cualitativa.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero la advertencia de "no validado para uso clínico" debe respetarse; no debe emplearse en decisiones diagnósticas o terapéuticas sin validación regulatoria adicional.
- El repositorio es un reempaquetado: los pesos y el modelo son del consorcio MONAI; cualquier cita debe dirigirse al paper original (arXiv:1810.11654) y al repositorio de MONAI.
- No se proporcionan métricas de rendimiento (Dice, etc.) en la información disponible, lo que impide evaluar su precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/segresnet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de segresnet-mlx: https://github.com/MedMLX/segresnet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Paper original de SegResNet: https://arxiv.org/abs/1810.11654
- Repositorio original en MONAI model-zoo: https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation
- Pesos originales: https://huggingface.co/MONAI/renalStructures_CECT_segmentation/tree/8ccbcd9573c004dc435d1913c0459ccd1a110ed1
- Dataset de ejemplo CPTAC-CCRCC: https://doi.org/10.7937/k9/tcia.2018.oblamn27
- Licencia: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx/blob/main/NOTICE
