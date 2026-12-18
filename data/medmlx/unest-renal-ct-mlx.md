# MedMLX/unest-renal-ct-mlx

## Resumen

UNesT (renal-ct-mlx) es un modelo de segmentación de imágenes médicas en 3D que identifica estructuras renales (corteza, médula y sistema colector) en tomografías computarizadas (TC) con contraste. Desarrollado originalmente por el consorcio MONAI y basado en el método UNesT de Xin Yu y coautores (arXiv:2203.02430), este repositorio de MedMLX es un reempaquetado del checkpoint oficial `MONAI/renalStructures_UNEST_segmentation` para su ejecución nativa en Apple Silicon mediante MLX.

El modelo resuelve una tarea concreta de imagen médica: la segmentación semántica multi-clase de subestructuras renales en volúmenes TC 3D, un paso relevante para cuantificación de volúmenes renales, planificación quirúrgica y estudios de función renal. Su relevancia actual radica en que permite ejecutar inferencia de segmentación 3D en hardware de consumo Apple (chips M-series con Metal), sin necesidad de GPUs NVIDIA ni de infraestructura en la nube, lo que facilita la investigación reproducible en entornos locales.

El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors convertidos desde el checkpoint FP32 original, preservando valores y layouts de los tensores. La licencia es Apache-2.0 y el modelo está orientado exclusivamente a investigación y educación, no validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNesT (3D Block Aggregate Transformer), según el método de Yu et al. (arXiv:2203.02430) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint convertido desde FP32 a safetensors para MLX) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (convertido desde el checkpoint FP32 de MONAI) |
| Libreria | mlx (nativa para Apple Silicon) |
| Pipeline | image-segmentation |
| Tamano del repositorio | 0,3 GB |
| Modelo base | MONAI/renalStructures_UNEST_segmentation (v0.2.7) |
| Entrada | TC 3D en NIfTI, unidades Hounsfield (HU), fase arterial o venosa portal con contraste |
| Salida | Máscara NIfTI con etiquetas 0 (fondo), 1 (corteza), 2 (médula), 3 (sistema pelvicalicial) |

## Arquitectura y entrenamiento

UNesT es un transformer de agregación de bloques en 3D (3D Block Aggregate Transformer) diseñado para segmentación volumétrica de estructuras renales. La arquitectura combina mecanismos de atención con agregación de bloques para procesar volúmenes TC 3D completos, superando las limitaciones de las CNN tradicionales en la captura de dependencias de largo alcance en imágenes médicas volumétricas. El checkpoint original fue entrenado por el consorcio MONAI para la segmentación de subestructuras renales (corteza, médula y sistema colector) en TC con contraste.

Los detalles específicos sobre el número de tokens de entrenamiento, la composición del dataset y el uso de técnicas como RLHF o DPO no están disponibles en la información proporcionada, ya que se trata de un modelo de segmentación de imagen y no de un modelo de lenguaje. La innovación técnica destacable de este repositorio concreto es la conversión del checkpoint FP32 original a safetensors para una implementación nativa en MLX, lo que permite ejecutar inferencia en Apple Silicon con Metal sin dependencias de CUDA. La conversión preserva los valores y layouts de los tensores originales.

## Capacidades

- Segmentación semántica 3D de estructuras renales en TC con contraste: corteza renal (etiqueta 1), médula (etiqueta 2) y sistema pelvicalicial/colector (etiqueta 3).
- Procesamiento de volúmenes TC 3D en formato NIfTI con unidades Hounsfield (HU).
- Inferencia nativa en Apple Silicon mediante MLX y Metal, sin necesidad de GPU NVIDIA.
- Soporte de fases de contraste arterial y venosa portal.
- Preservación de la geometría de salida: la máscara mantiene la forma del array de entrada y el afín efectivo del lector.
- Integración con CLI de MedMLX y servidor MCP para flujos de trabajo automatizados.
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües (es un modelo de segmentación de imagen).

## Casos de uso

- Cuantificación de volumen renal en investigación: el modelo segmenta corteza, médula y sistema colector en TC con contraste, permitiendo calcular volúmenes por subestructura para estudios de función renal o progresión de enfermedad renal crónica. Es adecuado porque produce máscaras multi-clase directamente en el espacio del volumen de entrada.
- Planificación quirúrgica preoperatoria: en cirugía renal parcial o trasplante, la segmentación de subestructuras ayuda a visualizar la anatomía del sistema colector y la corteza. El modelo es útil como herramienta de apoyo en investigación, aunque no está validado para uso clínico.
- Investigación en Apple Silicon sin infraestructura GPU: equipos de investigación con Macs M-series pueden ejecutar segmentación 3D localmente gracias a la implementación MLX nativa, reduciendo costes de nube y facilitando la reproducibilidad.
- Procesamiento por lotes de cohortes de TC: mediante la CLI de MedMLX o la API Python (`unest_mlx.run`), se pueden procesar múltiples volúmenes NIfTI de forma automatizada para construir datasets de segmentación o extraer características morfométricas.
- Integración en pipelines de imagen médica con MCP: el servidor MCP de MedMLX permite conectar el modelo a flujos de trabajo basados en agentes o herramientas, automatizando la segmentación dentro de pipelines de análisis de datos clínicos de investigación.
- Validación y comparación de implementaciones: el repositorio incluye registros de comparación (reference-comparison.json, native-run.json) que permiten verificar la equivalencia voxel a voxel entre la implementación MLX y la referencia MONAI en CPU FP32, útil para auditorías de reproducibilidad.
- Educación y formación en imagen médica: el modelo sirve como ejemplo práctico de segmentación 3D con transformers en entornos docentes, con requisitos de hardware accesibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Mean Dice (validación ImageVU RenalSeg, 96 volúmenes 3D) | 0,8523 | Reportado por MONAI para el modelo upstream |
| Comparación MLX vs MONAI CPU FP32 (1 caso AMOS22) | Coincidencia voxel a voxel, misma forma y afín | Mide acuerdo con la implementación de referencia, no precisión de segmentación |

No se han publicado resultados de benchmarks adicionales en la información disponible. La comparación MLX cubre un único caso y no establece rendimiento clínico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB en disco, lo que sugiere requisitos de memoria moderados para un modelo de segmentación 3D, pero no se especifica la VRAM necesaria.
- GPU recomendadas: Apple Silicon (chips M-series con Metal) es el objetivo principal de esta implementación MLX. No se especifican GPUs NVIDIA recomendadas para esta versión.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada; no se dispone de datos para GPUs de consumo NVIDIA en esta implementación.
- Opciones de despliegue: MLX nativo en Apple Silicon; CLI de MedMLX (`medmlx run unest ...`); paquete Python `unest-mlx>=0.5.0`; servidor MCP de MedMLX; descarga de pesos vía `huggingface-hub` con revisión fijada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedMLX/unest-renal-ct-mlx | Segmentación 3D MLX | no disponible | no disponible | Mean Dice 0,8523 (upstream, ImageVU RenalSeg) | Apache-2.0 | Hugging Face, MLX |
| MONAI/renalStructures_UNEST_segmentation | Segmentación 3D (original) | no disponible | no disponible | Mean Dice 0,8523 (ImageVU RenalSeg) | Apache-2.0 | Hugging Face, MONAI |
| Otros modelos de segmentación renal | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el checkpoint original de MONAI, del que este repositorio es una conversión para MLX. No se dispone de información sobre otros modelos comparables de segmentación renal en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para TC renal con contraste (fase arterial o venosa portal); su rendimiento en TC sin contraste no está establecido y, según los autores del paquete, el modelo falló en detectar riñones en exploraciones sin contraste probadas.
- No está validado para uso clínico; está destinado a investigación y educación. Las máscaras de salida deben revisarse antes de cualquier uso.
- La comparación MLX frente a la referencia MONAI cubre un único caso (AMOS22) y mide acuerdo con la implementación de referencia, no precisión de segmentación ni rendimiento clínico.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de segmentación, el riesgo relevante es de falsos positivos/negativos en la segmentación, no de alucinación textual.
- Limitaciones de idioma: el modelo procesa imágenes, no texto; la etiqueta de idioma "en" del repositorio no implica capacidades lingüísticas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso del autor indica que el modelo es para investigación y educación y no está validado para uso clínico; deben respetarse los avisos del repositorio (NOTICE) y citar el paper original de UNesT y el paper de MedMLX.
- La implementación MLX está orientada a Apple Silicon; no se proporcionan datos de rendimiento en otras plataformas.
- El repositorio es un reempaquetado: los pesos y el modelo son de MONAI; los problemas de calidad del modelo original aplican igualmente a esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/unest-mlx/
- GitHub de MedMLX UNesT: https://github.com/MedMLX/unest-mlx
- GitHub de MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper original UNesT: https://arxiv.org/abs/2203.02430
- Pesos originales MONAI: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/tree/f15df38db78f38865c8d49cbc4631f7a7286ef3b
- Documentación upstream: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/blob/f15df38db78f38865c8d49cbc4631f7a7286ef3b/docs/README.md
- Registro de comparación MLX vs referencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecución nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
