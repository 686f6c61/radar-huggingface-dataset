# MedMLX/vista3d-ct-mlx

## Resumen

MedMLX/vista3d-ct-mlx es un repositorio de pesos del modelo VISTA-3D (NV-Segment-CT) de NVIDIA, reempaquetado por MedMLX para su ejecución nativa con MLX sobre Apple Silicon. VISTA-3D es un modelo fundacional de segmentación de imagen médica 3D desarrollado por Yufan He y coautores en NVIDIA, presentado en CVPR 2025 (arXiv:2406.05285). Resuelve la segmentación automática de volumen completo en tomografías computarizadas (CT): recibe un volumen CT en formato NIfTI y devuelve una máscara de segmentación anatómica con múltiples clases.

El repositorio no entrena ni modifica el modelo: redistribuye los pesos originales de `nvidia/NV-Segment-CT` en un formato compatible con MLX, la librería de Apple para cómputo en Metal. Está orientado a investigación y educación en imagen médica sobre hardware Apple Silicon (Metal, Python 3.13), con un tamaño de repositorio de 0,9 GB. Su relevancia actual radica en permitir inferencia de un modelo fundacional médico 3D en equipos locales de Apple sin depender de CUDA ni de infraestructura cloud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de segmentación 3D; detalles en arXiv:2406.05285) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiquetas de clases) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | Pesos nativos MLX (repositorio de 0,9 GB) |

## Arquitectura y entrenamiento

VISTA-3D es un modelo fundacional unificado de segmentación para imagen médica 3D, desarrollado por NVIDIA y publicado en CVPR 2025. La información disponible en esta ficha no detalla la arquitectura interna (backbone, mecanismo de prompts, etc.); esos detalles deben consultarse en el paper original arXiv:2406.05285 y en el repositorio NVIDIA-Medtech/NV-Segment-CTMR.

El repositorio MedMLX/vista3d-ct-mlx es una conversión de los pesos originales de `nvidia/NV-Segment-CT` (revisión fijada `afb51518689f71e6abb367ee6301b2cd0225c66a`) para ejecución con MLX en Apple Silicon. No se ha realizado fine-tuning adicional por parte de MedMLX: el modelo base declarado es `nvidia/NV-Segment-CT` y la relación es de conversión de formato, no de entrenamiento nuevo. El repositorio incluye la librería `mlx-segment-ct` (versión >= 0.5.0) y un CLI/MCP server de MedMLX para su uso.

## Capacidades

- Segmentación automática de volumen completo en CT 3D a partir de ficheros NIfTI.
- Segmentación de múltiples clases anatómicas sin prompts (por defecto segmenta todas las clases).
- Selección de clases específicas mediante el parámetro `classes` (por ejemplo, `classes="liver, spleen"`).
- Entrada 3D CT en formato NIfTI (`.nii.gz`) y salida de máscara de segmentación anatómica.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con CLI de MedMLX y servidor MCP.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Investigación en segmentación médica: uso del modelo como baseline o componente en estudios de segmentación 3D de CT, aprovechando que es un modelo fundacional con pesos abiertos y paper publicado.
- Prototipado en equipos Apple Silicon: desarrollo y validación de pipelines de imagen médica en Mac con Metal, sin necesidad de GPU NVIDIA ni CUDA.
- Educación y docencia: demostración de segmentación automática de volumen completo en cursos de imagen médica o visión por computador.
- Preprocesado en pipelines de investigación: generación de máscaras anatómicas para alimentar análisis posteriores (volumetría, segmentación de órganos, etc.) en entornos locales.
- Evaluación comparativa de modelos fundacionales: comparar VISTA-3D frente a otros métodos de segmentación 3D sobre datasets propios en un entorno MLX.
- Integración en flujos MCP: uso del servidor MCP de MedMLX para incorporar la segmentación como herramienta en asistentes o agentes locales de investigación.
- Selección de órganos concretos: extracción de máscaras de clases específicas (hígado, bazo, etc.) mediante el parámetro `classes` para tareas de segmentación dirigida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Metal (Mac con chip M-series). No está diseñado para CUDA.
- VRAM/unified memory estimada: no disponible en la información proporcionada; el repositorio de pesos ocupa 0,9 GB, pero el consumo de memoria en inferencia depende del volumen CT de entrada y no se especifica.
- GPU recomendadas: Apple Silicon (M-series). No se indican modelos concretos ni requisitos mínimos de memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no aplica; esta conversión es específica de MLX/Apple Silicon.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run mlx-segment-ct ...`), paquete `mlx-segment-ct>=0.5.0`, servidor MCP de MedMLX. Requiere Python 3.13.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| MedMLX/vista3d-ct-mlx | Segmentación CT 3D (MLX) | NVIDIA Open Model License | Hugging Face, MLX | Conversión de NV-Segment-CT para Apple Silicon |
| nvidia/NV-Segment-CT | Segmentación CT 3D (original) | NVIDIA Open Model License | Hugging Face, NVIDIA | Modelo base original; pesos y método de NVIDIA |
| Otros modelos de segmentación 3D | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación.
- Licencia NVIDIA Open Model License: revisar los términos antes de cualquier uso comercial; el repositorio declara `license: other` con `license_name: nvidia-open-model`.
- Solo inglés en las etiquetas de clases; no es un modelo multilingüe.
- Es una conversión de formato, no un modelo nuevo: cualquier limitación del modelo original NV-Segment-CT aplica igualmente.
- Requiere hardware Apple Silicon con Metal y Python 3.13; no funciona en CUDA ni en CPU genérica según la información disponible.
- Riesgo de errores de segmentación en casos fuera de la distribución de entrenamiento del modelo original; no se documentan métricas de fiabilidad en esta ficha.
- El repositorio tiene pocas descargas (61) y likes (1), lo que indica adopción limitada y menor validación comunitaria.
- Los pesos se descargan en una revisión fijada; verificar la integridad y la revisión al reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/vista3d-ct-mlx
- Página del modelo MedMLX: https://medmlx.org/models/mlx-segment-ct/
- GitHub MedMLX: https://github.com/MedMLX/mlx-segment-ct
- GitHub MedMLX (CLI/MCP): https://github.com/MedMLX/medmlx
- Paper original VISTA-3D: https://arxiv.org/abs/2406.05285
- Repositorio original NVIDIA: https://github.com/NVIDIA-Medtech/NV-Segment-CTMR
- Pesos originales: https://huggingface.co/nvidia/NV-Segment-CT
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/vista3d-ct-mlx/blob/main/NOTICE
