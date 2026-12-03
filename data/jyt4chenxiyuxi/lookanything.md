# JYT4chenxiyuxi/LookAnything

## Resumen

LookAnything es un modelo fundacional de seguimiento de mirada (gaze following) desarrollado conjuntamente por la Sun Yat-Sen University, Tencent Robotics X, el Futian Laboratory, la Hong Kong Polytechnic University y la Tsinghua University. Se presenta como un modelo vision-language de instrucciones que unifica en un solo sistema la localización del objetivo de la mirada, su descripción y el razonamiento sobre ella, sustituyendo los pipelines especializados tradicionales por un único modelo generativo.

La innovación central son las *gaze-prior queries* aprendibles: representaciones latentes que capturan profundidad de escena, información de la cabeza de origen y geometría del objetivo mediante supervisión auxiliar. Esto elimina la necesidad de recortes de cabeza externos o mapas de profundidad en inferencia, ya que los decodificadores auxiliares pueden descartarse una vez entrenados. El modelo produce puntos, cajas, mapas de calor y respuestas en lenguaje natural.

El checkpoint publicado, LA-2B, ocupa 4,15 GiB y se distribuye bajo licencia Apache 2.0. El modelo se acompaña del dataset HoliGaze (311K pares pregunta-respuesta, con un conjunto de evaluación verificado por humanos de 8K muestras sobre 6.143 imágenes) que cubre nueve tareas de mirada en cinco dimensiones de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con gaze-prior queries aprendibles y decodificadores auxiliares (profundidad, cabeza, geometria del objetivo) |
| Parametros totales | aproximadamente 2B (checkpoint LA-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone) y .pt (attend_thing_aux.pt) |

## Arquitectura y entrenamiento

LookAnything es un modelo vision-language de instrucciones construido sobre un backbone transformer multimodal (configuración en `backbone/config.json`, no detallada en la información disponible). Sobre el backbone se añaden *gaze-prior queries* aprendibles que se entrenan con supervisión auxiliar de profundidad, cabeza y geometría del objetivo; estos decodificadores auxiliares solo se usan durante el entrenamiento y pueden omitirse en inferencia, de modo que el modelo final opera sin necesidad de recortes de cabeza ni mapas de profundidad externos.

El entrenamiento se apoya en el dataset HoliGaze, compuesto por 311K pares pregunta-respuesta: un corpus de entrenamiento de 303K muestras y HoliGaze-Bench, un conjunto de evaluación de 8K muestras verificado por humanos sobre 6.143 imágenes. El dataset abarca nueve tareas de mirada agrupadas en cinco dimensiones de capacidad (comprensión del objetivo, comprensión de la fuente, razonamiento espacial, interacción social y respondibilidad de consultas). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Localización del objetivo de la mirada mediante puntos y cajas delimitadoras.
- Generación de mapas de calor de mirada.
- Descripción en lenguaje natural del objetivo y de la fuente de la mirada.
- Razonamiento espacial sobre la mirada: orientación de profundidad y reconocimiento de dirección.
- Detección de contacto visual (gaze contact) para interacción social.
- Reconocimiento de referencias ambiguas y verificación de presencia en consultas de mirada.
- Respuestas en lenguaje natural a preguntas abiertas y de elección múltiple sobre escenas.
- Seguimiento de instrucciones multimodales (modelo vision-language instruction-following).
- Despliegue en robótica real (demostrado en un robot Unitree G1).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Robótica social y asistencial: el modelo permite a un robot identificar hacia dónde mira una persona y responder en consecuencia; la model card documenta un despliegue real en un Unitree G1, lo que lo hace adecuado para interacción humano-robot en entornos domésticos o de servicio.
- Analítica de atención en entornos comerciales: procesar imágenes de cámaras para estimar el objetivo de la mirada de los viandantes y generar mapas de calor agregados, útil para estudios de disposición de producto y señalética.
- Accesibilidad para personas con movilidad reducida: usar la dirección de la mirada como señal de control o intención en interfaces asistivas, aprovechando la localización de objetivo y la detección de contacto visual.
- Investigación en psicología cognitiva y ciencias del comportamiento: HoliGaze-Bench y las nueve tareas permiten evaluar de forma estandarizada la comprensión de la mirada en modelos y comparar con 33 vision-language models de referencia.
- Análisis de interacción social en vídeo: detectar contacto visual entre interlocutores para medir engagement en reuniones, entrevistas o sesiones educativas.
- Sistemas de conducción y vigilancia de atención: estimar la dirección de la mirada del conductor o del operario para detectar distracciones, apoyándose en el razonamiento de profundidad y orientación.
- Anotación automática de datasets de mirada: generar puntos, cajas y descripciones en lenguaje natural para acelerar el etiquetado de nuevos corpus de gaze following.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que el paper compara LookAnything con 33 vision-language models sobre HoliGaze-Bench y lo evalúa en cinco benchmarks convencionales de gaze following, pero las cifras concretas no se incluyen en el material proporcionado.

## Requisitos de hardware

- El checkpoint LA-2B ocupa 4,15 GiB en disco; con aproximadamente 2B parámetros, la inferencia en precisión completa requiere del orden de 4-6 GB de VRAM, y en cuantizaciones de 8 o 4 bits podría reducirse sustancialmente (no se publican cuantizaciones oficiales).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: probable por el tamaño del checkpoint, aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio oficial proporciona `predict.py` con entorno conda (Python 3.12) y `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados en la información proporcionada. La model card menciona que el paper compara el modelo con 33 vision-language models sobre HoliGaze-Bench, pero no se incluyen sus nombres, parámetros ni resultados. Como referencia cualitativa, los modelos de gaze following tradicionales suelen ser pipelines especializados (detección de cabeza, estimación de pose, proyección de rayo) que no ofrecen descripción en lenguaje natural ni razonamiento unificado; LookAnything los sustituye por un único modelo generativo de aproximadamente 2B parámetros con licencia Apache 2.0.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LookAnything (LA-2B) | ~2B | no disponible | Apache 2.0 | VLM unificado de gaze following |
| Pipelines clásicos de gaze following | no disponible | no aplica | variable | Etapas especializadas sin lenguaje natural |
| VLMs generalistas (33 comparados en el paper) | no disponible | no disponible | variable | No especializados en mirada |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible; al entrenarse sobre HoliGaze, puede heredar sesgos de composición del dataset (escenas, demografía y contextos no especificados).
- Riesgo de alucinación inherente a los modelos generativos: las descripciones en lenguaje natural del objetivo o la fuente de la mirada pueden ser plausibles pero incorrectas.
- No se especifican los idiomas soportados; la documentación y los ejemplos están en inglés, por lo que el rendimiento en castellano es incierto.
- No se detalla la longitud de contexto, lo que limita la planificación de despliegues con prompts largos o múltiples imágenes.
- El modelo está especializado en tareas de mirada; no debe asumirse un rendimiento generalista en otras tareas de visión o lenguaje.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 3 likes en el momento de la ficha, lo que indica escasa validación comunitaria.
- El dataset HoliGaze se anuncia como "coming soon"; su disponibilidad futura y condiciones no están confirmadas.
- Los decodificadores auxiliares (`attend_thing_aux.pt`) deben descargarse junto al backbone para reproducir el pipeline completo; omitirlos puede degradar el rendimiento si no se sigue la configuración prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JYT4chenxiyuxi/LookAnything
- Página del proyecto: https://look-anything.github.io/
- Paper en arXiv: https://arxiv.org/abs/2611.32351
- Repositorio GitHub: https://github.com/Look-Anything/LookAnything
- Demo: https://look-anything.github.io/#demo
