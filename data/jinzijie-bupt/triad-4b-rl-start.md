# jinzijie-bupt/TRIAD-4B-RL-start

## Resumen

TRIAD-4B-RL-start es un modelo multimodal de vídeo-texto desarrollado por jinzijie-bupt, obtenido a partir de Qwen3-VL-4B-Instruct mediante ajuste supervisado y 400 pasos de aprendizaje por refuerzo con una recompensa basada en IoU. Su tarea principal es el grounding temporal de eventos en vídeo (moment retrieval y highlight detection): localizar los intervalos de tiempo en los que ocurre el evento descrito por una consulta textual.

El modelo se publica como el punto de partida y la línea base frente a la que se compara TRIAD-4B en el artículo asociado, por lo que está pensado para quien quiera reproducir la comparación o entrenar objetivos propios. Con 4.437.815.808 parámetros, licencia Apache-2.0 y pesos en safetensors, es una alternativa ligera para tareas de recuperación temporal de momentos sin necesidad de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-language con encoder de vídeo/imagen) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el ejemplo de la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de Qwen3-VL-4B-Instruct: un transformer multimodal capaz de procesar entradas de imagen y vídeo junto con texto, con un processor específico (`AutoProcessor`) que aplica la plantilla de chat e incluye el parámetro `fps` para muestrear los fotogramas del vídeo. El modelo generativo produce respuestas en texto con un formato de intervalo explícito, `<answer>12 to 18</answer>`, que se interpreta como inicio y fin en segundos.

El entrenamiento consistió en ajuste supervisado sobre los conjuntos QVHighlights, Charades-STA y ActivityNet Captions, seguido de 400 pasos de RL con recompensa de IoU. La model card indica que las tres respuestas (para el modo de comparación de TRIAD) provienen de las probabilidades sobre los intervalos, que el repositorio de código interpreta; el uso con un único intervalo se puede hacer con `transformers` estándar. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de esos tres nombres.

## Capacidades

- Grounding temporal de eventos en vídeo: devuelve el intervalo de inicio y fin (en segundos) del evento descrito por una consulta textual.
- Moment retrieval: localización de un segmento que coincide con una consulta.
- Highlight detection: puntuación de fragmentos relevantes dentro de un vídeo.
- Procesamiento de vídeo con muestreo configurable mediante `fps` (el ejemplo usa 2 fps).
- Generación de texto en inglés con formato estructurado de intervalo (`<answer>... to ...</answer>`).
- Salida probabilística sobre intervalos cuando se usa el código del repositorio, lo que permite obtener varias respuestas candidatas.
- No se documenta tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Búsqueda de momentos en archivos de vídeo: dada una consulta como "una ballena salta fuera del agua", el modelo devuelve el tramo temporal exacto, útil para indexar contenido audiovisual.
- Edición y generación de clips: el intervalo devuelto sirve para recortar automáticamente los segmentos relevantes en un pipeline de edición.
- Sistemas de recomendación y resúmenes de vídeo: la detección de highlights permite realizar listas de los fragmentos más relevantes de un vídeo largo.
- Análisis deportivo o de vigilancia: localización de eventos concretos en grabaciones con etiquetas textuales, reduciendo el tiempo de revisión manual.
- Moderación de contenido: identificación de fragmentos que contienen eventos descritos por una política textual.
- Investigación en multimodalidad: punto de partida para entrenar objetivos propios o reproducir la comparación con TRIAD-4B sobre QVHighlights, Charades-STA y ActivityNet Captions.
- Aplicaciones de accesibilidad: localización de contenido para describir o subtitular fragmentos concretos de vídeo.

## Benchmarks y rendimiento

QVHighlights (en %, evaluación sobre la lista ordenada; HD y HIT@1 al umbral "very good"):

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-4B-RL-start | 82.00 | 68.71 | 61.75 | 44.51 | 74.19 |
| val | TRIAD-4B | 82.90 | 70.71 | 66.42 | 46.73 | 77.94 |
| test | TRIAD-4B-RL-start | 81.52 | 66.47 | 60.92 | 44.49 | 73.67 |
| test | TRIAD-4B | 82.36 | 67.44 | 65.19 | 46.61 | 77.82 |

QV-M² (consultas de test con varios intervalos coincidentes; ninguno de los modelos fue entrenado con anotaciones de QV-M²): mAP 32.33 para TRIAD-4B-RL-start y 40.96 para TRIAD-4B.

Benchmarks de intervalo único (en %):

| Benchmark | Modelo | R@0.3 | R@0.5 | R@0.7 | mIoU |
|---|---|---:|---:|---:|---:|
| Charades-STA | TRIAD-4B-RL-start | 85.2 | 76.0 | 58.1 | 65.3 |
| Charades-STA | TRIAD-4B | 85.5 | 76.3 | 58.2 | 65.5 |
| ActivityNet Captions | TRIAD-4B-RL-start | 72.1 | 55.3 | 35.8 | 52.6 |
| ActivityNet Captions | TRIAD-4B | 71.2 | 53.9 | 35.1 | 52.0 |

ActivityNet Captions se evalúa con respuestas greedy sobre val_2; la model card indica que TRIAD pierde aproximadamente un punto en ese conjunto.

## Requisitos de hardware

- VRAM estimada: con pesos en bfloat16 y 4.437.815.808 parámetros, sekitar 8,9 GB solo para pesos; el repositorio ocupa 8,9 GB. El consumo real depende del número de fotogramas muestreados y de la longitud de la secuencia de vídeo.
- GPU recomendadas: GPU con al menos 16 GB de VRAM para inferencia cómoda en bfloat16 (por ejemplo RTX 4090, A100 o H100). No se dispone de mediciones publicadas por modelo.
- GPU consumer: cabe en tarjetas consumer de 16 GB o más si se ajusta el número de fotogramas; en tarjetas de 8 GB sería necesario cuantizar, aunque no se documentan cuantizaciones específicas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo oficial); el repositorio de código `jinzijie-bupt/TRIAD` para el modo de múltiples intervalos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | QVHighlights val mAP | QVHighlights val R@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---:|---|
| TRIAD-4B-RL-start | 4.437.815.808 | No disponible | 61.75 | 82.00 | Apache-2.0 | Hugging Face |
| TRIAD-4B | No disponible | No disponible | 66.42 | 82.90 | No disponible | Hugging Face |
| Qwen3-VL-4B-Instruct | No disponible en la informacion | No disponible | No disponible | No disponible | Apache-2.0 (segun la model card) | Hugging Face |

El único comparable directo documentado es TRIAD-4B, que supera a TRIAD-4B-RL-start en QVHighlights (mAP 66.42 frente a 61.75 en val), QV-M² (40.96 frente a 32.33) y Charades-STA, mientras que TRIAD-4B-RL-start mejora ligeramente en ActivityNet Captions (mIoU 52.6 frente a 52.0).

## Limitaciones y advertencias

- La model card recomienda usar TRIAD-4B para cualquier uso distinto de entrenar objetivos propios o reproducir la comparación.
- El modelo está entrenado y evaluado en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no se documenta en la información disponible, pero el modelo genera intervalos numéricos que pueden ser imprecisos o inexistentes.
- El rendimiento en intervalos múltiples (QV-M²) es notablemente inferior al de respuestas con un único intervalo.
- La evaluación en ActivityNet Captions se realizó con respuestas greedy sobre val_2, con una pérdida de aproximadamente un punto respecto a TRIAD-4B.
- Licencia Apache-2.0 heredada de Qwen3-VL-4B-Instruct; los conjuntos de datos de entrenamiento (QVHighlights, Charades-STA, ActivityNet Captions) tienen sus propias condiciones de uso.
- No se documenta la longitud de contexto ni el coste computacional en función del número de fotogramas procesados.
- No hay resultados publicados de benchmarks en la información disponible fuera de los de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-4B-RL-start
- Modelo TRIAD-4B: https://huggingface.co/jinzijie-bupt/TRIAD-4B
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Página del proyecto: https://jinzijie-bupt.github.io/TRIAD/
- Repositorio de código: https://github.com/jinzijie-bupt/TRIAD
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
