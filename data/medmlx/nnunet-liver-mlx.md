# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un repositorio de Hugging Face que empaqueta los pesos del modelo nnU-Net para segmentación de hígado y tumores hepáticos en TC 3D, convertidos al formato MLX para su ejecución nativa en Apple Silicon. El modelo original fue desarrollado por Fabian Isensee y coautores (MIC-DKFZ) y el checkpoint de hígado es obra de Abbu J; este repositorio, mantenido por MedMLX, no entrena un modelo nuevo, sino que redistribuye los pesos publicados en Zenodo (registro 18807203) en un formato ejecutable con la librería MLX.

Se trata de un modelo de segmentación de imágenes médicas (pipeline `image-segmentation`) que toma volúmenes de TC en formato NIfTI y produce máscaras de segmentación de hígado y tumor. Su relevancia radica en que permite inferencia local en hardware Apple Silicon (Metal) sin depender de GPUs NVIDIA ni de servicios en la nube, lo que facilita flujos de investigación y educación con datos clínicos sensibles.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia CC-BY-4.0. Está etiquetado para investigación y educación, y el propio autor indica explícitamente que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D auto-configurada para segmentación biomédica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos MLX (formato nativo de la librería MLX); el modelo original usa pesos nnU-Net |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación biomédica publicado en Nature Methods (2021) que configura automáticamente la arquitectura, el preprocesado y el esquema de entrenamiento en función del dataset. La arquitectura es una red convolucional 3D del tipo U-Net con normalización por instancias y conexiones residuales, adaptada al volumen de entrada mediante un pipeline de preprocesado automático (reorientación, reescalado de espaciado y normalización de intensidades).

El entrenamiento y los pesos originales corresponden al checkpoint de hígado y tumor de nnU-Net, publicado en Zenodo (registro 18807203) y atribuido a Abbu J. Este repositorio no aporta información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre el uso de técnicas de ajuste como RLHF o DPO, que no aplican a un modelo de segmentación. La innovación técnica de este repositorio es la conversión y el empaquetado de los pesos para ejecución nativa en MLX sobre Apple Silicon con Metal, con una API de Python (`nnunet_mlx.named_models.liver.run`) y un CLI/MCP server de MedMLX.

## Capacidades

- Segmentación de hígado y tumor hepático en volúmenes de TC 3D en formato NIfTI.
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Ejecución mediante CLI de MedMLX (`medmlx run nnunet-liver`) o mediante el paquete independiente `nnunet-mlx`.
- API de Python que devuelve la ruta de la máscara de salida (`result["outputs"]["mask"]`).
- Descarga automática de pesos desde Hugging Face en una revisión fijada.
- Integración con un servidor MCP de MedMLX (según la documentación del repositorio).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en imagen médica: segmentación automática de hígado y tumores en cohortes de TC para estudios de volumetría y seguimiento, ejecutada localmente en un Mac con Apple Silicon para evitar el envío de datos clínicos a la nube.
- Educación y formación radiológica: generación de máscaras de referencia sobre casos de TC para comparar con anotaciones manuales en entornos docentes, aprovechando que la licencia CC-BY-4.0 permite redistribución con atribución.
- Prototipado de pipelines de radiómica: extracción de regiones de interés (hígado y tumor) como paso previo al cálculo de características radiómicas, usando la API de Python del paquete `nnunet-mlx`.
- Integración en flujos de trabajo con agentes: el servidor MCP de MedMLX permite invocar la segmentación desde asistentes compatibles con MCP, útil para automatizar tareas de preprocesado en investigación.
- Evaluación comparativa de frameworks: servir como referencia para medir el rendimiento de nnU-Net en MLX frente a la implementación original en PyTorch sobre el mismo volumen de TC.
- Desarrollo de herramientas de visualización: generar máscaras NIfTI de hígado y tumor para alimentar visores o cuadernos de análisis en proyectos de código abierto, con la obligación de citar nnU-Net y MedMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio está orientado a memoria unificada de Apple Silicon (MLX sobre Metal), no a VRAM dedicada de GPU.
- GPU recomendadas: Apple Silicon con soporte Metal (la model card indica "Apple Silicon · Metal · Python 3.13"); no se especifican modelos concretos de chip.
- Compatibilidad con GPU de consumo: el modelo está diseñado para chips de Apple Silicon, no para GPUs NVIDIA o AMD de consumo.
- Opciones de despliegue: CLI de MedMLX (`medmlx run nnunet-liver`), paquete Python `nnunet-mlx>=0.12.0`, servidor MCP de MedMLX y descarga manual de pesos con `huggingface-hub` en la revisión `3305c7d4ced25e41fbd47a62de52971e6624eaf5`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnunet-liver-mlx (este repositorio) | nnU-Net 3D para hígado y tumor en TC | MLX (Apple Silicon) | CC-BY-4.0 | Hugging Face, 149 descargas |
| nnU-Net original (MIC-DKFZ) | nnU-Net 3D, framework general | PyTorch | no disponible en la información proporcionada | GitHub MIC-DKFZ/nnUNet y pesos en Zenodo 18807203 |
| Otros modelos de segmentación hepática | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado en la información disponible es el nnU-Net original de MIC-DKFZ, del que este repositorio es un repackaging de pesos; la diferencia principal es el runtime (MLX frente a PyTorch) y el hardware objetivo (Apple Silicon frente a GPU NVIDIA/CPU).

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Sesgos conocidos: no disponible; al ser un modelo entrenado con un dataset concreto de TC hepático, su generalización a otras poblaciones, protocolos de adquisición o equipos no está documentada en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o negativos en la segmentación de tumores, sin métricas publicadas en este repositorio.
- Limitaciones de contexto o idioma: no aplica contexto de texto; el modelo procesa volúmenes de TC y las etiquetas del repositorio figuran en inglés.
- Restricciones de licencia: CC-BY-4.0 exige atribución; es necesario citar nnU-Net (Isensee et al., 2021) y, si se usa MedMLX, su artículo (Sandoval et al., 2026). El repositorio incluye un archivo NOTICE con avisos adicionales.
- Caveat para producción: el repositorio declara `inference: false` en los metadatos, por lo que no se ofrece inferencia gestionada en Hugging Face; la ejecución requiere el paquete `nnunet-mlx` y hardware Apple Silicon.
- Dependencia de revisión fijada: los pesos se descargan en la revisión `3305c7d4ced25e41fbd47a62de52971e6624eaf5`, por lo que cambios posteriores en el repositorio podrían no reflejarse en ejecuciones existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-liver-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
- Página del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net (MIC-DKFZ): https://github.com/MIC-DKFZ/nnUNet
- Pesos originales en Zenodo: https://zenodo.org/records/18807203
- Paper de nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Paper de nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Documentación de ejecución de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
