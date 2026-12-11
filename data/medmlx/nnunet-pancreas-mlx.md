# MedMLX/nnunet-pancreas-mlx

## Resumen

nnU-Net · Pancreas (MedMLX/nnunet-pancreas-mlx) es un modelo de segmentación de imágenes médicas en 3D que identifica el páncreas y el cáncer pancreático en tomografías computarizadas (TC). No es un modelo de lenguaje: es una red convolucional 3D de la familia nnU-Net, concretamente el checkpoint PancCTMultiTalentV2 con arquitectura ResEncUNet-L, desarrollado originalmente por Omer Durugol, Maximilian Rokuss y coautores en el marco del proyecto MIC-DKFZ/nnUNet y del método PANTHER.

El repositorio de MedMLX no entrena nada: repaqueta los pesos publicados en Zenodo (registro 17212158) y los convierte a safetensors para ejecutarse con MLX sobre Apple Silicon (Metal), sin reentrenamiento. Esto permite ejecutar inferencia de segmentación 3D en hardware de consumo de Apple (chips M-series) en lugar de depender de GPU NVIDIA.

Es relevante para investigadores y desarrolladores que trabajan en imagen médica y quieren prototipar pipelines de segmentación pancreática en local, con un modelo derivado de un checkpoint validado en competiciones y publicado con metodología detallada. El modelo está pensado exclusivamente para investigación y educación, no para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResEncUNet-L (nnU-Net, U-Net convolucional 3D con encoder residual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, entrada volumétrica) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de conversión) |
| Idiomas soportados | en (metadatos y documentación) |
| Licencia | CC-BY-4.0 (checkpoint original); datos de entrenamiento con términos adicionales (ver limitaciones) |
| Formato de pesos | safetensors (MLX); checkpoint original en formato nnU-Net |
| Tamano del repositorio | 0,4 GB |
| Modalidad de entrada | TC 3D en formato NIfTI (.nii.gz) |
| Tarea | Segmentación de páncreas y cáncer pancreático |
| Librería de inferencia | MLX (Apple Silicon, Metal) |
| Pipeline HF | image-segmentation |

## Arquitectura y entrenamiento

El modelo es un ResEncUNet-L de nnU-Net, una U-Net 3D con bloques residuales en el encoder, diseñada específicamente para segmentación volumétrica de imágenes médicas. nnU-Net se caracteriza por su autoconfiguración del pipeline (preprocesado, parches, aumentación y postprocesado) según las propiedades del dataset, lo que le ha valido un rendimiento de referencia en múltiples competiciones de segmentación médica.

El checkpoint PancCTMultiTalentV2 procede del método MultiTalent (arXiv:2303.14444), un enfoque de preentrenamiento multi-dataset para segmentación médica, seguido de un proceso de fine-tuning multi-etapa y ensembling descrito en el paper PANTHER (arXiv:2508.21775) para segmentación de tumores pancreáticos. El modelo se entrenó con datasets que incluyen PANORAMA, entre otros. MedMLX realizó únicamente la conversión del checkpoint a safetensors para MLX y adaptó los metadatos de folds y trainer, sin reentrenar los pesos.

## Capacidades

- Segmentación 3D de páncreas en TC abdominal.
- Detección y segmentación de cáncer pancreático (tumor) como clase diferenciada.
- Procesamiento de volúmenes NIfTI completos mediante pipeline por parches propio de nnU-Net.
- Ejecución en Apple Silicon mediante MLX y Metal, con gestión de memoria unificada.
- Integración con la CLI de MedMLX y su servidor MCP para flujos de trabajo automatizados.
- Uso programático desde Python mediante `nnunet_mlx.named_models.pancreas.run`.
- Descarga automática de pesos con revisión fijada (reproducibilidad del artefacto).

## Casos de uso

- Investigación en segmentación pancreática: ejecutar el checkpoint de referencia en un Mac para reproducir resultados o comparar contra nuevas propuestas sin montar infraestructura CUDA.
- Prototipado de pipelines de imagen médica: usar la CLI de MedMLX para encadenar preprocesado, inferencia y postprocesado sobre lotes de TC en local.
- Docencia y formación: demostrar el funcionamiento de nnU-Net y de la segmentación 3D en un entorno portátil con hardware de consumo.
- Evaluación de modelos en entornos con restricciones de privacidad: al ejecutarse en local sobre Apple Silicon, los volúmenes no salen del dispositivo, lo que facilita el cumplimiento en entornos de investigación con datos sensibles.
- Integración en asistentes de investigación vía MCP: conectar el modelo a un agente que reciba rutas de estudios y devuelva máscaras segmentadas de forma automatizada.
- Desarrollo de herramientas de anotación asistida: generar máscaras preliminares de páncreas y tumor para que radiólogos o anotadores las revisen y corrijan, acelerando la creación de datasets.
- Comparación de backend: usar el mismo checkpoint en MLX y en el repositorio original de nnU-Net para medir diferencias de rendimiento y fidelidad numérica entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (Dice, HD95, etc.) del checkpoint convertido ni comparaciones numéricas con otros modelos; solo referencia los papers originales para la metodología y los resultados del checkpoint upstream.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el repositorio pesa 0,4 GB y la inferencia se ejecuta con memoria unificada del chip Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte Metal; el tamaño del volumen y el número de parches determinan la memoria necesaria.
- GPU NVIDIA: no es el objetivo de este repositorio; para CUDA debe usarse el repositorio original MIC-DKFZ/nnUNet con el checkpoint de Zenodo.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no se especifica un mínimo de memoria unificada.
- Opciones de despliegue: MLX mediante el paquete `nnunet-mlx` (>=0.11.0), la CLI de MedMLX (`medmlx run nnunet-pancreas ...`) y el servidor MCP de MedMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/nnunet-pancreas-mlx | ResEncUNet-L (nnU-Net) | Segmentación páncreas y tumor en TC 3D | Volumen NIfTI 3D | CC-BY-4.0 | Hugging Face, MLX |
| Checkpoint original PancCTMultiTalentV2 (Zenodo 17212158) | ResEncUNet-L (nnU-Net) | Segmentación páncreas y tumor | Volumen NIfTI 3D | CC-BY-4.0 | Zenodo, PyTorch/CUDA |
| nnU-Net base (MIC-DKFZ) | U-Net 3D autoconfigurada | Segmentación médica general | Volumen 3D | Apache-2.0 (código) | GitHub |
| Otros modelos de segmentación pancreática | no disponible | Segmentación pancreática | no disponible | no disponible | no disponible |

La comparación directa de rendimiento entre el checkpoint MLX y el original no está documentada en la información disponible; se espera equivalencia numérica al no haber reentrenamiento, pero no se aportan métricas.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación; no debe usarse para diagnóstico ni decisiones médicas.
- Licencia de datos upstream: el modelo se entrenó con datasets que incluyen PANORAMA, con licencia CC-BY-NC-4.0, y el `dataset.json` incluido declara CC-BY-SA-4.0, mientras que el archivo de Zenodo figura como CC-BY-4.0. Estas discrepancias no están resueltas y pueden condicionar el uso comercial downstream.
- Obligación de atribución: al redistribuir hay que acreditar a Omer Durugol y Maximilian Rokuss (Zenodo) e identificar los cambios realizados por MedMLX.
- Riesgo de alucinación/errores de segmentación: como todo modelo de segmentación, puede producir máscaras incorrectas en anatomías atípicas, artefactos de imagen o tumores pequeños; se requiere revisión experta.
- Dependencia de plataforma: la implementación MLX solo funciona en Apple Silicon; no hay soporte CUDA en este repositorio.
- Idioma y dominio: documentación solo en inglés y dominio restringido a TC pancreática; no es un modelo generalista.
- Sin métricas publicadas del artefacto convertido: no hay garantía documentada de fidelidad numérica frente al checkpoint original más allá de la ausencia de reentrenamiento.
- Repositorio con muy poca adopción (22 descargas, 0 likes): menor probabilidad de soporte comunitario y de validación independiente del paquete MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/nnunet-pancreas-mlx
- Repositorio original nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Paper PANTHER: https://arxiv.org/abs/2508.21775
- Paper MultiTalent: https://arxiv.org/abs/2303.14444
- Pesos originales en Zenodo: https://zenodo.org/records/17212158
- DOI Zenodo: https://doi.org/10.5281/zenodo.17212158
- GitHub de MedMLX: https://github.com/MedMLX/nnunet-mlx
- Documentación de ejecución: https://github.com/MedMLX/nnunet-mlx/blob/main/README.md#run
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Web de MedMLX: https://medmlx.org/models/nnunet-mlx/
- Archivos del repositorio: https://huggingface.co/MedMLX/nnunet-pancreas-mlx/tree/main
