# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un repositorio de Hugging Face publicado por MedMLX que empaqueta los pesos del modelo nnU-Net para segmentación de hígado y tumor hepático en TC 3D, adaptados para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo original es obra de Abbu J y fue entrenado con nnU-Net, el framework de auto-configuración para segmentación de imagen biomédica desarrollado por Fabian Isensee y coautores (Nature Methods, 2021). MedMLX no entrena el modelo: repaqueta los pesos liberados en Zenodo (registro 18807203) para que puedan ejecutarse localmente en Macs con chip Apple Silicon.

La tarea es la segmentación semántica de hígado y tumor a partir de volúmenes de TC en formato NIfTI, con salida de máscaras etiquetadas. El pipeline declarado es `image-segmentation` y la librería es `mlx`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja que se trata de un checkpoint de segmentación de tamaño moderado, no de un modelo de lenguaje.

Su relevancia radica en que permite ejecutar un modelo médico de segmentación sin depender de GPU NVIDIA ni de servicios en la nube, lo que facilita la investigación y la docencia en entornos con hardware Apple. No obstante, el propio autor advierte que el modelo es para investigación y educación y no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red convolucional 3D, framework de auto-configuracion para segmentacion biomedica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de segmentacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos para MLX (libreria `mlx`); el repositorio ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación de imagen biomédica que se auto-configura: selecciona automáticamente el preprocesado, la arquitectura de red (U-Net 3D con variantes según la resolución del volumen), el esquema de entrenamiento, la augmentación de datos y las estrategias de inferencia (como el ensamblado de predicciones por folds y test-time augmentation). El checkpoint concreto corresponde a la tarea de segmentación de hígado y tumor en TC, entrenado por Abbu J con nnU-Net.

No se dispone en la información proporcionada de detalles sobre el número de volúmenes de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas de refinamiento posteriores. La innovación destacable de este repositorio no está en el entrenamiento, sino en el repaqueteado de los pesos originales (Zenodo 18807203) para ejecutarse con MLX sobre Apple Silicon y Metal, lo que permite inferencia local en hardware Apple sin GPU dedicada.

## Capacidades

- Segmentación de hígado y tumor hepático en volúmenes de TC 3D en formato NIfTI.
- Generación de máscaras etiquetadas con las clases de hígado y tumor.
- Ejecución local en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y su servidor MCP (`medmlx run nnunet-liver ...`).
- Uso como módulo Python (`from nnunet_mlx.named_models.liver import run`).
- Descarga automática de pesos en la primera ejecución, fijada a una revisión concreta.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es un modelo exclusivamente de segmentación de imagen.
- No se declara soporte multilingüe ni capacidades de visión general más allá de la segmentación de TC.

## Casos de uso

- Investigación en segmentación hepática: investigadores que trabajan en imagen médica pueden reproducir la segmentación de hígado y tumor en TC localmente en un Mac con Apple Silicon, sin necesidad de GPU NVIDIA ni de subir datos a la nube, lo que facilita el cumplimiento de requisitos de privacidad.
- Docencia y formación: en asignaturas de imagen médica o deep learning, el modelo permite mostrar de extremo a extremo cómo un framework como nnU-Net produce máscaras etiquetadas a partir de un volumen NIfTI, usando la CLI de MedMLX.
- Prototipado de pipelines de imagen médica: desarrolladores que construyen herramientas de análisis de TC pueden integrar el modelo como módulo Python (`nnunet_mlx.named_models.liver.run`) para obtener máscaras de hígado y tumor en fases tempranas de desarrollo.
- Integración en asistentes o agentes de investigación: el servidor MCP de MedMLX permite exponer la segmentación como herramienta invocable desde un agente, útil para flujos de análisis automatizado en entornos de laboratorio.
- Evaluación comparativa de frameworks de inferencia: sirve para comparar el rendimiento de MLX/Metal frente a implementaciones PyTorch en GPU sobre una misma tarea de segmentación 3D, dado que los pesos son los mismos que los originales de nnU-Net.
- Validación de preprocesado y formatos: al aceptar NIfTI como entrada, el modelo puede usarse para comprobar que un pipeline de adquisición o conversión de TC produce volúmenes correctamente formateados antes de pasarlos a otros sistemas.
- Demostraciones de privacidad por diseño: al ejecutarse completamente en local en Apple Silicon, es adecuado para demostrar flujos de análisis de imagen médica sin transferencia de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,1 GB, lo que sugiere un checkpoint de tamaño moderado, pero no se especifica el consumo de memoria durante la inferencia 3D.
- GPU recomendadas: el modelo está diseñado para Apple Silicon con Metal; no se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: requiere un Mac con chip Apple Silicon (serie M); no se indica compatibilidad con GPU de consumo de otras plataformas.
- Opciones de despliegue: MLX sobre Apple Silicon con Metal, Python 3.13; CLI de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`), paquete independiente `nnunet-mlx>=0.12.0`, y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnunet-liver-mlx (MedMLX) | Segmentacion TC 3D, MLX | no disponible | no aplica | no disponible | CC-BY-4.0 | Hugging Face, ejecucion local en Apple Silicon |
| nnU-Net liver (original, MIC-DKFZ / Zenodo 18807203) | Segmentacion TC 3D, PyTorch | no disponible | no aplica | referencia original del checkpoint | segun repositorio original | GitHub MIC-DKFZ/nnUNet y Zenodo |
| Otros modelos de segmentacion hepatica (p. ej. variantes U-Net 3D) | Segmentacion TC 3D | no disponible | no aplica | no disponible | variable | variable |

La comparativa se limita al modelo original de nnU-Net, del que este repositorio es un repaqueteado para MLX; no se dispone de datos de rendimiento para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- El propio autor indica que el modelo es para investigación y educación y que no está validado para uso clínico; no debe emplearse en decisiones diagnósticas o terapéuticas.
- No se han publicado métricas de rendimiento (Dice, Hausdorff, etc.) en la información disponible, por lo que no es posible evaluar su precisión frente al modelo original.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la advertencia de no validación clínica limita su uso en productos sanitarios regulados.
- El modelo está orientado exclusivamente a Apple Silicon con MLX; no se declara soporte para GPU NVIDIA, CPU genérica ni otros frameworks.
- La etiqueta de idioma es `en`; no se declara soporte multilingüe, aunque en un modelo de segmentación de imagen el idioma es poco relevante.
- No se dispone de información sobre sesgos, dominios de datos de entrenamiento ni generalización a distintos escáneres o protocolos de TC.
- El repositorio depende de la revisión fijada de los pesos (`3305c7d4ced25e41fbd47a62de52971e6624eaf5`); cambios en el repositorio o en Zenodo podrían afectar a la reproducibilidad.
- Es un repaqueteado de pesos ajenos: los créditos y la citación corresponden a nnU-Net (Isensee et al.) y a Abbu J, no a MedMLX.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net en arXiv: https://arxiv.org/abs/1809.10486
- Pesos originales en Zenodo: https://zenodo.org/records/18807203
- Paper de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
