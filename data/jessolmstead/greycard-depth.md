# jessolmstead/greycard-depth

## Resumen

Greycard-depth es una exportación a ONNX del modelo Depth Anything 3 Metric Large de ByteDance Seed, publicada por el desarrollador jessolmstead para su uso dentro de la herramienta greycard. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos originales de `depth-anything/DA3METRIC-LARGE` (revisión 4010e39) se mantienen intactos y solo se ha modificado el grafo para permitir formas de entrada libres en altura y anchura, algo que la exportación estándar de PyTorch no permite por defecto.

El modelo resuelve estimación de profundidad monocular métrica, es decir, produce un mapa de profundidad en el que las distancias son interpretables en metros mediante un factor de escala basado en la longitud focal en píxeles. Además emite un segundo mapa de cielo que permite separar regiones celestes del resto de la escena, útil para composición, máscaras y efectos.

La relevancia de esta ficha es acotada: es un artefacto de despliegue (ONNX, opset 17, dos ficheros: fp32 y fp16) con cero descargas y cero likes en el momento de la consulta, orientado a un pipeline concreto. Resulta útil para quien necesite ejecutar DA3 Metric Large fuera de PyTorch con resoluciones arbitrarias, pero no aporta mejoras de calidad sobre el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 (transformer con backbone DINOv2 y cabeza de profundidad), exportado a ONNX |
| Parámetros totales | no disponible (el fichero fp32 pesa 1.337.142.875 bytes; el fp16, 668.991.570 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | fp32 y fp16 (dos ficheros ONNX independientes) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), pesos embebidos en el grafo |

## Arquitectura y entrenamiento

La arquitectura subyacente es Depth Anything 3 Metric Large de ByteDance Seed. El export utiliza el código del paquete `depth-anything-3` versión 0.1.1 para reconstruir la red a partir del `config.json` publicado, y la exporta con torch 2.15.0, onnx 1.23.2 y onnxconverter-common 1.16.0. El autor indica que dos ejecuciones produjeron los mismos bytes, lo que sugiere un proceso determinista.

Las dos modificaciones respecto al grafo trazado original afectan únicamente a la forma dinámica. Primero, el positional embedding de DINOv2, que el código Python interpola con floats y que un trace fija para el tamaño concreto de ejecución, se sustituye por un nodo Resize cuyos escalados se derivan de la forma de la imagen (cúbico, a = -0,75, half-pixel, sin antialias, replicando el bicúbico de torch). Segundo, el último upsample de la cabeza toma sus tamaños de los valores del grafo en lugar de enteros de Python. No hay información sobre el dataset de entrenamiento, el número de tokens o el proceso de ajuste, ya que esta ficha describe una exportación y no el modelo original.

## Capacidades

- Estimación de profundidad monocular métrica: salida `depth` de forma (1, H, W) en float32, positiva, con valores mayores para objetos lejanos. La conversión a metros es `focal_px * depth / 300`, donde `focal_px` es la longitud focal en píxeles al tamaño de entrada.
- Segmentación de cielo: salida `sky` de forma (1, H, W) en float32, en un rango aproximado de 0 a 1,3, con umbral de cielo en 0,3 según la convención de Depth Anything 3.
- Entrada de forma libre: altura y anchura deben ser múltiplos de 14, con 504 en el lado largo (por ejemplo 504x336, 336x504, 504x378).
- Normalización ImageNet en la entrada, imagen en formato (1, 3, H, W) float32.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No hay capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de profundidad métrica permite generar nubes de puntos a escala real combinándolo con la longitud focal y los intrínsecos de la cámara, útil en pipelines de captura con drones o escaneo de interiores.
- Efectos de desenfoque de profundidad en postproducción: la salida `depth` alimenta máscaras de profundidad para aplicar depth of field sintético en vídeo o fotografía, con la ventaja de que la forma libre permite trabajar a la resolución nativa del clip.
- Sustitución de cielo en edición de imagen: la salida `sky` con umbral 0,3 proporciona una máscara directa para reemplazar el cielo sin segmentación adicional.
- Robótica móvil y navegación: la profundidad métrica en metros permite estimar distancias a obstáculos en tiempo real desde una cámara monocular, integrable en un runtime ONNX en el propio robot.
- Realidad aumentada: la profundidad por píxel facilita la oclusión correcta de objetos virtuales por geometría real y la colocación de anclajes a escala métrica.
- Control de calidad en inspección industrial: al ser métrico, permite medir dimensiones aproximadas de objetos en la escena y detectar desviaciones de profundidad en líneas de montaje.
- Despliegue en dispositivos Apple: el fichero fp16 es el que greycard entrega a Core ML, por lo que encaja en aplicaciones macOS o iOS que necesiten profundidad sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí documenta la fidelidad numérica de la exportación frente a torch en cinco formas (3:2 en ambos sentidos, 4:3, aproximadamente 16:9 y cuadrado):

| Fichero | Error máximo en `depth` | Error máximo en `sky` |
|---|---|---|
| fp32 | 5e-6 | 2e-5 |
| fp16 | 1,8e-3 | 2,3e-3 |

También advierte de que el fichero fp16, pese a ser más pequeño, se ejecuta más lento que el fp32 en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El fichero fp32 ocupa 1,34 GB y el fp16 0,67 GB, por lo que la inferencia requiere al menos esa cantidad de memoria más los buffers de activaciones, que dependen de la resolución de entrada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Por tamaño de pesos, cabría en GPUs con 6-8 GB o más, pero no hay datos de prueba publicados.
- Opciones de despliegue: ONNX Runtime es la vía natural; también es convertible a Core ML (el autor indica que el fp16 es el que greycard entrega a Core ML). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles. El autor solo señala que el fp16 es más lento que el fp32 en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida métrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| greycard-depth (esta ficha) | no disponible (1,34 GB fp32) | no aplica | Sí | Apache-2.0 | ONNX en Hugging Face |
| Depth Anything 3 Metric Large (original) | no disponible | no aplica | Sí | Apache-2.0 | Pesos PyTorch en Hugging Face |
| Depth Anything V2 (variantes) | no disponible en esta consulta | no aplica | Según variante métrica | Según variante | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de salida con alternativas. La comparación relevante es de formato y despliegue: esta exportación ofrece forma libre y ejecución fuera de PyTorch, mientras que el modelo original requiere el stack de torch y el paquete `depth-anything-3`.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo nuevo: la calidad de profundidad es la del DA3 Metric Large original, sin mejoras.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni evidencia de uso en producción.
- La forma de entrada está restringida: altura y anchura múltiplos de 14 y 504 en el lado largo. Resoluciones fuera de esa convención requieren redimensionado previo.
- El fp16 pierde precisión (hasta 1,8e-3 en profundidad y 2,3e-3 en cielo) y es más lento en CPU que el fp32.
- La conversión a metros depende de la longitud focal en píxeles al tamaño de entrada; un error en ese valor escala toda la profundidad de forma proporcional.
- No hay información sobre sesgos del modelo original ni sobre su comportamiento en escenas con poca luz, superficies reflectantes o texturas repetitivas.
- Licencia Apache-2.0 heredada de ByteDance Ltd.; se permite uso comercial, pero conviene conservar el aviso de copyright y el fichero LICENSE incluido.
- El autor advierte que estos exports son una forma modificada de la obra original y describe los cambios; cualquier redistribución debería mantener esa trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jessolmstead/greycard-depth
- Modelo original DA3 Metric Large: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Repositorio greycard: https://github.com/jessolmstead/greycard
- Repositorio Depth Anything 3 de ByteDance: https://github.com/ByteDance-Seed/Depth-Anything-3
- Licencia original: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/LICENSE
