# MedMLX/nnunet-brats-mlx

## Resumen

nnunet-brats-mlx es un repositorio de MedMLX que empaqueta los pesos del checkpoint BraTS de nnU-Net para su ejecución nativa en Apple Silicon mediante el framework MLX. No es un modelo de lenguaje, sino un modelo de segmentación de imágenes médicas: recibe cuatro secuencias de resonancia magnética cerebral (T1, T1ce, T2 y FLAIR) en formato NIfTI y genera una máscara de segmentación de regiones tumorales y edema. Los pesos originales son obra de Gowtham Krishnan Murugesan, Jeff Van Oss y Diana McCrumb, entrenados con nnU-Net por Fabian Isensee y coautores; MedMLX únicamente los reempaqueta para MLX sobre Metal.

El interés actual del repositorio radica en que permite ejecutar inferencia de un modelo médico de segmentación 3D directamente en hardware de consumo de Apple (chips de la serie M) sin depender de CUDA ni de infraestructura en la nube. El tamaño del repositorio es de 0,6 GB, lo que lo hace manejable en un portátil. Está orientado a investigación y educación, y el propio autor declara que no ha sido validado para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D auto-configurada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada volumétrica 3D) |
| Tipos de cuantización | no disponible (pesos en formato MLX nativo) |
| Idiomas soportados | inglés (metadatos; no aplica a la tarea) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX nativo (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación biomédica que se auto-configura (preprocesado, arquitectura, entrenamiento e inferencia) para cada tarea. La arquitectura es una U-Net 3D con conexiones de salto, adaptada al dataset BraTS 2021 de segmentación de tumores cerebrales en MRI. La entrada son cuatro volúmenes NIfTI alineados en la misma rejilla de vóxeles (T1, T1ce, T2 y FLAIR), y la salida es una máscara de segmentación de regiones tumorales y edema circundante.

Los detalles concretos de entrenamiento (número de épocas, composición exacta del dataset, esquema de aumento de datos, función de pérdida) no están disponibles en la información proporcionada. El repositorio no incluye información sobre RLHF, DPO ni otras técnicas de alineación, ya que no aplican a un modelo de segmentación. La innovación técnica destacable de este repositorio es la portabilidad de los pesos a MLX, lo que habilita ejecución nativa en Apple Silicon con Metal.

## Capacidades

- Segmentación de tumores cerebrales en MRI a partir de cuatro secuencias (T1, T1ce, T2, FLAIR).
- Procesamiento de volúmenes 3D en formato NIfTI.
- Inferencia nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con un servidor MCP.
- Uso mediante paquete Python independiente (`nnunet-mlx`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en neurooncología: segmentación automática de tumores y edema en cohortes de MRI para estudios retrospectivos, aprovechando la ejecución local en Apple Silicon sin enviar datos a la nube.
- Prototipado de pipelines de imagen médica: integración del modelo en scripts de Python mediante `nnunet_mlx.named_models.brats.run` para validar flujos de preprocesado y postprocesado antes de escalar a infraestructura mayor.
- Educación y docencia: demostración en aula de segmentación 3D con nnU-Net ejecutándose en un portátil con chip M, sin necesidad de GPU dedicada.
- Desarrollo de herramientas clínicas de apoyo (no diagnósticas): generación de máscaras preliminares que un especialista revisa, siempre fuera de un flujo clínico validado.
- Evaluación comparativa de frameworks: uso del checkpoint BraTS como referencia para medir rendimiento de MLX frente a implementaciones CUDA de nnU-Net.
- Automatización de análisis volumétrico: cálculo de volúmenes tumorales a partir de las máscaras generadas en estudios de seguimiento, con revisión humana posterior.
- Integración en agentes o asistentes de investigación: el servidor MCP de MedMLX permite invocar la segmentación desde flujos basados en agentes para tareas de análisis de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier chip de la serie M.
- GPU recomendadas: Apple Silicon (serie M) con soporte Metal; no se mencionan GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon (Mac con chip M).
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run nnunet-brats2021`), servidor MCP de MedMLX y paquete Python `nnunet-mlx>=0.12.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-brats-mlx (este) | nnU-Net 3D | T1, T1ce, T2, FLAIR (NIfTI) | MLX (Apple Silicon) | CC-BY-4.0 | Hugging Face |
| nnU-Net BraTS original (MIC-DKFZ) | nnU-Net 3D | T1, T1ce, T2, FLAIR (NIfTI) | PyTorch (CUDA) | según repositorio original | Zenodo 11582627 / GitHub |
| Otros modelos de segmentación BraTS | no disponible | MRI multimodal | no disponible | no disponible | no disponible |

La diferencia principal frente al nnU-Net original es el runtime: MLX sobre Apple Silicon frente a PyTorch sobre CUDA. Los pesos son los mismos.

## Limitaciones y advertencias

- No validado para uso clínico; el autor lo restringe explícitamente a investigación y educación.
- Requiere que los cuatro volúmenes MRI estén en la misma rejilla de vóxeles; entradas mal alineadas producen resultados incorrectos.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni para CPU convencional en este repositorio.
- Riesgo de sesgo derivado del dataset BraTS 2021 (población, equipos y protocolos de adquisición concretos), no cuantificado en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el uso clínico no está validado.
- El repositorio es un reempaquetado; la responsabilidad científica y la citación corresponden a los autores originales de nnU-Net y del checkpoint BraTS.
- No se proporcionan métricas de rendimiento (Dice, Hausdorff) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Pesos originales (Zenodo): https://zenodo.org/records/11582627
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/NOTICE
