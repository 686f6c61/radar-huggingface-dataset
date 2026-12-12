# fastforks/depth-anything-v2

## Resumen

Depth Anything V2 es un modelo de estimación de profundidad monocular desarrollado por el equipo de Depth Anything (Yang et al., 2024). Dado un único fotograma RGB, predice un mapa de profundidad denso, resolviendo el problema de la reconstrucción 3D a partir de una sola imagen sin necesidad de calibración estéreo ni sensores de profundidad. Es relevante porque combina un codificador DINOv2 con una cabeza DPT y se entrena sobre etiquetas sintéticas de alta calidad más 62 millones de imágenes reales pseudo-etiquetadas, lo que le permite generalizar a dominios no vistos.

El repositorio `fastforks/depth-anything-v2` no contiene pesos: es una model card que actúa como envoltorio del ecosistema fastforks, que descarga los pesos originales de los repositorios del autor y los verifica contra hashes SHA-256. Agrupa nueve variantes del modelo (Small, Base, Large) tanto en su versión relativa como en los ajustes métricos Hypersim (interiores) y Virtual KITTI 2 (exteriores), además de los checkpoints Distill-Any-Depth.

La familia emplea arquitecturas ViT (variantes S, B y L) con contexto de imagen completo; no es un modelo de lenguaje y no procesa texto. Su licencia es mixta: la mayoría de variantes son CC-BY-NC-4.0 (sin uso comercial), mientras que las variantes Small métricas Hypersim y VKITTI son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2) como codificador + cabeza DPT para regresión densa de profundidad |
| Parametros totales | No disponible (variantes ViT-S, ViT-B y ViT-L; el número exacto no figura en la información) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; procesa una imagen RGB de resolución variable) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No aplica (modelo de visión, sin entrada de texto) |
| Licencia | Mixta: CC-BY-NC-4.0 (Base, Large y métricas Base/Large) y Apache-2.0 (Small métricas Hypersim y VKITTI); ver tabla de variantes |
| Formato de pesos | `.pth` (PyTorch); los pesos los descarga fastforks desde los repos del autor y se verifican por SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder: un ViT preentrenado con DINOv2 extrae características de la imagen y una cabeza DPT las convierte en un mapa de profundidad denso a resolución de píxel. La versión relativa produce profundidad con escala y desplazamiento desconocidos (invariante a escala o afín), mientras que los ajustes métricos (Hypersim para interiores, Virtual KITTI 2 para exteriores) producen profundidad en metros. Las variantes métricas que dependen de la longitud focal aceptan intrínsecos de cámara mediante `model(image, intrinsics=K)` con una matriz K de 3x3 en píxeles; en `da3metric-large` la conversión es metros = salida x focal / 300, y sin intrínsecos se asume una focal de 300 px.

El entrenamiento se apoya en etiquetas sintéticas de alta calidad y en 62 millones de imágenes reales pseudo-etiquetadas, estrategia que el paper describe como clave para evitar el ruido de las etiquetas reales. El repositorio fastforks documenta además los checkpoints Distill-Any-Depth (He et al., 2025) de la misma red, que permiten destilar el modelo. El código original está fijado al commit `a561b84` del repositorio DepthAnything/Depth-Anything-V2.

## Capacidades

- Estimación de profundidad monocular densa a partir de una sola imagen RGB.
- Salida de profundidad relativa (invariante a escala, afín o logarítmica) o profundidad métrica en metros según la variante.
- Salida de profundidad inversa (`inverse_depth`) además de profundidad directa (`depth`).
- Soporte de intrínsecos de cámara para las variantes métricas que lo requieren (`metric3d-vit-large`, `da3metric-large`).
- Modelos de solo normales que devuelven vectores unitarios en marco de cámara `[B, H, W, 3]`.
- Backends de ejecución `portable` y `kernels`, con kernels CUDA en el repositorio `fastforks/kernels`.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un modelo de visión.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: a partir del mapa de profundidad métrico de las variantes Hypersim o VKITTI se puede retroproyectar la imagen a 3D para generar mallas o nubes de puntos en pipelines de fotogrametría.
- Realidad aumentada: insertar objetos virtuales con oclusión correcta usando la profundidad densa por píxel, adecuada para escenas de interior con la variante Hypersim.
- Automoción y robótica móvil: las variantes VKITTI, entrenadas en escenas de conducción, permiten estimar distancias a obstáculos en exteriores con profundidad en metros.
- Segmentación y matting asistidos por profundidad: usar el mapa de profundidad como señal auxiliar para separar primer plano y fondo en herramientas de edición de vídeo.
- Generación de datos sintéticos y aumento: producir mapas de profundidad de referencia para entrenar otros modelos o para validar pipelines de visión en CI.
- Efectos de desenfoque de profundidad de campo: aplicar bokeh sintético en postproducción usando la profundidad relativa de la variante Small, que es Apache-2.0 y admite uso comercial.
- Evaluación de modelos de profundidad: el repositorio fastforks sirve como referencia reproducible al verificar los pesos por SHA-256, útil para comparar variantes en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un ViT de tamaño S/B/L con cabeza DPT, las variantes Small y Base son ligeras y las Large requieren más memoria, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible en la información; los tags indican soporte CUDA y PyTorch.
- Compatibilidad con GPU de consumo: probable para las variantes Small y Base por su tamaño ViT reducido, aunque no se confirma con datos de la ficha.
- Opciones de despliegue: el paquete `fastforks` con backends `portable` y `kernels`; el código original de DepthAnything/Depth-Anything-V2 en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Profundidad métrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 (esta ficha) | ViT-S/B/L (no disponible el conteo exacto) | Imagen completa | Sí, en variantes Hypersim y VKITTI | Mixta (CC-BY-NC-4.0 / Apache-2.0) | Pesos en repos del autor, verificados por fastforks |
| Distill-Any-Depth | No disponible | Imagen completa | No disponible | No disponible | Checkpoints en `xingyang1/Distill-Any-Depth` |
| Otros modelos de profundidad (UniDepth v2, UniK3D, Depth Pro, MoGe, ZoeDepth) | No disponible | Imagen completa | Varía por modelo | No disponible | Mencionados en la card como alternativas del ecosistema fastforks |

## Limitaciones y advertencias

- Este repositorio no aloja pesos: es solo una model card; la descarga y verificación dependen del ecosistema fastforks y de los repositorios del autor.
- La licencia es mixta y restrictiva: las variantes Base y Large, así como las métricas Base y Large, son CC-BY-NC-4.0 y no permiten uso comercial. Solo las variantes Small métricas Hypersim y VKITTI son Apache-2.0.
- Las variantes relativas no producen metros: la escala y el desplazamiento son desconocidos, lo que impide su uso directo en medición de distancias sin calibración.
- Las variantes métricas que dependen de la focal requieren intrínsecos correctos; sin ellos se asume una focal de 300 px, incorrecta para cámaras reales.
- El modelo no procesa texto ni mantiene conversaciones: no es adecuado para tareas de lenguaje, tool calling ni agentes.
- No se dispone de datos de sesgos, alucinación o robustez fuera de los dominios de entrenamiento (interiores Hypersim, exteriores VKITTI).
- El rendimiento en dominios no cubiertos por los ajustes métricos puede degradarse; no se aportan métricas que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/depth-anything-v2
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- Licencia del autor: https://github.com/DepthAnything/Depth-Anything-V2/blob/main/README.md
- Pesos Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Base
- Pesos Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Large
- Pesos Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Métrico Hypersim Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Base
- Métrico Hypersim Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Large
- Métrico Hypersim Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Small
- Métrico VKITTI Base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Base
- Métrico VKITTI Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Large
- Métrico VKITTI Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Small
- Checkpoints Distill-Any-Depth: https://huggingface.co/xingyang1/Distill-Any-Depth
