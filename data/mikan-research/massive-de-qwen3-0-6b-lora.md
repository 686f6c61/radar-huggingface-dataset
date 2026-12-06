# mikan-research/massive-de-qwen3-0.6b-lora

## Resumen

El modelo `mikan-research/massive-de-qwen3-0.6b-lora` es un adaptador LoRA de 40 MB que se acopla al modelo base abierto `Qwen/Qwen3-0.6B` para realizar una tarea muy concreta: el análisis semántico (intent and slot filling) de peticiones en alemán dirigidas a un asistente de voz. Dada una frase como "weck mich am freitag um neun uhr", el modelo devuelve un marco JSON con la intención (una de 60 categorías) y los slots correspondientes (55 tipos posibles, como fecha, persona o aplicación), actuando como un parser estructurado listo para consumo de un programa.

El modelo lo desarrolla mikan-research dentro del proyecto Mikan, un pipeline de destilación que enseña a un modelo pequeño una tarea estrecha a partir de las respuestas de un modelo grande y verifica la no inferioridad con un margen fijado de antemano. El profesor es Qwen3-30B-A3B, que etiquetó 10.904 peticiones de voz; el alumno es Qwen3-0.6B, afinado mediante SFT sobre esas salidas. La relevancia práctica está en el coste: el adaptador es aproximadamente 50 veces más pequeño que el modelo del que aprende y puede ejecutarse en hardware propio sin enviar texto de usuarios a servidores de terceros.

La evaluación se realizó una única vez sobre el split de test de MASSIVE de-DE (2.974 ítems con anotaciones humanas), con una regla de aceptación pre-registrada: el modelo pequeño pasa si, con un 95 % de confianza, queda como máximo 3 puntos por debajo del grande. El resultado fue 57,6 % de coincidencia exacta de marco frente al 57,8 % del profesor, por lo que superó el criterio. La licencia es Apache 2.0 y el idioma soportado es únicamente el alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones en el modelo base; adaptador LoRA de 40 MB |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | No se publican versiones cuantizadas; las variantes 4-bit probadas no superaron el criterio de no inferioridad |
| Idiomas soportados | Alemán (de-DE) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-0.6B`, un transformer decoder-only de 0,6 mil millones de parámetros. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre las salidas de un profesor Qwen3-30B-A3B, que respondió a 10.904 peticiones de voz de ejemplo; no hubo etiquetado manual de esos ejemplos. Solo se entrena el adaptador LoRA, no los pesos completos, lo que permite el ajuste en una única GPU y mantiene el artefacto en 40 MB.

La innovación metodológica del proyecto Mikan no está en la arquitectura sino en el protocolo de evaluación: antes de entrenar se fijó un margen de no inferioridad (como máximo 3 puntos porcentuales por debajo del profesor, con 95 % de confianza) y ambos modelos se evaluaron una sola vez sobre 2.974 ítems del split de test de MASSIVE de-DE con marcos de referencia humanos. La métrica es exact frame match, muy estricta: un solo detalle incorrecto o ausente invalida toda la respuesta. El prompt de sistema es un mensaje corto y el modo de razonamiento (thinking) está desactivado durante la inferencia.

## Capacidades

- Análisis semántico de peticiones en alemán: extrae la intención (60 posibles) y los slots (55 tipos) de una frase de usuario.
- Salida estructurada en JSON con el formato `{"intent": ..., "slots": [{"type": ..., "value": ...}]}`, directamente consumible por una aplicación.
- Conservación literal de los valores de slot tal y como se dijeron en alemán (por ejemplo, "donnerstag" o "liste fünf").
- Generación de texto condicionada al prompt de sistema, con plantilla de chat de Qwen3 y thinking desactivado.
- No dispone de tool calling, capacidades de agente, visión, audio ni razonamiento multi-paso; es un parser de un solo turno.
- Multilingüismo limitado al alemán; no se declara soporte para otros idiomas.

## Casos de uso

- Asistentes de voz para dispositivos domésticos: el modelo convierte una orden hablada en alemán en un marco JSON que el firmware del dispositivo puede ejecutar directamente, con un coste de inferencia muy bajo al correr sobre 0,6B parámetros.
- Automatización de calendario y recordatorios: frases como "habe ich am donnerstag einen arzttermin" se transforman en una consulta estructurada con intención de calendario y slots de fecha y evento, lista para una API de agenda.
- Control de reproducción musical: peticiones del tipo "öffne spotify und spiel liste fünf" se resuelven en intenciones y slots de aplicación y lista de reproducción, integrándose en un reproductor o en un ecosistema de altavoces inteligentes.
- Enrutamiento de intenciones en centralitas telefónicas o chatbots de atención al cliente en alemán: el JSON de salida permite derivar la conversación al flujo o departamento correcto sin depender de un LLM grande en producción.
- Extracción de entidades para pipelines de datos: los slots identificados (fechas, personas, aplicaciones) pueden alimentar procesos de normalización, analítica o registro de comandos de usuario.
- Despliegue en el borde o en entornos con privacidad estricta: al ser un adaptador de 40 MB sobre un modelo de 0,6B, puede ejecutarse en hardware propio y evitar el envío de texto de usuarios a servidores externos, algo relevante en sectores regulados.
- Base para ajuste adicional: al ser un adaptador LoRA sobre un modelo abierto, un equipo puede continuar el entrenamiento con su propio dominio o ampliar el conjunto de intenciones y slots.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de MASSIVE de-DE (2.974 ítems, marcos de referencia humanos, coincidencia exacta de marco):

| Modelo | Exact frame match |
|---|---|
| massive-de-qwen3-0.6b-lora (este modelo) | 57,6 % |
| Qwen3-30B-A3B (profesor) | 57,8 % |

La métrica exact frame match exige que la intención y todos los slots coincidan exactamente, por lo que los valores absolutos son bajos incluso para el modelo grande. No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en precisión completa ocupa aproximadamente 1,2 GB en fp16; con el adaptador LoRA de 40 MB adicionales. En cuantización de 8 bits o 4 bits del base bajaría de 1 GB, aunque las versiones 4-bit probadas no superaron el criterio de no inferioridad y no se publican.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para despliegues en servidor, A100 o H100 no son necesarias por tamaño, pero pueden usarse para alta concurrencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-3 GB de VRAM libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `peft` (método documentado en la model card); el adaptador es compatible con librerías que soporten LoRA sobre Qwen3, aunque no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; con 0,6B parámetros y `max_new_tokens` de 96 en el ejemplo, la generación es rápida en GPU consumer, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact frame match (MASSIVE de-DE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| massive-de-qwen3-0.6b-lora | 0,6B + LoRA 40 MB | No disponible | 57,6 % | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30B (MoE) | No disponible | 57,8 % | No disponible en la información | Abierto según la model card |
| Alternativas específicas para MASSIVE de-DE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros adaptadores o modelos comparables de la misma categoría (parsers semánticos pequeños para MASSIVE de-DE) con los que establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo solo procesa alemán (de-DE); no se ha entrenado ni evaluado en otros idiomas.
- Está especializado exclusivamente en análisis semántico de peticiones de voz; no es un modelo generalista y no debe usarse para generación libre, código o razonamiento.
- Riesgo de alucinación: puede producir intenciones o slots no presentes en la petición, o valores de slot que no coincidan literalmente con el texto original; la métrica exact frame match penaliza cualquier desviación.
- El 57,6 % de coincidencia exacta implica que aproximadamente 4 de cada 10 peticiones no se resuelven correctamente en el test; en producción conviene añadir validación y fallback.
- Las versiones cuantizadas a 4 bits (para vLLM y llama.cpp) perdieron demasiada precisión y no se publican; desplegar en cuantización agresiva puede degradar la calidad por debajo del criterio de no inferioridad.
- El adaptador requiere cargar el modelo base Qwen3-0.6B por separado; no es un modelo autónomo.
- No se documentan sesgos específicos ni evaluaciones de robustez ante ruido de reconocimiento de voz, acentos o transcripciones imperfectas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B y de los datos MASSIVE antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-de-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento y predicciones: https://huggingface.co/datasets/mikan-research/massive-de-distill
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Guía de contribución y reproducción: https://github.com/mikan-research/mikan/blob/master/CONTRIBUTING.md
