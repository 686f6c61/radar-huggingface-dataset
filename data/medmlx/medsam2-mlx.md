# MedMLX/medsam2-mlx

## Resumen

MedSAM2 es un modelo de segmentación de imágenes médicas en 3D y vídeo desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), publicado en arXiv:2504.03600. Este repositorio, MedMLX/medsam2-mlx, no es un modelo nuevo: es un reempaquetado de los pesos oficiales de wanglab/MedSAM2 en formato safetensors float32 compatible con MLX (el framework de aprendizaje automático de Apple), sin reentrenamiento y preservando nombres, formas y valores originales.

El paquete incluye cinco checkpoints (`MedSAM2_latest`, `MedSAM2_2411`, `MedSAM2_CTLesion`, `MedSAM2_MRI_LiverLesion`, `MedSAM2_US_Heart`) para el grafo `sam2.1_hiera_t512` de la librería `medsam2-mlx`, orientados a segmentación guiada por prompt (cajas en coordenadas de píxel) con propagación entre cortes o fotogramas. Es relevante para investigadores que trabajan en imagen médica sobre portátiles y equipos con Apple Silicon, ya que permite ejecutar localmente un modelo de segmentación 3D sin depender de GPU NVIDIA ni de servidores en la nube. El repo ocupa 0,8 GB en total, correspondiente a los cinco safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (transformer de segmentación con memoria temporal), variante `sam2.1_hiera_t512` |
| Parametros totales | no disponible (no se indica en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 safetensors |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

MedSAM2 se basa en la familia SAM 2 (Segment Anything Model 2), adaptada a imagen médica 3D (volúmenes de TC y RM) y vídeo. El grafo usado en esta conversión es `sam2.1_hiera_t512`: SAM 2.1 con backbone Hiera-t y resolución de entrada de 512 píxeles. El modelo acepta prompts geométricos (cajas delimitadoras en píxeles) y produce máscaras de segmentación, con propagación hacia cortes o fotogramas adyacentes (`propagation="both"` en el ejemplo de la model card).

Este repositorio no aporta entrenamiento propio: es una conversión directa desde `wanglab/MedSAM2`, revisión `e4a6f35edd7e091619cbc0750f462f1574e23955`, sin reentrenamiento, conservando nombres, formas y valores de parámetros. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) corresponden a la model card original de WangLab y al paper arXiv:2504.03600, y no se detallan en la información proporcionada.

## Capacidades

- Segmentación de imágenes médicas en 3D (volúmenes de TC y RM) y en vídeo, guiada por caja delimitadora en píxeles (`box_xyxy_pixels`).
- Propagación de máscaras entre cortes o fotogramas en ambas direcciones (`propagation="both"`).
- Selección de fotograma o corte concreto (`frame_index`) y salida de resultados a un directorio de salida.
- Cinco checkpoints especializados: general (`MedSAM2_latest`), versión `MedSAM2_2411`, lesiones en TC (`MedSAM2_CTLesion`), lesiones hepáticas en RM (`MedSAM2_MRI_LiverLesion`) y corazón en ecografía (`MedSAM2_US_Heart`).
- Ejecución local en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso textual: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no aplicable; no procesa texto.

## Casos de uso

- Investigación en segmentación de lesiones en TC: cargar un volumen `ct.nii.gz`, pasar una caja alrededor de la lesión en un corte (`frame_index=40`) y propagar las máscaras hacia arriba y abajo; adecuado para estudios de reproducibilidad con validación sobre datasets de referencia, sin GPU dedicada.
- Segmentación de lesiones hepáticas en RM: usar el checkpoint `MedSAM2_MRI_LiverLesion` con cajas anotadas por un radiólogo en un corte y propagar el contorno, acelerando tareas de anotación en investigación retrospectiva.
- Segmentación cardíaca en ecografía: aplicar `MedSAM2_US_Heart` para delimitar estructuras cardíacas en secuencias ecográficas, con propagación temporal a lo largo de los fotogramas; útil en docencia y prototipos en portátiles Apple Silicon.
- Anotación asistida en proyectos de datos médicos: el usuario dibuja una única caja por lesión o estructura y el modelo genera máscaras en el resto de cortes, reduciendo el coste de etiquetado manual.
- Prototipado de pipelines de imagen médica offline: corre directamente en un Mac sin acceso a servidores, lo que permite experimentar con volúmenes reales bajo cumplimiento de privacidad local (los datos no salen del equipo).
- Docencia y educación en radiología computacional: los cinco checkpoints cubren tres modalidades (TC, RM, ecografía), lo que facilita demostrar segmentación guiada por prompt en distintos tipos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio no incluye métricas propias; los resultados de MedSAM2 se encontrarían en el paper original (arXiv:2504.03600), no aportado en la información proporcionada.

## Requisitos de hardware

- VRAM/unified memory: no disponible de forma explícita; el repositorio completo pesa 0,8 GB en safetensors float32, por lo que cada checkpoint individual debe ocupar bastante menos y un Mac con 16 GB de memoria unificada debería ser suficiente para inferencia, si bien no se da una cifra oficial.
- GPU recomendadas: Apple Silicon (requisito del framework MLX); no aplicable a GPU NVIDIA en esta distribución concreta.
- Consumer GPU: orientado a Apple Silicon (Mac); no se mencionan GPUs NVIDIA ni CUDA en la información disponible.
- Opciones de despliegue: librería `medsam2-mlx>=0.7.0` sobre MLX, instalación con `uv`; descarga con `huggingface-hub` (`hf download`); también existe `MedMLX/medsam2-ct-lesion-mlx` para descarga automática del checkpoint de TC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Parámetros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedMLX/medsam2-mlx | SAM 2.1 Hiera-t 512, conversión MLX | no disponible | CC-BY-SA-4.0 | Hugging Face, Apple Silicon | 5 checkpoints, sin reentrenamiento |
| wanglab/MedSAM2 | SAM 2.1 oficial, PyTorch | no disponible | CC-BY-SA-4.0 (uso investigación y educación) | Hugging Face | Modelo original; requiere PyTorch |
| MedMLX/medsam2-ct-lesion-mlx | subtipo de MedSAM2 | no disponible | no disponible en la información | Hugging Face | Solo checkpoint de lesiones en TC |
| SAM 2 (Meta) | SAM 2 generalista, sin adaptación médica | no disponible | Apache-2.0 (según conocimiento general; no aportado aquí) | Hugging Face | Comparativa no evaluada en la información disponible |

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use".
- Licencia CC-BY-SA-4.0 con restricciones de atribución (NOTICE y cita obligatoria) y cláusula share-alike; cualquier redistribución debe mantener la misma licencia.
- La model card original especifica uso exclusivo de investigación y educación, lo que limita el uso comercial del modelo original.
- Requiere un prompt de caja en píxeles alrededor del objetivo en un corte; la calidad de la segmentación depende de la precisión de esa caja.
- Dependencia de Apple Silicon y MLX: no es ejecutable en GPU NVIDIA ni en un pipeline estándar de PyTorch sin usar el repositorio original.
- Al ser una conversión sin reentrenamiento, mantiene los sesgos y limitaciones del modelo original (no detallados en la información disponible).
- No procesa texto, por lo que "idioma" no aplica; cualquier capacidad conversacional o de razonamiento textual queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-mlx
- Modelo base original: https://huggingface.co/wanglab/MedSAM2
- Repositorio oficial MedSAM2: https://github.com/bowang-lab/MedSAM2
- Paper original (arXiv): https://arxiv.org/abs/2504.03600
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- Guía de inicio en MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX/medsam2-mlx: https://github.com/MedMLX/medsam2-mlx
- Ficheros del repo: https://huggingface.co/MedMLX/medsam2-mlx/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Checkpoint de lesiones en TC: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Licencia: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/LICENSE_CC_BY_SA_4.0.txt
- NOTICE: https://huggingface.co/MedMLX/medsam2-mlx/blob/main/NOTICE
