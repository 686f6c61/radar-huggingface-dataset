# MedMLX/medsam2-ct-lesion-mlx

## Resumen

MedMLX/medsam2-ct-lesion-mlx es un paquete de pesos del modelo MedSAM2 de WangLab (Jun Ma, Bo Wang y coautores) convertidos al formato MLX para su ejecución en Apple Silicon mediante Metal. Se trata de un modelo de segmentación de imágenes médicas en 3D especializado en lesiones en tomografías computarizadas (CT): recibe un volumen CT y una caja delimitadora (box prompt) sobre un corte, y propaga la máscara de la lesión a lo largo de los cortes adyacentes.

El modelo original MedSAM2 se presenta en el artículo arXiv:2504.03600 como un modelo de segmentación "anything" para imágenes médicas 3D y vídeo. Este repositorio concreto contiene el checkpoint de lesiones CT y forma parte de un ecosistema más amplio de MedMLX que incluye cinco checkpoints (CT, lesión hepática en MRI, corazón en ecografía y dos generales).

Es relevante porque permite ejecutar inferencia de segmentación médica 3D en hardware de consumo Apple Silicon sin necesidad de GPU dedicada, mediante la librería MLX y el CLI medmlx, lo que facilita prototipado e investigación en equipos portátiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedSAM2 (segmentación promptable 3D; detalles arquitectónicos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

MedSAM2 es el modelo original desarrollado por WangLab (Jun Ma, Bo Wang y coautores), descrito en el artículo "MedSAM2: Segment Anything in 3D Medical Images and Videos" (arXiv:2504.03600). El repositorio MedMLX/medsam2-ct-lesion-mlx no entrena el modelo: únicamente convierte los pesos liberados por WangLab (wanglab/MedSAM2) al formato MLX safetensors sin reentrenamiento.

La información disponible no detalla la arquitectura interna (número de parámetros, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal). El modelo se presenta como un sistema de segmentación promptable que acepta una caja delimitadora sobre un corte CT y propaga la máscara a lo largo del eje de cortes (por ejemplo, 5 mm en cada dirección según el ejemplo de la model card).

## Capacidades

- Segmentación de lesiones en volúmenes CT 3D mediante box prompt a nivel de corte.
- Propagación de máscaras entre cortes adyacentes del volumen (`propagation="both"` con `slice_range` configurable).
- Inferencia sobre Apple Silicon con Metal y Python 3.13 mediante la librería MLX.
- Integración con el CLI de MedMLX y su servidor MCP.
- Soporte de entrada en formato NIfTI (`.nii.gz`).
- Capacidad de selección de corte (`frame_index`) y caja en píxeles (`box_xyxy_pixels`).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo (idioma declarado: inglés).

## Casos de uso

- Segmentación asistida de lesiones en CT de investigación: un investigador carga un volumen `.nii.gz`, selecciona un corte y una caja alrededor de la lesión, y obtiene máscaras propagadas en el rango de cortes especificado, útil para anotación semiautomática en estudios.
- Anotación acelerada de datasets médicos: usar el box prompt para inicializar máscaras que luego se revisan manualmente, reduciendo el tiempo de etiquetado en proyectos de investigación con decenas o cientos de volúmenes.
- Prototipado en portátiles Apple Silicon: ejecutar segmentación 3D en un Mac con GPU integrada sin depender de un servidor con GPU NVIDIA, gracias al backend MLX y Metal.
- Integración en pipelines de investigación vía MCP: exponer el modelo como herramienta en un servidor MCP para que un asistente o script orqueste la segmentación de volúmenes dentro de un flujo de análisis reproducible.
- Validación de algoritmos de segmentación: generar máscaras de referencia con MedSAM2 para comparar frente a métodos propios en estudios de benchmarking académico.
- Educación y demostraciones: ilustrar conceptos de segmentación promptable en 3D y propagación entre cortes en cursos de imagen médica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (la model card especifica "Apple Silicon · Metal · Python 3.13").
- VRAM/unified memory estimada: no disponible; el tamaño del repositorio es de 0,2 GB, lo que sugiere un checkpoint compacto, pero no se especifica el pico de memoria en inferencia.
- GPU recomendadas: no se indican modelos concretos; el requisito es un chip Apple Silicon con soporte Metal.
- Compatibilidad con GPU de consumo NVIDIA: no disponible (el paquete está orientado a MLX/Apple Silicon).
- Opciones de despliegue: librería `mlx`, paquete `medsam2-mlx>=0.6.0`, CLI `medmlx` con extra `[segment,mcp]`, y descarga de pesos vía `huggingface-hub` (`hf download`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/medsam2-ct-lesion-mlx | Segmentación CT 3D promptable | MLX safetensors (Apple Silicon) | cc-by-sa-4.0 | Hugging Face |
| wanglab/MedSAM2 | Segmentación médica 3D/vídeo (modelo base) | Pesos originales (PyTorch) | cc-by-sa-4.0 con restricción a investigación y educación según la model card original | Hugging Face |
| MedMLX/medsam2-mlx | Paquete con cinco checkpoints MedSAM2 (CT, MRI hígado, ecografía corazón, generales) | MLX safetensors | cc-by-sa-4.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para comparar numéricamente con alternativas como SAM 2 original o MedSAM.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Ambigüedad de licencia: la licencia CC-BY-SA-4.0 permite uso comercial, pero la model card original de MedSAM2 declara que los pesos solo pueden usarse para investigación y educación; el repositorio conserva ambas declaraciones sin resolver la contradicción.
- Obligaciones de atribución y share-alike: al compartir derivados hay que citar a los autores de MedSAM2, enlazar la fuente y la licencia, identificar cambios y preservar los términos share-alike.
- Dependencia de hardware: orientado a Apple Silicon con Metal; no está pensado para GPUs NVIDIA ni para despliegue en servidores Linux con CUDA.
- Idioma declarado únicamente inglés en los metadatos (aunque se trata de un modelo de imagen).
- Riesgo de alucinación en el sentido de máscaras incorrectas: al ser un modelo de segmentación promptable, la calidad depende de la caja inicial y del rango de cortes; no se documentan métricas de precisión en esta ficha.
- Repositorio con 105 descargas y 0 likes en el momento de la consulta; ecosistema joven y con validación limitada por la comunidad.
- No se especifican requisitos de memoria ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- GitHub de MedMLX/medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx/tree/main
- Artículo MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MedSAM2: https://github.com/bowang-lab/MedSAM2
- Artículo original MedSAM2: https://arxiv.org/abs/2504.03600
- Pesos originales: https://huggingface.co/wanglab/MedSAM2/tree/e4a6f35edd7e091619cbc0750f462f1574e23955
- Model card original: https://huggingface.co/wanglab/MedSAM2/blob/e4a6f35edd7e091619cbc0750f462f1574e23955/README.md
- Paquete con los cinco checkpoints: https://huggingface.co/MedMLX/medsam2-mlx
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
