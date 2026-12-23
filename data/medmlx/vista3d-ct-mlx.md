# MedMLX/vista3d-ct-mlx

## Resumen

MedMLX/vista3d-ct-mlx es un repositorio de pesos del modelo VISTA-3D (NV-Segment-CT) de NVIDIA, reempaquetado por MedMLX para su ejecución nativa con MLX sobre Apple Silicon. No es un modelo nuevo: se trata de una conversión de los pesos originales de NVIDIA (nvidia/NV-Segment-CT) a un formato compatible con el framework MLX de Apple, orientada a la segmentación automática de volúmenes CT 3D completos en equipos con chip de Apple.

El modelo resuelve la segmentación anatómica de imágenes médicas 3D: dado un volumen CT en formato NIfTI, produce máscaras de segmentación de estructuras anatómicas (órganos y clases predefinidas). VISTA-3D es un modelo fundacional de segmentación para imagen médica 3D presentado en CVPR 2025 por investigadores de NVIDIA, con capacidad de segmentar múltiples clases de forma unificada y de aceptar indicaciones (prompts) para seleccionar clases concretas.

Su relevancia actual radica en que permite ejecutar inferencia de imagen médica 3D localmente en Apple Silicon sin GPU NVIDIA, mediante MLX y Metal, lo que facilita prototipado e investigación en equipos de sobremesa y portátiles Mac. El repositorio ocupa 0,9 GB y declara explícitamente que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de segmentación 3D; arquitectura detallada en el paper arXiv:2406.05285) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | nvidia-open-model (NVIDIA Open Model License) |
| Formato de pesos | pesos para MLX (librería mlx); tamaño del repo 0,9 GB |
| Pipeline | image-segmentation |
| Entrada | volumen CT 3D en NIfTI (.nii.gz) |
| Salida | máscara de segmentación anatómica |
| Modelo base | nvidia/NV-Segment-CT |
| Librería | mlx |
| Plataforma | Apple Silicon (Metal), Python 3.13 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; remite al paper original de VISTA-3D (arXiv:2406.05285, CVPR 2025) y al repositorio de NVIDIA (NVIDIA-Medtech/NV-Segment-CTMR) para los detalles de arquitectura, método de entrenamiento y datos. Este repositorio de MedMLX únicamente reempaqueta los pesos liberados por NVIDIA (revisión afb51518689f71e6abb367ee6301b2cd0225c66a) para ejecutarlos con MLX en Apple Silicon.

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). Tampoco se detallan innovaciones técnicas específicas más allá de la naturaleza de modelo fundacional de segmentación 3D y la capacidad de segmentar todas las clases o un subconjunto seleccionado mediante el parámetro `classes`.

## Capacidades

- Segmentación automática de volúmenes CT 3D completos a partir de archivos NIfTI.
- Segmentación de todas las clases por defecto, o de un subconjunto seleccionado pasando `classes="liver, spleen"` (ejemplo de la model card).
- Modelo fundacional de segmentación unificada para imagen médica 3D (VISTA-3D).
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI de MedMLX y con un servidor MCP (`medmlx[segment,mcp]`).
- API Python (`mlx_segment_ct.run`) para integración en pipelines.
- Descarga de pesos fijada a una revisión concreta del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni multilingüismo; el idioma declarado es únicamente inglés.

## Casos de uso

- Investigación en segmentación médica 3D: ejecutar VISTA-3D localmente en un Mac con Apple Silicon para experimentar con segmentación de CT sin depender de GPU NVIDIA, usando la API Python `run(model="mlx-segment-ct", image_path=..., output_dir=...)`.
- Prototipado de pipelines de imagen médica: integrar la segmentación de órganos en scripts de procesamiento por lotes de volúmenes NIfTI, seleccionando clases concretas con el parámetro `classes`.
- Educación y docencia: demostrar segmentación anatómica 3D en un portátil Mac durante clases o talleres, con instalación mediante `uv tool install` y descarga automática de pesos en el primer uso.
- Herramientas de anotación asistida: generar máscaras iniciales de estructuras anatómicas que luego un especialista revise y corrija, acelerando flujos de etiquetado en investigación.
- Integración con asistentes basados en MCP: exponer la segmentación como herramienta en un servidor MCP de MedMLX para que agentes o interfaces conversacionales lancen segmentaciones sobre volúmenes CT.
- Evaluación comparativa de modelos de segmentación: usar los pesos reempaquetados para reproducir resultados de VISTA-3D en entornos Apple y comparar con otras implementaciones.
- Desarrollo de aplicaciones de escritorio en macOS: incorporar segmentación CT on-device en aplicaciones locales aprovechando MLX y Metal, sin enviar datos de imagen a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (Dice, Hausdorff, etc.) ni comparativas numéricas; remite al paper original de VISTA-3D (arXiv:2406.05285) para los resultados del modelo.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (chips Apple M) con Metal; Python 3.13.
- Tamaño de pesos: repositorio de 0,9 GB, por lo que el modelo cabe en la memoria unificada de equipos Apple Silicon de gama media y alta.
- VRAM/memoria unificada estimada: no disponible de forma explícita; el tamaño de los pesos (0,9 GB) sugiere que la inferencia es viable en configuraciones con varios GB de memoria unificada, aunque no se documenta el pico de memoria durante la segmentación de volúmenes 3D.
- GPU recomendadas: no aplica GPU NVIDIA; el modelo está pensado para Apple Silicon. No se indican modelos concretos de chip (M1, M2, M3, M4) ni requisitos mínimos.
- Opciones de despliegue: MLX (librería nativa), paquete `mlx-segment-ct>=0.5.0`, CLI de MedMLX (`medmlx run mlx-segment-ct ...`) y servidor MCP (`medmlx[segment,mcp]`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la model card indica `inference: false` en los metadatos, aunque documenta instrucciones de ejecución; conviene verificar la compatibilidad en la práctica.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/vista3d-ct-mlx | Segmentación CT 3D (VISTA-3D reempaquetado) | Apple Silicon (MLX/Metal) | nvidia-open-model | Hugging Face (MedMLX) |
| nvidia/NV-Segment-CT | Segmentación CT 3D (original) | GPU NVIDIA (framework original) | nvidia-open-model | Hugging Face (NVIDIA) |
| Otras alternativas de segmentación 3D | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de los modelos comparados; la comparativa se limita a plataforma, licencia y disponibilidad. El modelo de este repositorio es funcionalmente equivalente al original de NVIDIA, diferenciándose únicamente en el runtime (MLX frente al framework original).

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente "For research and education. Not validated for clinical use."
- Licencia NVIDIA Open Model License: es necesario revisar los términos completos (archivo LICENSE y NOTICE del repositorio) antes de cualquier uso comercial o redistribución.
- Idioma declarado únicamente inglés; no se documenta soporte multilingüe (poco relevante en segmentación de imagen, pero relevante para etiquetas o documentación).
- Dependencia de Apple Silicon y MLX: no es ejecutable en GPU NVIDIA ni en entornos Linux/Windows estándar sin adaptación.
- Metadatos contradictorios: la model card incluye `inference: false`, lo que puede indicar que la integración con el pipeline de Hugging Face no está soportada aunque la ejecución local con MLX sí esté documentada.
- Pesos fijados a una revisión concreta (cafcdc6e05973bb49f307f1f3d183dee15d3d626); cambios posteriores en el repositorio podrían no estar reflejados en la documentación.
- No se documentan sesgos, tasas de alucinación ni métricas de error del modelo en esta ficha; deben consultarse en el paper original.
- El repositorio es un reempaquetado de terceros (MedMLX) de pesos de NVIDIA; la responsabilidad sobre el modelo y su entrenamiento recae en NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/vista3d-ct-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NV-Segment-CT/tree/afb51518689f71e6abb367ee6301b2cd0225c66a
- Repositorio original NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Paper original VISTA-3D: https://arxiv.org/abs/2406.05285
- DOI del paper (CVPR 2025): https://doi.org/10.1109/CVPR52734.2025.01943
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-segment-ct/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de MedMLX: https://github.com/MedMLX/mlx-segment-ct
- Repositorio medmlx: https://github.com/MedMLX/medmlx
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
