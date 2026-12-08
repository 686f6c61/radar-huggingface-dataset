# mlboydaisuke/decider-0.8b-CoreAI

## Resumen

decider-0.8b-CoreAI es la conversión al runtime Core AI de Apple (`.aimodel`) del modelo Mapika/decider-0.8b, un fine-tuning de Qwen3.5-0.8B-Base orientado a la toma de decisiones tipadas. No es un modelo generativo: lee un estado (texto o JSON) y un conjunto de preguntas estructuradas —Choice con entre 2 y 255 opciones, Score con entre 2 y 10 niveles descritos, y Noul como probabilidad de "sí"— y devuelve una probabilidad calibrada para cada opción leyendo los logits de las letras en una posición de respuesta fija. Nunca emite texto.

La relevancia de esta ficha está en el formato de despliegue: es el primer modelo de decisión del zoo coreai-model-zoo y emplea el pipeline de exportación de Apple (`coreai-torch`, `coreai.llm.export`) para producir un bundle int8 de 1,34 GB que corre en GPU o Neural Engine de iPhone y Mac. El autor del fine-tuning reporta una precisión de 0,776 en tarea y 0,707 en held-out, con calibración por temperatura de 1,03.

El modelo base es Qwen3.5-0.8B-Base, con 0,8 mil millones de parámetros y una ventana de contexto de 4.096 tokens en este bundle. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), grafo decode-only S=1 sin bucle sobre el motor GPU pipelined de Core AI |
| Parámetros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B-Base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | int8 por bloque de 32 con cabeza int8 absmax-simétrica (`int8hu --head-sym`); build de referencia fp16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle `.aimodel` / `.aimodelc` (Core AI), compilado AOT para macOS con `--platform macOS --preferred-compute gpu --architecture h16c` |
| Tamaño del repositorio | 1,3 GB (bundle int8: 1,34 GB) |
| Pipeline | text-classification |
| Modelo base | Mapika/decider-0.8b (revisión `1ea5412`), a su vez fine-tuning de Qwen/Qwen3.5-0.8B-Base |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-0.8B-Base, un transformer decoder-only de 0,8 mil millones de parámetros. Mapika lo fine-tuneó durante una época sobre 1,47 millones de ejemplos para una tarea de lectura de logits en una ranura de respuesta, según la model card del autor. El resultado no genera tokens: en cada fila de pregunta, el último token es la ranura de respuesta y los logits del siguiente token en esa posición constituyen la lectura. Las etiquetas se extraen del tokenizador del bundle: las letras `A`..`Z` y después las primeras 229 cadenas de dos letras que codifican como un único token (255 etiquetas en total; `AA` = 5840, `AB` = 1803, etc.). Solo se leen las primeras `nopts` etiquetas y se aplica `p = softmax(logits[labels[:nopts]] / 1.03)`.

La conversión a Core AI mantiene el grafo en modo decode-only con S=1 y sin bucle, y requiere compilación AOT: en la build 26A428 el JIT del runtime Python registró `MTL4CommandQueueErrorDomain error 1` en cada forward. Las preguntas Score con `isolated_levels = true` se transforman en una fila sí/no por nivel (`<question>\nProposed answer: <level>\nDoes the proposed answer fit?`) y las probabilidades de nivel son la masa de "sí" normalizada. El layout es `state_first`, sin plantilla de chat ni token BOS. No se documenta en la información disponible el uso de RLHF o DPO; la calibración se resuelve con temperatura fija de 1,03.

## Capacidades

- Clasificación de decisiones tipadas: Choice (2–255 opciones), Score (2–10 niveles descritos) y Noul (probabilidad de sí), devolviendo una probabilidad por opción.
- Lectura de estado en texto plano o JSON como entrada de contexto.
- Salida de probabilidades calibradas, apta para umbrales y agregación posterior.
- Ejecución on-device en iPhone y Mac mediante Core AI, con cómputo en GPU o Neural Engine.
- Inferencia determinista por fila con reinicio de estado: la prueba de reset de estado re-ejecuta la fila 1 y obtiene logits idénticos bit a bit.
- Sin generación de texto, sin tool calling, sin capacidades de agente y sin visión ni audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Enrutamiento de intenciones en apps iOS: dado el texto de un mensaje de usuario y una pregunta Choice con las intenciones disponibles, el modelo devuelve la distribución de probabilidad sobre ellas y la app aplica un umbral para decidir si responde o escala a un humano.
- Clasificación de tickets de soporte: con un estado JSON con metadatos del ticket y una pregunta Choice de categorías, se obtiene la probabilidad por categoría; al ser calibrada, permite derivar automáticamente los casos de baja confianza.
- Puntuación de riesgo en formularios: una pregunta Score con niveles descritos (por ejemplo, de "ninguno" a "crítico") devuelve la masa de probabilidad por nivel, útil para priorizar revisiones.
- Filtros de seguridad y moderación: una pregunta Noul sobre si un contenido cumple una política concreta devuelve una probabilidad de sí que se compara con un umbral configurable.
- Decisión de siguiente acción en asistentes locales: con estado conversacional en JSON y una pregunta Choice de acciones (responder, pedir aclaración, buscar, escalar), el modelo resuelve la política de bajo nivel sin coste de generación.
- Clasificación offline en dispositivos sin conectividad: al ejecutarse como bundle Core AI en GPU o Neural Engine, permite decisiones en el propio iPhone sin enviar datos a servidores, relevante para datos personales o sanitarios.
- Validación de respuestas en pipelines de extracción: dado un par pregunta/respuesta propuesta, una pregunta Noul estima si la respuesta encaja, sirviendo como verificador barato antes de aceptar una extracción.

## Benchmarks y rendimiento

Datos medidos por el autor de la conversión en Apple M4 Max, macOS 27.0 (26A428), el 21 de septiembre de 2026, sobre un fixture de 13 peticiones y 44 filas (23 filas Choice con 3–10 opciones, 9 Noul, 10 filas Score aisladas, una fila de 11 opciones y una de 255 opciones):

| Métrica | fp16 (referencia) | int8hu --head-sym (ship) |
|---|---:|---:|
| Argmax de letra = oráculo fp32 | 44/44 | 44/44 |
| Argmax sobre vocabulario completo cae en una etiqueta de la fila | 44/44 | 44/44 |
| Máximo \|Δp\| sobre todas las probabilidades de opción | 0,0050 | 0,0084 |
| Media de las medias \|Δp\| por fila | 0,00018 | 0,00067 |
| Motor Swift pipelined, primer token greedy = etiqueta del oráculo | 44/44 | 44/44 |
| Prueba de reset de estado (logits idénticos bit a bit) | sí | sí |

El umbral de aceptación del bundle es argmax 44/44 sin exenciones, máximo \|Δp\| ≤ 0,02 y media de medias por fila ≤ 0,002. El margen mínimo top-2 del oráculo es 0,51, sin empates cercanos. Las cifras de precisión del modelo base reportadas por el autor del fine-tuning son 0,776 en tarea y 0,707 en held-out, con temperatura de calibración 1,03. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Bundle int8 de 1,34 GB; el repositorio completo ocupa 1,3 GB.
- Ejecución prevista en GPU o Neural Engine de Apple mediante Core AI (iOS 27 / macOS 27); no se documenta soporte para CUDA ni ROCm.
- Medido en Apple M4 Max; no se especifican requisitos mínimos de memoria unificada para iPhone en la información disponible.
- Compilación AOT obligatoria para macOS: `coreai-build compile ... --platform macOS --preferred-compute gpu --architecture h16c --expect-frequent-reshapes`.
- Dos rutas de ejecución: probabilidades vía runtime Python de Core AI con estados cero por fila, y motor Swift pipelined para el primer token greedy.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el formato `.aimodel` es específico de Core AI.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-0.8b-CoreAI | 0,8 B | 4.096 | Decisión tipada con probabilidades calibradas, on-device Core AI | Apache-2.0 | Hugging Face, bundle `.aimodel` |
| Mapika/decider-2b | No disponible | No disponible | Decisión tipada con la misma API `POST /v1/systemone` | No disponible | Hugging Face (referenciado en la card) |
| Mapika/decider-0.8b | 0,8 B | No disponible | Decisión tipada en formato original (PyTorch) | No disponible | Hugging Face |

La comparativa se limita a las variantes de la misma familia decider, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de decisión tipada en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: cualquier caso de uso que requiera respuestas redactadas necesita un modelo generativo adicional.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto de 4.096 tokens; una fila de 255 opciones ocupa al menos 1.275 tokens por construcción (la del fixture, 1.965), lo que limita el tamaño del estado en preguntas con muchas opciones.
- Requiere compilación AOT en macOS; el JIT del runtime Python falla con `MTL4CommandQueueErrorDomain error 1` en la build 26A428.
- Dependencia de la tokenización de etiquetas: las 255 etiquetas se derivan del tokenizador del bundle y cualquier cambio de tokenizador invalida el contrato de lectura.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; no se documentan evaluaciones de sesgo.
- El modelo base tiene 0,8 mil millones de parámetros, por lo que su capacidad de representación del estado es limitada frente a modelos mayores.
- Licencia Apache-2.0 permite uso comercial, pero la información disponible no detalla obligaciones de atribución adicionales del modelo base.
- Solo 43 descargas y 2 likes en el momento de la consulta: ecosistema y validación externa muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/decider-0.8b-CoreAI
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Card del zoo Core AI: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/decider-0.8b/README.md
- Script oráculo de conversión: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/decider/oracle_decider.py
- Fixtures de evaluación: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/decider-0.8b/fixtures-decider-0.8b.json
- Gate de lectura: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/decider/readout_gate_decider.py
- Transcripción del gate: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/decider-0.8b/gate-decider-0.8b-readout.json
- Leaderboard on-device DeviceMark: https://devicemark.github.io/
