# MedMLX/medsam2-mlx

## Resumen

MedMLX/medsam2-mlx es un paquete de cinco checkpoints del modelo MedSAM2 convertidos al framework MLX de Apple para su ejecución en Apple Silicon. MedSAM2 es un modelo de segmentación de imágenes médicas en 3D desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), que adapta la arquitectura SAM 2 (Segment Anything Model 2) al dominio médico para segmentar estructuras y lesiones en volúmenes de CT, MRI y ecografía. Este repositorio no entrena ni modifica el modelo: repackaging de los pesos originales publicados en wanglab/MedSAM2 en formato safetensors float32, preservando nombres, formas y valores de los parámetros.

La relevancia de esta conversión es práctica: permite ejecutar un modelo de segmentación médica 3D en hardware de consumo Apple (chips M-series) sin necesidad de GPUs NVIDIA, algo poco habitual en el ecosistema de imagen médica. El paquete incluye cinco variantes de pesos orientadas a distintas modalidades y tareas: un checkpoint general (`MedSAM2_latest`), una versión de noviembre de 2024 (`MedSAM2_2411`), y tres especializados en lesiones de CT, lesiones hepáticas en MRI y corazón en ecografía.

El modelo se distribuye bajo licencia CC-BY-SA-4.0 con fines de investigación y educación, y no está validado para uso clínico. El tamaño del repositorio es de 0,8 GB, lo que refleja pesos relativamente compactos para un modelo de segmentación 3D, coherente con la arquitectura hiera_t512 de SAM 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (graph `sam2.1_hiera_t512`), adaptada a imagen médica 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación, no de texto) |
| Tipos de cuantizacion | float32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float32) |
| Framework | MLX (Apple Silicon) |
| Pipeline | image-segmentation |
| Tamano del repositorio | 0,8 GB |
| Checkpoints incluidos | MedSAM2_latest, MedSAM2_2411, MedSAM2_CTLesion, MedSAM2_MRI_LiverLesion, MedSAM2_US_Heart |
| Modelo base | wanglab/MedSAM2 (revision e4a6f35edd7e091619cbc0750f462f1574e23955) |

## Arquitectura y entrenamiento

MedSAM2 se basa en la arquitectura SAM 2.1 de Meta, en concreto en la variante `hiera_t512`, un backbone jerárquico (Hiera) con un transformador de memoria que permite la propagación de máscaras a lo largo de secuencias de frames o volúmenes 3D. La adaptación al dominio médico consiste en un fine-tuning sobre datos de imagen médica para que el modelo aprenda a segmentar estructuras anatómicas y lesiones con prompts (cajas o puntos) en lugar de objetos naturales. El modelo original fue entrenado por WangLab; este repositorio no aporta información sobre el número de tokens, la composición del dataset ni si se empleó RLHF/DPO (conceptos, por otra parte, propios de modelos de lenguaje y no aplicables aquí).

La conversión a MLX no implica reentrenamiento: los pesos se transforman de su formato original al formato safetensors float32 manteniendo los nombres y valores de los parámetros. La innovación técnica de este repositorio es, por tanto, la portabilidad a Apple Silicon mediante MLX, junto con la inclusión de cinco checkpoints especializados que permiten seleccionar el más adecuado según la modalidad (CT, MRI, ecografía) y el tipo de estructura a segmentar. La propagación de máscaras (`propagation="both"`) permite extender una segmentación inicial a lo largo de un volumen, lo que es clave en imagen médica 3D.

## Capacidades

- Segmentación de imágenes médicas 3D (CT, MRI, ecografía) a partir de prompts de caja o punto.
- Propagación de máscaras a lo largo de volúmenes y secuencias de frames (`propagation` bidireccional).
- Cinco checkpoints especializados: general, versión 2411, lesiones de CT, lesiones hepáticas en MRI y corazón en ecografía.
- Ejecución en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA.
- Entrada de volúmenes en formato NIfTI (`.nii.gz`) y selección de frame concreto (`frame_index`).
- Salida de máscaras de segmentación en un directorio de salida configurable.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Segmentación de lesiones en CT: usando el checkpoint `MedSAM2_CTLesion`, un radiólogo o investigador puede delimitar lesiones en un volumen CT proporcionando una caja alrededor de la lesión en un slice y propagando la máscara al resto del volumen.
- Segmentación hepática en MRI: el checkpoint `MedSAM2_MRI_LiverLesion` permite aislar el hígado y lesiones hepáticas en estudios de resonancia, útil en investigación sobre cuantificación de volumen hepático.
- Análisis cardíaco en ecografía: `MedSAM2_US_Heart` permite segmentar el corazón en secuencias de ecocardiografía, facilitando estudios de función cardíaca en investigación.
- Investigación en imagen médica: el checkpoint general `MedSAM2_latest` sirve como base para experimentos de segmentación prompt-based en distintas modalidades, sin necesidad de reentrenar.
- Prototipado en portátiles Apple: investigadores que trabajan en un MacBook o Mac Studio pueden ejecutar el modelo localmente, sin depender de infraestructura GPU en la nube, gracias a la conversión MLX.
- Docencia y formación: el modelo permite demostrar técnicas de segmentación asistida por prompts en entornos educativos con hardware asequible.
- Preprocesado de datasets: generar máscaras automáticas o semiautomáticas para pipelines de investigación que requieran segmentaciones iniciales que luego se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (Dice, IoU, etc.) para estos checkpoints ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0,8 GB, por lo que la inferencia en float32 requiere del orden de 1-2 GB de memoria unificada, dependiendo del tamaño del volumen y del frame procesado.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte para GPUs NVIDIA en este repositorio.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada suficiente (8 GB en adelante es plausible, aunque no se especifica oficialmente).
- Opciones de despliegue: paquete `medsam2-mlx` (>=0.5.1) instalable con `uv pip install`, ejecución vía API Python (`from medsam2_mlx import run`) o CLI (`medmlx run medsam2`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/medsam2-mlx | no disponible | no aplica | CT, MRI, US (3D) | CC-BY-SA-4.0 | Hugging Face (MLX) |
| wanglab/MedSAM2 (original) | no disponible | no aplica | CT, MRI, US (3D) | CC-BY-SA-4.0 (investigación) | Hugging Face (PyTorch) |
| SAM 2.1 (Meta) | no disponible | no aplica | Imagen/vídeo natural | Apache 2.0 (según versión) | Repositorio Meta |
| nnU-Net | no disponible | no aplica | Imagen médica 3D | Apache 2.0 | GitHub |

La comparación principal es con el MedSAM2 original de WangLab: mismos pesos, distinto framework (MLX frente a PyTorch). Frente a nnU-Net, MedSAM2 es prompt-based (requiere una caja o punto inicial) mientras que nnU-Net entrena modelos específicos por tarea sin prompts; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "research and education. Not validated for clinical use".
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir igual, pero el modelo original también restringe a investigación y educación; conviene revisar ambas condiciones antes de un uso comercial.
- Requiere prompts: no es un modelo de segmentación automática sin intervención; necesita una caja o punto inicial en un slice.
- Dependencia de Apple Silicon: la conversión MLX no funciona en GPUs NVIDIA ni en CPU convencional sin adaptación.
- Riesgo de errores de segmentación en estructuras pequeñas, bordes o modalidades no representadas en el fine-tuning.
- Posibles sesgos derivados de los datos de entrenamiento del modelo original (población, equipos, protocolos de adquisición), no documentados en esta ficha.
- Sin métricas publicadas en este repositorio: no se puede evaluar la calidad de la conversión frente al original sin pruebas propias.
- Idiomas no aplicables, pero la documentación y la interfaz están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-mlx
- Modelo base: https://huggingface.co/wanglab/MedSAM2
- Repositorio original MedSAM2: https://github.com/bowang-lab/MedSAM2
- Paper MedSAM2: https://arxiv.org/abs/2504.03600
- Repositorio medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- Página del modelo MedMLX: https://medmlx.org/models/medsam2-mlx/
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Checkpoint CT lesion: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Licencia: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/LICENSE_CC_BY_SA_4.0.txt
- NOTICE: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/NOTICE
