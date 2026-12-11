# MedMLX/unest-renal-ct-mlx

## Resumen

UNesT · Renal CT es un modelo de segmentación de imágenes médicas en 3D que identifica las subestructuras del riñón (corteza, médula y sistema pielocalicial) en tomografías computarizadas (TC) con contraste. El modelo original fue desarrollado por el consorcio MONAI y se basa en el método UNesT (UNet Transformer) propuesto por Xin Yu y coautores en el artículo arXiv:2203.02430. Este repositorio concreto, publicado por MedMLX, no entrena un modelo nuevo: repaqueta el checkpoint FP32 original de MONAI (`renalStructures_UNEST_segmentation` v0.2.7) convirtiéndolo a safetensors para una implementación nativa en MLX, el framework de Apple para Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo de segmentación médica 3D directamente en hardware de consumo de Apple (chips M-series con Metal), sin depender de CUDA ni de GPUs de datacenter. El repositorio ocupa unos 0,3 GB y la inferencia se realiza sobre volúmenes NIfTI en unidades Hounsfield. Es un modelo de nicho, orientado a investigación y educación, no validado para uso clínico.

Arquitectónicamente es un transformer 3D con agregación por bloques (Block Aggregate Transformer), no un LLM: no genera texto ni razona, sino que produce una máscara de segmentación con cuatro etiquetas (fondo, corteza, médula y sistema colector). Su contexto no es una ventana de tokens, sino el volumen 3D completo de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNesT (UNet Transformer) con agregación por bloques 3D |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: volumen 3D completo, NIfTI en HU) |
| Tipos de cuantización | no disponible (checkpoint convertido de FP32 a safetensors) |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (nativo MLX) |
| Tarea | Segmentación de imágenes (image-segmentation) |
| Modalidad de entrada | TC 3D con contraste (arterial o portal-venoso) |
| Etiquetas de salida | 0 fondo, 1 corteza renal, 2 médula, 3 sistema pielocalicial |
| Framework | MLX (Apple Silicon, Metal) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | MONAI/renalStructures_UNEST_segmentation v0.2.7 |

## Arquitectura y entrenamiento

El modelo se basa en UNesT, una variante de UNet que sustituye las convoluciones por bloques de atención tipo transformer con agregación por bloques (Block Aggregate Transformer). Esta arquitectura está diseñada para capturar dependencias de largo alcance en volúmenes 3D, algo relevante en imagen médica donde las estructuras anatómicas se extienden a lo largo de múltiples cortes. El checkpoint original fue entrenado por el consorcio MONAI para la segmentación de subestructuras renales; los detalles exactos sobre número de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

MedMLX realizó una conversión del checkpoint FP32 original a safetensors para su implementación nativa en MLX, preservando los valores y layouts de los tensores. No se realizó un reentrenamiento ni un ajuste fino: es una reimplementación de inferencia. La validación de la conversión se hizo comparando la máscara MLX con la máscara de referencia de MONAI en CPU FP32 sobre un caso de AMOS22, obteniendo una coincidencia voxel a voxel con la misma forma y affine. Esta comparación mide la fidelidad de la implementación, no la precisión de la segmentación.

## Capacidades

- Segmentación 3D de subestructuras renales en TC con contraste: distingue corteza, médula y sistema pielocalicial.
- Procesamiento de volúmenes NIfTI en unidades Hounsfield, preservando la forma del array de entrada y el affine efectivo del lector.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integración con la CLI de MedMLX y su servidor MCP para flujos automatizados.
- API Python simple (`unest_mlx.run`) para integrar la segmentación en pipelines propios.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente de visión/segmentación.
- Capacidades multilingües: no aplica; el modelo no procesa texto, solo imágenes.

## Casos de uso

- Investigación en imagen médica renal: cuantificar volúmenes de corteza y médula en cohortes de TC con contraste para estudios de función renal o progresión de enfermedad, usando la salida NIfTI directamente en herramientas de análisis estadístico.
- Preprocesamiento para pipelines de radiómica: generar máscaras de subestructuras renales que sirvan como región de interés para extracción de características antes de modelos predictivos.
- Prototipado rápido en portátiles Apple: investigadores que trabajan en un MacBook con chip M-series pueden ejecutar la segmentación sin acceso a GPUs NVIDIA, gracias a la implementación MLX.
- Docencia y formación en segmentación médica: usar el modelo como ejemplo práctico de transformer 3D aplicado a imagen médica, con la ventaja de que corre en hardware asequible.
- Validación de herramientas de conversión de modelos: comparar la salida MLX con la referencia MONAI CPU para verificar la fidelidad de la implementación en nuevos casos.
- Integración en asistentes clínicos experimentales vía MCP: el servidor MCP de MedMLX permite que un agente orquestador invoque la segmentación como una herramienta dentro de un flujo de análisis de imágenes.
- Análisis de contraste en estudios longitudinales: comparar segmentaciones entre fases arterial y portal-venosa para estudiar variaciones en la captación de contraste por subestructura.

## Benchmarks y rendimiento

| Modelo | Métrica | Valor | Conjunto de datos |
|---|---|---|---|
| MONAI renalStructures_UNEST_segmentation (upstream) | Dice medio | 0,8523 | ImageVU RenalSeg, split de validación (96 volúmenes 3D) |
| MedMLX unest-renal-ct-mlx (MLX) | Coincidencia voxel a voxel con referencia MONAI CPU FP32 | 1 caso (AMOS22) | Comparación de implementación, no de precisión |

La comparación MLX cubre un único caso y mide acuerdo con la implementación de referencia, no precisión de segmentación clínica. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el modelo es ligero y cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte Metal. No requiere GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs discretas convencionales.
- Opciones de despliegue: MLX nativo, CLI de MedMLX, servidor MCP de MedMLX, paquete `unest-mlx` (Python 3.13).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX unest-renal-ct-mlx | UNesT (MLX) | TC 3D con contraste | Apache-2.0 | Hugging Face, MLX | Reempaquetado para Apple Silicon |
| MONAI renalStructures_UNEST_segmentation | UNesT (PyTorch) | TC 3D con contraste | Apache-2.0 | Hugging Face, MONAI | Modelo original, requiere PyTorch |
| Otros modelos de segmentación renal 3D (p. ej. nnU-Net) | CNN 3D | TC 3D | variable | variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y validado para TC renal con contraste (fase arterial o portal-venosa); su rendimiento en TC sin contraste no está establecido y los autores del paquete reportaron fallos en la detección de riñones en exploraciones sin contraste.
- No está validado para uso clínico: es una herramienta de investigación y educación. Las máscaras deben revisarse antes de cualquier uso.
- La comparación MLX frente a la referencia MONAI cubre un solo caso (AMOS22) y no demuestra precisión clínica.
- Riesgo de alucinación en el sentido de segmentaciones incorrectas o incompletas en anatomías atípicas, artefactos o volúmenes fuera de distribución.
- Sesgos conocidos: no documentados en la información disponible; el dataset de entrenamiento (ImageVU RenalSeg) puede no representar todas las poblaciones.
- Limitaciones de idioma: el modelo no procesa texto; la documentación está en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso de "no validado para uso clínico" debe respetarse; consultar el archivo NOTICE del repositorio.
- Dependencia de Apple Silicon: la implementación MLX no funciona en hardware no Apple; para otros entornos debe usarse el checkpoint original de MONAI.
- Requiere Python 3.13 y el ecosistema `uv`/`unest-mlx`; la compatibilidad con versiones anteriores no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Modelo base (MONAI): https://huggingface.co/MONAI/renalStructures_UNEST_segmentation
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper UNesT: https://arxiv.org/abs/2203.02430
- GitHub MedMLX unest-mlx: https://github.com/MedMLX/unest-mlx
- Documentación de ejecución: https://github.com/MedMLX/unest-mlx/blob/main/README.md#run
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Web MedMLX: https://medmlx.org/models/unest-mlx/
- Archivos del repositorio: https://huggingface.co/MedMLX/unest-renal-ct-mlx/tree/main
- Registro de comparación: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecución nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
- Documentación upstream: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/blob/f15df38db78f38865c8d49cbc4631f7a7286ef3b/docs/README.md
