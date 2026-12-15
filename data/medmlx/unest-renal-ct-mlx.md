# MedMLX/unest-renal-ct-mlx

## Resumen

`MedMLX/unest-renal-ct-mlx` es un checkpoint de segmentacion de estructuras renales en TC (tomografia computarizada) con contraste, empaquetado para ejecucion nativa en MLX sobre Apple Silicon. El modelo original es el bundle `renalStructures_UNEST_segmentation` v0.2.7 del consorcio MONAI, basado en el metodo UNesT (3D Block Aggregate Transformer) de Xin Yu y coautores (arXiv:2203.02430). MedMLX se limita a convertir el checkpoint FP32 original a safetensors y a ofrecer una implementacion MLX nativa con la misma semantica de inferencia.

La tarea resuelve es la segmentacion multiclase de tres subestructuras renales (corteza, medula y sistema pielocalicial) a partir de volumenes 3D NIfTI en unidades Hounsfield, adquiridos en fase arterial o venosa portal. El resultado es una mascara NIfTI con etiquetas 0 (fondo), 1 (corteza), 2 (medula) y 3 (sistema colector), conservando la forma y el affine efectivo del lector.

Su relevancia radica en que permite ejecutar un modelo medico 3D de forma local en hardware Apple (Metal) sin depender de GPU CUDA ni de servicios en la nube, lo que facilita prototipado e investigacion reproducible en equipos de sobremesa. El repositorio ocupa aproximadamente 0,3 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNesT (3D Block Aggregate Transformer), red de segmentacion 3D basada en transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en FP32 convertido a safetensors |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (convertido desde el checkpoint FP32 original de MONAI) |

## Arquitectura y entrenamiento

UNesT es una arquitectura de segmentacion 3D que combina un diseno tipo U-Net con bloques de agregacion de tipo transformer (Block Aggregate Transformer) para capturar dependencias de largo alcance en volumenes medicos. El modelo original fue entrenado por el consorcio MONAI para la segmentacion de subestructuras renales (corteza, medula y sistema pielocalicial) sobre TC con contraste.

El checkpoint distribuido por MedMLX no ha sido reentrenado: se trata de una conversion del checkpoint FP32 de `MONAI/renalStructures_UNEST_segmentation` v0.2.7 a safetensors, preservando los valores y layouts de los tensores, junto con una implementacion nativa en MLX para Apple Silicon. No se dispone de detalles sobre el numero de tokens, composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de segmentacion).

## Capacidades

- Segmentacion 3D multiclase de estructuras renales en TC con contraste: corteza (etiqueta 1), medula (etiqueta 2) y sistema pielocalicial (etiqueta 3), con fondo en 0.
- Procesamiento de volumenes NIfTI en unidades Hounsfield, en fase arterial o venosa portal.
- Salida en NIfTI (`outputs/mask.nii.gz`) que conserva la forma del array de entrada y el affine efectivo del lector.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, con Python 3.13.
- Integracion con la CLI y el servidor MCP de MedMLX (`medmlx run unest ...`) y con el paquete independiente `unest-mlx`.
- Descarga de pesos desde Hugging Face en la primera ejecucion, con revision fijada.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de segmentacion de imagenes.

## Casos de uso

- Prototipado de pipelines de segmentacion renal en equipos Apple: un investigador puede ejecutar la segmentacion completa en un Mac con Apple Silicon usando MLX, sin necesidad de GPU CUDA ni de subir datos clinicos a la nube, lo que simplifica la iteracion y protege la privacidad.
- Validacion de preprocesado de TC: el modelo sirve para comprobar que volumenes NIfTI en HU, con el affine correcto y en fase de contraste adecuada, producen mascaras coherentes antes de integrarlos en un pipeline mayor.
- Comparacion de implementaciones: al haberse verificado coincidencia voxel a voxel con la implementacion CPU FP32 de MONAI en un caso de AMOS22, el checkpoint es util como referencia para validar portes a otros backends (ONNX, TensorRT, Core ML).
- Investigacion academica reproducible: permite reproducir experimentos de segmentacion renal con un entorno ligero y una licencia permisiva (Apache-2.0), citando el paper original de UNesT.
- Educacion y formacion en imagen medica: sirve para demostrar conceptos de segmentacion 3D, etiquetado multiclase y manejo de NIfTI en cursos y talleres, con la advertencia de que no esta validado para uso clinico.
- Integracion en herramientas de anotacion asistida: el modelo puede preanotar mascaras renales que un radiologo revise y corrija, acelerando la creacion de datasets etiquetados en proyectos de investigacion.
- Analisis cuantitativo exploratorio: la separacion en corteza, medula y sistema colector permite calcular volumenes por subestructura en estudios de investigacion, siempre con revision humana de las mascaras.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor | Conjunto |
|---|---|---|---|
| MONAI renalStructures_UNEST_segmentation (upstream) | Mean Dice | 0,8523 | Validation split de ImageVU RenalSeg (96 volumenes 3D) |
| MedMLX unest-renal-ct-mlx (implementacion MLX) | Coincidencia voxel a voxel con MONAI CPU FP32 | 1 caso (AMOS22), misma forma y affine | No mide precision de segmentacion, sino acuerdo con la implementacion de referencia |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,3 GB, por lo que el peso de los parametros en FP32 es del orden de cientos de MB, mas el consumo de activaciones durante la inferencia 3D.
- GPU recomendadas: hardware Apple Silicon con Metal (el modelo esta disenado para MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama consumer (Mac con chip M-series); no se especifican modelos concretos ni minimos de memoria unificada.
- Opciones de despliegue: MLX nativo mediante la CLI de MedMLX (`medmlx run unest ...`) o el paquete `unest-mlx`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedMLX/unest-renal-ct-mlx | Segmentacion renal 3D en TC (MLX) | no disponible | no aplica | Coincidencia voxel a voxel con MONAI CPU FP32 en 1 caso AMOS22 | Apache-2.0 | Hugging Face, ejecucion nativa en Apple Silicon |
| MONAI/renalStructures_UNEST_segmentation | Segmentacion renal 3D en TC (referencia) | no disponible | no aplica | Mean Dice 0,8523 en validacion de ImageVU RenalSeg (96 volumenes) | Apache-2.0 (segun el repositorio de MedMLX) | Hugging Face, ejecucion en CPU/GPU via MONAI |
| Otras alternativas de segmentacion renal 3D | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado para TC renal con contraste (fase arterial o venosa portal); su rendimiento en TC sin contraste no esta establecido y, segun los autores del paquete, fallo en detectar rinones en exploraciones sin contraste probadas.
- No esta validado para uso clinico: la model card indica explicitamente que es para investigacion y educacion.
- La comparacion MLX frente a la implementacion de referencia cubre un unico caso (AMOS22) y mide acuerdo de implementacion, no precision de segmentacion.
- Riesgo de errores en la mascara: se recomienda revision humana antes de cualquier uso, incluso en investigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al proceder de un dataset concreto (ImageVU RenalSeg), puede generalizar peor a poblaciones o protocolos de adquisicion distintos.
- Restricciones de licencia: Apache-2.0 permite uso comercial segun la licencia, pero la model card restringe el uso a investigacion y educacion y lo desaconseja para uso clinico; conviene revisar el NOTICE del repositorio.
- El modelo no procesa texto ni tiene capacidades de lenguaje, razonamiento o tool calling; cualquier expectativa en ese sentido es erronea.
- Requiere Python 3.13 y hardware Apple Silicon con Metal para la implementacion MLX; no se documenta soporte para otros backends en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/unest-mlx/
- GitHub de MedMLX unest-mlx: https://github.com/MedMLX/unest-mlx
- GitHub de MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Modelo base MONAI: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper original de UNesT: https://arxiv.org/abs/2203.02430
- Registro de comparacion con la referencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecucion nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
