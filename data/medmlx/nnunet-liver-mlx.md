# MedMLX/nnunet-liver-mlx

## Resumen

nnunet-liver-mlx es un paquete de pesos del modelo nnU-Net para segmentacion de higado y tumores hepaticos en TC 3D, reempaquetado por MedMLX para su ejecucion nativa en Apple Silicon mediante el framework MLX. El modelo original fue entrenado por Abbu J con la metodologia nnU-Net de Fabian Isensee y coautores, y los pesos proceden del repositorio oficial MIC-DKFZ/nnUNet publicado en Zenodo. MedMLX no entrena un modelo nuevo: adapta y redistribuye los pesos existentes para que funcionen en GPUs integradas de Apple a traves de Metal.

El problema que resuelve es la inferencia local de segmentacion medica volumetrica sin depender de CUDA ni de infraestructura en la nube. La entrada es un volumen de TC en formato NIfTI y la salida es una mascara de segmentacion con etiquetas de higado y tumor. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto de segmentacion (no un modelo de lenguaje), con arquitectura U-Net 3D configurada automaticamente por nnU-Net.

Es relevante para desarrolladores e investigadores que trabajan en imagen medica en equipos Apple y necesitan un pipeline reproducible y ligero para prototipado, docencia o investigacion, con la advertencia explicita de que no esta validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D con configuracion automatica de preprocesado, parche y entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos MLX nativos (repositorio de 0,1 GB); entrada y salida en NIfTI |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentacion biomedica que configura automaticamente la arquitectura U-Net (profundidad, numero de canales, tamano de parche, estrategia de muestreo y aumento de datos) a partir de las propiedades del dataset. La variante para higado y tumor opera sobre volumenes de TC 3D y produce etiquetas multi-clase (higado y tumor). El articulo de referencia es Isensee et al., Nature Methods 2021 (arXiv:1809.10486).

MedMLX no aporta entrenamiento nuevo: reempaqueta los pesos liberados en Zenodo (registro 18807203) para ejecutarlos con MLX sobre Apple Silicon y Metal. No se dispone en la informacion proporcionada de datos sobre numero de tokens, composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de refinamiento posteriores. La innovacion tecnica del paquete es la portabilidad a MLX y la integracion con la CLI y el servidor MCP de MedMLX, no cambios en el modelo.

## Capacidades

- Segmentacion de higado y tumores hepaticos en TC 3D a partir de ficheros NIfTI.
- Inferencia local en Apple Silicon mediante MLX y Metal, sin requerir CUDA.
- Ejecucion via CLI de MedMLX (`medmlx run nnunet-liver`) y via API Python (`nnunet_mlx.named_models.liver.run`).
- Integracion con servidor MCP de MedMLX para flujos automatizados.
- Descarga de pesos bajo demanda desde Hugging Face con revision fijada.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es un modelo puramente de segmentacion de imagen.

## Casos de uso

- Prototipado de pipelines de segmentacion hepatica en equipos Mac: un investigador puede ejecutar la segmentacion de un TC en local usando la CLI de MedMLX, sin configurar CUDA ni servidores externos.
- Docencia y formacion en imagen medica: el modelo permite demostrar el flujo completo de preprocesado, inferencia y visualizacion de mascaras en un portatil Apple Silicon.
- Validacion de resultados frente a implementaciones de referencia: al usar los pesos originales de nnU-Net, sirve para comparar la salida en MLX con la inferencia clasica en PyTorch.
- Automatizacion de analisis retrospectivo de cohortes de TC: mediante el servidor MCP o la API Python se pueden procesar lotes de estudios NIfTI y almacenar las mascaras resultantes.
- Integracion en aplicaciones de escritorio para Mac: desarrolladores que construyen herramientas de visualizacion medica pueden incrustar la inferencia local sin depender de la nube.
- Investigacion reproducible: al fijar una revision concreta de los pesos y documentar la cita de nnU-Net y MedMLX, se facilita la replicacion de experimentos en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de pesos ocupa 0,1 GB, pero el consumo en memoria durante la inferencia 3D depende del tamano del volumen y del parche.
- GPU recomendadas: Apple Silicon con soporte Metal (el autor indica Apple Silicon, Metal y Python 3.13). No se documentan GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se especifican modelos concretos (M1, M2, M3, M4) ni requisitos minimos de memoria unificada.
- Opciones de despliegue: MLX nativo, CLI de MedMLX, paquete `nnunet-mlx` (>=0.12.0) y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-liver-mlx (este) | Segmentacion 3D en MLX | no disponible | no aplica | CC-BY-4.0 | Hugging Face, pesos MLX |
| nnU-Net original (MIC-DKFZ) | Segmentacion 3D en PyTorch | no disponible | no aplica | no disponible en la informacion | GitHub MIC-DKFZ/nnUNet, pesos en Zenodo |
| Otros modelos de segmentacion hepatica | Segmentacion 3D | no disponible | no aplica | no disponible | no disponible |

La comparativa se limita al modelo original de nnU-Net, del que este repositorio es un reempaquetado para MLX; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para uso clinico: el autor indica explicitamente que es para investigacion y educacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero deben respetarse los avisos del repositorio (NOTICE) y citar nnU-Net y MedMLX.
- Dependencia de plataforma: requiere Apple Silicon con Metal y Python 3.13; no funciona en GPU NVIDIA ni en CPU generica segun la documentacion.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos en la segmentacion: no se documentan metricas de rendimiento ni validacion externa en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no aplica a texto; la documentacion y etiquetas estan en ingles.
- Caveat de produccion: al ser un reempaquetado de pesos ajenos, la responsabilidad de validacion clinica y de reproducibilidad recae en el usuario; conviene fijar la revision de pesos indicada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/nnunet-liver-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/nnunet-mlx/
- GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Pesos originales en Zenodo: https://zenodo.org/records/18807203
- Paper nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Paper nnU-Net (Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/nnunet-liver-mlx/blob/main/NOTICE
