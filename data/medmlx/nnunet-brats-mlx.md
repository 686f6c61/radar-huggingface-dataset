# MedMLX/nnunet-brats-mlx

## Resumen

`MedMLX/nnunet-brats-mlx` es un repositorio que empaqueta los pesos del checkpoint BraTS de nnU-Net para su ejecución nativa en MLX sobre Apple Silicon. El modelo original, desarrollado por Fabian Isensee y coautores (nnU-Net), con el checkpoint BraTS entrenado por Gowtham Krishnan Murugesan, Jeff Van Oss y Diana McCrumb, resuelve la segmentación automática de tumores cerebrales a partir de cuatro secuencias de resonancia magnética (T1, T1ce, T2 y FLAIR) en formato NIfTI.

La relevancia de este repositorio radica en que permite ejecutar un modelo de segmentación médica validado en la literatura (nnU-Net, Nature Methods 2021) directamente en hardware Apple Silicon mediante Metal, sin depender de CUDA ni de infraestructura en la nube. El tamaño del repositorio es de 0,6 GB y la librería de inferencia es MLX.

Se trata de un modelo de segmentación de imágenes y no de un modelo de lenguaje: no tiene parámetros de tipo transformer generativo, ni ventana de contexto, ni capacidades de generación de texto. Las filas de la tabla de especificaciones que no aplican a esta categoría se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional U-Net auto-configurada para segmentación biomédica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos MLX (repositorio de 0,6 GB; revisión fijada `c361d42c15d4623a59b0c1090ece1c5c462fe243`) |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación biomédica que se auto-configura (preprocesado, arquitectura, entrenamiento e inferencia) a partir de las propiedades del dataset. La arquitectura es una red convolucional de tipo U-Net con conexiones de salto, entrenada específicamente sobre el dataset BraTS 2021 para segmentar regiones tumorales cerebrales. Los detalles concretos de número de capas, canales, tokens de entrenamiento y composición del dataset no están disponibles en la información proporcionada; el repositorio remite al paper original de nnU-Net (arXiv:1809.10486 y Nature Methods 2021) y a los pesos originales en Zenodo (registro 11582627).

Este repositorio no entrena un modelo nuevo: repaqueta los pesos liberados por el equipo de nnU-Net para ejecutarlos en MLX sobre Apple Silicon con Metal. La innovación técnica del repositorio es la portabilidad a hardware Apple y la integración con la CLI y el servidor MCP de MedMLX, que descargan los pesos en la primera ejecución desde una revisión fijada del repositorio.

## Capacidades

- Segmentación de tumores cerebrales en resonancia magnética a partir de cuatro secuencias: T1, T1ce, T2 y FLAIR.
- Entrada en formato NIfTI (`.nii.gz`) con las cuatro volúmenes alineados en la misma rejilla de vóxeles.
- Salida de máscara de segmentación de las regiones tumorales y el edema circundante.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin CUDA.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos automatizados.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión por computador especializado en segmentación.

## Casos de uso

- Investigación en neuroimagen: uso del checkpoint BraTS para reproducir experimentos de segmentación tumoral en entornos Apple Silicon sin GPU NVIDIA, aprovechando que los pesos son los originales de nnU-Net.
- Docencia y formación: ejecución local en un portátil Apple para demostrar el pipeline completo de segmentación (carga de NIfTI, inferencia, máscara de salida) en asignaturas de imagen médica.
- Prototipado de herramientas clínicas de apoyo: generación de máscaras preliminares de tumor y edema para revisión por parte de especialistas, siempre en contexto de investigación y no de uso clínico validado.
- Automatización de pipelines de análisis: integración mediante el servidor MCP de MedMLX para encadenar la segmentación con etapas posteriores de volumetría o extracción de características radiómicas.
- Comparación de métodos: uso como línea base de referencia frente a otros modelos de segmentación, dado que nnU-Net es un estándar ampliamente citado en la literatura.
- Procesado por lotes en local: ejecución de la CLI `medmlx run nnunet-brats2021` sobre directorios de estudios para generar máscaras de forma reproducible con una revisión de pesos fijada.
- Desarrollo de aplicaciones de escritorio: incorporación del paquete `nnunet-mlx` en herramientas nativas de macOS que requieran inferencia sin conexión y sin enviar datos de imagen a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips de la familia M) con Metal; el repositorio está etiquetado como `apple-silicon` y usa la librería MLX.
- VRAM unificada estimada: no disponible de forma explícita; el repositorio de pesos ocupa 0,6 GB, por lo que el modelo es manejable en equipos Apple Silicon con memoria unificada moderada, aunque el consumo real durante la inferencia sobre volúmenes 3D no está documentado en la información proporcionada.
- GPU recomendadas: no disponible; el modelo está orientado a GPU integradas de Apple Silicon, no a A100, H100 ni RTX.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: CLI de MedMLX (`medmlx run nnunet-brats2021`), paquete Python `nnunet-mlx>=0.12.0` y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Entorno: Python 3.13; los pesos se descargan en la primera ejecución desde la revisión fijada `c361d42c15d4623a59b0c1090ece1c5c462fe243`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/nnunet-brats-mlx | Segmentación de tumores cerebrales (nnU-Net BraTS) en MLX | no disponible | no aplica | CC-BY-4.0 | Hugging Face, ejecución local en Apple Silicon |
| nnU-Net BraTS original (MIC-DKFZ) | Segmentación de tumores cerebrales (nnU-Net BraTS) | no disponible | no aplica | según repositorio original (no disponible en la información) | GitHub MIC-DKFZ/nnUNet y pesos en Zenodo 11582627 |
| Otros modelos de segmentación BraTS | Segmentación de tumores cerebrales | no disponible | no aplica | no disponible | no disponible |

La comparativa se limita al modelo original de nnU-Net, del que este repositorio es un repaqueteado para MLX; no se dispone de datos de benchmarks ni de parámetros para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y educación; el propio autor indica que no está validado para uso clínico.
- No debe utilizarse como herramienta de diagnóstico ni para decisiones médicas sin validación adicional y supervisión profesional.
- Requiere que los cuatro volúmenes MRI (T1, T1ce, T2, FLAIR) estén en la misma rejilla de vóxeles y en formato NIfTI; entradas mal alineadas o con canales incorrectos producen resultados inválidos.
- Dependencia de hardware Apple Silicon y Metal: no se ofrece soporte para CUDA ni para GPU NVIDIA en este repositorio.
- Los pesos se descargan desde una revisión fijada; cambios en el repositorio o en la disponibilidad de la revisión pueden afectar a la reproducibilidad.
- Riesgo de sesgo y de generalización limitada a la distribución del dataset BraTS 2021; no hay información sobre el rendimiento en poblaciones o equipos de adquisición distintos.
- La licencia CC-BY-4.0 exige atribución; deben citarse el paper de nnU-Net y, si se usa MedMLX, el paper de MedMLX.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar el rendimiento cuantitativo en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original de nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original de nnU-Net (Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- Paper original de nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Pesos originales en Zenodo: https://zenodo.org/records/11582627
- Licencia: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/NOTICE
