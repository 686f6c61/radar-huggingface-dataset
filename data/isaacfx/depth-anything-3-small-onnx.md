# isaacfx/depth-anything-3-small-onnx

## Resumen

`isaacfx/depth-anything-3-small-onnx` es una exportación a ONNX de un único archivo del modelo Depth Anything 3 Small, un modelo de estimación de profundidad monocular desarrollado por ByteDance Seed. El repositorio no entrena ni modifica el modelo original: se limita a fusionar en un solo fichero (`depth-anything-3-small.onnx`, 105.329.872 bytes) los dos ficheros que componen la exportación ONNX de referencia de `onnx-community/depth-anything-v3-small` (`onnx/model.onnx` y `onnx/model.onnx_data`), sin alterar pesos ni grafo.

El modelo resuelve la estimación de profundidad densa a partir de una o varias imágenes RGB, devolviendo un mapa de profundidad junto con confianza, intrínsecos y extrínsecos de cámara. Su relevancia práctica es la de un artefacto de despliegue: al ser un único fichero ONNX float32 verificable por SHA-256, facilita la distribución empaquetada en aplicaciones de escritorio y pipelines locales, que es precisamente el uso declarado por el autor (la herramienta de mapas de profundidad de AMV Studio).

La ficha describe el artefacto ONNX y, cuando procede, las características del modelo base Depth Anything 3 Small. La información disponible sobre arquitectura, entrenamiento y benchmarks del modelo base es limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Depth Anything 3 Small, Depth Anything 3, ByteDance Seed) |
| Parametros totales | no disponible (pesos float32 de 104.702.464 bytes en el fichero de datos, aproximadamente 26 millones de parametros en float32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen con altura y anchura multiples de 14 y dinamicas) |
| Tipos de cuantizacion | no disponible en este repositorio (pesos float32 sin cuantizar; el modelo base es cuantizable por ser ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX en un unico fichero (`depth-anything-3-small.onnx`), float32, sin datos externos |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que procede de Depth Anything 3 (ByteDance Seed), publicado en el repositorio `ByteDance-Seed/Depth-Anything-3` con pesos `depth-anything/DA3-SMALL` bajo licencia Apache-2.0, y que la exportación ONNX de referencia es `onnx-community/depth-anything-v3-small`.

La única intervención realizada en este repositorio es de almacenamiento: se cargan `onnx/model.onnx` y su fichero de datos externo `onnx/model.onnx_data` con el paquete `onnx` de Python y se guardan como un único fichero con `save_as_external_data=False`. El autor declara explícitamente que los pesos y el grafo no fueron editados, cuantizados ni convertidos. Los checksums SHA-256 publicados permiten verificar la integridad: `b622801c69643a7e32fafbba4190b3c6de0a3f06b6d8cc566d4a582035003b65` para el fichero fusionado, frente a `396008798244a074297fd88e450433b1357fc687f534939375c804ded86e7b2a` (grafo) y `802bb24741e67f5bb2b369fc64d40afe11439cc895d676d658d65cfb75c9860f` (datos) de los ficheros originales.

La interfaz de entrada es `pixel_values`, float32, con forma `[batch, images, 3, height, width]`, RGB escalado a 0-1 y normalizado con la media y desviación estándar de ImageNet; altura y anchura deben ser múltiplos de 14 y son dinámicas. Las salidas son `predicted_depth` con forma `[batch, images, height, width]`, `confidence`, `extrinsics` e `intrinsics`.

## Capacidades

- Estimación de profundidad monocular densa a partir de imágenes RGB, con salida de mapa de profundidad por píxel.
- Procesamiento de múltiples imágenes por lote y por muestra (dimensiones `batch` e `images` en la entrada), lo que permite estimar profundidad de varias vistas en una sola pasada.
- Predicción de parámetros de cámara: intrínsecos y extrínsecos, además de la profundidad.
- Salida de confianza asociada a la predicción de profundidad.
- Resolución de entrada dinámica, restringida a múltiplos de 14 en altura y anchura.
- Ejecución mediante runtime ONNX, sin dependencia de PyTorch en inferencia.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente de visión.

## Casos de uso

- Mapas de profundidad en aplicaciones de escritorio: el caso declarado por el autor es la herramienta local de mapas de profundidad de AMV Studio (The AMV Syndicate), que descarga una copia fijada y verificada por checksum. El formato de fichero único simplifica el empaquetado y la distribución.
- Reconstrucción 3D y fotogrametría: al devolver `predicted_depth`, `intrinsics` y `extrinsics`, el modelo permite estimar la geometría de una escena a partir de varias vistas en una misma pasada, útil para pipelines de reconstrucción de escena.
- Efectos de desenfoque de fondo y bokeh sintético en postproducción de vídeo e imagen: el mapa de profundidad por píxel alimenta máscaras de desenfoque selectivo o de cambio de plano de enfoque.
- Realidad aumentada y superposición de objetos: la profundidad y los intrínsecos permiten colocar elementos virtuales coherentes con la geometría de la escena capturada.
- Automatización de análisis de escenas en robótica o vehículos: la profundidad densa y la confianza por píxel sirven como entrada a módulos de evitación de obstáculos o de navegación, ejecutándose en local con ONNX Runtime.
- Verificación de integridad en pipelines de CI: los checksums SHA-256 publicados permiten fijar el artefacto en un pipeline de despliegue y comprobar que la descarga no ha sido alterada antes de cargarlo.
- Procesamiento por lotes en servidor sin GPU: al ser un ONNX float32 de aproximadamente 105 MB, puede ejecutarse con ONNX Runtime en CPU para tareas de extracción de profundidad no críticas en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas de evaluación del modelo base ni del artefacto ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos float32 ocupan aproximadamente 105 MB (104.702.464 bytes de datos más el grafo). Con activaciones y buffers de entrada/salida, el consumo típico se sitúa en el rango de 0,5 a 2 GB de VRAM dependiendo de la resolución de entrada y del tamaño de lote, aunque no se dispone de mediciones publicadas.
- GPU recomendadas: no hay recomendaciones publicadas. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es apta; por el tamaño del modelo, no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, con margen amplio, en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 o superiores). También es viable en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), y cualquier runtime compatible con ONNX. No se proporcionan ficheros GGUF ni formatos para llama.cpp u Ollama, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `isaacfx/depth-anything-3-small-onnx` (este) | no disponible (aprox. 26 M en float32) | imagen RGB, altura y anchura múltiplos de 14, dinámicas | no disponible | Apache-2.0 | Hugging Face, fichero ONNX único |
| `depth-anything/DA3-SMALL` (modelo base) | no disponible | no disponible en la información proporcionada | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| `onnx-community/depth-anything-v3-small` | no disponible | misma interfaz ONNX | no disponible | Apache-2.0 | Hugging Face, ONNX con fichero de datos externo |

La diferencia práctica entre este repositorio y `onnx-community/depth-anything-v3-small` es únicamente el empaquetado: un solo fichero frente a dos (`model.onnx` más `model.onnx_data`), con pesos y grafo idénticos. Frente a `depth-anything/DA3-SMALL`, la diferencia es el formato: ONNX listo para inferencia frente a pesos originales del modelo. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de estimación de profundidad.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; al ser un modelo de visión entrenado por ByteDance Seed, no se dispone de análisis de sesgo publicados en la información proporcionada.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede producir profundidades plausibles pero incorrectas en superficies reflectantes, transparentes, texturas repetitivas o escenas fuera de su distribución de entrenamiento. La salida `confidence` debe usarse para filtrar predicciones poco fiables.
- Restricción de resolución: altura y anchura de entrada deben ser múltiplos de 14; no se documenta el rango de resoluciones soportado ni el comportamiento fuera de él.
- El repositorio no incluye información sobre idiomas porque el modelo no procesa texto.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia. La autoría del modelo corresponde a los autores de Depth Anything 3; el autor de este repositorio solo reclama el cambio de empaquetado.
- Caveat de producción: el artefacto está publicado para un caso de uso concreto (AMV Studio) y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros. Conviene verificar los checksums SHA-256 antes de usarlo y contrastar el comportamiento con la exportación de referencia de `onnx-community`.
- Los pesos están en float32 sin cuantizar; si se necesita menor huella o mayor velocidad, habrá que cuantizar el modelo por cuenta propia, ya que este repositorio no ofrece variantes cuantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/isaacfx/depth-anything-3-small-onnx
- Modelo base en Hugging Face: https://huggingface.co/depth-anything/DA3-SMALL
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/depth-anything-v3-small
- Repositorio oficial de Depth Anything 3 (ByteDance Seed): https://github.com/ByteDance-Seed/Depth-Anything-3
