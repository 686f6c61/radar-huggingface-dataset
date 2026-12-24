# lemonweed6312/SCAV

## Resumen

SCAV (Selective Convergence Audio-Visual) es un conjunto de checkpoints preentrenados para localización audio-visual de fuentes sonoras duales, presentado en el artículo *Whence the Voice? Self-supervised Dual-source Audio-Visual Localisation via Selective Convergence* (ECCV 2026) por Han Hu, Dongheng Lin, Yuqi Hou, Haotian Li, Hyung Jin Chang y Jianbo Jiao. El modelo aborda localizar en el espacio visual múltiples fuentes de sonido simultáneas (por ejemplo, dos personas hablando a la vez en un vídeo) sin necesidad de anotaciones manuales de localización durante el entrenamiento.

La propuesta se basa en una arquitectura progresiva de dos etapas: una etapa 1 aprende la localización de la fuente dominante a partir de audio mezclado mediante aprendizaje contrastivo, y una etapa 2 utiliza el prior espacial producido por la etapa 1 para desacoplar características visuales y de audio y revelar la fuente subdominante. El repositorio incluye dos checkpoints, `best-stage1.pth` (arquitectura `FlowAttnHardWayModel`) y `best-stage2.pth` (arquitectura `ASLNet`), con un tamaño total aproximado de 0,8 GB.

Es relevante ahora porque propone una alternativa self-supervised a los métodos supervisados de separación y localización conjunta, con un rendimiento reportado de 43,2 FPS en una única GPU NVIDIA A100 en un solo paso hacia adelante. No obstante, la ficha de Hugging Face no aporta información sobre parámetros totales, licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos etapas: `FlowAttnHardWayModel` (etapa 1) y `ASLNet` (etapa 2) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la unidad de entrada es vídeo/audio) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch `.pth` (`checkpoints/best-stage1.pth`, `checkpoints/best-stage2.pth`) |
| Librería | PyTorch |
| Tamaño del repositorio | 0,8 GB |
| Dataset de entrenamiento | `happy-new-bears/VGGSound-Duet-Mask` |
| Tarea | Localización audio-visual de fuentes sonoras (dual-source) |

## Arquitectura y entrenamiento

SCAV emplea un esquema progresivo de dos etapas. La etapa 1 (`FlowAttnHardWayModel`) aprende la localización de la fuente dominante a partir de audio mezclado usando aprendizaje contrastivo y genera mapas de calor que actúan como prior espacial. La etapa 2 (`ASLNet`) consume ese prior para desacoplar las características visuales y de audio y localizar la fuente subdominante. El método explota el comportamiento de convergencia selectiva observado en modelos contrastivos audio-visuales y no requiere anotaciones manuales de localización durante el entrenamiento.

El entrenamiento es self-supervised y se apoya en el dataset `happy-new-bears/VGGSound-Duet-Mask`, una variante del dataset VGGSound con mezclas duales enmascaradas. No se han publicado en la información disponible detalles sobre el número de tokens, composición completa del dataset, ni sobre fases de RLHF o DPO (no aplicables, en principio, a un modelo de localización). Los dos checkpoints deben usarse conjuntamente, ya que la etapa 2 depende de los mapas de calor de la etapa 1.

## Capacidades

- Localización audio-visual de la fuente sonora dominante a partir de audio mezclado.
- Localización progresiva de dos fuentes sonoras simultáneas en el espacio visual.
- Generación de mapas de calor (heatmaps) del prior espacial en la etapa 1.
- Aprendizaje self-supervised sin anotaciones de localización.
- Inferencia de ambas fuentes en un solo paso hacia adelante.
- Rendimiento reportado de 43,2 FPS en una NVIDIA A100.
- No es un modelo de generación de texto: no ofrece generación de lenguaje, código ni razonamiento textual.
- No se indica soporte de tool calling, agentes ni capacidades multilingües en la información disponible.

## Casos de uso

- Localización de hablantes en vídeos de reuniones: el modelo puede señalar las regiones visuales correspondientes a dos interlocutores que hablan simultáneamente, usando el pipeline de dos etapas sin requerir anotaciones manuales.
- Análisis de vídeos de entrevistas o debates: identificación espacial de quién emite cada sonido en escenas con solapamiento de voz, útil para indexación automática de contenido.
- Sistemas de videoconferencia inteligente: generación de encuadres activos o resaltado de la región del hablante dominante a partir de los heatmaps de la etapa 1.
- Investigación en separación audio-visual: SCAV puede servir como baseline self-supervised para métodos que combinan separación de fuentes y localización espacial.
- Análisis forense o de contenido audiovisual: localización de fuentes sonoras en grabaciones multivoz sin necesidad de etiquetas previas.
- Integración en pipelines de etiquetado automático de vídeo: generación de pseudo-etiquetas espaciales de fuente sonora que alimenten otros modelos supervisados.
- Evaluación comparativa de modelos contrastivos audio-visuales: uso de los checkpoints como referencia en protocolos de benchmarking sobre VGGSound y conjuntos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo explícito en la model card es el rendimiento de inferencia de 43,2 FPS en una NVIDIA A100 en un solo paso hacia adelante.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,8 GB, lo que sugiere que el modelo podría cargarse en GPU consumer, pero no se confirma.
- GPU recomendadas: NVIDIA A100 (el artículo reporta 43,2 FPS en una A100); no se especifican otras GPU.
- Encaje en GPU consumer: no disponible de forma explícita.
- Opciones de despliegue: el repositorio oficial está basado en PyTorch (`torch.load`), con scripts de evaluación; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de localización audio-visual).
- Requisitos de entorno: Python ≥ 3.8, PyTorch ≥ 1.12, NumPy, h5py, OpenCV, scikit-learn, matplotlib, tqdm y FFmpeg; CUDA recomendado.
- Latencia y throughput: 43,2 FPS en A100 (un único forward pass para ambas fuentes).

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El artículo citado (arXiv:2608.05816) podría contener comparativas con métodos supervisados y self-supervised de localización audio-visual, pero esos datos no están en la model card.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCAV | No disponible | No disponible | 43,2 FPS en A100 (reportado) | No disponible | Hugging Face y GitHub oficiales |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no especificada en la model card ni en los metadatos de Hugging Face: no se puede asumir uso comercial sin consultar al autor.
- No se dispone de información sobre sesgos sustanciales del modelo más allá de los heredados del dataset `VGGSound-Duet-Mask`.
- No se han publicado métricas de precisión de localización en la información disponible; no se puede verificar el rendimiento real fuera del dato de FPS.
- El pipeline requiere cargar ambos checkpoints (`best-stage1.pth` y `best-stage2.pth`) de forma coordinada; usar solo la etapa 2 no es funcional según la model card.
- Los checkpoints están acoplados a las definiciones exactas de `FlowAttnHardWayModel` y `ASLNet` del repositorio oficial; desviaciones en la instanciación pueden impedir la carga.
- No aplica a tareas generativas textuales ni multilingües; su ámbito es estrictamente la localización audio-visual.
- No se proporciona información sobre robustez frente a condiciones acústicas adversas, ruido de fondo ni tipos específicos de contenido audiovisual.

## Enlaces

- Hugging Face: https://huggingface.co/lemonweed6312/SCAV
- Repositorio GitHub: https://github.com/happy-new-bears/SCAV
- Página del proyecto: https://happy-new-bears.github.io/scav-project-page/
- Artículo (arXiv): https://arxiv.org/abs/2608.05816
- PDF del artículo: https://happy-new-bears.github.io/scav-project-page/Han_ECCV_2026_CAMERA_READY.pdf
- Dataset: https://huggingface.co/datasets/happy-new-bears/VGGSound-Duet-Mask
