# MedMLX/unest-renal-ct-mlx

## Resumen

UNesT (renal) en formato MLX es un modelo de segmentación de imágenes médicas en 3D que identifica corteza renal, médula y sistema colector (pelvicalicial) en TC abdominal con contraste. El modelo original lo desarrolla el consorcio MONAI, sobre el método UNesT de Xin Yu y coautores (arXiv:2203.02430), y este repositorio de MedMLX es un reempaquetado nativo para MLX que permite ejecutarlo en Apple Silicon vía Metal.

El checkpoint reproduce el bundle `renalStructures_UNEST_segmentation` de MONAI (versión 0.2.7), convertido de FP32 a safetensors sin alterar valores ni layouts de los tensores. El interés práctico reside en que permite ejecutar un segmentador 3D médico realista en hardware de consumo de Apple (Mac con chip de serie M) sin depender de CUDA ni de un servidor con GPU dedicada.

El repositorio ocupa 0,3 GB y se publica bajo licencia Apache-2.0, con soporte declarado únicamente en inglés y enfoque explícito a investigación y educación, no validado para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNesT (3D Block Aggregate Transformer), implementación nativa MLX del checkpoint MONAI |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada volumétrica 3D en NIfTI; el detalle de tamaño de parche no figura en la información) |
| Tipos de cuantización | FP32 en el checkpoint original; la conversión a safetensors para MLX preserva valores y layouts (no se documentan formatos cuantizados) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint MLX), convertido desde FP32 del bundle MONAI |

## Arquitectura y entrenamiento

UNesT es una variante de red segmentadora en 3D para volúmenes médicos, basada en el trabajo "Characterizing Renal Structures with 3D Block Aggregate Transformers" (Yu et al., 2022). El checkpoint procede del bundle `renalStructures_UNEST_segmentation` de MONAI (v0.2.7), entrenado para segmentar subestructuras renales en TC. MedMLX ha realizado únicamente la conversión de pesos FP32 a safetensors para su carga en MLX, manteniendo la fidelidad numérica respecto al original.

No se han detallado en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de RLHF o DPO, algo esperable en un modelo de segmentación supervisada por máscaras. El desarrollo del modelo es atribuible íntegramente a MONAI; MedMLX solo empaqueta y adapta la inferencia.

## Capacidades

- Segmentación semántica 3D de estructuras renales en TC contrastado (fases arterial o portal-venosa): corteza (etiqueta 1), médula (etiqueta 2) y sistema pelvicalicial (etiqueta 3), con fondo en 0.
- Acepta entrada NIfTI en unidades Hounsfield y devuelve `mask.nii.gz` con la misma forma y affine efectivo que el volumen original.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencia de CUDA.
- Integración con CLI `medmlx` y servidor MCP asociado.
- Uso en scripts Python vía `unest_mlx.run(image_path=..., output_dir=...)`.
- No dispone de tool calling, agentes, capacidades conversacionales, visión general, audio ni razonamiento multilingüe: es un segmentador específico de dominio.
- No se documenta soporte de modo thinking, tool calling ni multimodalidad general.

## Casos de uso

- Investigación en radiología: segmentación automática de subestructuras renales en cohortes de TC contrastado para calcular volúmenes renales o distribución corteza/médula.
- Preprocesado para pipelines de imagen médica: generar máscaras de órganos como etapa previa a análisis cuantitativos de perfusión o modelado 3D.
- Prototipado en Mac: desarrollar y depurar algoritmos de segmentación en Apple Silicon sin disponer de GPU NVIDIA, aprovechando la librería MLX.
- Formación y docencia: mostrar salidas del modelo en clase o talleres, dado que la licencia Apache-2.0 permite redistribución.
- Evaluación comparativa de implementaciones: usar el runner MLX como referencia de portabilidad frente a la implementación CPU FP32 de MONAI (verificado voxel a voxel en un caso AMOS22).
- Integración en aplicaciones locales de escritorio para médicos o investigadores que trabajen con NIfTI en Mac (por ejemplo, visores con plugins Python).
- Automatización de tareas de anotación asistida: preetiquetar volúmenes para revisión humana posterior.

## Benchmarks y rendimiento

| Modelo / datos | Conjunto | Métrica | Resultado |
|---|---|---|---|
| MONAI `renalStructures_UNEST_segmentation` | ImageVU RenalSeg, split de validación (96 volúmenes 3D) | Dice medio | 0,8523 |
| Implementación MLX (UNesT renal CT, un caso AMOS22) | AMOS22 (1 caso) | Concordancia voxel a voxel con MONAI CPU FP32 | Coincidencia total, misma forma y affine |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo consistente con la naturaleza de modelo de segmentación. La comparación MLX recoge únicamente acuerdo con la referencia, no precisión clínica.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita. El tamaño del repositorio es de 0,3 GB, lo que sugiere que el checkpoint FP32 ocupa del orden de cientos de MB; la memoria de inferencia depende del tamaño del volumen 3D y del parche.
- Hardware objetivo: Apple Silicon con Metal (chips de la serie M) y Python 3.13, según la documentación de MedMLX.
- GPU NVIDIA: no aplica a esta implementación; el modelo original puede ejecutarse mediante MONAI en CPU o CUDA.
- Despliegue:
  - CLI: `medmlx run unest image_path=ct.nii.gz output_dir=unest`.
  - Paquete: `unest-mlx>=0.5.1` en un entorno Python 3.13.
  - Servidor MCP disponible a través de `medmlx`.
  - Descarga de pesos con `huggingface-hub`.
- Latencia y throughput: no disponibles; depende del tamaño del volumen y del chip Apple.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX UNesT renal CT (este) | Segmentación renal 3D en TC | UNesT traducido a MLX | NIfTI 3D en HU, TC contrastado | Apache-2.0 | Hugging Face |
| MONAI `renalStructures_UNEST_segmentation` | Segmentación renal 3D en TC | UNesT original | NIfTI 3D en HU, TC contrastado | Apache-2.0 | Hugging Face |
| Otras implementaciones MONAI del model zoo (segmentación de órganos abdominales) | Segmentación multiorgánica 3D | Varias (nnU-Net, UNETR, etc.) | Volúmenes CT/MRI | Generalmente Apache-2.0 | Hugging Face / GitHub |

No se dispone de resultados comparativos adicionales con otros segmentadores renales en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento no validado en TC sin contraste; los autores del paquete reportan que el modelo no detectó riñones en escaneos sin contraste.
- Validación clínica ausente: el propio autor indica que el modelo está pensado para investigación y educación, no para uso clínico.
- La comparación MLX cubre un único caso (AMOS22) y mide concordancia con la referencia, no exactitud clínica.
- Sesgos de dominio: entrenado con datos como ImageVU RenalSeg; el desempeño fuera de ese dominio y de poblaciones similares no está caracterizado.
- Riesgo de alucinación/segmentación errónea: es un segmentador, no un modelo generativo, pero puede producir máscaras incorrectas en volúmenes atípicos; revisar siempre las salidas.
- Idiomas: la documentación y soporte declarado son solo en inglés; no es relevante para el contenido de imagen, pero sí para la documentación.
- Restricciones de licencia: Apache-2.0 permite uso comercial del código y los pesos, pero la ausencia de validación clínica desaconseja su uso en producción sanitaria sin aprobación regulatoria.
- Requisitos de entrada estrictos: NIfTI 3D en HU, fase arterial o portal-venosa; entradas fuera de ese formato pueden producir resultados inválidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/unest-renal-ct-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/unest-renal-ct-mlx/tree/main
- Modelo base MONAI: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/tree/f15df38db78f38865c8d49cbc4631f7a7286ef3b
- Documentación del modelo base: https://huggingface.co/MONAI/renalStructures_UNEST_segmentation/blob/f15df38db78f38865c8d49cbc4631f7a7286ef3b/docs/README.md
- Paper original UNesT: https://arxiv.org/abs/2203.02430
- Repositorio original MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- Página del modelo en MedMLX: https://medmlx.org/models/unest-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX unest-mlx: https://github.com/MedMLX/unest-mlx
- Documentación de ejecución y entradas/salidas: https://github.com/MedMLX/unest-mlx/blob/main/README.md#run y https://github.com/MedMLX/unest-mlx/blob/main/README.md#inputs-and-outputs
- Repositorio MedMLX principal: https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Registro de comparación: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/reference-comparison.json
- Registro de ejecución nativa: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/native-run.json
- Licencia: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/unest-renal-ct-mlx/blob/main/NOTICE
