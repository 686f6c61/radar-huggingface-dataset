# fastforks/vitpose-plus-small-fp16

## Resumen

vitpose-plus-small-fp16 es una conversión a float16 del modelo de estimación de pose humana usyd-community/vitpose-plus-small, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo checkpoint original (ViTPose+, variante small) con los pesos cuantizados a media precisión, manteniendo en float32 aquellas tensores sensibles (estadísticas de normalización, embeddings, tensores 0-d/1-d y los tensores bajo el prefijo `head.`) que se degradarían con float16.

El modelo base ViTPose+ es un estimador de pose 2D basado en un backbone transformer ViT (Vision Transformer) con un cabezal de decodificación de keypoints. La variante small reduce el número de parámetros y el coste computacional respecto a las variantes base y large, lo que la hace adecuada para inferencia en tiempo real o en hardware modesto. El repo ocupa 0,1 GB y el archivo de pesos resultante pesa 71,9 MB frente a los 132,6 MB del original en float32.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de cuantización reproducible y verificado (el autor demuestra que la salida es idéntica a la del modelo original en float32 en sus pruebas golden), y por otro ilustra el patrón de publicación de pesos "fastforks", pensado para cargarse directamente en float16 sobre CUDA sin pérdida medible de precisión en las métricas de keypoints y bounding boxes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para estimación de pose 2D (ViTPose+) |
| Parámetros totales | no disponible (variante "small" del ViTPose+; el archivo de pesos ocupa 71,9 MB en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | float16 (145 de 353 tensores en fp16; el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`vitpose-plus-small-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es ViTPose+, un estimador de pose humana 2D que emplea un backbone Vision Transformer y un cabezal de decodificación de keypoints. La variante small reduce la profundidad y el ancho del transformer respecto a las variantes mayores, lo que disminuye el coste de inferencia a cambio de una precisión algo menor. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino específicas en la información proporcionada.

Esta publicación concreta no reentrena ni modifica la arquitectura: aplica una conversión determinista de float32 a float16 tensor a tensor. El script `convert_fp16.py` (commit `ab4505eba` del repositorio fastforks) redondea cada valor float32 a float16, pero conserva en float32 los tensores que float16 alteraría de forma apreciable (valores con |x| > 65504 o error relativo > 1e-3), las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, y todos los tensores bajo `head.`, que el runner de fastforks computa en float32 plegándolos en una convolución y repackeándolos para un kernel. Los nombres de claves, las formas y los tensores enteros se mantienen sin cambios.

## Capacidades

- Estimación de pose humana 2D: detección de keypoints (puntos articulares) sobre imágenes de personas.
- Detección de bounding boxes de personas, con salida de cajas y puntuaciones asociadas.
- Puntuaciones de confianza por keypoint (`keypoint_scores`) y por instancia (`scores`).
- Inferencia en float16 sobre CUDA con precisión numérica verificada frente al original en float32.
- Compatible con carga estándar mediante `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Análisis de movimiento deportivo: el modelo detecta keypoints de articulaciones en vídeo o secuencia de imágenes, lo que permite calcular ángulos y trayectorias para evaluación técnica de gestos deportivos. Su tamaño reducido (71,9 MB en fp16) facilita el despliegue en estaciones de análisis locales.
- Monitorización de ergonomía en puestos de trabajo: a partir de imágenes de cámara, se estiman posturas y se alerta de posiciones de riesgo. La variante small permite ejecución en tiempo real en GPU de gama media.
- Animación y captura de movimiento: extracción de esqueletos 2D para rigging o retargeting en pipelines de animación, donde la latencia baja y el reducido consumo de memoria del fp16 son ventajosos.
- Control de calidad en fabricación: verificación de posturas de operarios en líneas de montaje para detectar gestos inseguros, integrable en sistemas de visión industrial con CUDA.
- Investigación en visión por computador: modelo de referencia ligero para experimentos de estimación de pose, con la ventaja de que la conversión fp16 está verificada byte a byte frente al original.
- Aplicaciones de realidad aumentada: superposición de elementos gráficos sobre el cuerpo del usuario en tiempo real, donde el bajo peso del checkpoint reduce el tiempo de carga en dispositivos con GPU integrada.
- Preprocesado para modelos de acción o gesto: los keypoints y cajas generados sirven como entrada a clasificadores de comportamiento, aprovechando la salida estructurada del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (AP, AR, mAP de keypoints) en la información disponible. La model card sí incluye una verificación numérica de la conversión frente al original en float32, con los errores medios y máximos medidos contra la salida de referencia almacenada:

| Modo | Métrica | Error medio / máximo (este archivo) | Error medio / máximo (original) | Salida vs original | Resultado |
|---|---|---|---|---|---|
| portable | keypoints | 0,01398 / 0,06365 (límite 0,13 / 0,75) | 0,01398 / 0,06365 | idéntica | PASS |
| portable | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica | PASS |
| portable | keypoint_scores | 0,001806 / 0,008797 (límite 0,012 / 0,068) | 0,001806 / 0,008797 | idéntica | PASS |
| portable | scores | 0,000897 / 0,001593 (límite 0,0061 / 0,012) | 0,000897 / 0,001593 | idéntica | PASS |
| kernels | keypoints | 0,03953 / 0,2512 (límite 0,13 / 0,75) | 0,03953 / 0,2512 | idéntica | PASS |
| kernels | boxes | 0 / 0 (límite 1e-06 / 1e-06) | 0 / 0 | idéntica | PASS |
| kernels | keypoint_scores | 0,003059 / 0,01448 (límite 0,012 / 0,068) | 0,003059 / 0,01448 | idéntica | PASS |
| kernels | scores | 0,001024 / 0,001719 (límite 0,0061 / 0,012) | 0,001024 / 0,001719 | idéntica | PASS |

La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que todos los tensores que el runner mantiene (parámetros, buffers y copias plegadas/repackeadas del kernel) son byte-idénticos en modo portable y kernels.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 71,9 MB en fp16, por lo que la huella de pesos es inferior a 100 MB; el consumo total depende del tamaño de la imagen de entrada y del batch, pero es reducido y cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se hizo en una RTX 5060 Ti. También es viable en GPUs de gama de entrada y en GPUs integradas con soporte CUDA.
- Cabe en GPU de consumo: sí, en todas las NVIDIA consumer recientes (RTX 30xx, 40xx, 50xx) e incluso en modelos con poca VRAM.
- Opciones de despliegue: el modelo está pensado para el runner de fastforks (carga directa en float16 sobre CUDA). Sin fastforks, es un safetensors estándar que se puede cargar con PyTorch mediante `load_state_dict`, que castea los tensores fp16 al dtype del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fastforks/vitpose-plus-small-fp16 | ViTPose+ small, fp16 | no disponible (71,9 MB en fp16) | safetensors | Apache-2.0 | Conversión verificada, salida idéntica al original |
| usyd-community/vitpose-plus-small | ViTPose+ small, fp32 | no disponible (132,6 MB en fp32) | safetensors | Apache-2.0 | Modelo base original, sin cuantizar |
| Otras variantes ViTPose+ (base/large) | ViTPose+ | mayores que small | safetensors | Apache-2.0 | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo (AP/AR) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto, no soporta tool calling ni razonamiento; su uso queda limitado a estimación de pose y detección de personas.
- La variante small sacrifica precisión frente a las variantes base y large de ViTPose+; no se dispone de cifras concretas de esa pérdida.
- La conversión a float16 conserva en float32 los tensores sensibles, pero el uso fuera del runner de fastforks requiere comprobar que el `load_state_dict` castea correctamente los tensores fp16 al dtype del modelo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de keypoints espurios en imágenes con oclusiones, personas parcialmente visibles o resoluciones bajas.
- Sesgos: no documentados en la información disponible; como todo estimador de pose, puede degradarse en posturas atípicas, cuerpos no estándar o condiciones de iluminación adversas.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión fp16 es de los mantenedores de fastforks.
- fastforks no está afiliado a los autores del modelo base; la model card lo indica explícitamente.
- No se documentan limitaciones de idioma (no aplica) ni de longitud de contexto (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vitpose-plus-small-fp16
- Modelo base: https://huggingface.co/usyd-community/vitpose-plus-small/tree/0c30b6534bb621af0162b481176742577264e36e
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
- Evidencia de licencia del modelo base: https://huggingface.co/usyd-community/vitpose-base-simple
