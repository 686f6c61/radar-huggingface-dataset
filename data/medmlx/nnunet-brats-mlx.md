# MedMLX/nnunet-brats-mlx

## Resumen

nnunet-brats-mlx es un paquete de pesos del modelo nnU-Net especializado en la segmentación de tumores cerebrales a partir de resonancias magnéticas multicanal (T1, T1ce, T2 y FLAIR), empaquetado para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo original es obra de Gowtham Krishnan Murugesan, Jeff Van Oss y Diana McCrumb, entrenado con la metodología nnU-Net de Fabian Isensee y coautores; este repositorio, mantenido por MedMLX, no entrena un modelo nuevo, sino que repaqueta los pesos publicados en Zenodo (registro 11582627) para que funcionen con Metal y Python 3.13 en equipos Mac.

La relevancia de esta ficha radica en que traslada un pipeline de segmentación médica de referencia (nnU-Net, publicado en Nature Methods en 2021) al ecosistema local de Apple, eliminando la dependencia de GPUs NVIDIA y de infraestructura en la nube para tareas de investigación. El repositorio ocupa 0,6 GB y se distribuye con licencia CC-BY-4.0, lo que permite reutilización con atribución.

No se trata de un modelo de lenguaje: es un modelo de segmentación de imágenes médicas 3D, con una arquitectura U-Net configurada automáticamente por nnU-Net, y su ámbito declarado es exclusivamente la investigación y la educación, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D configurada automáticamente por nnU-Net (segmentación de imágenes médicas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de MLX) |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos nativos de MLX (repositorio de 0,6 GB); entrada en NIfTI |
| Entrada | 4 volúmenes MRI: T1, T1ce, T2, FLAIR (NIfTI, misma rejilla de vóxeles) |
| Salida | máscara de segmentación de tumor cerebral |
| Librería | mlx (native-mlx, apple-silicon) |
| Pipeline | image-segmentation |
| Inferencia | false (según metadatos de la model card) |

## Arquitectura y entrenamiento

El modelo subyacente es nnU-Net, un framework de segmentación biomédica que configura automáticamente la arquitectura, el preprocesado y el entrenamiento en función del dataset, sin intervención manual. La red es una U-Net (en su variante 3D para volúmenes MRI) que combina un codificador de reducción progresiva con un decodificador de recuperación de resolución y conexiones de salto. El checkpoint concreto es el de BraTS, entrenado sobre el dataset Brain Tumor Segmentation con las cuatro secuencias MRI como canales de entrada.

Los detalles de entrenamiento (número de tokens o épocas, composición exacta del dataset, uso de aumentación o estrategias de validación) no están disponibles en la información proporcionada. La model card atribuye el entrenamiento a Murugesan, Van Oss y McCrumb con la metodología de Isensee et al., y remite al repositorio MIC-DKFZ/nnUNet y al paper de Nature Methods (2021) para los detalles metodológicos. La innovación de este repositorio no es arquitectónica sino de portabilidad: reimplementa la inferencia en MLX para ejecutarse sobre Metal en Apple Silicon, con integración en una CLI y un servidor MCP.

## Capacidades

- Segmentación de tumores cerebrales en volúmenes MRI 3D a partir de cuatro secuencias (T1, T1ce, T2, FLAIR).
- Procesamiento de imágenes médicas en formato NIfTI, con la exigencia de que los cuatro volúmenes compartan la misma rejilla de vóxeles.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin GPU NVIDIA.
- Integración con la CLI de MedMLX y con un servidor MCP para flujos de trabajo automatizados.
- Uso programático desde Python mediante `nnunet_mlx.named_models.brats.run`.
- Descarga automática de pesos desde Hugging Face en una revisión fijada.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente de segmentación.

## Casos de uso

- Investigación en neurooncología: segmentar regiones tumorales en cohortes de MRI para cuantificar volúmenes y comparar subgrupos, ejecutando el modelo localmente en un Mac sin infraestructura cloud.
- Prototipado de pipelines de imagen médica: usar la CLI de MedMLX para encadenar preprocesado, segmentación y análisis de métricas en un entorno reproducible con Python 3.13.
- Docencia y formación: demostrar el funcionamiento de nnU-Net sobre BraTS en equipos de estudiante con Apple Silicon, sin necesidad de GPUs dedicadas.
- Automatización asistida por agentes: exponer el modelo como herramienta mediante el servidor MCP de MedMLX para que un agente orqueste la segmentación de estudios almacenados en disco.
- Validación de preprocesados: comprobar que los cuatro volúmenes de un estudio están correctamente alineados en la misma rejilla antes de alimentar pipelines de investigación.
- Reproducibilidad de experimentos: fijar la revisión de pesos (`7632a1f3...`) para garantizar que los resultados de segmentación son idénticos entre ejecuciones y equipos.
- Análisis retrospectivo de datos: procesar lotes de estudios NIfTI en local para estudios de investigación sin enviar datos clínicos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (Metal). El modelo está empaquetado específicamente para MLX y no se distribuye para CUDA.
- VRAM estimada: no disponible. El repositorio de pesos ocupa 0,6 GB, pero el consumo en memoria durante la inferencia 3D depende del tamaño del volumen y no se documenta.
- GPU recomendadas: chips Apple Silicon (M-series) con soporte Metal; no se especifican modelos concretos ni memoria unificada mínima.
- Cabe en GPU de consumo: sí, en el sentido de que está diseñado para equipos Mac de consumo, aunque no se detallan requisitos mínimos de memoria unificada.
- Opciones de despliegue: CLI de MedMLX (`medmlx run nnunet-brats2021`), paquete `nnunet-mlx>=0.11.0`, API de Python y servidor MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-brats-mlx (este) | nnU-Net BraTS repaquetado | T1, T1ce, T2, FLAIR | Apple Silicon (MLX/Metal) | CC-BY-4.0 | Hugging Face, pesos en 0,6 GB |
| nnU-Net original (MIC-DKFZ) | nnU-Net BraTS | T1, T1ce, T2, FLAIR | PyTorch, CUDA/CPU | según repositorio original | GitHub MIC-DKFZ/nnUNet y Zenodo 11582627 |
| Otros segmentadores BraTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos de segmentación BraTS no está disponible en la información proporcionada. La diferencia principal frente al nnU-Net original es la plataforma de ejecución: este repositorio prioriza Apple Silicon, mientras que el original se distribuye para PyTorch.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni decisiones médicas.
- Requiere que los cuatro volúmenes MRI estén en la misma rejilla de vóxeles; un desalineamiento produce resultados incorrectos.
- Dependencia de plataforma: diseñado para Apple Silicon y MLX; no hay soporte declarado para CUDA ni para otras arquitecturas.
- Los metadatos indican `inference: false`, lo que puede afectar a la integración automática en algunas herramientas de Hugging Face.
- Sin datos publicados de benchmarks, latencia ni consumo de memoria en la información disponible.
- Sesgos: no documentados. Al entrenarse sobre BraTS, el comportamiento fuera de la distribución de ese dataset (otras secuencias, poblaciones o protocolos) no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas o incompletas en casos atípicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la model card restringe el uso a investigación y educación; conviene revisar el archivo NOTICE antes de cualquier uso en producción.
- Los pesos pertenecen a los autores originales; cualquier uso debe citar el paper de nnU-Net y, en su caso, el de MedMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/nnunet-brats-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-brats-mlx/tree/main
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net (arXiv): https://arxiv.org/abs/1809.10486
- Pesos originales (Zenodo): https://zenodo.org/records/11582627
- GitHub de MedMLX nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Documentación de ejecución: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Sitio web del modelo: https://medmlx.org/models/nnunet-mlx/
- Licencia: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/nnunet-brats-mlx/blob/main/NOTICE
