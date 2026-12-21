# MedMLX/medsam2-mlx

## Resumen

MedMLX/medsam2-mlx es un paquete de cinco checkpoints de MedSAM2 convertidos al framework MLX de Apple para su ejecución en Apple Silicon. MedSAM2 es un modelo de segmentación promptable de imágenes médicas en 3D y vídeo desarrollado por Jun Ma, Bo Wang y colaboradores (WangLab), publicado en arXiv:2504.03600. La conversión no implica reentrenamiento: se preservan nombres de parámetros, formas y valores del modelo original wanglab/MedSAM2.

El paquete incluye los checkpoints `MedSAM2_latest`, `MedSAM2_2411`, `MedSAM2_CTLesion`, `MedSAM2_MRI_LiverLesion` y `MedSAM2_US_Heart`, todos en formato safetensors float32 y compatibles con el grafo `sam2.1_hiera_t512` de la librería `medsam2-mlx`. El repositorio ocupa 0,8 GB y está orientado a investigación y educación, no a uso clínico validado.

Su relevancia radica en permitir segmentación médica promptable (con cajas o puntos) en hardware de consumo Apple Silicon sin depender de GPUs NVIDIA ni de servicios en la nube, facilitando prototipado e investigación en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM2.1 Hiera Tiny (grafo `sam2.1_hiera_t512`), segmentación promptable con propagación temporal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

MedSAM2 se basa en la arquitectura SAM2 (Segment Anything Model 2) aplicada al dominio médico. El grafo utilizado es `sam2.1_hiera_t512`, correspondiente a la variante Hiera Tiny con resolución de entrada de 512 píxeles. El modelo realiza segmentación promptable: recibe una imagen (o volumen) y una indicación del objetivo (por ejemplo, una caja delimitadora en una rodaja), y propaga la máscara a rodajas adyacentes o fotogramas consecutivos.

Los pesos incluidos son conversiones directas de wanglab/MedSAM2 (revisión `e4a6f35edd7e091619cbc0750f462f1574e23955`) sin reentrenamiento. Los detalles de entrenamiento, composición del dataset y método de ajuste pertenecen al trabajo original de WangLab y no se reproducen en esta ficha; consúltese el paper arXiv:2504.03600. La innovación principal del paquete es el port a MLX para Apple Silicon, con la misma semántica de pesos que el modelo original.

## Capacidades

- Segmentación promptable de imágenes médicas 2D y volúmenes 3D (CT, MRI, ecografía) a partir de cajas o puntos.
- Propagación de máscaras entre rodajas adyacentes o fotogramas (`propagation="both"` en la API de `medsam2-mlx`).
- Checkpoints especializados: lesiones en CT (`MedSAM2_CTLesion`), lesiones hepáticas en MRI (`MedSAM2_MRI_LiverLesion`) y corazón en ecografía (`MedSAM2_US_Heart`), además de los checkpoints generales `MedSAM2_latest` y `MedSAM2_2411`.
- Procesamiento local en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA.
- Entrada en formatos de imagen médica como NIfTI (`.nii.gz`) según el ejemplo de la model card.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Segmentación de lesiones en CT: usar `MedSAM2_CTLesion` con una caja sobre la lesión en una rodaja central y propagar la máscara a las rodajas adyacentes para obtener una segmentación volumétrica preliminar.
- Delineación de lesiones hepáticas en MRI: emplear `MedSAM2_MRI_LiverLesion` para generar máscaras iniciales que un radiólogo revisa y corrige, acelerando flujos de anotación.
- Segmentación cardíaca en ecografía: aplicar `MedSAM2_US_Heart` para delimitar estructuras cardíacas en vídeo ecográfico y calcular métricas preliminares.
- Anotación asistida en investigación: generar máscaras candidatas sobre datasets propios y revisarlas manualmente, reduciendo el tiempo de etiquetado en estudios de imagen médica.
- Prototipado en portátiles Apple Silicon: desarrollar y validar pipelines de segmentación médica en un Mac con MLX, sin infraestructura GPU, antes de escalar a producción.
- Educación y docencia: demostrar conceptos de segmentación promptable y propagación temporal en asignaturas de imagen médica con ejecución local.
- Preprocesado para pipelines de análisis: obtener regiones de interés (ROI) segmentadas que alimenten etapas posteriores de cuantificación o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio completo ocupa 0,8 GB; cada checkpoint en float32 es sustancialmente menor, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon de gama consumer.
- Opciones de despliegue: librería `medsam2-mlx` (>=0.6.0) sobre MLX; descarga de pesos con `huggingface-hub` (`hf download`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/medsam2-mlx | Segmentación médica promptable (SAM2.1 Hiera Tiny) en MLX | no disponible | imagen/volumen, resolución 512 | CC-BY-SA-4.0 | Hugging Face, Apple Silicon |
| wanglab/MedSAM2 | Segmentación médica promptable (original) | no disponible | imagen/volumen | investigación y educación (según model card original) | Hugging Face, PyTorch |
| SAM 2.1 (Meta) | Segmentación promptable general (imagen y vídeo) | no disponible | imagen/vídeo | licencia de Meta (no verificada aquí) | Repositorio oficial de Meta |

La diferencia clave de medsam2-mlx frente a wanglab/MedSAM2 es el runtime (MLX en Apple Silicon frente a PyTorch) y el empaquetado de cinco checkpoints especializados; los pesos son idénticos. Frente a SAM 2.1 general, MedSAM2 está ajustado al dominio médico.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que es para investigación y educación.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir-igual, pero la model card original restringe a investigación y educación; revisar compatibilidad antes de uso en producción.
- Riesgo de segmentaciones incorrectas en casos fuera de dominio o con prompts mal colocados; requiere revisión humana.
- No es un modelo de lenguaje: carece de capacidades de texto, razonamiento simbólico o tool calling.
- Dependencia de Apple Silicon y MLX: no ejecutable en GPU NVIDIA sin port adicional.
- Idiomas y sesgos: no disponibles en la información proporcionada.
- Los checkpoints especializados están limitados a las modalidades indicadas (CT, MRI hepática, ecografía cardíaca); el rendimiento fuera de esas modalidades no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/medsam2-mlx
- Modelo base: https://huggingface.co/wanglab/MedSAM2
- Repositorio original: https://github.com/bowang-lab/MedSAM2
- Paper MedSAM2: https://arxiv.org/abs/2504.03600
- Repositorio MedMLX: https://github.com/MedMLX/medsam2-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/medsam2-mlx/
- Guía de inicio: https://medmlx.org/get-started/
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Checkpoint CT específico: https://huggingface.co/MedMLX/medsam2-ct-lesion-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/medsam2-mlx/tree/main
