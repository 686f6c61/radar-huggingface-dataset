# MedMLX/medsam2-ct-lesion-mlx

## Resumen

MedSAM2 es un modelo de segmentación de imágenes médicas en 3D desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), presentado en el artículo arXiv:2504.03600. Este repositorio concreto, MedMLX/medsam2-ct-lesion-mlx, es una reconversión de los pesos oficiales del checkpoint de segmentación de lesiones en TC (tomografía computarizada) al formato MLX safetensors, sin reentrenamiento, para su ejecución en Apple Silicon mediante Metal. Lo publica el proyecto MedMLX.

El modelo resuelve la segmentación interactiva y propagada de lesiones en volúmenes de TC: el usuario aporta una caja delimitadora (box prompt) sobre un corte y el modelo propaga la máscara por los cortes adyacentes. Es relevante porque permite ejecutar una tarea de segmentación médica 3D en hardware de consumo de Apple (ordenadores con chip M), con un repo de 0,2 GB y soporte de NIfTI, sin depender de GPU de datacenter.

La información disponible no detalla el número de parámetros, la arquitectura interna ni la longitud de contexto del modelo; estos datos no se publican en la ficha del repositorio y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación basado en prompts; detalles internos no publicados en esta ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (operación a nivel de corte y propagación entre cortes) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors MLX; no se detallan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-SA-4.0 (con advertencia separada de uso solo para investigación y educación en la fuente original) |
| Formato de pesos | safetensors (formato MLX); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (si es un transformer, un ViT segmentador o una variante de SAM2 adaptada a 3D). Se sabe que MedSAM2 pertenece a la familia de "segment anything" aplicada a imágenes médicas 3D, con capacidad de segmentación guiada por prompts y propagación entre cortes, según la demostración de la model card (una caja sobre un corte propaga la máscara 5 mm en ambas direcciones).

Este repositorio no ha reentrenado el modelo: MedMLX convirtió el checkpoint de lesiones en TC de wanglab/MedSAM2 al formato MLX safetensors. Por tanto, los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al trabajo original de WangLab y no se recogen en la información proporcionada. No se indica tampoco si hubo ajuste fino adicional sobre el checkpoint base.

## Capacidades

- Segmentación de imágenes médicas en 3D: genera máscaras de lesiones en volúmenes de TC a partir de un prompt de caja (box prompt) en un corte.
- Propagación entre cortes: propaga la máscara hacia delante y hacia atrás (parámetro `propagation="both"`) dentro de un rango de cortes especificado (`slice_range`).
- Entrada basada en NIfTI: trabaja con ficheros `.nii.gz`, indicando `frame_index` para el corte y coordenadas de caja en píxeles (`box_xyxy_pixels`).
- Ejecución en Apple Silicon: usa MLX y Metal, con pesos descargados desde Hugging Face en una revisión fijada.
- Integración con CLI y servidor MCP: el paquete MedMLX ofrece una CLI (`medmlx run medsam2 ...`) y un servidor MCP para uso programático.
- Idioma de documentación y etiquetas: inglés.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling; es un modelo de imagen dedicado a segmentación.

## Casos de uso

- Segmentación asistida de lesiones en TC: un radiólogo o investigador marca con una caja la lesión en un corte concreto y el modelo genera y propaga la máscara por los cortes vecinos, acelerando la delimitación manual de volúmenes.
- Anotación de datasets de investigación: generación de máscaras preliminares en volúmenes de TC para acelerar el etiquetado de conjuntos de datos de estudio, con revisión posterior humana.
- Prototipado en portátiles Apple: evaluación y demostración de pipelines de segmentación médica 3D en un Mac con chip M, usando MLX, sin necesidad de GPU de datacenter.
- Medición de volumen tumoral: a partir de las máscaras propagadas, calcular el volumen de una lesión a lo largo de los cortes para estudios longitudinales exploratorios.
- Integración en flujos MCP: uso del servidor MCP de MedMLX para invocar la segmentación desde agentes o herramientas de investigación en local.
- Docencia y formación: demostración práctica de segmentación interactiva en imágenes médicas en entornos de educación, dado el uso declarado para investigación y educación.
- Validación de metodología de segmentación: comparar los resultados de MedSAM2 con anotaciones de referencia en estudios metodológicos sobre prompts y propagación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: no disponible de forma explícita; el repositorio pesa 0,2 GB, lo que sugiere requisitos de memoria modestos, pero no se publican cifras de consumo.
- Hardware objetivo: Apple Silicon con Metal (Mac con chip M), según la model card ("Apple Silicon · Metal · Python 3.13").
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) para esta reconversión MLX; está pensada para Apple Silicon.
- Compatibilidad con GPU de consumo: orientada a ordenadores Apple con chip M; no se indica soporte para GPU NVIDIA en este repositorio.
- Opciones de despliegue: paquete `medsam2-mlx` (Python 3.13), CLI de MedMLX y servidor MCP; descarga de pesos con `huggingface-hub` en una revisión fijada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/medsam2-ct-lesion-mlx | Segmentación de lesiones en TC (MLX, Apple Silicon) | no disponible | no disponible | CC-BY-SA-4.0 | Hugging Face (este repo), CLI/MCP MedMLX |
| wanglab/MedSAM2 | Segmentación médica 3D (checkpoint original, múltiples modalidades) | no disponible | no disponible | CC-BY-SA-4.0 (con cláusula de investigación/educación) | Hugging Face y GitHub de WangLab |
| MedMLX/medsam2-mlx | Paquete con los cinco checkpoints MedSAM2 (TC, hígado RM, ecocardio, general) | no disponible | no disponible | CC-BY-SA-4.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con otras alternativas; los modelos de la tabla son variantes del mismo trabajo original o reconversiones del mismo.

## Limitaciones y advertencias

- Uso declarado solo para investigación y educación: la model card indica "Not validated for clinical use" y la fuente original señala que los pesos son solo para investigación y educación.
- Ambigüedad de licencia: la licencia CC-BY-SA-4.0 permite uso comercial, pero la model card del modelo original afirma que los pesos son solo para investigación y educación; ambas afirmaciones se preservan y no se explica su relación. Cualquier uso comercial debe revisarse con cautela.
- Obligaciones de atribución y share-alike: al compartir derivados hay que acreditar a los autores de MedSAM2, enlazar la fuente y la licencia, identificar cambios y respetar la cláusula share-alike.
- Sin validación clínica: no hay evidencia en la información disponible de validación clínica ni de rendimiento en conjuntos de datos independientes.
- Dependencia de plataforma: la reconversión está orientada a Apple Silicon y al runtime MLX; no se indica compatibilidad con otros backends.
- Entrada acotada: el flujo documentado se basa en una caja de prompt por corte y un rango de cortes, sin garantía de generalización a otras modalidades fuera del checkpoint de TC de lesiones.
- Datos incompletos: no se publican número de parámetros, arquitectura, benchmarks ni latencias, lo que dificulta la evaluación técnica previa a su uso.
- Riesgo de alucinación: al ser un modelo de segmentación, el riesgo se traduce en máscaras incorrectas o inestables en lesiones de bajo contraste o bordes difusos; no se aportan métricas que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- Guía de inicio MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- GitHub de MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx/tree/main
- Artículo MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Artículo original MedSAM2: https://arxiv.org/abs/2504.03600
- Repositorio original WangLab: https://github.com/bowang-lab/MedSAM2
- Pesos originales: https://huggingface.co/wanglab/MedSAM2/tree/e4a6f35edd7e091619cbc0750f462f1574e23955
- Model card original: https://huggingface.co/wanglab/MedSAM2/blob/e4a6f35edd7e091619cbc0750f462f1574e23955/README.md
- Paquete MedMLX con los cinco checkpoints: https://huggingface.co/MedMLX/medsam2-mlx
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
