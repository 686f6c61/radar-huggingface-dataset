# Jens-Duttke/Depth-Anything-1-ONNX

## Resumen

Depth Anything V1 - ONNX (FP16) es un repositorio de exportaciones ONNX en precisión FP16 de los dos checkpoints más pequeños de Depth Anything V1 (small y base), un modelo de estimación de profundidad monocular desarrollado originalmente por LiheYoung y publicado en CVPR 2024. El repositorio lo mantiene Jens-Duttke para el registro de profundidad de Oku3D y es consumible por cualquier runtime compatible con ONNX Runtime.

El modelo resuelve la estimación de profundidad y disparidad a partir de una única imagen RGB, devolviendo un mapa de disparidad relativa (cerca = valor alto) con dimensiones libres múltiplos del tamaño de parche 14. Su relevancia radica en que sustituye conversiones previas a 4 bits por exportaciones FP16 con una desviación media absoluta inferior al 0,05 % respecto al checkpoint original de PyTorch, manteniendo tiempos de inferencia de milisegundos en GPU consumer.

La arquitectura subyacente es un transformer de visión (ViT) con codificador DINOv2, en dos variantes: small (48 MB en ONNX) y base (187 MB en ONNX). No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) para estimación de profundidad monocular, basado en Depth Anything V1 |
| Parámetros totales | No disponible (checkpoints small y base; el tamaño en disco es 48 MB y 187 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de altura y anchura libres múltiplos de 14) |
| Tipos de cuantización | FP16 (pesos en FP16, frontera de entrada/salida en FP32) |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets 20, optimizado); variantes Core ML en la carpeta `coreml/` |

## Arquitectura y entrenamiento

El modelo es un export de Depth Anything V1, un estimador de profundidad monocular basado en un codificador ViT (DINOv2) seguido de un decodificador de profundidad denso. La entrada es una imagen RGB normalizada con estadísticas de ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`) con forma `[1, 3, height, width]`, donde altura y anchura son libres y múltiplos del tamaño de parche 14. La salida es `predicted_depth` con forma `[1, 14*(height//14), 14*(width//14)]`, interpretada como disparidad relativa (cerca = valor alto), convención de Depth Anything que no requiere inversión para warping estéreo.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que el repositorio solo documenta la exportación, no el entrenamiento del modelo original. La innovación técnica destacable de esta exportación es que los pesos están en FP16 mientras la frontera de entrada/salida permanece en FP32, de modo que el consumidor entrega tensores en el formato que ya tiene y las conversiones ocurren dentro del grafo. Además, se incluyen variantes Core ML para macOS que reescriben el grafo para que el Core ML execution provider de ONNX Runtime ejecute la totalidad en Neural Engine, GPU y CPU: en small se expande FastGelu en Add y Gelu; en base, además, se escalan las entradas de normalización que exceden el rango de FP16.

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB.
- Salida de disparidad relativa (cerca = valor alto) compatible con warping estéreo sin inversión.
- Resolución de entrada flexible: altura y anchura libres múltiplos de 14 (batch fijo en 1).
- Ejecución en GPU mediante ONNX Runtime (DirectML en Windows, Core ML en macOS) y en CPU.
- Variantes optimizadas para Core ML que ejecutan el grafo completo en Neural Engine, GPU y CPU en macOS.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento, visión más allá de la propia tarea de profundidad, ni audio.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el modelo genera mapas de disparidad relativa que alimentan pipelines de nubes de puntos o mallas; su salida sin inversión simplifica el warping estéreo en herramientas de reconstrucción.
- Efectos de profundidad en vídeo y fotografía: aplicar desenfoque de fondo o bokeh sintético desplazando píxeles según el mapa de disparidad, con latencias de 2 a 16 ms por fotograma en GPU consumer según resolución.
- Realidad aumentada y superposición de objetos: insertar elementos virtuales coherentes con la escena estimando la profundidad relativa de la superficie; la resolución libre múltiplo de 14 permite adaptar la entrada a la resolución de cámara.
- Robótica y navegación de bajo coste: estimar obstáculos y distancias relativas en robots con cámara monocular y GPU embebida, usando la variante small (48 MB) por su menor huella de memoria.
- Procesamiento por lotes en servidor con ONNX Runtime: integrar el modelo en un servicio de inferencia que recibe imágenes y devuelve mapas de profundidad, aprovechando la compatibilidad con cualquier consumidor de ONNX Runtime y la opción de fijar dimensiones libres por resolución para no perder rendimiento.
- Aplicaciones en macOS: usar las variantes de la carpeta `coreml/` para ejecutar el grafo completo en Neural Engine, GPU y CPU mediante el Core ML execution provider, con correlación de 0,9999 o superior respecto al modelo original en CPU.
- Estéreo y visión por computador en tiempo real: calcular disparidad para emparejamiento estéreo o generación de vistas sintéticas con la convención de salida de Depth Anything.

## Benchmarks y rendimiento

Precisión: desviación media absoluta respecto al checkpoint de PyTorch a 518 px sobre las cuatro imágenes de ejemplo, como porcentaje del rango de profundidad de referencia.

| Variante | Esta exportación | Conversión a 4 bits que sustituye |
|---|---|---|
| small | 0,05 % | 2,54 % |
| base | 0,04 % | 1,37 % |

Rendimiento: GeForce RTX 5070 Ti, ONNX Runtime 1.24.4 sobre DirectML, dimensiones libres fijadas por resolución, mejor de 20 ejecuciones en sesión nueva (2026-09-21).

| Variante | 252 px | 364 px | 518 px |
|---|---|---|---|
| small | 2,0 ms | 3,3 ms | 7,0 ms |
| base | 2,9 ms | 5,5 ms | 15,6 ms |

El autor advierte de que fijar las dimensiones libres es crítico: con las dimensiones abiertas, el mismo grafo se ejecuta en kernels genéricos y pierde una parte importante de este rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los pesos es 48 MB (small) y 187 MB (base) en FP16, por lo que la huella es reducida.
- GPU recomendadas: el autor reporta mediciones en GeForce RTX 5070 Ti con DirectML; por el tamaño, cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte DirectML o Core ML; también ejecuta en CPU mediante el CPU execution provider.
- Opciones de despliegue: ONNX Runtime (DirectML en Windows, Core ML en macOS, CPU), y las variantes Core ML de la carpeta `coreml/`.
- Latencia: 2,0 ms (small) y 2,9 ms (base) a 252 px; 7,0 ms (small) y 15,6 ms (base) a 518 px en RTX 5070 Ti con DirectML y dimensiones fijadas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V1 small (esta exportación ONNX FP16) | No disponible (48 MB en FP16) | No aplica | 0,05 % MAD vs PyTorch a 518 px; 7,0 ms a 518 px en RTX 5070 Ti | Apache-2.0 | Hugging Face |
| Depth Anything V1 base (esta exportación ONNX FP16) | No disponible (187 MB en FP16) | No aplica | 0,04 % MAD vs PyTorch a 518 px; 15,6 ms a 518 px en RTX 5070 Ti | Apache-2.0 | Hugging Face |
| LiheYoung/depth-anything-small-hf (original PyTorch) | No disponible | No aplica | Referencia de precisión | Apache-2.0 | Hugging Face |
| LiheYoung/depth-anything-base-hf (original PyTorch) | No disponible | No aplica | Referencia de precisión | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de estimación de profundidad (por ejemplo, MiDaS o ZoeDepth) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión: no genera texto ni mantiene conversaciones; no debe evaluarse con métricas de LLM.
- Batch fijo en 1: la exportación no admite lotes mayores sin modificar el grafo.
- Entrada restringida: altura y anchura deben ser múltiplos de 14 y la imagen debe normalizarse con media y desviación de ImageNet; no hacerlo degrada la salida.
- Rendimiento dependiente de fijar dimensiones: si se dejan abiertas, se ejecutan kernels genéricos y se pierde parte del rendimiento medido.
- Salida relativa: el mapa es disparidad relativa, no profundidad métrica absoluta; para distancias reales se requiere calibración externa.
- Sesgos y alucinación: no hay información sobre sesgos del modelo original en la documentación disponible; como todo estimador monocular, puede fallar en escenas ambiguas, superficies reflectantes o texturas repetitivas.
- Licencia Apache-2.0 heredada de los checkpoints, permisiva para uso comercial con atribución; consultar el archivo `LICENSE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Jens-Duttke/Depth-Anything-1-ONNX
- Checkpoint base small: https://huggingface.co/LiheYoung/depth-anything-small-hf
- Checkpoint base base: https://huggingface.co/LiheYoung/depth-anything-base-hf
- Repositorio original Depth Anything: https://github.com/LiheYoung/Depth-Anything
- Oku3D: https://oku3d.com
- Paper de referencia: Yang et al., CVPR 2024 (Depth Anything)
