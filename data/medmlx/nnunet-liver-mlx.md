# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un repositorio de MedMLX que redistribuye los pesos del modelo nnU-Net para segmentación de hígado y tumores hepáticos en TC 3D, empaquetados en formato nativo para MLX y ejecutables sobre Apple Silicon. El modelo original y los pesos pertenecen a Abbu J y a Fabian Isensee y coautores; MedMLX solo adapta el paquete para su ejecución local con Metal en macOS.

El modelo resuelve un problema concreto de imagen médica: separar la silueta del hígado y las lesiones tumorales en volúmenes de tomografía computarizada en formato NIfTI. Su relevancia radica en que permite inferencia local en hardware Apple sin depender de GPU de servidor, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que facilita prototipos de investigación y docencia sobre equipos de escritorio con chip Apple.

La entrada es un volumen TC 3D en NIfTI y la salida es una máscara de segmentación con etiquetas de hígado y tumor. El repositorio está marcado con `inference: false` en la model card, y la librería declarada es `mlx`, con Python 3.13 como entorno recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D convolucional auto-configurada), adaptada a MLX; los detalles exactos de bloques y kernels no estan disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes); no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos de nnU-Net empaquetados para MLX (repositorio de ~0,1 GB); formatos exactos de fichero no disponibles |

## Arquitectura y entrenamiento

La arquitectura subyacente es nnU-Net, un metodo auto-configurable de segmentacion biomedica basado en redes U-Net (en este caso sobre volúmenes 3D de TC). La model card indica que el checkpoint de hígado fue entrenado por Abbu J con nnU-Net, framework desarrollado por Fabian Isensee y coautores y publicado en Nature Methods (2021). MedMLX no reentrena el modelo: repaqueta los pesos originalmente publicados en Zenodo (registro 18807203) para ejecutarlos en MLX sobre Apple Silicon con Metal.

No se dispone de informacion sobre el numero de tokens o volumenes de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO (no aplica en segmentacion) ni innovaciones tecnicas adicionales de la adaptacion MLX, salvo el propio empaquetado nativo y la ejecucion local en Apple Silicon. La libreria declarada es `mlx` y la model card describe la inferencia con el CLI de MedMLX y el paquete `nnunet-mlx`.

## Capacidades

- Segmentacion de hígado y tumores hepáticos en volúmenes TC 3D en formato NIfTI.
- Generacion de máscaras con etiquetas separadas de hígado y tumor.
- Ejecucion local en Apple Silicon mediante Metal, sin GPU de servidor.
- Inferencia reproducible a partir de una revision fijada de los pesos en Hugging Face.
- Integracion con el CLI de MedMLX (`medmlx run nnunet-liver`) y con su servidor MCP.
- Uso programatico desde Python mediante `nnunet_mlx.named_models.liver.run`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es un modelo exclusivamente de segmentacion de imagen.

## Casos de uso

- Prototipos de investigacion en imagen medica: investigar algoritmos de post-procesado o validacion sobre segmentaciones de hígado generadas localmente en un Mac con Apple Silicon, sin infraestructura GPU.
- Docencia y formacion: demostrar en aula o laboratorio como funciona nnU-Net sobre casos TC reales ejecutando el modelo en un portatil Apple.
- Preprocesado en pipelines de investigacion: generar máscaras de hígado y tumor como paso previo a extracciones de radiomica o calculo de volumen hepatico en estudios retrospectivos.
- Evaluacion de hardware on-device: medir latencia y consumo de inferencia 3D en chips Apple dentro de proyectos que comparan despliegue local frente a servidor.
- Integracion en flujos MCP: usar el servidor MCP de MedMLX para exponer la segmentacion como herramienta a agentes internos de laboratorio que orquestan tareas de analisis.
- Validacion cruzada de resultados: comparar segmentaciones producidas por el paquete MLX frente a las generadas con el nnU-Net original en PyTorch para detectar discrepancias de implementacion.
- Reproducibilidad academica: descargar una revision fijada de los pesos (`3305c7d4ced25e41fbd47a62de52971e6624eaf5`) y reproducir experimentos con el checkpoint exacto citado en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno diseñado para Apple Silicon con Metal; requiere Python 3.13 segun la model card.
- VRAM unificada estimada: no disponible en la informacion proporcionada; el repositorio de pesos ocupa aproximadamente 0,1 GB, pero el consumo en inferencia sobre volumenes TC 3D no esta cuantificado.
- GPU recomendadas: chips Apple Silicon (series M); no se especifican modelos concretos ni requisitos minimos de memoria unificada.
- No esta pensado para GPU NVIDIA ni para despliegue en servidores CUDA; para ello debe usarse el nnU-Net original.
- Opciones de despliegue: CLI de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`), paquete `nnunet-mlx>=0.13.0` y API Python (`nnunet_mlx.named_models.liver.run`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-liver-mlx (este) | nnU-Net adaptado a MLX | Segmentacion hígado y tumor en TC 3D | Volumen TC 3D NIfTI | CC-BY-4.0 | Hugging Face, ejecucion en Apple Silicon |
| nnU-Net original (MIC-DKFZ/nnUNet) | nnU-Net 3D | Segmentacion biomedica general | Volumenes 3D | Licencia del proyecto original (consultar repositorio) | GitHub y pesos en Zenodo 18807203 |
| Otros modelos de segmentacion hepática | no disponible | Segmentacion de hígado | no disponible | no disponible | no disponible |

La comparativa directa con otros checkpoints especificos de hígado no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente que es para investigacion y educacion.
- La model card marca `inference: false` en los metadatos, aunque documenta comandos de ejecucion mediante MedMLX; conviene verificar el flujo real de inferencia en el repositorio.
- Dependencia exclusiva de Apple Silicon y Metal: no es portable a GPU NVIDIA sin recurrir al nnU-Net original.
- Repaquete de pesos de terceros: cualquier problema de calidad del modelo original se hereda tal cual; MedMLX no reentrena ni corrige.
- Idiomas: solo se declara `en`; no aplica a texto, pero la documentacion y los avisos estan en ingles.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de segmentaciones erroneas en casos fuera de distribucion; no hay datos de rendimiento publicados en esta ficha para acotarlo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero la propia model card restringe el uso previsto a investigacion y educacion; respetar ambas condiciones.
- Requiere citar nnU-Net (Isensee et al., 2021) y, si se usa MedMLX, el articulo de MedMLX.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Ficheros del repositorio: https://huggingface.co/MedMLX/nnunet-liver-mlx/tree/main
- Pagina del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Pesos originales (Zenodo): https://zenodo.org/records/18807203
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
