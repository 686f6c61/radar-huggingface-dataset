# MedMLX/vista3d-ct-mlx

## Resumen

MedMLX/vista3d-ct-mlx es un repositorio de inferencia en formato MLX nativo para Apple Silicon que empaqueta los pesos del modelo VISTA-3D (NV-Segment-CT) de NVIDIA, un modelo fundacional de segmentación de imágenes médicas en 3D. El trabajo original corresponde a Yufan He y coautores en NVIDIA, publicado en CVPR 2025 (arXiv:2406.05285), y este repositorio lo adapta para su ejecución local en chips Apple Silicon mediante Metal y la librería MLX, sin necesidad de GPU NVIDIA ni de servicios en la nube.

El modelo resuelve la segmentación automática de volúmenes completos de tomografía computarizada (CT) en formato NIfTI, produciendo máscaras anatómicas de múltiples órganos y estructuras. VISTA-3D es un modelo unificado que combina segmentación automática de clases predefinidas con segmentación interactiva guiada por prompts, lo que lo convierte en una herramienta versátil para investigación en imagen médica. Su relevancia actual radica en que permite ejecutar un modelo fundacional médico de gran tamaño de forma local y privada en hardware de consumo Apple, un escenario históricamente limitado a estaciones de trabajo con GPUs dedicadas.

El repositorio ocupa 0,9 GB, está etiquetado como `image-segmentation`, usa la librería `mlx` y se distribuye bajo la licencia NVIDIA Open Model License. La model card indica explícitamente que es para investigación y educación, y que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo fundacional de segmentación 3D (VISTA-3D / NV-Segment-CT) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de visión 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model`) |
| Formato de pesos | Pesos MLX nativos (repositorio de 0,9 GB); entrada en NIfTI (`.nii.gz`) |
| Libreria | mlx |
| Modelo base | nvidia/NV-Segment-CT |
| Tamano del repositorio | 0,9 GB |
| Pipeline | image-segmentation |
| Hardware objetivo | Apple Silicon (Metal) |
| Python | 3.13 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento; remite al repositorio original de NVIDIA (`NVIDIA-Medtech/NV-Segment-CTMR`) y al paper arXiv:2406.05285. Según la información disponible, VISTA-3D es un modelo fundacional unificado para segmentación de imagen médica 3D, entrenado por NVIDIA, que soporta tanto segmentación automática de clases como segmentación interactiva mediante prompts. No se proporcionan en la información disponible datos sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO.

La innovación de este repositorio concreto no está en el modelo sino en el empaquetado: adapta los pesos liberados por NVIDIA a MLX nativo para Apple Silicon, permitiendo inferencia local en Metal. La model card indica que los pesos se descargan en la primera ejecución en una revisión fijada, y que sin prompts el modelo segmenta todas las clases, mientras que se pueden seleccionar clases concretas (por ejemplo `classes="liver, spleen"`).

## Capacidades

- Segmentación automática de volúmenes completos de CT en 3D a partir de archivos NIfTI (`.nii.gz`).
- Segmentación de múltiples clases anatómicas; por defecto segmenta todas las clases disponibles.
- Selección de clases específicas mediante el parámetro `classes` (por ejemplo, hígado o bazo).
- Segmentación interactiva guiada por prompts (según la descripción del modelo original VISTA-3D).
- Salida de máscaras de segmentación anatómica en 3D.
- Ejecución local en Apple Silicon mediante MLX y Metal, con privacidad de datos al no requerir envío a la nube.
- Integración mediante CLI de MedMLX y servidor MCP.
- Uso como librería Python (`from mlx_segment_ct import run`).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto generativo; es un modelo de visión/segmentación, no un LLM.

## Casos de uso

- Segmentación de órganos en investigación radiológica: el modelo procesa volúmenes CT completos en NIfTI y genera máscaras anatómicas, adecuado para estudios retrospectivos y análisis poblacionales donde se necesita automatizar la delineación de estructuras sin infraestructura de GPU dedicada.
- Prototipado en equipos con Mac: investigadores que desarrollan pipelines de imagen médica pueden ejecutar la segmentación localmente en un Mac con Apple Silicon, evitando configurar entornos CUDA y facilitando la reproducibilidad.
- Privacidad de datos clínicos en fase de investigación: al ejecutarse en local con MLX, los volúmenes CT no salen del dispositivo, lo que resulta adecuado para conjuntos de datos sensibles en entornos de investigación con requisitos de confidencialidad.
- Selección dirigida de estructuras: mediante el parámetro `classes` (por ejemplo `liver, spleen`), se pueden segmentar solo los órganos de interés, reduciendo el coste computacional y simplificando la salida para tareas concretas de análisis.
- Integración en flujos automatizados con MCP: el servidor MCP de MedMLX permite conectar el modelo a agentes o herramientas que orquesten tareas de procesamiento de imagen, útil para pipelines de investigación reproducibles.
- Educación y docencia en imagen médica: al ser un modelo de código y pesos abiertos para investigación, sirve para demostrar conceptos de segmentación 3D y modelos fundacionales en cursos y talleres, con la advertencia de que no está validado clínicamente.
- Evaluación comparativa de métodos de segmentación: el modelo puede usarse como referencia o baseline en estudios que comparen algoritmos de segmentación de CT en 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas (Dice, Hausdorff, etc.) ni comparativas numéricas; cualquier dato de rendimiento habría que consultarlo en el paper original arXiv:2406.05285, que no se incluye en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (la model card especifica "Apple Silicon · Metal · Python 3.13").
- VRAM/tamaño de pesos: el repositorio ocupa 0,9 GB, por lo que el modelo es manejable en memoria unificada de equipos Apple Silicon; no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: no se indican modelos concretos; el requisito es un chip Apple Silicon con soporte Metal. No se menciona compatibilidad con GPU NVIDIA, AMD u otras.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con GPUs de consumo de otras plataformas.
- Opciones de despliegue: CLI de MedMLX (`medmlx run mlx-segment-ct ...`), servidor MCP de MedMLX, paquete Python `mlx-segment-ct>=0.5.0`, y descarga manual de pesos con `huggingface-hub` (`hf download MedMLX/vista3d-ct-mlx --revision ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/vista3d-ct-mlx | Segmentación CT 3D (MLX, Apple Silicon) | No disponible | No aplica (visión 3D) | NVIDIA Open Model License | Hugging Face, repo 0,9 GB |
| nvidia/NV-Segment-CT (modelo base) | Segmentación CT 3D (original) | No disponible | No aplica (visión 3D) | NVIDIA Open Model License | Hugging Face (pesos originales) |
| Otros modelos de segmentación médica 3D | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo base original de NVIDIA, del que este repositorio es un repackaging para MLX. No se dispone en la información proporcionada de datos sobre alternativas comparables (por ejemplo, otros modelos fundacionales de segmentación médica 3D) ni de sus métricas, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y educación; la model card indica explícitamente "Not validated for clinical use" (no validado para uso clínico).
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial; el repositorio la etiqueta como `license: other` con nombre `nvidia-open-model`.
- El modelo está orientado a CT en 3D; no se indica soporte para otras modalidades de imagen (RM, rayos X, etc.) ni para texto generativo.
- Idioma declarado: inglés; no se indica soporte multilingüe.
- No se dispone de información sobre sesgos, tasas de alucinación (en el sentido de falsos positivos/negativos en segmentación) ni métricas de robustez en la información proporcionada.
- La inferencia está limitada a Apple Silicon con MLX; no se indica compatibilidad con otras plataformas de hardware.
- Los pesos se descargan en una revisión fijada; conviene verificar la revisión para reproducibilidad.
- Al ser un repackaging de pesos de terceros, la responsabilidad sobre el método y los pesos recae en el modelo original de NVIDIA; se recomienda citar el paper original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Página del modelo MedMLX: https://medmlx.org/models/mlx-segment-ct/
- GitHub de MedMLX Segment-CT: https://github.com/MedMLX/mlx-segment-ct
- Documentación de ejecución: https://github.com/MedMLX/mlx-segment-ct/blob/main/README.md#run
- Paper MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Paper original VISTA-3D (arXiv): https://arxiv.org/abs/2406.05285
- Repositorio original NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Pesos originales NVIDIA: https://huggingface.co/nvidia/NV-Segment-CT/tree/afb51518689f71e6abb367ee6301b2cd0225c66a
- Licencia: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
- Repositorio MedMLX (CLI y MCP): https://github.com/MedMLX/medmlx
- DOI de la publicación CVPR: https://doi.org/10.1109/CVPR52734.2025.01943
