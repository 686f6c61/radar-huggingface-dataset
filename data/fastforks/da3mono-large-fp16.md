# fastforks/da3mono-large-fp16

## Resumen

da3mono-large-fp16 es una conversión a precisión mixta (FP16) del modelo DA3MONO-LARGE, desarrollado por el equipo de Depth Anything 3, publicada por el usuario fastforks bajo el formato de la librería FastForks. El modelo original está especializado en estimación de profundidad monocular (*depth estimation*), una tarea de visión por computador que consiste en predecir un mapa de profundidad denso a partir de una única imagen RGB.

La conversión no implica reentrenamiento: se ha tomado el checkpoint original y se han convertido la mayoría de los tensores a FP16, manteniendo en FP32 las dos convoluciones finales de salida (profundidad y cielo), los vectores y otros tensores sensibles a la precisión. El resultado es un checkpoint que pasa de 1336,73 MB a 671,96 MB, lo que reduce a la mitad el tamaño de descarga y almacenamiento sin cambiar el comportamiento del modelo, según la validación del autor en una RTX 5060 Ti.

Su relevancia práctica es directa: permite desplegar un modelo de estimación de profundidad de alta calidad en GPU de consumo con inferencia en CUDA FP16, manteniendo resultados idénticos a los del checkpoint original en las pruebas comparativas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: depth-anything/DA3MONO-LARGE, tarea depth-estimation) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | FP16 (precisión mixta; convoluciones finales de profundidad y cielo, vectores y tensores sensibles en FP32) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (0,7 GB en el repo; 671,96 MB el archivo de pesos) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible la arquitectura interna del modelo base DA3MONO-LARGE (tipo de backbone, número de capas, mecanismos de atención o decodificador de profundidad). Se sabe que pertenece a la familia Depth Anything 3 y que su tarea es la estimación de profundidad monocular, con dos cabezas de salida finales: una para el mapa de profundidad y otra para la máscara de cielo, ambas implementadas como convoluciones.

El proceso de creación de este checkpoint no incluye entrenamiento ni ajuste fino: es una conversión de precisión realizada con un script de Python y NumPy incluido en el repositorio (`convert_fp16.py`), ejecutado el 17 de diciembre de 2026. La conversión preserva en FP32 las capas `model.head.scratch.output_conv2.2.` y `model.head.scratch.sky_output_conv2.2.`, así como vectores y tensores sensibles a la precisión. La validación se hizo comparando tensores del runner, salidas golden y resultados en el conjunto DAVIS entre el checkpoint original y la copia FP16, en dos modos (portable y kernels), con resultados idénticos en ambos modos.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Generación de máscara de cielo (cabeza de salida específica para cielo).
- Inferencia en CUDA FP16 con resultados equivalentes al checkpoint original en FP32/FP16.
- Ejecución en dos modos de inferencia: portable (406 tensores) y kernels (455 tensores).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo puramente de visión.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el modelo genera mapas de profundidad densos por imagen que se pueden usar como entrada para pipelines de reconstrucción de escena, nubes de puntos o mallas 3D en aplicaciones de escaneo de interiores y exteriores.
- Realidad aumentada y efectos de profundidad: permite segmentar primer plano y fondo en tiempo real para insertar objetos virtuales con oclusión correcta en aplicaciones móviles o de escritorio con GPU de consumo.
- Automoción y robótica: estimación de distancia a obstáculos a partir de cámaras monocolor, útil en sistemas de asistencia a la conducción o navegación de robots de bajo coste donde no hay LiDAR.
- Edición de imagen y vídeo: generación de mapas de profundidad para desenfoque de fondo (bokeh), reiluminación o composición de capas en herramientas de postproducción.
- Evaluación de modelos de profundidad: al ser una copia FP16 validada frente al original, sirve como referencia de despliegue ligero en benchmarks y comparativas de precisión de profundidad.
- Despliegue en dispositivos con VRAM limitada: su tamaño reducido (671,96 MB de pesos) permite ejecutarlo en GPU de consumo como la RTX 5060 Ti citada por el autor, facilitando prototipado local sin infraestructura de servidor.
- Procesamiento por lotes de imágenes en servidores: la reducción de tamaño a la mitad abarata el almacenamiento y la transferencia en pipelines que procesan grandes volúmenes de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión de profundidad en la información disponible. La única validación reportada por el autor es de equivalencia funcional entre el checkpoint original y la copia FP16, no de precisión absoluta:

| Modo | Tensores | Llamadas golden | Muestras DAVIS |
|---|---:|---:|---:|
| portable | 406 | 1 | 5 |
| kernels | 455 | 1 | 5 |

Según el autor, en una RTX 5060 Ti el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores del runner, salidas golden y resultados DAVIS idénticos en cada modo. Las comprobaciones DAVIS comparan solo las salidas, sin evaluar la precisión de la profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 671,96 MB en FP16, el modelo cabe holgadamente en GPU de consumo, aunque el consumo total depende de la resolución de entrada y del modo de inferencia.
- GPU recomendadas: el autor valida en una RTX 5060 Ti; por tamaño, cualquier GPU NVIDIA con soporte CUDA FP16 y al menos varios GB de VRAM debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, según la validación del autor en RTX 5060 Ti.
- Opciones de despliegue: el repositorio usa la librería FastForks; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| da3mono-large-fp16 (este) | No disponible | No aplica (visión) | Equivalente al original en validación DAVIS (5 muestras) | Apache-2.0 | Hugging Face, repo de 0,7 GB |
| depth-anything/DA3MONO-LARGE (original) | No disponible | No aplica (visión) | Referencia de precisión del que deriva | Apache-2.0 | Hugging Face |
| Otros modelos de depth estimation (p. ej. familia Depth Anything anterior) | No disponible en la información proporcionada | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo original del que deriva esta conversión.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de visión, puede heredar sesgos del dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la estimación de profundidad puede producir mapas poco fiables en escenas fuera de distribución, con oclusiones severas o iluminación extrema.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin entrada de texto); las limitaciones vendrían de la resolución de imagen admitida, que no se detalla.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el repositorio incluye un archivo NOTICE y una licencia específica para el script de conversión (LICENSE-conversion, Apache-2.0).
- Caveats para producción: la validación DAVIS se hizo con solo 5 muestras y sin evaluar la precisión de la profundidad; para aplicaciones críticas conviene validar con el checkpoint original en FP32 o con un conjunto de evaluación propio. El autor recomienda usar el checkpoint original para precisión completa. La conversión no incluye reentrenamiento, por lo que cualquier cambio de comportamiento respecto al original sería un defecto de la conversión, no una mejora.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/da3mono-large-fp16
- Modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE
- README del modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE/blob/f465978e618db8cc79c83b8bbf24964857db1875/README.md
- Checkpoint original: https://huggingface.co/depth-anything/DA3MONO-LARGE/resolve/f465978e618db8cc79c83b8bbf24964857db1875/model.safetensors
- Script de conversión incluido en el repo: convert_fp16.py (referenciado en la model card)
- Archivo NOTICE y licencias del repo: LICENSE, LICENSE-conversion, NOTICE (referenciados en la model card)
