# MedMLX/nnunet-pancreas-mlx

## Resumen

nnunet-pancreas-mlx es un repositorio de Hugging Face publicado por MedMLX que empaqueta, en formato MLX safetensors, el checkpoint PancCTMultiTalentV2 ResEncUNet-L de nnU-Net para segmentacion 3D de pancreas y cancer pancreatico en tomografias computarizadas (CT). El modelo original es obra de Omer Durugol, Maximilian Rokuss y coautores, y procede del ecosistema MIC-DKFZ/nnUNet; MedMLX no lo reentrena, sino que convierte los pesos publicados en Zenodo (registro 17212158) para ejecutarlos en Apple Silicon mediante MLX y Metal.

La relevancia de esta publicacion es de infraestructura: permite ejecutar inferencia de segmentacion medica 3D en hardware de consumo Apple (chips M-series) sin GPU dedicada, algo poco habitual en pipelines de imagen medica basados en nnU-Net. El repositorio ocupa 0,4 GB y se distribuye bajo licencia CC-BY-4.0, con la advertencia explicita de que es para investigacion y educacion y no esta validado para uso clinico.

Al tratarse de un modelo de segmentacion de imagen y no de un modelo de lenguaje, no dispone de parametros de contexto, capacidades conversacionales ni soporte multilingue en el sentido habitual; los campos correspondientes se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net ResEncUNet-L (encoder residual U-Net 3D), checkpoint PancCTMultiTalentV2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; no aplica a la tarea de segmentacion) |
| Licencia | CC-BY-4.0 (checkpoint en Zenodo); avisos adicionales sobre datasets de entrenamiento |
| Formato de pesos | safetensors (MLX), tamano del repo 0,4 GB |
| Pipeline | image-segmentation |
| Entrada / salida | CT pancreatico 3D en NIfTI / mascara de segmentacion de pancreas y cancer |
| Libreria | mlx (Apple Silicon, Metal, Python 3.13) |

## Arquitectura y entrenamiento

El modelo subyacente es un nnU-Net con configuracion ResEncUNet-L, una U-Net 3D con bloques residuales en el encoder, entrenada con el metodo MultiTalent (arXiv:2303.14444) para segmentacion medica multi-dataset, y afinada con la estrategia PANTHER de fine-tuning multi-etapa y ensembling descrita en arXiv:2508.21775 para segmentacion de tumores pancreaticos. El checkpoint concreto es PancCTMultiTalentV2, orientado a CT pancreatico.

MedMLX no ha reentrenado el modelo: ha convertido el checkpoint publicado a safetensors MLX y ha adaptado los metadatos de fold y trainer del pipeline de nnU-Net. El numero de tokens, la composicion exacta del dataset y los detalles de aumentado no estan disponibles en la informacion proporcionada; la model card indica que el entrenamiento upstream uso datasets como PANORAMA, con licencia CC-BY-NC-4.0, y que el `dataset.json` original incluye un campo de licencia CC-BY-SA-4.0.

## Capacidades

- Segmentacion 3D de pancreas en CT abdominal.
- Segmentacion de cancer pancreatico (etiquetas de pancreas y tumor en CT axial y coronal, segun la imagen de ejemplo de la model card).
- Procesamiento de volumenes NIfTI como entrada y generacion de mascaras de segmentacion como salida.
- Ejecucion en Apple Silicon mediante MLX y Metal, con Python 3.13.
- Integracion con la CLI y el servidor MCP de MedMLX (`medmlx run nnunet-pancreas`).
- Uso como modulo Python (`nnunet_mlx.named_models.pancreas.run`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision/segmentacion.

## Casos de uso

- Investigacion en imagen medica abdominal: segmentar pancreas y tumor en cohortes de CT para estudios de volumetria y analisis retrospectivo, aprovechando que el modelo es un checkpoint nnU-Net validado en la literatura (PANTHER/MultiTalent).
- Prototipado en portatil Apple Silicon: ejecutar inferencia local de segmentacion 3D sin GPU NVIDIA, util para investigadores que desarrollan en Mac y quieren validar pipelines antes de escalar a cluster.
- Preprocesado de datasets para entrenamiento: generar mascaras iniciales de pancreas/tumor que luego se revisan y corrigen manualmente, reduciendo el tiempo de anotacion.
- Educacion y docencia: demostrar el funcionamiento de nnU-Net y de la inferencia MLX en cursos de imagen medica computacional, dado que la licencia permite uso educativo.
- Integracion en herramientas de escritorio: la CLI de MedMLX y el servidor MCP permiten incorporar la segmentacion a aplicaciones locales de visualizacion o analisis en macOS.
- Evaluacion comparativa de frameworks: medir rendimiento de MLX frente a PyTorch/CUDA en la misma arquitectura nnU-Net para decidir la plataforma de despliegue en investigacion.
- Reproducibilidad de resultados publicados: al ser una conversion sin reentrenamiento del checkpoint de Zenodo, sirve para verificar que los pesos originales producen las mismas mascaras en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (Dice, Hausdorff, etc.) ni comparativas numericas; solo remite a los papers originales (arXiv:2508.21775 y arXiv:2303.14444) para el rendimiento del metodo upstream.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repositorio de pesos ocupa 0,4 GB, pero la memoria de inferencia para volumenes CT 3D completos depende del tamano de la imagen y del sliding window de nnU-Net, y no se documenta.
- GPU recomendadas: Apple Silicon con Metal (chips M-series); no se especifica modelo minimo ni cantidad de memoria unificada.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA/AMD en esta publicacion (el formato es MLX).
- Opciones de despliegue: MLX via `nnunet-mlx>=0.12.0`, CLI de MedMLX (`uv tool install "medmlx[segment,mcp]"`), servidor MCP de MedMLX, y descarga de pesos con `huggingface-hub` fijando la revision `70d41a6a7d12d3b31e8bfdeb89ff238bd33a0edc`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-pancreas-mlx (este) | nnU-Net ResEncUNet-L (PancCTMultiTalentV2) | Segmentacion 3D pancreas y cancer en CT | MLX safetensors, Apple Silicon | CC-BY-4.0 (con avisos de datasets) | Hugging Face, 95 descargas |
| Checkpoint original PancCTMultiTalentV2 (Zenodo 17212158) | nnU-Net ResEncUNet-L | Segmentacion 3D pancreas y cancer | Pesos nnU-Net, PyTorch | CC-BY-4.0 | Zenodo |
| nnU-Net generico (MIC-DKFZ/nnUNet) | nnU-Net (multiples configuraciones) | Segmentacion medica multi-dataset | PyTorch | Apache-2.0 (codigo) | GitHub |
| MultiTalent (arXiv:2303.14444) | nnU-Net multi-dataset | Segmentacion medica multi-organo | PyTorch | no disponible | Paper |

La diferencia principal frente al checkpoint original es el runtime: este repositorio permite inferencia en Apple Silicon con MLX, mientras que el original esta pensado para PyTorch/CUDA. No se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente "For research and education. Not validated for clinical use."
- Ambiguedad de licencias en los datos de entrenamiento: el checkpoint se publica como CC-BY-4.0, pero el entrenamiento uso datasets como PANORAMA (CC-BY-NC-4.0) y el `dataset.json` upstream contiene un campo CC-BY-SA-4.0; las implicaciones para uso downstream no estan resueltas independientemente.
- Restriccion de uso comercial potencial: la presencia de datos CC-BY-NC en el entrenamiento puede limitar el uso comercial aunque el archivo de pesos figure como CC-BY-4.0; conviene revisar el NOTICE antes de uso comercial.
- Riesgo de alucinacion en segmentacion: como todo modelo de segmentacion, puede producir falsos positivos o mascaras incompletas en tumores pequenos o casos fuera de distribucion; no hay metricas publicadas en esta ficha para acotar el error.
- Dependencia de plataforma: los pesos estan en formato MLX y requieren Apple Silicon con Metal y Python 3.13; no son directamente utilizables en CUDA sin reconversion.
- Sin datos de cuantizacion ni de requisitos de memoria: no se documentan variantes ligeras ni el consumo de memoria para volumenes grandes.
- Repositorio con poca traccion: 95 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- No incluye imagenes de entrenamiento en el repositorio; solo pesos convertidos.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper PANTHER (arXiv:2508.21775): https://arxiv.org/abs/2508.21775
- Paper MultiTalent (arXiv:2303.14444): https://arxiv.org/abs/2303.14444
- Pesos originales en Zenodo: https://zenodo.org/records/17212158
- DOI Zenodo: https://doi.org/10.5281/zenodo.17212158
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/tree/main
