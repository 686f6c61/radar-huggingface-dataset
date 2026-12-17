# fastforks/da3metric-large-fp16

## Resumen

`fastforks/da3metric-large-fp16` es una conversión a precisión mixta (FP16) del modelo `depth-anything/DA3METRIC-LARGE`, desarrollado por el equipo de Depth Anything 3. Se trata de un modelo de estimación de profundidad métrica a partir de una sola imagen, es decir, predice distancias reales en el mundo (no solo profundidad relativa) para cada píxel de la escena. La conversión la ha realizado el usuario `fastforks` sin reentrenamiento, manteniendo en FP32 las dos convoluciones finales de salida (profundidad y cielo) y otros tensores sensibles a la precisión.

El interés de esta versión radica en la reducción de tamaño: el checkpoint pasa de 1336,73 MB a 671,96 MB, lo que facilita la descarga y el almacenamiento en despliegues con GPU de consumo. El autor valida que, cargando el original en CUDA FP16 y esta copia en el mismo modo, los tensores del runner, las salidas golden y los resultados sobre DAVIS son idénticos. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `depth-anything/DA3METRIC-LARGE`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (precisión mixta con tensores y convoluciones de salida en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`da3metric-large-fp16.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada más allá de que se trata de un modelo de estimación de profundidad métrica basado en el checkpoint `depth-anything/DA3METRIC-LARGE` de Depth Anything 3. La conversión realizada por `fastforks` no implica reentrenamiento: se aplica precisión mixta FP16 al checkpoint original, manteniendo en FP32 las dos convoluciones finales de salida (`model.head.scratch.output_conv2.2.` y `model.head.scratch.sky_output_conv2.2.`) así como vectores y tensores sensibles a la precisión.

El proceso de conversión es reproducible mediante el script `convert_fp16.py` incluido en el repositorio, que verifica el SHA-256 del checkpoint fuente contra `base_model_sha256` en `config.json`. El SHA-256 esperado del archivo resultante es `e494ce9895c7bd6665a9f0b72324b74885641fbe0c36b91c2cd60243f82c165a`. No se dispone de información sobre el número de tokens, composición del dataset ni técnicas de ajuste (RLHF/DPO) del modelo base.

## Capacidades

- Estimación de profundidad métrica a partir de una imagen: predice distancias reales en el mundo para cada píxel.
- Predicción de mapa de cielo (sky output) mediante una convolución de salida dedicada.
- Inferencia en FP16 en CUDA con resultados idénticos al checkpoint original cargado en el mismo modo.
- Validación funcional mediante tensores del runner, llamadas golden y muestras DAVIS (solo comparación de salidas, sin evaluación de precisión de profundidad).
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción 3D y realidad aumentada: el modelo proporciona profundidad métrica por píxel, lo que permite colocar objetos virtuales a distancias reales en la escena sin necesidad de calibración adicional.
- Robótica móvil y navegación: la profundidad métrica alimenta mapas de ocupación y planificación de trayectorias en tiempo real, con un checkpoint de 672 MB apto para GPUs de consumo embarcadas.
- Automoción y ADAS: estimación de distancias a obstáculos y peatones a partir de cámara monocular, útil como complemento a sensores LiDAR o en vehículos sin ellos.
- Fotografía computacional y edición: generación de mapas de profundidad para efecto bokeh, reenfoque o segmentación por distancia en aplicaciones de escritorio y móvil.
- Visión por computador en pipelines de producción: integración en servicios de inferencia CUDA FP16 donde el tamaño reducido del checkpoint acelera la descarga y el despliegue en contenedores.
- Análisis de escenas aéreas y de interiores: medición de distancias en imágenes de dron o de interior para inventario, inspección o modelado arquitectónico.
- Evaluación comparativa de modelos de profundidad: al ser una réplica funcional del original en FP16, sirve para validar pipelines de inferencia y reproducir resultados DAVIS sin diferencias numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta validación de equivalencia funcional frente al checkpoint original en CUDA FP16 sobre una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden | Muestras DAVIS |
|---|---:|---:|---:|
| portable | 406 | 1 | 5 |
| kernels | 455 | 1 | 5 |

Las comprobaciones DAVIS comparan únicamente las salidas, sin evaluar la precisión de la profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 671,96 MB en FP16, por lo que la VRAM necesaria será del orden de 1-2 GB incluyendo activaciones, dependiendo de la resolución de entrada.
- GPU recomendadas: el autor valida en una RTX 5060 Ti en CUDA FP16; por tamaño, cabe en cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, con margen amplio gracias al tamaño reducido del checkpoint.
- Opciones de despliegue: el repositorio usa la librería `fastforks`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/da3metric-large-fp16` | no disponible | no disponible | equivalente funcional al base en FP16 | Apache-2.0 | Hugging Face |
| `depth-anything/DA3METRIC-LARGE` | no disponible | no disponible | checkpoint original en precisión completa | Apache-2.0 | Hugging Face |
| Otros modelos de profundidad métrica | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al checkpoint original: misma salida funcional en CUDA FP16, con un tamaño de 671,96 MB frente a 1336,73 MB.

## Limitaciones y advertencias

- La validación del autor comprueba equivalencia de salidas, no la precisión de la profundidad estimada; no hay métricas de error métrico publicadas para esta conversión.
- El modelo base es de Depth Anything 3 y esta versión no ha sido reentrenada: cualquier sesgo o limitación del original se hereda.
- Al ser una conversión FP16, no debe usarse como referencia de precisión completa; para máxima fidelidad numérica se recomienda el checkpoint original.
- No se dispone de información sobre sesgos, dominios de entrenamiento ni comportamiento fuera de distribución.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; el repositorio incluye un archivo NOTICE que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No es un modelo de lenguaje: no soporta entrada de texto, tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/da3metric-large-fp16
- Modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Checkpoint original (safetensors): https://huggingface.co/depth-anything/DA3METRIC-LARGE/resolve/4010e39f3634a45bc60553321fb49fb760bd594e/model.safetensors
- README del modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE/blob/4010e39f3634a45bc60553321fb49fb760bd594e/README.md
- Script de conversión: `convert_fp16.py` (incluido en el repositorio)
- Archivo NOTICE: `NOTICE` (incluido en el repositorio)
- Licencia de conversión: `LICENSE-conversion` (incluido en el repositorio)
