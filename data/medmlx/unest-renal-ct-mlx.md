# MedMLX/unest-renal-ct-mlx

## Resumen

UNesT (renal-ct-mlx) es un modelo de segmentación de imagen médica en 3D desarrollado originalmente por el consorcio MONAI (Xin Yu y coautores) y republicado por MedMLX como implementación nativa en MLX para Apple Silicon. Su tarea concreta es segmentar tres subestructuras renales —corteza, médula y sistema pelvicalicial— en tomografías computarizadas (TC) 3D con contraste, en fase arterial o portal-venosa. El modelo base es `MONAI/renalStructures_UNEST_segmentation` v0.2.7.

La relevancia de este repositorio no está en el algoritmo —que procede íntegramente de MONAI— sino en la conversión del checkpoint FP32 original a safetensors y su reimplementación en MLX, lo que permite ejecutar la inferencia en hardware Apple Silicon (Metal) sin depender de CUDA. Es un caso de uso típico de investigación y prototipado local en entornos macOS, no un modelo nuevo.

El repositorio ocupa 0,3 GB y su pipeline es `image-segmentation`. El modelo no es un LLM: no genera texto ni razona, sino que produce máscaras de segmentación voxel a voxel a partir de volúmenes NIfTI en unidades Hounsfield.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNesT (3D Block Aggregate Transformer), red de segmentación 3D |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en FP32 convertido a safetensors |
| Idiomas soportados | Ingles (metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (nativo MLX); entrada y salida en NIfTI (.nii.gz) |

## Arquitectura y entrenamiento

UNesT es una arquitectura de segmentación 3D basada en transformers con agregación por bloques (Block Aggregate Transformer), descrita por Yu et al. en arXiv:2203.02430 ("Characterizing Renal Structures with 3D Block Aggregate Transformers"). Está diseñada específicamente para volúmenes 3D de TC renal y produce una máscara con cuatro etiquetas: 0 (fondo), 1 (corteza renal), 2 (médula) y 3 (sistema pelvicalicial).

El entrenamiento original es responsabilidad de MONAI. La model card indica que el modelo se entrenó para segmentación de subestructuras renales, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no procede en un modelo de segmentación). MedMLX solo ha convertido el checkpoint FP32 de MONAI a safetensors para su implementación nativa en MLX, preservando los valores y layouts de los tensores. No se documenta ninguna innovación técnica adicional en la conversión.

## Capacidades

- Segmentación 3D de subestructuras renales (corteza, médula y sistema pelvicalicial) en TC con contraste.
- Entrada en formato NIfTI (.nii.gz) en unidades Hounsfield, adquirida en fase arterial o portal-venosa.
- Salida en NIfTI con máscara de etiquetas 0/1/2/3, conservando la forma del array de entrada y la afinidad efectiva del lector.
- Inferencia nativa en MLX sobre Apple Silicon con Metal y Python 3.13.
- Descarga automática de pesos desde el repositorio al primer uso, fijada a una revisión concreta.
- Integración opcional mediante el CLI de MedMLX y su servidor MCP.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni visión fuera del dominio de segmentación.

## Casos de uso

- Prototipado local en macOS: investigadores que quieran probar reconstructores renales en un Mac con Apple Silicon sin montar un entorno CUDA pueden instalar `unest-mlx` con `uv` y ejecutar la segmentación directamente sobre Metal.
- Evaluación previa al despliegue clínico: útil para validar pipelines de preprocesado NIfTI y de posprocesado de máscaras antes de pasar a un entorno con GPU NVIDIA en producción.
- Integración en pipelines de investigación con CLI/MCP: el comando `medmlx run unest image_path=ct.nii.gz output_dir=unest` permite encadenar la segmentación con otros pasos analíticos desde scripts o desde un servidor MCP, sin escribir código de inferencia.
- Segmentación de cohortes de TC renal en estudios académicos: el modelo está entrenado con datos de ImageVU RenalSeg (96 volúmenes 3D) y puede aplicarse a series volumétricas para extraer métricas de volumen de corteza y médula, siempre con revisión manual.
- Comparación de implementaciones: al haberse verificado coincidencia voxel a voxel con la referencia FP32 de MONAI en un caso de AMOS22, sirve como base para validar reimplementaciones MLX frente al original.
- Automatización de extracción de máscaras en entornos sin GPU dedicada: al ejecutarse en MLX, puede correr en estaciones de trabajo Mac para preprocesar estudios antes de enviarlos a servidores de entrenamiento o anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la implementación MLX. La model card recoge dos datos de evaluación:

| Evaluación | Resultado |
|---|---|
| Modelo original (MONAI) en validación de ImageVU RenalSeg (96 volúmenes 3D) | Dice medio de 0,8523 |
| Implementación MLX frente a MONAI CPU FP32 en un caso de AMOS22 | Coincidencia voxel a voxel, misma forma y misma afinidad (mide acuerdo con la referencia, no precisión clínica) |

No hay comparativas con otros modelos publicadas en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, por lo que la huella de disco y memoria del checkpoint es reducida.
- Inferencia diseñada para Apple Silicon con Metal y Python 3.13; no requiere GPU NVIDIA ni CUDA.
- No se ha publicado una estimación de VRAM/unified memory concreta ni el modelo concreto de chip Apple recomendado; no disponible.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para este modelo de segmentación).
- Vías de ejecución documentadas: CLI de MedMLX (`uv tool install --python 3.13 "medmlx[segment,mcp]"`), servidor MCP de MedMLX, o el paquete independiente `unest-mlx>=0.5.2` con API `run(image_path=..., output_dir=...)`.
- Latencia y throughput no están publicados; no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/unest-renal-ct-mlx | Segmentación 3D UNesT en MLX | TC renal con contraste | Apache-2.0 | Hugging Face, implementación MLX |
| MONAI/renalStructures_UNEST_segmentation | Mismo modelo, checkpoint FP32 original | TC renal con contraste | Apache-2.0 | Hugging Face, pesos originales |
| Otros modelos de segmentación renal de MONAI o nnU-Net | Segmentación 3D | TC abdominal | Variable | No disponible en la información proporcionada |

El único comparable directo es el checkpoint original de MONAI, del que este repositorio es una conversión. No se han identificado en la información disponible otros modelos alternativos con datos comparativos.

## Limitaciones y advertencias

- Modelo orientado a investigación y educación; no está validado para uso clínico.
- Entrenado para TC renal con contraste (fase arterial o portal-venosa). Los autores del paquete indican que el modelo falló al localizar riñones en exploraciones sin contraste; el rendimiento en ese caso no está establecido.
- La verificación frente a la referencia de MONAI cubre un único caso de AMOS22 y mide acuerdo de implementación, no precisión de segmentación.
- Es obligatorio revisar las máscaras generadas antes de cualquier uso analítico o clínico.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación (no aplica a un modelo de segmentación), pero la falta de validación clínica y el tamaño limitado del conjunto de validación (96 volúmenes) son caveats relevantes.
- La licencia Apache-2.0 permite uso comercial del código, pero el modelo original pertenece a MONAI y la model card recomienda citar el paper de Yu et al. (2022); deben consultarse las notas del repositorio (NOTICE).
- El repositorio está marcado con `inference: false` en la model card; la inferencia se realiza mediante el paquete `unest-mlx` o el CLI de MedMLX, no mediante la API de inferencia de Hugging Face.
- La implementación requiere Apple Silicon y MLX; no es portable a entornos Linux/CUDA sin usar la versión original de MONAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/unest-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX/unest-mlx: https://github.com/MedMLX/unest-mlx
- GitHub de MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/unest-renal-ct-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Paper original de UNesT: https://arxiv.org/abs/2203.02430
- Repositorio original Project-MONAI/model-zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales de MONAI: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/tree/f15df38db78f38865c8d49cbc4631f7a7286ef3b
- Documentación del modelo original: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/blob/f15df38db78f38865c8d49cbc4631f7a7286ef3b/docs/README.md
- Registro de comparación con la referencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecución nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
