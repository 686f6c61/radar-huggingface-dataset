# fastforks/vitpose-base-fp16

## Resumen

vitpose-base-fp16 es una conversión a float16 del modelo de estimación de pose humana usyd-community/vitpose-base, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint original con 73 de sus 209 tensores en coma flotante reducidos a precisión de 16 bits, mientras que el resto (estadísticas de normalización, embeddings, tensores 0-d y 1-d y todo lo que cuelga de `head.`) permanece en float32. El resultado pasa de 360 MB a 189 MB, una reducción de aproximadamente el 47,5 % en el peso del fichero.

El modelo subyacente, ViTPose-Base, es un transformer de visión (ViT) dedicado a la detección de keypoints —esqueleto humano— sobre imágenes, desarrollado por el grupo USYD. La relevancia de esta ficha concreta es de infraestructura: permite cargar el detector de pose en pipelines que trabajan en fp16 sobre CUDA con la garantía de que la salida es byte a byte idéntica a la del original en float32, según la verificación incluida en la model card.

Es un artefacto de nicho orientado a quien ya usa fastforks como runner: fuera de ese ecosistema se comporta como un safetensors convencional cuyos tensores fp16 se castean al dtype del modelo al hacer `load_state_dict`. La licencia Apache-2.0 se mantiene y la autoría intelectual sigue en los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para estimación de pose; checkpoint derivado de usyd-community/vitpose-base |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el fichero pesa 189,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (73 de 209 tensores en coma flotante); resto en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`vitpose-base-fp16.safetensors`, 188 958 196 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del ViTPose-Base original: un Vision Transformer que procesa la imagen y produce mapas de calor de keypoints junto con cajas y puntuaciones. Esta publicación no entrena nada; aplica una conversión determinista de float32 a float16 mediante el script `convert_fp16.py` de fastforks (commit `ab4505eba`), con la opción `--keep head.` para preservar en float32 la cabeza del modelo. La política de conversión es selectiva: se mantienen en float32 los tensores que float16 alteraría de forma apreciable (valores con |x| > 65504 o error relativo > 1e-3), los embeddings de posición y token, los tensores de dimensión 0 y 1 y las estadísticas de normalización. Los nombres de clave, las formas y los tensores enteros no cambian.

La verificación documentada compara la salida de este fichero con la del original en dos modos (portable y kernels) sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130. En ambos modos la salida es idéntica a la del float32 original y el test golden pasa: por ejemplo, en modo portable los keypoints dan un error medio/máximo de 0,04147/0,384 frente a los límites 0,13/0,75, y las cajas dan 0/0. No hay datos sobre el dataset de entrenamiento original ni sobre el número de tokens o imágenes usadas, porque la model card no los incluye.

## Capacidades

- Estimación de pose humana: detección de keypoints sobre imágenes, con salida de coordenadas, cajas y puntuaciones de confianza.
- Producción de mapas de calor de keypoints y puntuaciones por keypoint.
- Ejecución en float16 sobre CUDA dentro del runner de fastforks, con resultado idéntico al original en float32.
- Carga como safetensors estándar fuera de fastforks, con casteo automático de los tensores fp16 al dtype del modelo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la tarea de pose.

## Casos de uso

- Análisis de movimiento deportivo: cargar el modelo en fp16 para estimar la posición de articulaciones en secuencias de vídeo de entrenamiento, reduciendo el peso en memoria del checkpoint a la mitad respecto al original.
- Control de calidad en vídeo y streaming: usar la salida de keypoints y puntuaciones para detectar encuadres incorrectos o personas mal posicionadas en un pipeline de producción, aprovechando que la salida fp16 es idéntica a la float32.
- Preprocesado para animación y avatares: extraer esqueletos por fotograma como entrada de un sistema de retargeting o de animación procedural, donde el tamaño reducido del checkpoint simplifica el despliegue en varios nodos.
- Investigación en visión por computador: servir como referencia fp16 reproducible para comparar implementaciones de inferencia, dado que la model card incluye hashes SHA-256 y resultados de verificación por modo.
- Despliegue en GPUs de gama consumer: el fichero de 189 MB cabe holgadamente en tarjetas con 8 GB o menos, lo que permite ejecutar el detector de pose en estaciones de trabajo modestas para tareas de etiquetado o prototipado.
- Evaluación de ergonomía en puestos de trabajo: estimar posturas a partir de imágenes de cámara para señalar ángulos o posiciones de riesgo, integrando el modelo en un servicio de análisis por lotes.

## Benchmarks y rendimiento

La model card no publica métricas de precisión de pose (AP, PCK, etc.) sobre datasets estándar. Lo que sí documenta es la verificación numérica de la conversión frente al original:

| Modo | Metrica | Este fichero (medio / max) | Original (medio / max) | Salida vs original |
|---|---|---|---|---|
| portable | keypoints | 0,04147 / 0,384 (límite 0,13 / 0,75) | 0,04147 / 0,384 | idéntica |
| portable | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica |
| portable | keypoint_scores | 0,004217 / 0,01836 (límite 0,012 / 0,068) | 0,004217 / 0,01836 | idéntica |
| portable | scores | 0,000154 / 0,000262 (límite 0,0061 / 0,012) | 0,000154 / 0,000262 | idéntica |
| kernels | keypoints | 0,03024 / 0,1762 (límite 0,13 / 0,75) | 0,03024 / 0,1762 | idéntica |
| kernels | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica |
| kernels | keypoint_scores | 0,002582 / 0,01417 (límite 0,012 / 0,068) | 0,002582 / 0,01417 | idéntica |
| kernels | scores | 0,000866 / 0,001391 (límite 0,0061 / 0,012) | 0,000866 / 0,001391 | idéntica |

No se han publicado resultados de benchmarks de precisión de pose en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 189 MB; con activaciones y buffers de inferencia el consumo es de pocos GB, aunque la cifra exacta no está documentada.
- GPU recomendadas: la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti; cualquier GPU CUDA compatible con torch 2.14.1+cu130 debería servir. Para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño del fichero.
- Opciones de despliegue: runner de fastforks (modos portable y kernels); fuera de él, carga como safetensors estándar con `load_state_dict` y casteo al dtype del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitpose-base-fp16 (este) | no disponible (189 MB) | no aplica | float16 selectivo | Apache-2.0 | Hugging Face, runner fastforks |
| usyd-community/vitpose-base | no disponible (360 MB) | no aplica | float32 | Apache-2.0 | Hugging Face |
| usyd-community/vitpose-base-simple | no disponible | no aplica | float32 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la información disponible no incluye otros detectores de pose con los que contrastar parámetros o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso conversacional es ajeno a su función.
- La conversión no ha sido validada más allá de la verificación numérica documentada en una única GPU (RTX 5060 Ti) y una única versión de torch (2.14.1+cu130).
- Fuera del runner de fastforks, el comportamiento depende del casteo de `load_state_dict`; no se garantiza la identidad byte a byte con el original en otros entornos.
- La model card advierte de que fastforks no está afiliado a los autores originales; la autoría intelectual y el copyright permanecen en usyd-community.
- No hay información sobre sesgos del detector de pose (por ejemplo, sesgos demográficos o de encuadre) ni sobre su robustez en condiciones de iluminación u oclusión adversas.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de keypoints erróneos en imágenes fuera de distribución; las puntuaciones de confianza deben usarse como filtro.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y el NOTICE que describe el cambio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/vitpose-base-fp16
- Modelo base: https://huggingface.co/usyd-community/vitpose-base/tree/95be2991424e646950d656bb7fc15ec9be119700
- Variante simple del modelo base: https://huggingface.co/usyd-community/vitpose-base-simple
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` en el repositorio fastforks (commit `ab4505eba`)
