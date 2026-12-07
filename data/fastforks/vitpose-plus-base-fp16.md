# fastforks/vitpose-plus-base-fp16

## Resumen

vitpose-plus-base-fp16 es una conversión a float16 del modelo de estimación de pose humana usyd-community/vitpose-plus-base, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos del ViTPose+ original, con 145 de sus 353 tensores en coma flotante convertidos a float16 para reducir el tamaño del repositorio de 501,6 MB a 259,8 MB (aproximadamente la mitad). El modelo resuelve la detección de keypoints (articulaciones) y cajas del cuerpo en imágenes, una tarea clásica de visión por computador con aplicaciones en análisis deportivo, robótica, animación y monitorización.

La relevancia de esta ficha es doble. Por un lado, documenta una variante de cuantización de un backbone ViT para pose, útil para quien necesite reducir el peso en disco o la memoria de inferencia manteniendo la fidelidad numérica. Por otro lado, la model card es inusualmente rigurosa: incluye hashes SHA-256, el script de conversión determinista y una verificación tensor a tensor contra el original en dos modos de ejecución (portable y kernels), con resultados idénticos. Esa trazabilidad es el principal valor añadido frente al modelo base.

El modelo base pertenece a la familia ViTPose+, una arquitectura transformer de visión (ViT) para estimación de pose, desarrollada por el grupo de investigación usyd-community. Esta conversión concreta está pensada para ejecutarse con el runner de fastforks sobre CUDA en float16, aunque el fichero safetensors también es cargable de forma estándar con `load_state_dict`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) para estimación de pose, variante ViTPose+ base |
| Parámetros totales | no disponible (el tamaño del fichero float16 es de 259,8 MB; el original float32, 501,6 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | float16 (145 de 353 tensores flotantes); el resto permanece en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`vitpose-plus-base-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un ViTPose+, un transformer de visión que procesa la imagen y produce keypoints y cajas del cuerpo. Esta publicación no entrena ni ajusta el modelo: solo convierte a float16 los tensores que toleran la reducción de precisión sin degradar la salida. La conversión es determinista y se realizó con el script `convert_fp16.py` del repositorio fastforks (commit `cb2a142b8`), invocado con `--keep head.` para preservar en float32 los tensores bajo el prefijo `head.`, que el runner de fastforks calcula en float32 (los pliega en una convolución y los reempaqueta para un kernel). También se mantienen en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3).

Los nombres de claves, las formas y los tensores enteros se conservan sin cambios. La verificación documentada carga el fichero en float16 sobre CUDA (NVIDIA GeForce RTX 5060 Ti, torch 2.14.1+cu130) y compara cada tensor que el runner mantiene (parámetros, buffers y copias de kernel plegadas y reempaquetadas) contra el original: el resultado es byte a byte idéntico en modo portable y en modo kernels. El test golden del modelo pasa con los mismos errores medios y máximos que el original, lo que confirma que la cuantización no introduce desviación medible en la salida.

## Capacidades

- Estimación de pose humana: detección de keypoints (articulaciones) y de cajas del cuerpo sobre imágenes.
- Salida con puntuaciones: el modelo devuelve `keypoints`, `boxes`, `keypoint_scores` y `scores`, según los tensores verificados en la model card.
- Ejecución en float16 sobre CUDA con el runner de fastforks, en modos portable y kernels.
- Carga estándar como safetensors: sin fastforks, `load_state_dict` convierte los tensores float16 al dtype del modelo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No se documentan modos especiales (thinking, visión adicional, audio) más allá de la tarea de pose.

## Casos de uso

- Análisis deportivo: extraer keypoints de fotogramas de vídeo para calcular ángulos articulares y trayectorias de movimiento; el modelo es adecuado porque su salida incluye puntuaciones de confianza por keypoint que permiten filtrar detecciones poco fiables.
- Animación y captura de movimiento: usar los keypoints y cajas como entrada para rigging o retargeting en pipelines de producción; la reducción a float16 baja el peso en disco a la mitad, lo que facilita distribuirlo en equipos de artistas.
- Robótica e interacción persona-máquina: estimar la pose de una persona en tiempo real desde la cámara de un robot; el formato float16 y la verificación en CUDA lo hacen apto para despliegue en GPUs de gama media.
- Monitorización de seguridad en entornos industriales: detectar posturas de riesgo o caídas a partir de keypoints; las cajas y puntuaciones permiten umbralizar y reducir falsos positivos.
- Investigación en visión por computador: servir como baseline reproducible de ViTPose+ con pesos de menor tamaño y hashes verificables, útil para comparar experimentos sin descargar el original float32.
- Aplicaciones móviles o de borde con GPU: desplegar el modelo en dispositivos con memoria limitada gracias a los 259,8 MB del fichero, siempre que el runtime soporte safetensors y float16.
- Preprocesado en pipelines de datos: generar anotaciones de pose a gran escala sobre un corpus de imágenes antes de entrenar otros modelos, aprovechando la fidelidad numérica verificada frente al original.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (AP, PCK, MMLU, HumanEval u otros). Lo que sí documenta es una verificación de fidelidad numérica frente al modelo original, con los errores medios y máximos de la salida:

| Modo | Métrica | Este fichero (media / máx.) | Original (media / máx.) | Salida vs. original | Resultado |
|---|---|---|---|---|---|
| portable | keypoints | 0,02567 / 0,1489 (límite 0,13 / 0,75) | 0,02567 / 0,1489 | idéntica | PASS |
| portable | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica | PASS |
| portable | keypoint_scores | 0,000886 / 0,003265 (límite 0,012 / 0,068) | 0,000886 / 0,003265 | idéntica | PASS |
| portable | scores | 0,000793 / 0,001432 (límite 0,0061 / 0,012) | 0,000793 / 0,001432 | idéntica | PASS |
| kernels | keypoints | 0,08061 / 0,4972 (límite 0,13 / 0,75) | 0,08061 / 0,4972 | idéntica | PASS |
| kernels | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica | PASS |
| kernels | keypoint_scores | 0,00366 / 0,01521 (límite 0,012 / 0,068) | 0,00366 / 0,01521 | idéntica | PASS |
| kernels | scores | 0,003822 / 0,007043 (límite 0,0061 / 0,012) | 0,003822 / 0,007043 | idéntica | PASS |

No se han publicado resultados de benchmarks de precisión de pose (AP, PCK) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 259,8 MB en float16, por lo que la VRAM necesaria será del orden de unos pocos cientos de MB más el espacio de activaciones, que depende de la resolución de entrada.
- GPU recomendadas: la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti; cualquier GPU CUDA con soporte de float16 debería servir. No se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, según la verificación en RTX 5060 Ti; el tamaño del fichero es compatible con GPUs de gama media y baja.
- Opciones de despliegue: runner de fastforks (modos portable y kernels) sobre CUDA en float16; carga estándar con `load_state_dict` desde safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitpose-plus-base-fp16 (esta ficha) | no disponible (259,8 MB en float16) | no aplica | fidelidad idéntica al original en la verificación documentada | Apache-2.0 | Hugging Face (fastforks) |
| usyd-community/vitpose-plus-base | no disponible (501,6 MB en float32) | no aplica | referencia original | Apache-2.0 | Hugging Face (usyd-community) |
| Otras variantes ViTPose de usyd-community | no disponible | no aplica | no disponible | Apache-2.0 (según metadatos citados) | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación se limita al modelo base y a variantes de la misma familia.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda cualquier sesgo o limitación del ViTPose+ original, que no se documenta en esta ficha.
- Riesgo de alucinación en el sentido de detecciones falsas: como todo estimador de pose, puede producir keypoints con baja confianza en oclusiones o posturas extremas; conviene usar los umbrales de `keypoint_scores` y `scores`.
- La cuantización float16 se aplicó solo a 145 de 353 tensores; los tensores bajo `head.` y otros sensibles permanecen en float32, de modo que el ahorro de memoria es parcial.
- La verificación se realizó en una única GPU (RTX 5060 Ti) y una única versión de torch (2.14.1+cu130); el comportamiento en otros entornos no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks, que no están afiliados a los autores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07; no hay evidencia de uso en producción.
- No soporta texto, código ni tareas lingüísticas: no debe evaluarse con benchmarks de lenguaje.
- La fecha de creación indicada (2026-12-07) es futura respecto a la mayoría de referencias habituales; conviene verificar la vigencia del repositorio antes de depender de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/vitpose-plus-base-fp16
- Modelo base: https://huggingface.co/usyd-community/vitpose-plus-base/tree/92be54d7a29e42fad47b6e2ca01dd9e685a61e0d
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia citada: https://huggingface.co/usyd-community/vitpose-base-simple
- Script de conversión: `convert_fp16.py` (en el repositorio fastforks, `tools/convert_fp16.py`, commit `cb2a142b8`)
