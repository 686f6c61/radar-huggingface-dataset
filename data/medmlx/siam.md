# MedMLX/siam

## Resumen

SIAM (Segment It All Model) v0.3 es un modelo de segmentación de imagen médica desarrollado por Romain Valabregue y coautores, empaquetado para MLX por MedMLX. Segmenta tejidos de cerebro y cabeza a partir de cualquier volumen 3D de resonancia magnética (T1, T2, FLAIR, contraste) o tomografía computarizada (CT), produciendo 17 etiquetas tisulares más una etiqueta de anomalía para detección de patología. La entrada es un volumen NIfTI y la salida es un mapa de etiquetas alineado con la rejilla del volumen original.

El modelo se basa en una red nnU-Net con codificador residual, entrenada sobre imágenes sintéticas generadas a partir de un conjunto reducido de plantillas de cabeza de alta calidad, lo que le permite ser independiente del contraste de la imagen de entrada. Predice a 0,75 mm isotrópicos y devuelve las etiquetas reorientadas exactamente a la rejilla de entrada.

Esta versión de MedMLX no es un reentrenamiento: repaqueta los pesos oficiales de la release de cinco folds publicada en Zenodo (pred_DS108_LcsfP_Ano, trainer nnUNetTrainerNoDA, 3d_fullres, época 4000) en formato safetensors float32 para su ejecución local en Apple Silicon mediante Metal y MLX. Es relevante ahora porque permite ejecutar localmente en equipos Mac una segmentación cerebral completa sin depender de GPU NVIDIA ni de servicios en la nube, con una fidelidad numérica verificada frente a PyTorch nnU-Net 2.8.1 (99,995 % de coincidencia de vóxeles en un T1 de cabeza completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con codificador residual (red de segmentación 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; resolución de predicción 0,75 mm isotrópicos) |
| Tipos de cuantizacion | no disponible; pesos almacenados en float32 safetensors, sin cuantización |
| Idiomas soportados | inglés (etiquetas y documentación); la tarea es de imagen, no de texto |
| Licencia | CC-BY-4.0 (pesos); código upstream Apache-2.0 |
| Formato de pesos | safetensors (float32) |
| Libreria | MLX (Apple Silicon / Metal) |
| Pipeline | image-segmentation |
| Entrada | volumen 3D NIfTI (T1, T2, FLAIR, CT, etc.) |
| Salida | mapa de etiquetas con 17 tejidos + 1 etiqueta de anomalía |
| Tamano del repositorio | 2,8 GB |
| Folds | 5 (ensamblado por defecto; seleccionable con `fold=`) |
| Estrategia de inferencia | ventanas deslizantes gaussianas con paso 0,5, sin espejo, reorientación a RAS sin interpolación |

## Arquitectura y entrenamiento

SIAM se construye sobre nnU-Net, un framework de segmentación biomédica auto-configurable, con una red de codificador residual. El entrenamiento original (de los autores, no reproducido en este repositorio) se realizó sobre imágenes sintéticas generadas a partir de unas pocas plantillas de cabeza de alta calidad. Este enfoque de entrenamiento sintético hace que el modelo no dependa del contraste de la imagen de entrada: el mismo modelo se aplica a T1, T1 con contraste, T2, FLAIR o CT, como se muestra en los ejemplos de glioma de la model card.

La versión 0.3 añade una etiqueta `Anomalies` para detección de patología, además de las 16 etiquetas tisulares (materia gris cortical, materia blanca, LCR, ventrículos, materia gris cerebelosa, tálamo, pálido, putamen, caudado, accumbens, amígdala, hipocampo, duramadre, vascular, cráneo y tejido blando extracraneal). La conversión a MLX conserva únicamente los pesos de red en float32 safetensors, descartando el estado del optimizador y los alias duplicados del decodificador. La inferencia reproduce fielmente `siam-pred -m 0`: reorientación a orden de vóxeles RAS sin interpolación, ensamblado de los cinco folds con ventanas gaussianas a paso 0,5 sin espejo, y reorientación exacta de vuelta a la rejilla de entrada.

## Capacidades

- Segmentación 3D de cerebro y cabeza completa a partir de un único volumen NIfTI.
- Independencia del contraste: funciona con T1, T1 con contraste, T2, FLAIR y CT sin cambio de modelo.
- 17 etiquetas tisulares anatómicas más una etiqueta `Anomalies` para patología.
- Predicción a 0,75 mm isotrópicos con salida en la rejilla del volumen de entrada.
- Ensamblado de cinco folds integrado (o selección de un fold individual).
- Opción `voxel_size=` para cabezas pequeñas (por ejemplo, neonatos), equivalente a `-voxelsize` del original.
- Ejecución local en Apple Silicon con Metal y MLX, en Python 3.13.
- Integración con CLI de MedMLX y servidor MCP.
- No soporta tool calling, agentes, razonamiento multi-paso, visión en sentido general ni capacidades multilingües de texto: es exclusivamente un modelo de segmentación de imagen médica.

## Casos de uso

- Investigación en neuroimagen: segmentar automáticamente T1 de cabeza completa de cohortes públicas (como OpenNeuro) para obtener volumetría de estructuras cerebrales sin GPU NVIDIA, ejecutando en un Mac local.
- Análisis de glioma multicontraste: aplicar el mismo modelo a T1, T1 con contraste, T2 y FLAIR de un caso de glioma para obtener segmentaciones comparables entre secuencias, aprovechando su independencia del contraste.
- Estudios pediátricos y neonatales: usar `voxel_size=` para adaptar la resolución de predicción a cabezas pequeñas y obtener etiquetas alineadas con la rejilla original.
- Detección preliminar de anomalías: la etiqueta `Anomalies` permite señalar regiones patológicas como paso previo a revisión radiológica en investigación.
- Pipelines de preprocesado: generar máscaras de cráneo, duramadre o tejido blando extracraneal para skull-stripping o normalización en flujos de análisis de imagen.
- Docencia y formación: demostrar segmentación 3D en cursos con equipos Apple, usando el CLI de MedMLX y el servidor MCP para integrar el modelo en notebooks y asistentes.
- Replicación de resultados: reproducir la inferencia de `siam-pred -m 0` en Mac con fidelidad verificada (99,995 % de coincidencia de vóxeles frente a PyTorch nnU-Net 2.8.1) para validar estudios sin infraestructura CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de fidelidad de la conversión frente a PyTorch nnU-Net 2.8.1 (CPU, float32):

| Prueba | Coincidencia de vóxeles | Dice mínimo | Diferencia máx. de probabilidad |
|---|---|---|---|
| T1 de cabeza completa (5 folds, paso 0,5, sin espejo) | 99,995 % | 0,9996 (excepto `Anomalies`: 0,998, <0,5 mL en cabeza sana) | 0,004 |
| Glioma skull-stripped en orientación LPS (fold 0) | 99,990 % | 0,9995 | no disponible |

## Requisitos de hardware

- Memoria unificada estimada: unos 16 GB para una resonancia de cabeza típica; el consumo crece con el campo de visión.
- GPU recomendadas: Apple Silicon con Metal (M-series); no requiere GPU NVIDIA.
- Cabe en equipos consumer Apple con al menos 16 GB de memoria unificada; no hay datos para otras plataformas.
- Opciones de despliegue: paquete `nnunet-mlx>=0.12.0` (Python 3.13), CLI de MedMLX (`medmlx run siam ...`) y servidor MCP de MedMLX; los pesos se descargan automáticamente a la caché compartida en el primer uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIAM v0.3 (MedMLX, MLX) | nnU-Net residual, 3D | no disponible | 0,75 mm isotrópicos | CC-BY-4.0 (pesos) | Hugging Face, MLX / Apple Silicon |
| SIAM v0.3 original (Valabregue et al.) | nnU-Net residual, 3D | no disponible | 0,75 mm isotrópicos | CC-BY-4.0 (pesos), Apache-2.0 (código) | GitHub + Zenodo, PyTorch |
| nnU-Net 2.8.1 (framework genérico) | nnU-Net auto-configurable | no disponible | dependiente del dataset | Apache-2.0 | GitHub, PyTorch |

La comparativa con otros segmentadores de cabeza (por ejemplo, SynthSeg o FreeSurfer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- La etiqueta `Anomalies` tiene menor fidelidad que el resto en la verificación (Dice 0,998 frente a ≥0,9996) y en una cabeza sana representa menos de 0,5 mL.
- El consumo de memoria crece con el campo de visión; volúmenes de cabeza completa requieren del orden de 16 GB de memoria unificada.
- Ejecución restringida a Apple Silicon con Metal y MLX; no hay soporte documentado para CUDA ni CPU en este repositorio.
- Los pesos son CC-BY-4.0: el uso comercial está permitido con atribución, pero se debe citar el paper de Valabregue et al. y acreditar a los autores.
- El código upstream es Apache-2.0, con condiciones distintas a las de los pesos.
- El modelo está entrenado sobre imágenes sintéticas derivadas de pocas plantillas; no hay datos publicados sobre sesgos demográficos ni sobre generalización a poblaciones o patologías fuera de los ejemplos mostrados.
- La documentación y las etiquetas están en inglés; no hay capacidades de texto ni multilingües.
- No se han publicado benchmarks cuantitativos de rendimiento (Dice por estructura) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/siam
- Página del modelo en MedMLX: https://medmlx.org/models/siam/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de nnunet-mlx: https://github.com/MedMLX/nnunet-mlx
- Repositorio original de SIAM: https://github.com/romainVala/SIAM
- Paper de SIAM: https://arxiv.org/abs/2605.02737
- Pesos originales en Zenodo: https://zenodo.org/records/17733431
- Paper de nnU-Net: https://arxiv.org/abs/1809.10486
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 del código upstream: https://github.com/romainVala/SIAM/blob/main/LICENSE
- Dataset OpenNeuro ds000001: https://openneuro.org/datasets/ds000001
- Caso de glioma (Bartnik et al.): https://doi.org/10.5281/zenodo.22205631
