# MedMLX/merlin

## Resumen
Merlin es un codificador de imágenes médicas 3D desarrollado por Louis Blankemeier, Ashwin Kumar y colegas de Stanford (grupo Stanford MIMI), publicado en Nature en 2026. Este repositorio concreto (MedMLX/merlin) contiene una conversión a MLX del codificador de imagen en FP32 y del clasificador de fenotipos del checkpoint original, pensada para ejecutarse en Apple Silicon. El modelo parte de datos de tomografía computarizada (CT) en unidades Hounsfield y produce vectores de características de 2.048 dimensiones junto con cuatro rejillas espaciales.

Su relevancia radica en que permite extraer representaciones de imagen médica 3D y puntuar 1.692 fenotipos PheWAS (phecodes) de forma local en hardware Apple, sin necesidad de GPU dedicada, algo poco habitual en el ecosistema de imagen médica que suele depender de PyTorch y CUDA. La conversión conserva el backbone i3_resnet y la cabeza clasificadora lineal del checkpoint de Stanford.

El repositorio pesa 0,5 GB e incluye pesos safetensors, configuración y cabecera de clasificación. Los componentes de texto, riesgo a cinco años y generación de informes están en repositorios hermanos (merlin-text, merlin-five-year, merlin-report).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D residencial (i3_resnet) con normalización por lotes congelada y cabeza lineal de clasificación; convertida a MLX |
| Parametros totales | 117.517.632 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de extracción de características; entrada 3D CT en unidades Hounsfield) |
| Tipos de cuantizacion | FP32 únicamente en el repo (no se declaran versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto en este repo) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 470 MB FP32, `classifier.safetensors` 14 MB FP32); librería MLX |

## Arquitectura y entrenamiento
El repositorio convierte el backbone `encode_image.i3_resnet` y su clasificador del checkpoint `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI. Se trata de una CNN 3D estilo ResNet de 117,5 millones de parámetros con normalización por lotes congelada, que acepta volúmenes CT flotantes en unidades Hounsfield y emite un vector global no normalizado de 2.048 valores y cuatro rejillas espaciales intermedias. La conversión adapta la disposición de tensores a MLX; el modelo original incluye codificadores de texto y modelos de riesgo adicionales fuera de este repositorio.

No se detallan en la información disponible el número de tokens equivalentes, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF/DPO (poco habituales en este tipo de modelos de imagen). El nombre del checkpoint sugiere entrenamiento conjunto con un Longformer clínico y pérdidas tipo CLIP, aunque no se proporcionan detalles cuantitativos de los datos empleados.

## Capacidades
- Extracción de características de volúmenes CT 3D en unidades Hounsfield (salida pooled de 2.048 valores y cuatro rejillas espaciales).
- Clasificación multi-etiqueta de 1.692 fenotipos PheWAS (phecodes) mediante una probabilidad independiente por fenotipo.
- Salida de ranking de fenotipos más probables (`top_phenotypes`), como muestra el ejemplo de la model card.
- Inferencia local en Apple Silicon mediante MLX, con descarga de pesos on-the-fly en el primer uso.
- Reutilización del codificador para procesar cohortes de múltiples volúmenes (`output_selection="pooled"`).
- Integración mediante paquete Python `merlin_mlx` y CLI `medmlx` (con soporte MCP).

## Casos de uso
- Inferencia de fenotipos en cohortes de estudio: clasificar volúmenes CT en 1.692 phecodes para análisis PheWAS sobre cohortes de investigación, con salida probabilística por fenotipo y ranking de los más probables.
- Extracción de embeddings para modelos downstream: generar vectores de 2.048 dimensiones por estudio para entrenar clasificadores de riesgo o modelos de supervivencia sobre esas características.
- Investigación clínica retrospectiva: procesar cohortes de CT archivadas (NIfTI + metadatos JSON) para derivar rasgos semánticos sin necesidad de GPU dedicada.
- Prototipado en estaciones Apple Silicon: experimentar con modelos de imagen médica 3D localmente en un Mac con MLX, útil en entornos clínicos o académicos donde no hay infraestructura CUDA.
- Análisis de máxima proyección y mapas de atención: inspeccionar las rejillas espaciales y canales de características (como los canales 89 y 47 mostrados en la model card) para validar la coherencia anatómica de las representaciones.
- Componente base de pipelines multimodales Merlin: usar este codificador como módulo de imagen dentro del conjunto más amplio junto a merlin-text, merlin-five-year y merlin-report para construir informes clínicos automáticos.
- Control de calidad de datos de imagen: comparar embeddings pooled entre estudios para detectar volúmenes atípicos o fuera de distribución en conjuntos de CT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: el repositorio completo ocupa 0,5 GB (≈484 MB de pesos FP32: 470 MB encoder + 14 MB clasificador). La memoria efectiva adicional depende del tamaño del volumen CT de entrada y de los mapas intermedios de la red convolucional 3D.
- GPU recomendadas: el modelo está empaquetado para MLX (Apple Silicon, por ejemplo chips M1/M2/M3/M4). No declara soporte CUDA ni Python convencional; no se enumeran GPU dedicadas concretas.
- Cabida en consumer GPU: al estar orientado a Apple Silicon, su ejecución nativa es mediante memoria unificada de Mac, no mediante GPU discrete desacopladas.
- Opciones de despliegue: librería MLX; paquete `merlin-mlx>=0.2.2` con CLI `medmlx run`; integración vía MCP (`medmlx[mcp]>=0.15.0`); ejemplo Python con `from merlin_mlx import run`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Entrada | Contexto/ámbito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merlin (MedMLX, este repo) | 117,5 M (encoder) | Volumen CT 3D en HU | 2.048-d embedding + 1.692 fenotipos | MIT | MLX / Apple Silicon |
| Checkpoint original Stanford MIMI Merlin | No disponible en la información | CT 3D + texto | Incluye codificador de imagen, texto, riesgo a 5 años y report generator | MIT | PyTorch (repo StanfordMIMI/Merlin) |
| TotalSegmentator (referencia citada para datos de CT) | No disponible | CT 3D | Segmentación anatómica | No disponible en la información | No disponible en la información |

No se dispone de comparativas numéricas con otros modelos de extracción de características en imagen médica en la información disponible.

## Limitaciones y advertencias
- Es una conversión a MLX: las prestaciones y resultados están ligados a la librería MLX y al hardware Apple Silicon; no se declara soporte para otras plataformas.
- Entrada restringida a CT en unidades Hounsfield y con metadatos coherentes (`Modality=CT`, `IntensityUnits=HU`, `SpatialUnits=mm`); usarlo con otras modalidades o unidades puede producir salidas sin significado.
- Solo se incluye el codificador de imagen y el clasificador; el codificador de texto, el modelo de riesgo a cinco años y el generador de informes están en repositorios separados, por lo que este repo no cubre el pipeline completo.
- Los pesos se distribuyen únicamente en FP32; no hay variantes cuantizadas documentadas.
- Modelo con finalidad declarada de investigación (tag `research`); cualquier uso clínico requeriría validación externa que no se declara en la información.
- Riesgo de alucinación/clasificación errónea en fenotipos: las probabilidades del clasificador no están calibradas explícitamente según la información disponible.
- Licencia MIT del checkpoint original: verificar atribuciones y cita requerida (Blankemeier et al., Nature 2026) en publicaciones o productos derivados.
- No se declaran sesgos conocidos, pero tampoco se documenta la composición demográfica del dataset de entrenamiento.

## Enlaces
- [Repositorio Hugging Face MedMLX/merlin](https://huggingface.co/MedMLX/merlin)
- [Model guide](https://medmlx.org/models/merlin-mlx/)
- [Get started with MedMLX](https://medmlx.org/get-started/)
- [GitHub merlin-mlx](https://github.com/MedMLX/merlin-mlx)
- [Archivos del repositorio](https://huggingface.co/MedMLX/merlin/tree/main)
- [Paper MedMLX (medRxiv)](https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1)
- [Paper Merlin en Nature (2026)](https://doi.org/10.1038/s41586-026-10181-8)
- [Código original StanfordMIMI/Merlin](https://github.com/StanfordMIMI/Merlin)
- [Lista de fenotipos PheWAS](https://github.com/StanfordMIMI/Merlin/blob/e1552df771367aa2589ec7dcfd3151dc91f8ce74/documentation/phenotypes.csv)
- [Checkpoint Stanford MIMI Merlin](https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c)
- [merlin-text](https://huggingface.co/MedMLX/merlin-text)
- [merlin-five-year](https://huggingface.co/MedMLX/merlin-five-year)
- [merlin-report](https://huggingface.co/MedMLX/merlin-report)
- [Dataset TotalSegmentator (Zenodo)](https://doi.org/10.5281/zenodo.10047263)
- [Licencia MIT en el repo](https://huggingface.co/MedMLX/merlin/blob/main/LICENSE)
