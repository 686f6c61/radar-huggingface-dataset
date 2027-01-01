# chetanjaat0011/LivePortrait

## Resumen

LivePortrait es un modelo de animación de retratos (image-to-video) desarrollado por Kuaishou Technology en colaboración con la Universidad de Ciencia y Tecnología de China y la Universidad de Fudan. Su objetivo es generar vídeos animados y realistas a partir de una imagen estática de un rostro, transfiriendo expresiones faciales y movimientos de la cabeza desde un vídeo de conducción (driving video) mediante técnicas de *stitching* (fusión de regiones) y *retargeting* (reorientación de movimiento).

El modelo se publicó junto al informe técnico arXiv:2407.03168 y su código de inferencia oficial en PyTorch. Esta ficha corresponde a una réplica comunitaria del autor `chetanjaat0011` con pesos en formato ONNX, licencia MIT y un tamaño de repositorio de 2,1 GB. La arquitectura combina un extractor de puntos clave faciales, un módulo de apariencia y un generador de *warps* implícitos para producir animaciones de alta fidelidad sin necesidad de modelos generativos pesados.

Su relevancia radica en la eficiencia: frente a enfoques basados en difusión, LivePortrait logra animaciones rápidas y controlables con un coste computacional reducido, lo que facilita su despliegue en entornos con recursos limitados para aplicaciones de avatares, edición de vídeo y creación de contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de animación de retratos basada en warping implícito y módulos de apariencia (no disponible el detalle arquitectónico completo en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (según los tags del repositorio) |

## Arquitectura y entrenamiento

LivePortrait propone un pipeline de animación de retratos que separa la información de apariencia, expresión y pose. El sistema extrae puntos clave faciales (keypoints) de la imagen fuente y del vídeo de conducción, y mediante módulos de *stitching* y *retargeting* controla la transferencia de expresiones y movimientos de cabeza. La innovación principal es el uso de *warps* implícitos que permiten deformar la imagen de forma realista sin recurrir a modelos generativos costosos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF/DPO en la información proporcionada. El repositorio incluye el código de inferencia oficial en PyTorch, mientras que esta réplica comunitaria ofrece pesos en formato ONNX para su uso con la librería `liveportrait`.

## Capacidades

- Animación de retratos a partir de una imagen estática y un vídeo de conducción (image-to-video).
- Transferencia de expresiones faciales y movimientos de cabeza mediante *retargeting*.
- Control de *stitching* para fusionar regiones faciales y mejorar la coherencia.
- Edición de pose para retratos fuente en la interfaz Gradio.
- Edición de vídeo de retrato (v2v) según las actualizaciones del proyecto.
- Soporte de concatenación de audio y vídeo, autocorte de vídeo de conducción y creación de plantillas para proteger la privacidad.
- Modelo de animales disponible como versión separada (según el changelog del proyecto).
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües (no aplica).

## Casos de uso

- Creación de avatares animados para redes sociales: a partir de una foto fija y un vídeo de referencia, el modelo genera un clip animado del rostro con expresiones y movimientos naturales, útil para contenido de corta duración.
- Edición de vídeo de retrato (v2v): permite modificar la expresión o la pose de un vídeo existente manteniendo la identidad del sujeto, adecuado para postproducción.
- Animación de fotos para presentaciones corporativas: generar vídeos breves de presentadores a partir de retratos estáticos para vídeos corporativos o e-learning.
- Prototipado de personajes en videojuegos: animar retratos de personajes 2D con movimientos faciales controlados por un vídeo de conducción.
- Investigación en visión por computador: el modelo sirve como referencia para estudiar técnicas de *warps* implícitos, *stitching* y *retargeting* facial.
- Aplicaciones de privacidad controlada: el uso de plantillas y autocorte de vídeo de conducción permite animar retratos sin exponer el vídeo original de la persona.
- Integración en pipelines de generación de contenido: al estar disponible en ONNX y con licencia MIT, puede integrarse en flujos de producción para animar retratos de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 2,1 GB, lo que sugiere requisitos moderados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el proyecto menciona soporte para macOS con Apple Silicon, lo que indica que puede ejecutarse en hardware de consumo.
- Opciones de despliegue: código oficial en PyTorch, pesos en ONNX, interfaz Gradio y paquete para Windows.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LivePortrait (este repositorio) | no disponible | no aplica | no disponible | MIT | Hugging Face (réplica comunitaria), GitHub oficial |
| Alternativas de animación de retratos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de animación de retratos, el riesgo se centra en artefactos visuales o deformaciones, no en alucinación textual.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución, aunque conviene revisar los términos de los componentes de terceros (por ejemplo, InsightFace).
- Caveats para producción: esta ficha corresponde a una réplica comunitaria con 0 descargas y 0 likes; se recomienda verificar la integridad de los pesos frente al repositorio oficial `KwaiVGI/LivePortrait`. El repositorio incluye dependencias externas como FFmpeg e InsightFace.

## Enlaces

- Hugging Face: https://huggingface.co/chetanjaat0011/LivePortrait
- Paper (arXiv): https://arxiv.org/pdf/2407.03168
- Página del proyecto: https://liveportrait.github.io
- Repositorio oficial en GitHub: https://github.com/KwaiVGI/LivePortrait
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/KwaiVGI/liveportrait
- Pesos oficiales en Hugging Face: https://huggingface.co/KwaiVGI/LivePortrait
- Paquete para Windows: https://huggingface.co/cleardusk/LivePortrait-Windows/tree/main
