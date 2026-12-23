# MedMLX/unest-renal-ct-mlx

## Resumen

UNesT (renal-ct-mlx) es un modelo de segmentacion de imagen medica en 3D desarrollado originalmente por el consorcio MONAI (bundle `renalStructures_UNEST_segmentation`, v0.2.7) y empaquetado por MedMLX para su ejecucion nativa en Apple Silicon mediante el framework MLX. Su tarea consiste en segmentar tres subestructuras renales (corteza, medula y sistema pielocalicial) a partir de tomografias computarizadas (CT) con contraste, en fase arterial o portal-venosa, en formato NIfTI y unidades Hounsfield.

El modelo se basa en el metodo UNesT (3D Block Aggregate Transformers) de Xin Yu y coautores, publicado en arXiv:2203.02430, y resuelve un problema clasico de imagen medica: la segmentacion volumetrica precisa de estructuras renales finas, donde los transformadores agregados por bloques capturan dependencias de largo alcance en volumenes 3D. Es relevante ahora porque MedMLX ofrece una implementacion nativa para MLX que permite ejecutar inferencia en hardware Apple Silicon (Metal) sin depender de CUDA, con los pesos FP32 originales convertidos a safetensors y preservando valores y layouts de tensor.

El repositorio ocupa 0,3 GB y acumula 134 descargas. La licencia es Apache-2.0, aunque el uso declarado es exclusivamente de investigacion y educacion, sin validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNesT (3D Block Aggregate Transformers), transformer de agregacion por bloques para segmentacion volumetrica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos convertidos de FP32 a safetensors para MLX) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la tarea es de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (conversion del checkpoint FP32 original de MONAI) |

## Arquitectura y entrenamiento

UNesT es un transformer 3D de agregacion por bloques disenado para segmentacion volumetrica de estructuras renales. A diferencia de las U-Net convolucionales clasicas, utiliza mecanismos de atencion por bloques que agregan informacion a lo largo de los ejes del volumen, lo que permite modelar dependencias espaciales de largo alcance en CT abdominales. El checkpoint original es el bundle `MONAI/renalStructures_UNEST_segmentation` v0.2.7, entrenado para segmentar corteza renal, medula y sistema pielocalicial.

Los detalles concretos de entrenamiento (numero de tokens o volumenes, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La evaluacion upstream de MONAI reporta un Dice medio de 0,8523 sobre el split de validacion de ImageVU RenalSeg, compuesto por 96 volumenes 3D. MedMLX realizo unicamente una conversion de formato del checkpoint FP32 a safetensors para la implementacion nativa en MLX, preservando los valores y layouts de los tensores; no se realizo reentrenamiento ni ajuste fino.

## Capacidades

- Segmentacion volumetrica 3D de subestructuras renales en CT con contraste: corteza renal (etiqueta 1), medula (etiqueta 2) y sistema pielocalicial (etiqueta 3), con fondo como etiqueta 0.
- Procesamiento de entradas NIfTI en unidades Hounsfield, en fase arterial o portal-venosa.
- Generacion de mascaras que conservan la forma del array de entrada y la affine efectiva del lector.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, con Python 3.13.
- Integracion mediante CLI de MedMLX (`medmlx run unest`) y servidor MCP.
- API de Python (`unest_mlx.run`) para integrar la inferencia en pipelines propios.
- Descarga de pesos bajo demanda desde Hugging Face en una revision fijada.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo puramente de segmentacion de imagen.

## Casos de uso

- Segmentacion renal automatizada en estudios de investigacion: el modelo procesa volumenes CT con contraste y devuelve una mascara NIfTI con las tres subestructuras, adecuada para cohortes de estudio donde se necesita cuantificacion volumetrica reproducible.
- Cuantificacion de volumen cortical y medular: al separar corteza y medula en etiquetas distintas, permite calcular ratios cortico-medulares en estudios de funcion renal dentro de proyectos de analisis retrospectivo.
- Analisis del sistema pielocalicial: la etiqueta 3 aislada el sistema colector, util para medir dilatacion o volumen en investigacion sobre hidronefrosis.
- Preprocesado para pipelines de imagen medica: la mascara generada puede alimentar etapas posteriores (registro, radiomica, extraccion de caracteristicas) en flujos de trabajo con MONAI o similares.
- Prototipado en estaciones de trabajo Apple Silicon: investigadores con Mac con chip M-series pueden ejecutar inferencia local sin GPU NVIDIA, gracias a la implementacion MLX con Metal.
- Integracion en asistentes o agentes de investigacion via MCP: el servidor MCP de MedMLX permite invocar la segmentacion desde entornos compatibles con el protocolo, por ejemplo para automatizar el procesado de series CT en un flujo de analisis.
- Validacion de implementaciones: al coincidir voxel a voxel con la referencia MONAI CPU FP32 en un caso de AMOS22, sirve como referencia de portabilidad para comparar implementaciones en otros backends.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor | Dataset |
|---|---|---|---|
| MONAI renalStructures_UNEST_segmentation (upstream) | Dice medio | 0,8523 | ImageVU RenalSeg, split de validacion (96 volumenes 3D) |
| Implementacion MLX (MedMLX) | Concordancia voxel a voxel con MONAI CPU FP32 | Coincidencia total en 1 caso (misma forma y affine) | AMOS22 (1 caso) |

La comparacion MLX mide acuerdo con la implementacion de referencia, no precision de segmentacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, lo que sugiere un modelo de tamano moderado que cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con Metal (la implementacion es nativa MLX); no se mencionan GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada; no se proporcionan requisitos minimos de memoria.
- Opciones de despliegue: MLX nativo via CLI de MedMLX (`medmlx run unest`), paquete `unest-mlx>=0.5.0`, API Python `unest_mlx.run` y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedMLX/unest-renal-ct-mlx | Segmentacion renal 3D (UNesT) en MLX | no disponible | no aplica | Dice 0,8523 (upstream, ImageVU RenalSeg) | Apache-2.0 | Hugging Face, MLX |
| MONAI/renalStructures_UNEST_segmentation | Segmentacion renal 3D (UNesT) original | no disponible | no aplica | Dice 0,8523 (ImageVU RenalSeg) | Apache-2.0 | Hugging Face, MONAI |
| Otros modelos de segmentacion renal | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable en la informacion disponible es el checkpoint original de MONAI, del que este repositorio es una conversion de formato para MLX. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- El modelo esta disenado para CT renal con contraste (fase arterial o portal-venosa); su rendimiento en CT sin contraste no esta establecido y los autores del paquete indican que fallo en localizar rinones en exploraciones sin contraste probadas.
- No esta validado para uso clinico; el uso declarado es de investigacion y educacion. Las mascaras deben revisarse antes de cualquier uso.
- La comparacion MLX frente a MONAI cubre un unico caso (AMOS22) y no establece rendimiento clinico.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existen riesgos de segmentacion erronea o incompleta en casos fuera de distribucion (patologia, artefactos, fases de contraste distintas).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial segun la licencia, pero la model card restringe explicitamente el uso a investigacion y educacion y lo declara no validado clinicamente; en produccion sanitaria habria que evaluar requisitos regulatorios adicionales.
- Dependencia de plataforma: la implementacion es nativa de MLX y Apple Silicon; no se ofrece soporte para CUDA u otras plataformas en este repositorio.
- Requiere Python 3.13 y descarga de pesos en una revision fijada; la inferencia no esta habilitada como API alojada (`inference: false`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Modelo base: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation
- Pesos originales (revision f15df38): https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/tree/f15df38db78f38865c8d49cbc4631f7a7286ef3b
- Documentacion upstream: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/blob/f15df38db78f38865c8d49cbc4631f7a7286ef3b/docs/README.md
- Repositorio original: https://github.com/Project-MONAI/model-zoo
- Paper original (UNesT): https://arxiv.org/abs/2203.02430
- Pagina del modelo en MedMLX: https://medmlx.org/models/unest-mlx/
- Guia de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX UNesT: https://github.com/MedMLX/unest-mlx
- GitHub del CLI MedMLX: https://github.com/MedMLX/medmlx
- Documentacion de entradas y salidas: https://github.com/MedMLX/unest-mlx/blob/main/README.md#inputs-and-outputs
- Registro de comparacion de referencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecucion nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
