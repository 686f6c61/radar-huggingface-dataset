# MedMLX/segresnet-renal-cect-mlx

## Resumen

SegResNet para segmentación de estructuras renales en TC con contraste (CECT) es un checkpoint de imagen médica empaquetado por MedMLX a partir del bundle `renalStructures_CECT_segmentation` del consorcio MONAI. El modelo original se basa en la arquitectura SegResNet propuesta por Andriy Myronenko, una red convolucional 3D con regularización por autoencoder.

Este repositorio no aporta pesos nuevos: repaqueta los pesos originales de MONAI para ejecutarse de forma nativa con MLX sobre Apple Silicon (Metal). La tarea es la segmentación de cinco estructuras renales a partir de tres fases de TC (arterial, venosa y excretora), con entrada y salida en volumen 3D.

Es relevante porque permite ejecutar inferencia de segmentación médica 3D localmente en ordenadores con chip de Apple, sin GPU dedicada, y porque el repo ocupa solo unos 0,1 GB, lo que facilita la experimentación en investigación y docencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SegResNet (CNN 3D con regularización por autoencoder) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación por vóxel, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiquetado del repo; la tarea es de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos nativos MLX (tamaño del repo: ~0,1 GB) |
| Entrada | Tres volúmenes de TC (arterial, venosa, excretora) en NIfTI (.nii.gz) |
| Salida | Máscara con cinco etiquetas de estructura renal |
| Pipeline | image-segmentation |
| Librería | medmlx |
| Requisito de ejecución | Apple Silicon con Metal, Python 3.13 |

## Arquitectura y entrenamiento

SegResNet es una variante de U-Net 3D con bloques residuales en el encoder y el decoder, e incluye una rama auxiliar de autoencoder que actúa como regularización durante el entrenamiento. Fue propuesta originalmente por Andriy Myronenko para segmentación de tumores cerebrales en RM (arXiv:1810.11654).

En este caso, el checkpoint de MONAI se ha entrenado (o adaptado) para segmentar estructuras renales en TC con contraste multifásico, produciendo cinco etiquetas. No se ha publicado en la información disponible el número de volúmenes de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplica a un modelo de segmentación). La innovación destacable de este repositorio es el port nativo a MLX para ejecución en Apple Silicon, no un cambio en la arquitectura del modelo.

## Capacidades

- Segmentación 3D de cinco estructuras renales a partir de TC con contraste multifásico.
- Fusión implícita de tres fases (arterial, venosa, excretora) siempre que compartan la misma rejilla de vóxeles.
- Inferencia local en Apple Silicon mediante MLX/Metal.
- Integración con el CLI de MedMLX (`medmlx run segresnet-renal-cect`) y con un servidor MCP.
- Uso desde Python mediante el paquete `segresnet-mlx>=0.7.2`.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Investigación en segmentación renal: permite reproducir el pipeline de MONAI localmente en un Mac para experimentos de comparación algorítmica sin acceso a GPU.
- Docencia y formación: ejecutar segmentación 3D real sobre casos públicos (por ejemplo CPTAC-CCRCC) en portátiles Apple Silicon para ilustrar pipelines de imagen médica.
- Prototipado rápido de análisis volumétrico: obtener máscaras renales para medir volúmenes y explorar métricas de segmentación antes de pasar a producción en servidor.
- Desarrollo de aplicaciones on-device: integrar el modelo en herramientas locales con privacidad por diseño, donde los volúmenes de TC no salen del equipo del usuario.
- Integración en agentes con MCP: exponer la segmentación como herramienta a un flujo automatizado (por ejemplo, un asistente que preprocesa estudios y extrae métricas).
- Validación de datos: usar las máscaras como etiquetas de referencia aproximadas para control de calidad de estudios anotados manualmente en un dataset de investigación.
- Benchmarking de rendimiento MLX: medir tiempos de inferencia en distintos chips Apple frente a implementaciones CUDA/PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con Metal; no está pensada para GPU NVIDIA ni CPU x86 (aunque el CLI depende además de Python 3.13).
- Tamaño del repositorio: ~0,1 GB, lo que reduce mucho los requisitos de memoria de almacenamiento frente a otros modelos de imagen médica.
- VRAM/unified memory estimada: no disponible en la información publicada; al ser una CNN 3D, el consumo depende sobre todo del tamaño del volumen de entrada y del parche procesado.
- GPU recomendadas: no aplica en el sentido de NVIDIA/AMD; el público objetivo son equipos con chip Apple (M1 o posterior con soporte Metal).
- Opciones de despliegue: CLI de MedMLX, paquete `segresnet-mlx`, y servidor MCP de MedMLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/segresnet-renal-cect-mlx | Segmentación renal TC | SegResNet 3D | No aplica | Apache-2.0 | Hugging Face, MLX |
| MONAI/renalStructures_CECT_segmentation | Segmentación renal TC | SegResNet 3D | No aplica | No especificada en la info disponible | Hugging Face, PyTorch/MONAI |
| Otros modelos de segmentación 3D (p. ej. nnU-Net) | Segmentación médica 3D | CNN U-Net adaptativa | No aplica | Variable según repositorio | Múltiple |

La diferencia clave entre MedMLX y el bundle original de MONAI es el runtime (MLX frente a PyTorch/MONAI). Los pesos son los mismos, conforme indica la propia model card.

## Limitaciones y advertencias

- Uso previsto: investigación y educación; la model card indica explícitamente que no está validado para uso clínico.
- Los tres volúmenes de TC deben compartir exactamente la misma rejilla de vóxeles; si no, el pipeline falla o produce resultados inválidos.
- Requiere Apple Silicon con Metal y Python 3.13; no hay soporte documentado para CUDA ni para otras plataformas.
- Es una red convolucional 3D: el consumo de memoria escala con el tamaño del volumen, aunque el repo sea pequeño.
- Riesgo de resultados incorrectos en volúmenes con parámetros de adquisición distintos a los de entrenamiento; no se documentan rangos de intensidad ni protocolos de preprocesado en la información pública disponible.
- Licencia Apache-2.0 para los pesos, pero debe citarse el trabajo original de SegResNet y el bundle de MONAI; el repo incluye un fichero NOTICE.
- Al ser un repaquete, cualquier corrección o mejora técnica depende del repositorio upstream de MONAI.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/segresnet-renal-cect-mlx
- Modelo base (MONAI): https://huggingface.co/MONAI/renalStructures_CECT_segmentation
- Repositorio original (model-zoo): https://github.com/Project-MONAI/model-zoo/tree/dev/models/renalStructures_CECT_segmentation
- Paper original (SegResNet): https://arxiv.org/abs/1810.11654
- Página del modelo en MedMLX: https://medmlx.org/models/segresnet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio MedMLX (GitHub): https://github.com/MedMLX/segresnet-mlx
- Repositorio del CLI/MCP: https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Dataset de ejemplo (CPTAC-CCRCC): https://doi.org/10.7937/k9/tcia.2018.oblamn27
