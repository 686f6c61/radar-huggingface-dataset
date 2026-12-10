# BH-Language-AI/bs-sft-1.2b-v8

## Resumen

bs-sft-1.2b-v8 es un modelo de lenguaje de 1.384.987.392 parámetros (aproximadamente 1,2B) especializado en bosnio, desarrollado por BH-Language-AI. Se trata de una variante afinada mediante SFT (supervised fine-tuning) sobre el modelo bs-sft-1.2b-v5, entrenada desde cero con una arquitectura propia y orientada específicamente a tareas de lectura y respuesta de opción múltiple (multiple choice).

El modelo no pretende ser una mejora generalista: es un intercambio deliberado. El autor documenta que la precisión en lectura con opción múltiple sube del 39,53 % (v5) al 85,64 % (v8), mientras que tareas como diacríticos y clasificación retroceden. La model card es explícita al respecto y recomienda usar v5 para fines generales y v8 para tareas de lectura y selección de respuestas.

La relevancia de esta ficha radica en que documenta un caso de especialización por repetición de SFT con olvido catastrófico medido y publicado, algo poco habitual en model cards de modelos pequeños. El modelo se distribuye bajo licencia Apache 2.0 y usa pesos en formato safetensors con código personalizado (custom_code).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura personalizada (custom-architecture), etiqueta bs_llm |
| Parámetros totales | 1.384.987.392 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer propia (etiquetada como custom-architecture y bs_llm), entrenada desde cero por el autor y afinada posteriormente mediante SFT. La versión v8 se obtiene tras tres repeticiones de ajuste sobre v5, con la secuencia v5 -> v6 (MC + upsampling) -> v7 (rebalanceo de diacríticos/clasificación) -> v8 (sin cloze, diacríticos x3). Cada repetición consiste en 1 época, learning rate 1e-5, sobre una GPU L40S durante aproximadamente 10 minutos y entre 3,7 y 6,4 millones de tokens por repetición.

El dato de entrenamiento específico de lectura procede de 18.357 ejemplos de opción múltiple generados con el mismo generador (artículos distintos, misma forma). El autor verifica que no hay contaminación: 0 ítems comparten la frase en blanco con el conjunto de entrenamiento y 0 ítems provienen de un artículo con tres o más frases en entrenamiento. Las posiciones de respuesta están equilibradas (D 167, C 155, A 133, B 117), lo que elimina el sesgo hacia una letra concreta que afectaba a v5. No se documentan detalles sobre el corpus base de preentrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en bosnio.
- Lectura y respuesta de opción múltiple (multiple choice) sobre artículos largos, con precisión del 85,64 % en el benchmark interno reading_mc v3.1.
- Tool calling / function calling (75,00 % en la tarea tool_call del benchmark interno).
- Clasificación de texto (75,80 % en classification).
- Manejo de ijekavica, variante del bosnio (90,75 %).
- Clasificación temática tipo topic_sib200 (84,31 %).
- Restauración de diacríticos (59,14 %, degradado respecto a v5).
- Capacidades multilingües: limitadas al bosnio según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación automática de comprensión lectora: el modelo responde preguntas de opción múltiple sobre artículos en bosnio con un 85,64 % de acierto, lo que permite construir sistemas de evaluación de comprensión para materiales educativos o editoriales.
- Generación de exámenes y bancos de preguntas: dado un artículo bosnio, sirve como referencia para validar la calidad de preguntas de opción múltiple generadas por otros sistemas, ya que su formato de respuesta está entrenado de forma explícita.
- Clasificación temática de noticias y documentos: con un 84,31 % en topic_sib200, puede integrarse en pipelines de etiquetado de contenido bosnio para archivos, bibliotecas digitales o agregadores.
- Asistentes de lectura para medios digitales: el modelo puede responder preguntas cerradas sobre el contenido de un artículo, adecuado cuando el usuario elige entre opciones predefinidas.
- Extracción de respuestas en formularios estructurados: su rendimiento en tool_call (75,00 %) permite integrarlo en flujos donde el modelo selecciona entre opciones o invoca funciones con parámetros acotados.
- Normalización de texto bosnio con ijekavica: con un 90,75 % en la tarea ijekavica, puede apoyar tareas de normalización lingüística en corpus bosnios, aunque no debe usarse para diacríticos por su degradación a 59,14 %.
- Prototipado e investigación en PLN de lenguas de bajos recursos: al ser un modelo de 1,2B entrenado desde cero y con licencia Apache 2.0, es útil como base para experimentos de ajuste en bosnio con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo runner y decodificación greedy:

| Tarea | v4 | v5 | v8 |
|---|---|---|---|
| overall (v3, 2.704) | 60,39 | 62,06 | 57,58 |
| tool_call | 74,00 | 73,67 | 75,00 |
| classification | 79,80 | 84,20 | 75,80 |
| ijekavica | 88,75 | 91,50 | 90,75 |
| topic_sib200 | 76,47 | 83,33 | 84,31 |
| diacritics | 70,86 | 71,00 | 59,14 |
| reading_mc v3.1 (4 opciones, azar 25 %) | 2,20 | 39,53 | 85,64 |
| referencia DeepSeek en el mismo MC | — | — | 84,97 |

El autor advierte que la comparación con DeepSeek no es equivalente: DeepSeek obtiene 84,97 % zero-shot, mientras que v8 fue entrenado sobre 18.357 ejemplos de opción múltiple del mismo generador. No se dispone de un held-out con un generador distinto de preguntas, por lo que la generalización a formatos nuevos no está medida.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,38B parámetros en safetensors, los pesos en fp16 ocupan aproximadamente 2,8 GB; en fp32, unos 5,5 GB. No se publican cuantizaciones, por lo que la VRAM real depende de la implementación y del código personalizado.
- GPU recomendadas: el autor entrenó con NVIDIA L40S (48 GB). Para inferencia, una GPU consumer con 8-12 GB debería ser suficiente en fp16 si el código personalizado lo permite.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se resuelva la carga del código personalizado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al requerir custom_code, la carga vía transformers con trust_remote_code es la vía esperada. No hay GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| bs-sft-1.2b-v8 | 1,38B | no disponible | Apache 2.0 | Bosnio, lectura MC |
| bs-sft-1.2b-v5 | 1,38B (misma familia) | no disponible | Apache 2.0 | Bosnio, uso general |
| DeepSeek (referencia del autor) | no disponible | no disponible | no disponible | Referencia zero-shot en MC |

La comparación más directa es con v5 del mismo autor: v8 gana en reading_mc (85,64 frente a 39,53), tool_call (75,00 frente a 73,67) y topic_sib200 (84,31 frente a 83,33), pero pierde en overall (57,58 frente a 62,06), classification (75,80 frente a 84,20) y diacritics (59,14 frente a 71,00). No se dispone de comparativas con otros modelos bosnios de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico documentado: diacritics cae de 71,00 (v5) a 59,14 (v8) y classification de 84,20 a 75,80 tras las repeticiones de SFT sobre datos de lectura.
- El rendimiento global (overall) baja de 62,06 (v5) a 57,58 (v8); no es un modelo mejor en todo.
- Riesgo de sobreajuste al formato de opción múltiple: los 18.357 ejemplos de entrenamiento provienen del mismo generador; no hay evaluación con un generador distinto de preguntas.
- La comparación con DeepSeek no es equivalente (zero-shot frente a entrenado en el formato).
- Idiomas: solo bosnio; no se documenta soporte multilingüe.
- Longitud de contexto no publicada, lo que limita la planificación de despliegues con documentos largos.
- Requiere custom_code para cargar el modelo; no hay pesos GGUF ni cuantizaciones publicadas.
- Riesgo de alucinación no cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni evaluación en producción.
- Sesgos: el autor corrige el sesgo de posición en las respuestas MC (posiciones equilibradas), pero no documenta otros sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v8
- Modelo base v5: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Dataset de predicciones por ítem: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
