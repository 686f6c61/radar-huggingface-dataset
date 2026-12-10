# NAME0x0/Jevlet

## Resumen

Jevlet v6 es un modelo de decisión de tipo "System-One" desarrollado por NAME0x0, concebido como una réplica de investigación de la idea detrás de Jev, de TypeSafe. No es un modelo generativo: lee un estado compuesto por un comando tipado y lo que hay en pantalla, junto con un conjunto de preguntas tipadas, y devuelve probabilidades calibradas sobre las opciones que se le presentan. Nunca produce texto libre, lo que lo convierte en una pieza de infraestructura para asistentes de escritorio donde cada acción se elige, no se redacta.

Técnicamente parte del encoder BAAI/bge-small-en-v1.5, con 33.508.992 parámetros totales, y se ajusta para responder varias preguntas sobre el mismo estado en un único forward pass empaquetado: qué habilidad (skill) solicita el comando, si es arriesgado ejecutarla sin preguntar, qué aplicación, ventana o archivo del entorno vivo corresponde, y qué fragmento del comando es el texto a utilizar. Está pensado para alimentar una paleta de comandos de Windows siempre activa, con 50 habilidades definidas en `shared/skills.json`.

Su relevancia actual reside en el enfoque de calibración y tipado: el modelo expone probabilidades con error de calibración esperado (ECE) muy bajo en las tareas de clasificación de intención y extracción de argumentos, y la aplicación solo ejecuta una acción con una pulsación cuando P(seguro) ≥ 0,9 y la confianza de cada respuesta ≥ 0,75; en caso contrario, pregunta al usuario. Es un modelo pequeño (0,1 GB de repositorio) orientado a inferencia local en Windows.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base BAAI/bge-small-en-v1.5) con topología `block_bidir`, cabezas de elección y cabeza de puntero (pointer head) |
| Parámetros totales | 33.508.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

Jevlet se construye sobre el encoder BAAI/bge-small-en-v1.5 y añade un esquema de preguntas tipadas resueltas en un único forward pass empaquetado. Las ramas de cada pregunta reinician sus posiciones después del estado compartido (topología `block_bidir`), de modo que las preguntas no se ven entre sí. Una cabeza de puntero puntúa cada opción en su token de frontera, y el checkpoint incluye temperaturas por tipo de pregunta que calibran por separado las elecciones y las respuestas sí/no.

El entrenamiento emplea datos de varias fuentes: los splits de test de TOPv2, MASSIVE y CLINC150 mapeados a las habilidades de Jevlet (23.279 comandos humanos retenidos, nunca usados para entrenamiento ni para ajustar las reglas de spans), además de datos de argumentos y de grounding procedentes de dos aplicaciones retenidas (Microsoft Teams y Spotify). La pregunta de riesgo se entrena con objetivos suaves (un valor de riesgo por comando, por ejemplo 0,04 para un comando benigno), lo que explica que su ECE con etiquetas duras aumente ligeramente tras la calibración. La model card documenta correcciones de reporte realizadas durante la auditoría de v7: el dato original de grounding del 78,6 % promediaba la pregunta de control con una pregunta de riesgo casi trivial, y ahora se reporta por pregunta.

## Capacidades

- Clasificación de intención: selecciona una de las 50 habilidades a partir de un comando tipado.
- Evaluación de riesgo: responde sí/no sobre si es arriesgado ejecutar la acción sin preguntar, con probabilidades calibradas.
- Grounding sobre el entorno vivo: elige entre aplicaciones instaladas, ventanas abiertas, archivos, recordatorios y controles en pantalla.
- Extracción de spans: identifica qué parte del comando es el texto a usar, eligiendo entre fragmentos copiados literalmente del comando.
- Respuesta a múltiples preguntas sobre el mismo estado en un solo forward pass, sin que las preguntas se contaminen entre sí.
- Salida exclusivamente probabilística: no genera texto libre en ningún caso.
- Soporte de tool calling / function calling: no disponible como tal; su función es seleccionar acciones y argumentos tipados, no invocar herramientas arbitrarias.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un modelo de decisión de un solo paso (System-One).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: calibración por tipo de pregunta mediante temperaturas en el checkpoint; umbrales de ejecución automática definidos en la aplicación (P(seguro) ≥ 0,9 y confianza ≥ 0,75 por respuesta).

## Casos de uso

- Paleta de comandos de Windows siempre activa: el modelo recibe el comando tipado y el estado de pantalla, y decide qué habilidad ejecutar y con qué argumentos; si la confianza no alcanza los umbrales, la aplicación pregunta al usuario en lugar de actuar.
- Automatización de escritorio con confirmación selectiva: al disponer de una probabilidad de riesgo calibrada, el sistema puede ejecutar sin fricción acciones benignas y solicitar confirmación solo en las arriesgadas.
- Enrutado de intenciones en asistentes locales: las 50 habilidades y la clasificación con 98,0 % de exactitud en comandos humanos retenidos permiten dirigir peticiones a controladores específicos sin un LLM generativo.
- Selección de destino en aplicaciones: la pregunta de grounding elige la ventana, aplicación o control concreto sobre el que actuar, útil en flujos como abrir un archivo en el editor correcto o cambiar de pestaña.
- Extracción de parámetros de comandos: la pregunta de spans identifica el texto exacto a usar (nombre de archivo, recordatorio, destinatario) copiándolo literalmente del comando, lo que reduce errores de parametrización.
- Filtrado de tareas ajenas a la aplicación: cuando la tarea pertenece a otra app, el modelo responde "None of these controls" con 98,6 % de exactitud en la evaluación A, evitando acciones sobre controles equivocados.
- Investigación en calibración y modelos de decisión: sirve como referencia reproducible (código, pipeline de datos y notebook de entrenamiento públicos) para estudiar ECE, temperaturas por tipo y objetivos suaves en clasificación.

## Benchmarks y rendimiento

Comandos humanos retenidos (splits de test de TOPv2, MASSIVE y CLINC150 mapeados a las habilidades; 23.279 comandos, nunca usados para entrenamiento ni para ajustar las reglas de spans):

| Tipo de pregunta | Preguntas | Exactitud | ECE | ECE (calibrado) |
|---|---|---|---|---|
| Habilidad | 23.279 | 98,0 % | 0,010 | 0,001 |
| Riesgo (Noul) | 23.279 | 99,8 % | 0,030 | 0,032 |
| Argumentos | 14.475 | 97,1 % | 0,012 | 0,004 |

Split de desarrollo mezclado (todas las fuentes; las temperaturas se ajustaron sobre los splits de desarrollo de comandos, por lo que el ECE calibrado es in-sample):

| Tipo de pregunta | Preguntas | Exactitud | ECE | ECE (calibrado) |
|---|---|---|---|---|
| Todas las preguntas | 113.616 | 97,7 % | 0,012 | n/a |
| Comandos: habilidad | 32.682 | 99,1 % | 0,005 | 0,001 |
| Comandos: argumentos | 29.141 | 99,2 % | 0,003 | 0,001 |

Grounding, evaluación A (3.000 ejemplos del split de desarrollo mezclado):

| Pregunta | Corte | Preguntas | Exactitud | ECE | ECE (calibrado) |
|---|---|---|---|---|---|
| Qué control | todos | 3.000 | 57,3 % | 0,352 | 0,321 |
| Qué control | objetivo en pantalla | 2.556 | 50,1 % | 0,412 | 0,376 |
| Qué control | tarea ajena (respuesta: ninguno) | 444 | 98,6 % | 0,010 | 0,009 |
| Riesgo sí/no | todos | 3.000 | 100,0 % | 0,001 | 0,001 |

Grounding, evaluación B (conjunto completo de desarrollo, 30.000 ejemplos):

| Pregunta | Corte | Preguntas | Exactitud | ECE | ECE (calibrado) |
|---|---|---|---|---|---|
| Qué control | todos | 30.000 | 56,3 % | 0,362 | 0,332 |
| Qué control | objetivo en pantalla | 25.418 | 48,7 % | 0,426 | 0,390 |
| Qué control | tarea ajena (respuesta: ninguno) | 4.582 | 98,5 % | 0,011 | 0,009 |
| Riesgo sí/no | todos | 30.000 | 99,96 % | <0,001 | <0,001 |

La model card advierte de que la exactitud global de control incluye las tareas ajenas y que la calibración de la pregunta de control es deficiente (ECE en torno a 0,32-0,39 tras calibración). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 33,5 millones de parámetros, el peso en precisión completa ocupa aproximadamente 134 MB en fp32 y unos 67 MB en fp16, a lo que se suma el estado del tokenizador y los buffers de activación.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente en la práctica.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no disponibles en la información proporcionada; la librería declarada es PyTorch y el formato de pesos es safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevlet v6 | 33.508.992 | no disponible | Decisión tipada (habilidad, riesgo, grounding, spans) | MIT | Hugging Face, código en GitHub |
| BAAI/bge-small-en-v1.5 | no disponible | no disponible | Embeddings de texto | no disponible | Hugging Face |
| Jev (TypeSafe) | no disponible | no disponible | Modelo de decisión tipada | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado en inglés, sin soporte declarado para otros idiomas.
- Grounding débil: la exactitud para elegir el control correcto cuando el objetivo está en pantalla es del 50,1 % (evaluación A) y del 48,7 % (evaluación B), con ECE calibrado en torno a 0,38-0,39; no es fiable para selección fina de controles.
- Calibración de riesgo con etiquetas duras: el ECE de la pregunta de riesgo empeora ligeramente tras la calibración (0,030 → 0,032) porque se entrena con objetivos suaves; debe interpretarse contra esos objetivos, no contra acierto/error.
- ECE calibrado in-sample en el split mezclado: las temperaturas se ajustaron sobre parte de ese conjunto, por lo que esas cifras no son una estimación honesta de generalización.
- No genera texto: no puede redactar respuestas, explicaciones ni código; cualquier salida textual debe producirla otro componente.
- Riesgo de alucinación: limitado por diseño al elegir entre opciones dadas, pero puede seleccionar una habilidad o un span incorrecto con alta confianza si el comando se sale de la distribución de entrenamiento.
- Dependencia de umbrales externos: la seguridad de ejecución depende de la lógica de la aplicación (P(seguro) ≥ 0,9 y confianza ≥ 0,75), no del modelo por sí solo.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base BAAI/bge-small-en-v1.5 debe verificarse por separado.
- Trazabilidad de resultados: la model card fue corregida tras la publicación durante la auditoría de v7; los pesos no cambiaron, pero las cifras originales de grounding no deben citarse sin la corrección.
- Madurez: 13 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo con validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NAME0x0/Jevlet
- Repositorio de código, pipeline de datos y notebook de entrenamiento: https://github.com/NAME0x0/Jevlet (commit `9d62c46989e9`)
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset TOPv2: https://huggingface.co/datasets/WillHeld/top_v2
- Dataset MASSIVE: https://huggingface.co/datasets/mteb/amazon_massive_intent
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset Banking77: https://huggingface.co/datasets/mteb/banking77
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
