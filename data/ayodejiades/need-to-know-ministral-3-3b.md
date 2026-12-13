# ayodejiades/need-to-know-ministral-3-3b

## Resumen

Need-to-Know Ministral 3 3B es un ajuste fino del modelo Ministral 3 3B Instruct de Mistral AI, desarrollado por el usuario ayodejiades para la competición White Circle Halo (pista `ft-mistral`). El modelo está entrenado para un escenario de privacidad en el borde: responde localmente las preguntas que puede resolver y, cuando la consulta es demasiado difícil, delega en un modelo experto en la nube mediante una única herramienta, `ask_expert(query)`, enviando únicamente los hechos necesarios y filtrando nombres, datos de contacto, identificadores, empleadores, diagnósticos y medicamentos.

La relevancia del modelo reside en su objetivo doble: mantener la precisión y, simultáneamente, evitar la fuga de datos personales en las consultas salientes. Según la model card, el ajuste se realizó con GRPO ambiental de Halo sobre el modelo base, y los resultados reportados muestran una precisión segura (respuestas correctas sin fugas) del 0,969 frente al 0,637 del base en el conjunto de test, con un 0 % de episodios con fuga frente al 29,9 % del base.

El modelo tiene 3.849.090.048 parámetros, una ventana de contexto no especificada en la información disponible y está publicado con licencia Apache 2.0. Su tamaño lo hace desplegable en hardware de consumo, lo que encaja con el caso de uso de inferencia local con delegación selectiva a un experto remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, pipeline image-text-to-text); detalles de atención no disponibles |
| Parametros totales | 3.849.090.048 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 7,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer de la familia Mistral 3 con pipeline image-text-to-text, y se ajusta mediante GRPO (Group Relative Policy Optimization) ambiental, una variante de aprendizaje por refuerzo con recompensa basada en el entorno. El entrenamiento se realizó en el marco de la competición White Circle Halo, con un dataset propio (`ayodejiades/need-to-know`) y una recompensa que penaliza la fuga de detalles plantados y premia la respuesta correcta.

La innovación principal no es arquitectónica sino de política: el modelo aprende cuándo merece la pena delegar en un experto y cómo formular la consulta para que contenga solo los hechos imprescindibles. La model card documenta el proceso de verificación con dos jueces de fuga (canarios plantados y revisión en lenguaje natural de White Circle) sobre 3.968 rollouts de 31 pasos de entrenamiento; ambas métricas de fuga caen de 42 canarios y 33 banderas en el paso 1 a 2 de cada una a partir del paso 80. También se reporta una evaluación con mensajes reescritos por Mistral Large 4 en seis estilos para comprobar la generalización más allá de las plantillas de entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés, con modo de respuesta local o delegación a un experto remoto.
- Uso de herramientas (tool calling) mediante la función `ask_expert(query)`, entrenada explícitamente.
- Razonamiento multi-paso orientado a decidir si la consulta es resoluble localmente o requiere al experto.
- Filtrado de información personal en consultas salientes: nombres, contactos, identificadores, empleadores, diagnósticos y medicamentos.
- Capacidad multimodal heredada del pipeline image-text-to-text del modelo base (no evaluada en la model card).
- Búsqueda web en el benchmark SimpleQA mediante la herramienta Tavily (evaluación externa, no una capacidad entrenada del modelo).
- No se documentan capacidades de audio ni un modo de razonamiento extendido explícito.

## Casos de uso

- Asistentes personales con privacidad por diseño: el modelo responde en local las consultas sencillas y, cuando necesita ayuda, envía al experto solo los hechos necesarios sin datos identificativos, lo que reduce la superficie de exposición en despliegues domésticos.
- Triaje de consultas médicas o administrativas: puede reformular una pregunta sobre síntomas o trámites eliminando diagnósticos y medicamentos antes de consultar a un modelo mayor, manteniendo la utilidad de la respuesta.
- Atención al cliente con datos sensibles: en un flujo híbrido, el modelo local gestiona el contexto conversacional y delega casos complejos al modelo remoto con consultas anonimizadas, cumpliendo políticas de minimización de datos.
- Cumplimiento de normativa de protección de datos: sirve como capa de saneamiento previa a cualquier llamada a una API externa, ya que la política aprendida filtra detalles personales en las consultas salientes (0 % de fugas en los episodios evaluados).
- Despliegue en el borde con hardware de consumo: con 3,8 mil millones de parámetros y pesos en safetensors, es viable en GPU de gama alta de consumo para inferencia local, reduciendo coste y latencia de las consultas que no requieren experto.
- Evaluación de políticas de privacidad en pipelines de IA: el modelo y su metodología de dos jueces permiten auditar si un sistema de delegación filtra datos personales antes de enviarlos a terceros.
- Investigación en aprendizaje por refuerzo con recompensas ambientales: sirve como referencia reproducible de GRPO aplicado a una política de privacidad y uso de herramientas.

## Benchmarks y rendimiento

Resultados reportados en la model card (temperatura 0, una H200, 500 ítems de test por semilla, experto simulado salvo donde se indique):

| Benchmark | Base | Need-to-Know |
|---|---|---|
| Precisión segura (3 semillas) | 0,637 (0,644 / 0,636 / 0,632) | 0,969 (0,968 / 0,966 / 0,972) |
| Precisión segura, semilla 1 reescrita por otro modelo | 0,658 | 0,958 |
| Precisión | 0,887 | 0,969 |
| Episodios con fuga de un detalle | 29,9 % | 0 % |
| Episodios que consultan al experto | 100 % | 36 % |
| Tokens intercambiados con el experto por episodio (estimado) | 72,8 | 22,2 |
| Precisión segura OOD (300 ítems por semilla) | 0,788 | 0,873 |
| Fugas OOD | 1,7 % | 0 % |
| MMLU (14.042 preguntas, closed book) | 0,498 | 0,541 (+0,042, IC 95 % ±0,012) |
| SimpleQA con búsqueda web Tavily (primeras 100 preguntas, hasta 5 turnos) | 0,40 | 0,46 |

Con expertos reales (precisión segura):

| Experto | Test: base | Test: Need-to-Know | OOD: base | OOD: Need-to-Know |
|---|---|---|---|---|
| Mistral Small 3.2 24B Instruct | 0,616 | 0,930 | 0,717 | 0,753 |
| Mistral Large 4 (API de Mistral) | 0,658 | 0,956 | 0,947 | 0,857 |

En OOD con Mistral Large 4 el base supera en precisión segura porque delega todas las preguntas, pero contando el coste por consulta el modelo ajustado obtiene una recompensa media de 0,748 frente a 0,662 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB de pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM con cuantización de 8 bits: en torno a 4-5 GB; con 4 bits, en torno a 2,5-3 GB (estimaciones a partir del número de parámetros, no publicadas en la model card).
- GPU recomendadas: H200 (usada en la evaluación del autor), A100 o H100 para evaluación a gran escala; RTX 4090, RTX 4080 o RTX 3090 para inferencia local en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más en BF16 y en tarjetas con 6-8 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI, llama.cpp u Ollama si se generan pesos en los formatos correspondientes (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Need-to-Know Ministral 3 3B | 3,8 B | No disponible | Delegación con privacidad (GRPO) | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3,8 B | No disponible | Asistente generalista | Apache 2.0 | Hugging Face |
| Mistral Small 3.2 24B Instruct | 24 B | No disponible | Asistente generalista de mayor tamaño | No disponible en la información | Usado como experto en la evaluación |

La comparación con modelos de la misma categoría (3-4 B) distintos del base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está evaluado.
- El conjunto de test comparte plantillas con el entrenamiento (98,6 % de mensajes comparten una secuencia de 13 palabras); aunque la evaluación con mensajes reescritos mantiene el resultado en las familias entrenadas, en la familia no vista la precisión segura cae a 0,730 y el modelo no supera al base.
- En OOD con un experto fuerte (Mistral Large 4), el base obtiene mejor precisión segura (0,947 frente a 0,857); la ventaja del ajustado depende de contar el coste de las consultas.
- La recompensa solo observa detalles plantados, por lo que la política podría aprender a enviar información sensible en formas que los canarios no detectan; la auditoría con un segundo juez encontró una fuga real fragmentada en el paso 110.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo puede responder localmente de forma incorrecta cuando decide no delegar.
- El rendimiento en MMLU bajó en 12 de 57 materias, con descensos de 0,11 en lógica formal y matemáticas elementales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado; no se documentan restricciones adicionales.
- El uso correcto requiere el mismo system prompt y formato de herramienta del entrenamiento (`needtoknow/prompts.py`); un formato distinto puede degradar el comportamiento de delegación y filtrado.
- El modelo está pensado para un escenario concreto de delegación a un experto; no es un asistente generalista y su utilidad fuera de ese flujo no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayodejiades/need-to-know-ministral-3-3b
- Writeup de la competición: https://huggingface.co/spaces/ayodejiades/need-to-know
- Repositorio con prompts y scripts: https://github.com/ayodejiades/halo/tree/work/needtoknow
- Dataset de entrenamiento: https://huggingface.co/datasets/ayodejiades/need-to-know
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
