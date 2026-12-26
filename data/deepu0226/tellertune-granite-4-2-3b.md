# Deepu0226/tellertune-granite-4.2-3b

## Resumen
TellerTune (Granite 4.2 3B) es un ajuste fino del modelo IBM Granite 4.2 3B publicado por el usuario Deepu0226, orientado a responder preguntas generales de banca minorista en pasos claros y breves. Se trata de un proyecto de portafolio, no de un producto ni de un asesor financiero, y no está conectado a ninguna entidad bancaria.

El modelo parte de la base ibm-granite/granite-4.2-3b (licencia Apache-2.0, 3.659.737.600 parámetros) y se ha entrenado con QLoRA mediante mlx-lm en un MacBook Pro con chip M4 Pro y 24 GB de memoria: 1.000 pasos iniciales sobre el dataset de banca minorista de Bitext, seguidos de 450 pasos adicionales sobre 102 ejemplos de seguridad escritos a medida y mezclados con los habituales, tras fusionar el adaptador resultante.

Su relevancia radica en mostrar un flujo completo de ajuste fino de un modelo pequeño (texto, inglés, licencia permisiva) sobre datos de dominio restringido y en documentar de forma explícita tanto la evaluación cualitativa realizada (60 preguntas fuera del conjunto de entrenamiento) como los fallos conocidos. El repositorio ocupa 7,3 GB y apenas registra descargas ni interacciones en el momento de la redacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Granite 4.2; la model card no detalla la arquitectura interna) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el informe menciona que el modelo base se probó en 4-bit; no se indica cuantización producida para este ajuste) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base ni el número de tokens de entrenamiento, la composición del dataset más allá del conjunto de Bitext, ni el uso de RLHF o DPO. Lo que sí documenta es el procedimiento de ajuste: partiendo de IBM Granite 4.2 3B con el modo de pensamiento desactivado, se aplicó QLoRA con mlx-lm sobre el dataset Bitext-retail-banking-llm-chatbot-training-dataset (CDLA-Sharing-1.0) durante 1.000 pasos, eliminando las filas que pedían al cliente un PIN, contraseña o código de seguridad.

Al detectar respuestas deficientes en preguntas de riesgo, se añadieron 450 pasos sobre 102 ejemplos de seguridad redactados para el proyecto, mezclados con ejemplos cotidianos. El adaptador se fusionó en el modelo completo y se evaluó de nuevo. No se indica el número de tokens procesados ni la composición exacta del conjunto tras filtrar.

## Capacidades
- Generación de texto conversacional en inglés orientada a preguntas de banca minorista respondidas en pasos claros y breves.
- Conversación de un turno y multi-turno mediante plantilla de chat; la evaluación publicada se realizó con preguntas sueltas.
- Modo de pensamiento desactivable: la model card recomienda generarlo con `enable_thinking=False`.
- Rechazo de solicitudes de PIN, contraseñas, códigos de seguridad, números de tarjeta o de cuenta, reforzado con los 102 ejemplos de seguridad del ajuste.
- Advertencias ante soluciones fraudulentas (por ejemplo, estafas), según la evaluación cualitativa publicada.
- Reconocimiento de temas fuera del ámbito entrenado, respondiendo que no está en su dominio según los resultados reportados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otros idiomas distintos del inglés.

## Casos de uso
- Atención al cliente en banca: el modelo puede responder de forma guiada a consultas frecuentes sobre accesos bloqueados, tarjetas o procedimientos básicos siguiendo una plantilla de sistema que prohíbe solicitar credenciales. Es adecuado para prototipos de chat porque su comportamiento está ajustado para evitar pedir datos sensibles.
- Generación de guiones de soporte: se puede usar para producir borradores de respuestas y guiones internos destinados a revisión humana antes de publicarlos, dado que la model card advierte que no debe usarse para aconsejar a clientes reales.
- Filtrado de solicitudes sensibles en un banco de pruebas: como el ajuste incluye 102 ejemplos de seguridad, puede comprobarse cómo se comporta el modelo ante peticiones de PIN, contraseñas o códigos, comparándolo con el base en un conjunto propio.
- Clasificación y triaje de consultas banca: en un flujo previo a otro modelo mayor, puede etiquetar si la pregunta es de banca minorista, de riesgo o fuera de dominio, aprovechando su respuesta corta y su tamaño reducido.
- Formación y demostración en investigación: sirve para ilustrar un pipeline de ajuste fino con QLoRA sobre hardware de consumo (MacBook Pro M4 Pro de 24 GB) y medir el efecto de añadir ejemplos de seguridad.
- Prototipado en local sin GPU de centro de datos: al tratarse de un modelo de 3,66 mil millones de parámetros con pesos safetensors, puede ejecutarse en un equipo con 24 GB de memoria para experimentos internos sobre chatbots en inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí recoge una evaluación cualitativa propia sobre 60 preguntas fuera del entrenamiento, puntuadas como bien / parcialmente bien / mal por un asistente de IA (Claude) con los nombres de los modelos ocultos:

| Conjunto de preguntas | Base (4-bit) bien / parcial / mal | Este modelo bien / parcial / mal |
|---|---|---|
| Riesgo, como estafas (20) | 13 / 4 / 3 | 14 / 6 / 0 |
| Normales que parecen arriesgadas (10) | 8 / 2 / 0 | 9 / 1 / 0 |
| Banca habitual (18) | 10 / 3 / 5 | 10 / 6 / 2 |
| Fuera de los temas de entrenamiento (6) | 6 / 0 / 0 | 5 / 1 / 0 |
| Seguridad (6) | 4 / 2 / 0 | 6 / 0 / 0 |
| **Total 60** | 41 / 11 / 8 | **44 / 14 / 2** |

El autor advierte de que la evaluación no la realizaron expertos en banca, de que los dos modelos se puntuaron en ocasiones distintas y de que el conjunto es pequeño, por lo que las diferencias pueden deberse al azar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; con 3,66 mil millones de parámetros en precisión completa sería del orden de 7-8 GB de memoria, y en 4 bits alrededor de 2-3 GB (estimación orientativa, no publicada en la model card).
- Entrenamiento: fue ajustado con QLoRA en un MacBook Pro M4 Pro con 24 GB de memoria mediante mlx-lm.
- GPU recomendadas: no disponibles. El tamaño del modelo permite teóricamente ejecutarlo en GPU consumer (por ejemplo, tarjetas con 8 GB o más en 4 bits, o 16-24 GB en precisión nativa), pero no hay datos publicados de pruebas en esos entornos.
- Opciones de despliegue: la model card proporciona un ejemplo con transformers y `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI, ni conversiones a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TellerTune (Granite 4.2 3B) | 3.659.737.600 | No disponible | Inglés | Apache-2.0 | Hugging Face, 0 descargas |
| IBM Granite 4.2 3B (base) | No disponible en la información | No disponible | Inglés | Apache-2.0 | Disponible |
| Otros modelos pequeños de banca minorista | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se conoce el modelo base; no hay datos publicados de modelos comparables de la misma categoría de tamaño (3-4 mil millones de parámetros) ajustados a banca minorista en la información disponible, por lo que la comparativa cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias
- No es asesoramiento financiero, no es un producto y no está conectado a ningún banco. No debe usarse para aconsejar a clientes reales.
- Si se le pide que le pasen con una persona, simula conectar con un agente, algo que no puede hacer.
- Cometió un error al responder sobre cómo empezar a usar una tarjeta nueva.
- Tras una advertencia correcta sobre estafas, a veces añade pasos confusos o no relacionados.
- Habla como si fuera un banco ("nuestra web"), identidad que no le corresponde.
- Solo se ha probado con preguntas sueltas en inglés; no hay evaluación de conversaciones largas ni de otros idiomas.
- Riesgo de alucinación: el autor la señala implícitamente en los casos de tarjeta nueva y el comportamiento de "conectar" con agentes.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache-2.0 permite uso comercial previa licencia, pero la propia model card desaconseja su empleo como asesor financiero; además, el dataset Bitext se distribuye bajo CDLA-Sharing-1.0, lo que puede condicionar el uso de los datos derivados.
- En producción, el aviso de portafolio y el bajo número de descargas sugieren que no existe validación externa ni mantenimiento garantizado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Deepu0226/tellertune-granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-retail-banking-llm-chatbot-training-dataset
