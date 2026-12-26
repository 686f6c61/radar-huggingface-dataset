# MedMLX/swin-unetr-mlx

## Resumen

Swin UNETR para segmentación de órganos abdominales en TC 3D, empaquetado por MedMLX como implementación nativa de MLX para Apple Silicon. El checkpoint original es el bundle `swin_unetr_btcv_segmentation` del consorcio MONAI, basado en el método Swin UNETR de Yucheng Tang y coautores (arXiv:2111.14791). MedMLX no modifica los pesos: los repaqueta para ejecutarse en MLX sobre GPU de Apple mediante Metal, con una CLI y un servidor MCP propios.

El modelo recibe volúmenes de TC abdominal en formato NIfTI y produce una máscara con 13 etiquetas de órganos más fondo. Resuelve la segmentación volumétrica 3D sin necesidad de infraestructura CUDA ni de exportar a ONNX/TensorRT, lo que lo hace relevante para investigadores que trabajan en portátiles y equipos Mac con Apple Silicon y quieren prototipar pipelines de imagen médica en local.

El repositorio ocupa 0,3 GB y se distribuye bajo Apache-2.0. La model card lo declara explícitamente para investigación y educación, sin validación clínica.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin UNETR (transformer con ventanas desplazadas tipo Swin como encoder + decoder UNet con conexiones de salto; segmentación 3D) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; entrada volumétrica NIfTI) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiquetas y documentación); la tarea es de imagen, no de texto |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos nativos MLX (repositorio de 0,3 GB, librería `mlx`); el formato exacto de fichero no se detalla en la información disponible |

## Arquitectura y entrenamiento

Swin UNETR es una red de segmentación 3D que sustituye el encoder convolucional de una UNet por un transformer Swin con atención por ventanas desplazadas, manteniendo un decoder tipo UNet con conexiones de salto que reconstruye la máscara a resolución completa. El método se presentó en "Self-Supervised Pre-Training of Swin Transformers for 3D Medical Image Analysis" (Tang et al., 2021, arXiv:2111.14791), que propone preentrenamiento autosupervisado sobre volúmenes médicos antes del ajuste fino supervisado.

Los pesos incluidos son los del bundle BTCV de MONAI, entrenados sobre el conjunto de segmentación abdominal BTCV para predecir 13 estructuras más fondo. MedMLX no ha reentrenado ni ajustado el modelo: solo ha portado la inferencia a MLX para ejecución nativa en Apple Silicon con Metal. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a un modelo discriminativo de segmentación).

## Capacidades

- Segmentación 3D de órganos abdominales en TC: entrada NIfTI, salida de 13 etiquetas de órgano más fondo.
- Procesamiento volumétrico completo, no切片 2D aisladas: la arquitectura Swin UNETR opera sobre el volumen 3D.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integración como servidor MCP y CLI (`medmlx run`) para automatizar pipelines.
- Descarga de pesos con revisión fijada (pinned revision) desde Hugging Face Hub.
- No soporta generación de texto, tool calling, agentes, visión general ni capacidades multilingües de lenguaje: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Prototipado de pipelines de segmentación abdominal en portátiles Mac: investigadores que necesitan procesar TC NIfTI sin GPU NVIDIA pueden ejecutar `medmlx run swin-unetr` directamente sobre Apple Silicon, con el checkpoint de MONAI como referencia estable.
- Verificación de resultados antes de enviar a producción: usar la segmentación local como baseline para comparar con modelos propios o para revisar máscaras de un caso concreto en un entorno de investigación.
- Integración en flujos de trabajo con MCP: el servidor MCP de MedMLX permite exponer la segmentación como herramienta a agentes o asistentes que necesiten procesar estudios de imagen en local.
- Automatización de experimentos de investigación: la CLI y la API Python (`from swin_unetr_mlx import run`) permiten lanzar lotes de inferencia sobre directorios de NIfTI y guardar máscaras en un `output_dir`.
- Educación y docencia en imagen médica: al ser un bundle ligero (0,3 GB) y ejecutarse en hardware de consumo, sirve para demostrar segmentación 3D con transformer en cursos y talleres sin infraestructura de servidor.
- Análisis exploratorio de volúmenes de TC para extracción de medidas volumétricas por órgano: la máscara de 13 etiquetas permite calcular volúmenes y comparar entre estudios dentro de un proyecto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (Dice, Hausdorff, etc.) del checkpoint ni comparativas numéricas; únicamente remite al artículo original de Swin UNETR para el método.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio de pesos ocupa 0,3 GB, lo que da una cota inferior del peso en memoria de los parámetros, pero el pico de memoria durante la inferencia 3D depende del tamaño del volumen y no se especifica.
- GPU recomendadas: Apple Silicon con Metal (requisito del paquete MLX). No se mencionan GPU NVIDIA, A100, H100 ni RTX como soportadas por esta implementación nativa.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada, según la orientación del proyecto ("on-device medical imaging AI for Apple Silicon"); no se detallan modelos concretos ni mínimos de memoria.
- Opciones de despliegue: MLX nativo en Apple Silicon; CLI de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`) y paquete standalone `swin-unetr-mlx>=0.5.1`; servidor MCP de MedMLX. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/swin-unetr-mlx | Swin UNETR (MLX) | Segmentación TC abdominal 3D | Volumen NIfTI 3D | Apache-2.0 | Hugging Face, MLX |
| MONAI/swin_unetr_btcv_segmentation | Swin UNETR (PyTorch) | Segmentación TC abdominal 3D | Volumen NIfTI 3D | Apache-2.0 (según repo original) | Hugging Face, MONAI model zoo |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo de este repositorio es un repaquete del bundle de MONAI; la diferencia principal no está en rendimiento ni en pesos, sino en el runtime (MLX/Metal frente a PyTorch/CUDA). No se han encontrado en la información proporcionada otros modelos comparables con datos de benchmarks para una comparativa numérica.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use." No debe usarse en decisiones diagnósticas ni en producción sanitaria sin validación regulatoria.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre BTCV, puede degradarse en dominios de imagen distintos (otras modalidades, protocolos de adquisición o poblaciones diferentes).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí en el de etiquetas incorrectas o fragmentadas en órganos no representados en el conjunto de entrenamiento; el modelo siempre asigna una de las 14 clases (13 órganos + fondo).
- Limitaciones de idioma: no es un modelo de lenguaje; la única relevancia lingüística es la documentación y las etiquetas en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la recomendación del autor es solo investigación y educación; el uso clínico queda fuera de lo validado.
- Dependencia de plataforma: la implementación MLX requiere Apple Silicon y Metal; no hay ruta CUDA documentada en este repositorio.
- Versión de Python fijada a 3.13 en las instrucciones de instalación de la CLI.
- Repositorio de tamaño reducido (0,3 GB) y con 152 descargas: comunidad y soporte limitados.
- Las descargas de pesos se fijan a una revisión concreta del repositorio de Hugging Face; conviene reproducir esa revisión en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/swin-unetr-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/swin-unetr-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX/swin-unetr-mlx: https://github.com/MedMLX/swin-unetr-mlx
- Repositorio GitHub de la CLI MedMLX: https://github.com/MedMLX/medmlx
- Artículo original de Swin UNETR (arXiv:2111.14791): https://arxiv.org/abs/2111.14791
- Repositorio original Project-MONAI/model-zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales MONAI/swin_unetr_btcv_segmentation: https://huggingface.co/MONAI/swin_unetr_btcv_segmentation/tree/e3e994c2b1438f84f431162a6b319f2819500c65
- Documentación de ejecución en el README de MedMLX: https://github.com/MedMLX/swin-unetr-mlx/blob/main/README.md#run
- Artículo de MedMLX (medRxiv, DOI 10.64898/2026.10.28.26366762): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Licencia: https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/LICENSE
- Avisos (NOTICE): https://huggingface.co/MedMLX/swin-unetr-mlx/blob/main/NOTICE
- Ficheros del repositorio: https://huggingface.co/MedMLX/swin-unetr-mlx/tree/main
- Conjunto AMOS22 (imágenes de ejemplo, Yuanfeng Ji et al., Zenodo, CC BY-SA 4.0): https://doi.org/10.5281/zenodo.7262581
