# MedMLX/nnunet-brats-mlx

## Resumen

nnunet-brats-mlx es un repositorio de Hugging Face desarrollado por MedMLX que empaqueta los pesos publicados del modelo nnU-Net entrenado sobre el conjunto BraTS 2021 para la segmentación de tumores cerebrales en resonancia magnética (MRI). No es un modelo de lenguaje, sino una red convolucional de segmentación de imagen médica cuya innovación principal es su portabilidad a Apple Silicon mediante MLX y Metal, permitiendo inferencia en dispositivo local.

El modelo original procede del trabajo de nnU-Net (Isensee et al., Nature Methods 2021) y del checkpoint BraTS de Krishnan Murugesan, Van Oss y McCrumb. MedMLX se limita a recompilar los pesos liberados en Zenodo (11582627) en formato nativo MLX, con un CLI y un servidor MCP para su ejecución en macOS con Python 3.13.

Su relevancia radica en habilitar pipelines de imagen médica exploratoria en hardware de consumo Apple sin depender de GPU dedicadas ni entornos CUDA, algo útil en investigación, docencia y prototipado. El repositorio ocupa 0,6 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional auto-configurada (nnU-Net) para segmentación de imagen médica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX nativo) |
| Idiomas soportados | en (ingles; etiquetas y documentacion) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX nativo (library_name: mlx); pesos originales en Zenodo 11582627 |

| Parametro adicional | Valor |
|---|---|
| Nombre del checkpoint | nnUNet BraTS 2021 / nnunet-brats2021 |
| Modificad de imagen | Image segmentation (MRI cerebral) |
| Entradas | Cuatro secuencias MRI en NIfTI: T1, T1ce, T2 y FLAIR |
| Salida | Mascara de segmentacion de tumores (outputs["mask"]) |
| Plataforma de inferencia | Apple Silicon, Metal, Python 3.13 |
| Tamano del repositorio | 0,6 GB |
| Revision pineada | c361d42c15d4623a59b0c1090ece1c5c462fe243 |
| Descargas registradas | 164 |
| Likes | 0 |
| Fecha de creacion | 2026-10-13 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

nnU-Net (self-configuring medical image segmentation) es una arquitectura U-Net convolucional completa sin atención ni transformers, diseñada para adaptarse automáticamente a las propiedades del dataset (espaciado, padding, profundidad de red, esquema de augmentación). El checkpoint BraTS 2021 segmenta regiones tumorales y edema perilesional a partir de cuatro secuencias MRI referenciadas con los mismos voxeles (T1, T1ce, T2 y FLAIR). No hay datos disponibles en la información proporcionada sobre el volumen concreto de datos de entrenamiento, la composición del dataset BraTS utilizado, ni sobre el uso de RLHF o DPO, que en este tipo de modelo supervisado no aplican.

La única aportación de MedMLX es la recompilación de pesos para MLX, la librería de Apple para computo en Apple Silicon. La modelación en sí, el entrenamiento y los pesos originales pertenecen a los autores originales, citados en la model card: nnU-Net (Isensee et al., Nature Methods 2021) y el checkpoint BraTS de Krishnan Murugesan, Van Oss y McCrumb. No se detallan en la información disponible innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), ya que el modelo no es autorregresivo.

## Capacidades

- Segmentación automática de tumores cerebrales en MRI a partir de cuatro secuencias (T1, T1ce, T2, FLAIR) en formato NIfTI.
- Delimitación de regiones tumorales y edema perilesional, según la ilustración de la model card.
- Inferencia en dispositivo sobre Apple Silicon mediante MLX y Metal.
- Integración con un CLI (`medmlx run nnunet-brats2021 ...`) y con un servidor MCP de MedMLX.
- API de Python: `from nnunet_mlx.named_models.brats import run`.
- Descarga automática de pesos desde el repositorio de Hugging Face en una revisión fijada.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, ni capacidades conversacionales; no dispone de tool calling ni de agentes. El pipeline es exclusivamente `image-segmentation`.

## Casos de uso

- Investigación en neuroimagen: uso del modelo como línea base reproducible para comparar nuevos métodos de segmentación de tumores cerebrales, aprovechando la disponibilidad de pesos nnU-Net BraTS en MLX sobre portátiles Mac.
- Prototipado clínico supervisado: desarrollo de visores o scripts de previsualización de volúmenes segmentados en un entorno local con Apple Silicon, sin infraestructura CUDA.
- Docencia y formación: ejecución en aulas con equipos Mac para explicar pipelines end to end de segmentación de imagen médica con datos BraTS.
- Integración en aplicaciones Mac de escritorio: uso de la librería `nnunet-mlx` dentro de apps nativas para Mac que consumen volúmenes NIfTI y generan máscaras locales.
- Agentes de investigación con MCP: exposición del modelo a través del servidor MCP de MedMLX para que otros flujos (por ejemplo, pipelines automatizados de experimentación) lancen segmentaciones sin salir del entorno.
- Análisis previo a visualización 3D: generación de máscaras que alimenten herramientas de renderizado o cuantificación volumétrica en flujos de investigación.
- Validación de robustez de pipelines: uso del checkpoint como referencia fija para pruebas de preprocesado (reorientación, remuestreo) sobre las cuatro secuencias MRI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (Dice, sensibilidad, etc.) del checkpoint BraTS ni comparaciones con otros métodos.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con soporte Metal (Python 3.13).
- Peso del repositorio: 0,6 GB; la memoria de trabajo efectiva para inferencia 3D sobre cuatro volúmenes NIfTI depende del tamaño de los volúmenes y del esquema de parches de nnU-Net, y no se detalla en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; la intención de MedMLX es ejecución en Apple Silicon. No está admitida (por la vía MLX aquí distribuida) la ejecución sobre CUDA.
- Compatibilidad con GPU de consumo: sí, sobre Apple Silicon; no se indica soporte ni rutas de ejecución para RTX 4090, A100 ni H100 en la información disponible.
- Opciones de despliegue: paquete `nnunet-mlx>=0.13.0`, CLI `medmlx` con extra `segment,mcp`, servidor MCP de MedMLX y `huggingface-hub` para descarga manual de pesos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-brats-mlx (este) | nnU-Net BraTS 2021 (segmentación MRI) | Apple Silicon vía MLX | Sí, en este repo | CC-BY-4.0 | Hugging Face MedMLX |
| nnU-Net original (MIC-DKFZ/nnUNet) | nnU-Net genérico | PyTorch (CUDA/CPU) | Repositorio oficial | Segun repo original (no detallada aqui) | GitHub MIC-DKFZ |
| Checkpoint BraTS original | nnU-Net BraTS | PyTorch | Zenodo 11582627 | Segun Zenodo (no detallada aqui) | Zenodo 11582627 |
| Otros segmentadores BraTS (p. ej. mri_segmenters en MONAI) | Redes varias (U-Net, V-Net, etc.) | PyTorch | Repositorios varios | Diversas | no disponible en la informacion proporcionada |

Nota: los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Riesgo de mala segmentación: al ser un modelo de segmentación no autorregresivo no "alucina" texto, pero puede producir máscaras incorrectas en casos fuera de la distribución de entrenamiento (secuencias ponderadas distintas, artefactos, tumores atípicos).
- Requisitos de entrada: las cuatro secuencias MRI (T1, T1ce, T2 y FLAIR) deben estar en la misma rejilla de voxeles; las claves del diccionario nombran cada canal.
- Plataforma: la vía de inferencia publicada asume Apple Silicon, Metal y Python 3.13; en otros entornos puede no ser directamente ejecutable.
- Licencia: CC-BY-4.0 exige atribución; cumplir los avisos del fichero NOTICE y citar los autores originales del checkpoint y de nnU-Net.
- Sesgos conocidos: no disponibles en la información proporcionada; se desconoce la distribución demográfica y de protocolos de adquisición del dataset BraTS utilizado.
- Idiomas: solo inglés en la documentación y etiquetas; el modelo no es lingüístico.
- Idiomas o contexto: no aplica más allá de la ausencia de capacidades textuales.
- En producción: cualquier uso que asuma fiabilidad diagnóstica o clasificación precisa del grado tumoral requiere validación propia y supervisión experta.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Ficheros del repositorio: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/main
- Licencia (CC-BY-4.0): https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/NOTICE
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx (MedMLX): https://github.com/MedMLX/nnunet-mlx
- Documentación de ejecución de MedMLX: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Repositorio original de nnU-Net (MIC-DKFZ): https://github.com/MIC-DKFZ/nnUNet
- Artículo original de nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Artículo original de nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Pesos originales en Zenodo: https://zenodo.org/records/11582627
- Artículo de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Preprint de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
