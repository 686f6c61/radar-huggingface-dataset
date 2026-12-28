# fastforks/depth-anything-v2

## Resumen

Depth Anything V2 es un modelo de estimación de profundidad monocular desarrollado por el equipo de Depth Anything (Yang et al., 2024). Toma una única imagen RGB como entrada y produce un mapa de profundidad o profundidad inversa, utilizando un codificador ViT basado en DINOv2 y una cabeza de decodificación DPT. Se entrenó con etiquetas sintéticas y 62 millones de imágenes reales pseudo-etiquetadas, lo que le permite generalizar mejor que sus predecesores en escenas reales no vistas.

La ficha que nos ocupa, `fastforks/depth-anything-v2`, no aloja pesos propios: es una tarjeta de modelo que actúa como índice y verificador de integridad (SHA-256) de los pesos publicados por los autores originales en Hugging Face. Incluye variantes relativas (Small, Base, Large), variantes métricas afinadas para Hypersim (interior) y Virtual KITTI 2 (exterior), así como los checkpoints de destilación Distill-Any-Depth de He et al. (2025).

Es relevante ahora porque consolida en un único punto de entrada múltiples variantes con licencias mixtas (Apache-2.0 para las Small métricas, CC-BY-NC-4.0 para el resto), facilitando la selección según el caso de uso y la verificación de integridad de los pesos descargados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2) como codificador + cabeza DPT |
| Parametros totales | No disponible (variantes Small, Base y Large; cifras exactas no publicadas en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen) |
| Licencia | Mixta: Apache-2.0 en variantes Small métricas (Hypersim y VKITTI); CC-BY-NC-4.0 en el resto |
| Formato de pesos | `.pth` (PyTorch) |
| Entrada | Una imagen RGB |
| Salida | Mapa de profundidad o profundidad inversa (`inverse_depth`, `depth`) |
| Backends | `portable`, `kernels` |
| Pipeline | `depth-estimation` |

## Arquitectura y entrenamiento

Depth Anything V2 emplea un codificador Vision Transformer (ViT) inicializado desde DINOv2, seguido de una cabeza de decodificación DPT (Dense Prediction Transformer) que produce el mapa de profundidad. Existen variantes Small, Base y Large, así como variantes métricas afinadas sobre Hypersim (escenas interiores) y Virtual KITTI 2 (escenas exteriores de conducción).

El entrenamiento combina etiquetas sintéticas de alta precisión con 62 millones de imágenes reales pseudo-etiquetadas, una estrategia que busca reducir la brecha entre datos sintéticos y reales. La ficha también referencia los checkpoints Distill-Any-Depth (He et al., 2025) de la misma red, orientados a destilación.

Un detalle técnico relevante es la gestión de la escala: las variantes relativas producen profundidad sin escala conocida (`scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse`), mientras que las variantes métricas devuelven metros. Algunas variantes métricas requieren el parámetro `intrinsics=K` (matriz `[3,3]` en píxeles de la entrada) para calcular metros correctamente; sin él se asume una focal de 300 px, lo que introduce error en cámaras reales.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Producción de mapas de profundidad relativa (sin escala) y de profundidad métrica (en metros) según la variante.
- Variantes especializadas para interiores (Hypersim) y exteriores de conducción (VKITTI).
- Salida de profundidad inversa (`inverse_depth`) además de profundidad (`depth`).
- Soporte de backends `portable` y `kernels`.
- Verificación de integridad de pesos mediante SHA-256.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio: es exclusivamente un modelo de visión para profundidad.

## Casos de uso

- Reconstrucción 3D a partir de vídeo o fotografías: usar la variante métrica (Hypersim o VKITTI) para obtener distancias en metros y alimentar pipelines de reconstrucción o SLAM.
- Realce de imagen y efecto bokeh: la profundidad relativa de las variantes Small/Base/Large permite segmentar primer plano y fondo para desenfoque selectivo.
- Navegación asistida y robótica: la variante métrica VKITTI, afinada en escenas de conducción, es adecuada para estimar distancias a obstáculos en exteriores.
- Modelado de interiores y realidad aumentada: la variante Hypersim métrica proporciona profundidad en metros para superponer objetos virtuales con oclusión correcta.
- Preprocesado para modelos generativos: los mapas de profundidad sirven como condicionamiento en pipelines de difusión para control de estructura.
- Análisis de escenas en producción audiovisual: estimar profundidad por fotograma para composición, rotoscopia o generación de mapas de disparidad.
- Evaluación de integridad de pesos en entornos regulados: la tarjeta fastforks permite verificar SHA-256 de los pesos descargados antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia orientativa, los ViT Small/Base/Large con cabeza DPT suelen requerir entre 1 y 4 GB en FP16 para inferencia por imagen, pero esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible. El modelo está etiquetado con `cuda` y `pytorch`, por lo que se espera soporte en GPU NVIDIA.
- Cabida en GPU de consumo: no confirmado en la información disponible; por el tamaño típico de ViT Small/Base, es probable en GPUs de consumo, pero no se aporta dato verificado.
- Opciones de despliegue: backends `portable` y `kernels` del proyecto fastforks; código original en el repositorio Depth-Anything-V2. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de profundidad).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Depth Anything V2 (este) | Profundidad monocular ViT+DPT | Mixta (Apache-2.0 / CC-BY-NC-4.0) | Pesos en HF de depth-anything | Variantes Small/Base/Large y métricas |
| Depth Anything V1 | Profundidad monocular | No disponible en la ficha | No disponible | Predecesor; no se aportan datos comparativos |
| Distill-Any-Depth (He et al., 2025) | Destilación de la misma red | No disponible | Pesos en xingyang1/Distill-Any-Depth | Referenciado en la ficha como checkpoints de la misma red |
| ZoeDepth / Metric3D / UniDepth / MoGe | Profundidad monocular | No disponible | No disponible | Mencionados en la ficha como modelos del mismo ecosistema fastforks, sin datos comparativos |

No se dispone de métricas comparativas (AbsRel, δ1, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la mayoría de variantes (Base, Large, métricas Base/Large, relativas) son CC-BY-NC-4.0, lo que prohíbe uso comercial. Solo las variantes Small métricas (Hypersim y VKITTI) son Apache-2.0.
- Este repositorio no contiene pesos: es una tarjeta índice; el usuario debe descargar los pesos desde los repositorios de los autores y verificar el SHA-256.
- Las variantes relativas no devuelven metros: la escala es desconocida o invariante, lo que impide mediciones absolutas.
- Las variantes métricas que dependen de la focal requieren `intrinsics=K`; sin él se asume una focal de 300 px, lo que produce errores en cámaras reales.
- Riesgo de alucinación en profundidad: en escenas fuera de la distribución de entrenamiento (interiores vs. exteriores) la precisión puede degradarse; se recomienda elegir la variante afinada al dominio.
- No es un modelo de texto ni multilingüe: no soporta idiomas, tool calling ni agentes.
- No se han publicado benchmarks en la información disponible, por lo que no se puede validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/depth-anything-v2
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original Depth-Anything-V2: https://github.com/DepthAnything/Depth-Anything-V2
- Licencia (referencia): https://github.com/DepthAnything/Depth-Anything-V2/blob/main/README.md
- Pesos Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Base
- Pesos Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Large
- Pesos Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Pesos Metric Hypersim Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Base
- Pesos Metric Hypersim Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Large
- Pesos Metric Hypersim Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Small
- Pesos Metric VKITTI Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Base
- Pesos Metric VKITTI Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Large
- Pesos Metric VKITTI Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Small
- Distill-Any-Depth: https://huggingface.co/xingyang1/Distill-Any-Depth
