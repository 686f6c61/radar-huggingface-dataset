# comet3d/distill-any-depth-small-fp16-head32

## Resumen

Distill-Any-Depth Small fp16 head32 es una exportación a ONNX del modelo Distill-Any-Depth Small, un estimador de profundidad monocular (monocular depth estimation, MDE) desarrollado originalmente por xingyang1 y publicado en el artículo "Distill Any Depth: Distillation Creates a Stronger Monocular Depth Estimator" (arXiv:2502.19204). Esta variante concreta la mantiene el usuario comet3d (Comet3D) y se usa en su producto Relievo para generación de mapas de profundidad. El modelo toma una imagen RGB y devuelve un mapa de profundidad relativo donde valores mayores indican mayor cercanía a la cámara.

La particularidad de esta versión es la mezcla de precisiones: la práctica totalidad de los pesos y del grafo de cómputo están en float16, pero los últimos 8 nodos (la cabeza de profundidad, desde la última proyección del cuello) se mantienen en float32 para evitar que la salida se cuantice. La entrada y la salida permanecen en float32. El resultado es un artefacto ONNX de unos 0,1 GB, pensado para despliegue en entornos de inferencia ligeros.

Es relevante porque combina la calidad de un modelo destilado de profundidad con un formato de despliegue portable (ONNX) y una licencia permisiva (Apache-2.0 sobre los pesos), lo que facilita su integración en pipelines de visión por computador sin depender del ecosistema PyTorch ni de GPU de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad monocular; detalle del backbone no indicado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 en pesos y computo, con cabeza de profundidad en float32; entrada y salida en float32 |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache-2.0 (pesos); el codigo original es MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original. Se sabe que Distill-Any-Depth Small es un estimador de profundidad monocular obtenido mediante destilación, según el título del artículo de referencia (arXiv:2502.19204), pero no se especifican en la información proporcionada el backbone, el número de parámetros, el volumen de datos de entrenamiento ni la composición del dataset.

En cuanto a esta exportación concreta, la innovación técnica es el esquema de precisión mixta: se convierten pesos y cómputo a float16 salvo los últimos 8 nodos del grafo (la cabeza de profundidad a partir de la última proyección del cuello), que permanecen en float32 para preservar la fidelidad de la salida. La entrada esperada es `pixel_values` con forma `[1, 3, H, W]`, con H y W múltiplos de 14 y normalización ImageNet. La salida es `predicted_depth` con forma `[1, H, W]`, profundidad relativa donde valores mayores indican mayor cercanía. Para ejecución en DirectML es necesario poner `allowzero` a 0 en el nodo Reshape antes de cargar el modelo.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Salida de profundidad relativa (no métrica): valores mayores indican mayor cercanía.
- Procesamiento de imágenes con resolución arbitraria siempre que H y W sean múltiplos de 14.
- Despliegue portable vía ONNX Runtime en CPU, GPU y aceleradores compatibles (incluido DirectML).
- Inferencia en float16 con cabeza en float32 para preservar precisión en la salida.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de profundidad relativa por imagen sirve como entrada para generar nubes de puntos o mallas, integrándose en herramientas como la del propio autor (Relievo) para flujos de captura 3D a partir de fotos.
- Efectos de desenfoque de fondo (bokeh) en postproducción: la profundidad relativa permite separar primer plano y fondo para aplicar desenfoque selectivo en editores de imagen o vídeo.
- Realidad aumentada: colocar objetos virtuales con oclusión correcta respecto a la escena real, usando la profundidad estimada para determinar qué elementos tapan a qué.
- Robótica y navegación ligera: estimación de distancias relativas en tiempo real desde una cámara monocular en dispositivos con recursos limitados, gracias al tamaño reducido del artefacto ONNX.
- Preprocesado en pipelines de visión: generación de mapas de profundidad como característica adicional para tareas posteriores (segmentación, detección) en sistemas donde no se dispone de sensor de profundidad.
- Despliegue en el borde (edge): al ser un ONNX de ~0,1 GB en fp16, puede ejecutarse en dispositivos con aceleración DirectML o en CPU, sin necesidad de GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio (0,1 GB) sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer, pero no se indica el consumo real de memoria en inferencia.
- GPU recomendadas: no especificadas en la model card; al ser ONNX, es compatible con cualquier GPU soportada por ONNX Runtime (NVIDIA, AMD vía DirectML, Intel).
- GPU consumer: previsiblemente sí, dado el tamaño del artefacto, aunque no se confirma con datos de la model card.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML); requiere ajustar `allowzero` a 0 en el nodo Reshape para DirectML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Profundidad relativa, no métrica: la salida no está en unidades físicas (metros), por lo que no sirve directamente para medición de distancias absolutas sin calibración.
- Restricción de resolución: H y W deben ser múltiplos de 14; otras resoluciones requieren redimensionado previo.
- Normalización obligatoria: la entrada debe usar normalización ImageNet.
- Ajuste específico para DirectML: es necesario modificar el nodo Reshape (`allowzero` a 0) antes de cargar el modelo en ese backend.
- Sin información sobre sesgos o dominios de entrenamiento: la model card no detalla la composición del dataset, por lo que se desconoce el comportamiento en escenas fuera de distribución.
- Riesgo de artefactos en regiones ambiguas: como todo estimador monocular, puede fallar en superficies reflectantes, texturas repetitivas o escenas sin referencias de escala.
- Licencia: pesos bajo Apache-2.0 y código original bajo MIT, permisivas para uso comercial; conviene verificar la procedencia del modelo base (xingyang1/Distill-Any-Depth) para confirmar compatibilidad.
- Modelo derivado de terceros: es una exportación no oficial del modelo original, por lo que no cuenta con el respaldo del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comet3d/distill-any-depth-small-fp16-head32
- Modelo base: https://huggingface.co/xingyang1/Distill-Any-Depth
- Exportación ONNX intermedia: https://huggingface.co/Neogenics1987/distill-any-depth-small-onnx
- Artículo de referencia: https://arxiv.org/abs/2502.19204
