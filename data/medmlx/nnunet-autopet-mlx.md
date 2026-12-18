# MedMLX/nnunet-autopet-mlx

## Resumen

nnunet-autopet-mlx es un repositorio de pesos de un modelo de segmentacion de lesiones tumorales en imagenes medicas FDG PET/CT, empaquetado para su ejecucion en Apple Silicon mediante MLX. No es un modelo de lenguaje: es un modelo de vision (segmentacion de imagenes volumetricas 3D) basado en la arquitectura nnU-Net, concretamente en el checkpoint ganador de la segunda edicion del challenge AutoPET II, desarrollado originalmente por Fabian Isensee y Klaus H. Maier-Hein (MIC-DKFZ).

El modelo recibe como entrada dos volumenes NIfTI alineados (una tomografia computarizada, CT, y una imagen PET en unidades SUV) y produce una mascara de segmentacion de tumores. La contribucion de este repositorio, mantenido por MedMLX, es exclusivamente el reempaquetado de los pesos originales para MLX en Apple Silicon, con una interfaz de ejecucion via CLI y servidor MCP.

Es relevante para investigadores y desarrolladores que trabajan en imagen medica on-device, ya que permite ejecutar un modelo de segmentacion 3D de referencia sin GPU dedicada, directamente en hardware Apple, aunque su uso esta restringido a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D configurada automaticamente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes, no aplica) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX nativo) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | MLX (nativo); tamano del repo 2.0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentacion de imagenes medicas que configura automaticamente una U-Net (en este caso 3D) adaptada al dataset. El checkpoint concreto corresponde al challenge AutoPET II, donde el objetivo es segmentar lesiones tumorales en imagenes FDG PET/CT. La innovacion principal del trabajo original ("Look Ma, no code: fine tuning nnU-Net for the AutoPET II challenge by only adjusting its JSON plans") consistio en obtener un rendimiento competitivo modificando unicamente los ficheros JSON de planes de nnU-Net, sin cambios de codigo.

No se dispone de informacion detallada sobre el numero de tokens, composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a un modelo de segmentacion). El repositorio MedMLX no aporta datos adicionales de entrenamiento: solo redistribuye los pesos liberados en Zenodo (registro 8362371) para MLX en Apple Silicon.

## Capacidades

- Segmentacion de lesiones tumorales en volumenes 3D a partir de CT y PET (SUV) alineados.
- Procesamiento de imagenes medicas en formato NIfTI (`.nii.gz`).
- Inferencia nativa en Apple Silicon usando el framework MLX y Metal.
- Ejecucion via CLI de MedMLX (`medmlx run nnunet-autopet ...`) y via API Python (`nnunet_mlx.named_models.autopet.run`).
- Integracion con servidor MCP de MedMLX para flujos asistidos por agentes.
- Descarga automatica de pesos desde Hugging Face en la primera ejecucion, con revision fijada.
- No soporta generacion de texto, razonamiento, codigo, tool calling generico ni capacidades multilingues: es exclusivamente un modelo de segmentacion.

## Casos de uso

- Investigacion en oncologia: segmentacion automatizada de lesiones en estudios FDG PET/CT para cuantificar carga tumoral en cohortes de investigacion, aprovechando que el checkpoint proviene del challenge AutoPET II.
- Prototipado on-device en macOS: desarrolladores que quieran probar segmentacion 3D en un Mac con Apple Silicon sin depender de GPUs NVIDIA ni de servicios en la nube.
- Pipelines de preprocesado en imagen medica: integracion del modelo como paso de segmentacion dentro de flujos que luego calculan metricas volumetricas o extraen regiones de interes.
- Educacion y docencia: demostraciones de segmentacion medica con nnU-Net en entornos de aula con hardware Apple, gracias a la licencia CC-BY-4.0 y al empaquetado ligero.
- Integracion con agentes via MCP: uso del servidor MCP de MedMLX para orquestar tareas de segmentacion desde asistentes que invocan herramientas.
- Reproducibilidad de resultados: ejecucion local de los pesos oficiales de AutoPET II con una revision fijada (`c184a41d...`), util para replicar experimentos.
- Evaluacion comparativa de frameworks: comparar el rendimiento de MLX frente a PyTorch en la misma tarea de segmentacion sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias (Dice, sensibilidad, etc.) ni comparativas de rendimiento en Apple Silicon.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repo ocupa 2.0 GB, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon para cargar pesos y volumenes.
- GPU recomendadas: hardware Apple Silicon con Metal (serie M). No se mencionan GPUs NVIDIA ni CUDA.
- Cabe en hardware consumer: si, en equipos Apple Silicon (Mac con chip M).
- Opciones de despliegue: paquete `nnunet-mlx>=0.12.0`, CLI de MedMLX (`uv tool install "medmlx[segment,mcp]"`), servidor MCP de MedMLX, y descarga manual de pesos con `huggingface-hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| nnunet-autopet-mlx (este) | nnU-Net 3D, checkpoint AutoPET II en MLX | CC-BY-4.0 | Hugging Face (MedMLX) | Solo Apple Silicon (MLX) |
| nnU-Net AutoPET II original (MIC-DKFZ) | nnU-Net 3D en PyTorch | Segun repositorio original | Zenodo 8362371 / GitHub MIC-DKFZ | Multiplataforma con GPU NVIDIA |
| Otros checkpoints nnU-Net de segmentacion medica | nnU-Net | variable | Hugging Face / Zenodo | Dependen de la tarea y dataset |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido a investigacion y educacion: el propio autor indica que no esta validado para uso clinico.
- Requiere volumenes CT y PET (SUV) alineados; entradas mal alineadas o con claves incorrectas producen resultados invalidos.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica sin reempaquetado.
- La licencia CC-BY-4.0 exige atribucion; ademas, el autor pide citar el paper original de Isensee y Maier-Hein.
- Riesgo de alucinacion no aplica como tal, pero si el riesgo de falsos positivos/negativos en segmentacion, relevante en cualquier contexto clinico.
- No hay metricas publicadas en el repositorio que permitan verificar el rendimiento en MLX frente al original.
- El modelo esta entrenado sobre datos de AutoPET II; su generalizacion a otras distribuciones (otros trazadores, protocolos o equipos) no esta documentada aqui.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-autopet-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper original (arXiv:2309.13747): https://arxiv.org/abs/2309.13747
- Pesos originales (Zenodo 8362371): https://zenodo.org/records/8362371
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Ficheros del repo: https://huggingface.co/MedMLX/nnunet-autopet-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/nnunet-autopet-mlx/blob/main/NOTICE
