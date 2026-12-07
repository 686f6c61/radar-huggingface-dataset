# mlboydaisuke/OpenThai-SystemOne-CoreAI

## Resumen

OpenThai-SystemOne-CoreAI es un modelo de decisión (no generativo) para tailandés e inglés, publicado por el usuario mlboydaisuke como una conversión al runtime Core AI de Apple del modelo original iapp/OpenThai-SystemOne. El modelo recibe un estado y una pregunta tipada (Choice, Score o Noul) y devuelve probabilidades sobre opciones, en lugar de generar texto libre. Su relevancia radica en que ejemplifica el patrón "System One" (decisión rápida de un solo paso) frente a los modelos generativos de razonamiento largo, y en que está empaquetado en el formato `.aimodel` de Core AI para ejecución on-device en GPU o Neural Engine de Apple.

El modelo parte de la torre de texto de Qwen3.5-0.8B-Base, continuó su preentrenamiento en tailandés y sustituyó la cabeza de lenguaje por una cabeza de slots sesgada de 256 vías. La conversión conserva el grafo de decodificación de Qwen3.5 (S=1, sin bucles) con tres modificaciones: prefijo de pesos `model.*`, embedding de 248.339 filas y la cabeza de slots en la posición de `lm_head`. Se publican dos variantes: int8lin (bundle de envío) y fp16 (referencia), ambas con contexto de 4.096 tokens y salida de logits de forma `[1, 1, 256]`.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5-0.8B-Base, con cabeza de slots sesgada de 256 vías en lugar de `lm_head` |
| Parametros totales | no disponible (base Qwen3.5-0.8B-Base; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8lin (bundle de envío) y fp16 (referencia) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundle de Core AI, exportado con `coreai-torch`); repo de 2,6 GB |
| Pipeline | zero-shot-classification |
| Salida | logits `[1, 1, 256]` (probabilidades por slot) |
| Temperaturas | choice 1,058534; score 1,043141; noul 1,006767 (derivadas de `exp(log_temperature)`) |
| Token de respuesta | `<|ts_answer|>` (id 248082) |
| Embedding | 248.339 filas |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only basado en la torre de texto de Qwen3.5-0.8B-Base. El preentrenamiento continuado se realizó sobre tailandés, y la cabeza de modelado de lenguaje se reemplazó por una cabeza de slots sesgada de 256 vías. El grafo de conversión usa la receta de decodificación de Qwen3.5 con S=1 y sin bucles, adaptada con el prefijo de pesos `model.*`, un embedding de 248.339 filas y la cabeza de slots en la posición de `lm_head`. El modelo no genera texto: la lectura se realiza en el token `<|ts_answer|>`.

El contrato de lectura define una fila independiente por pregunta, sin plantilla de chat ni BOS, con la secuencia `<|ts_state|> <state>`, `<|ts_q|>`, el tipo de pregunta (`<|ts_choice|>`, `<|ts_score|>` o `<|ts_noul|>`), las opciones y `<|ts_answer|>`. Para k opciones se dividen los logits de slot por la temperatura del tipo de pregunta, se enmascaran los slots k..254 a infinito negativo y se aplica softmax sobre los 256 slots; se devuelve `p_options = p_full[:k] / sum(p_full[:k])` y se conserva `p_full[255]` como abstención. Los índices de slot no son ids de vocabulario. Choice admite hasta 255 opciones; Score usa niveles 2–10; Noul usa slots 0 = no y 1 = sí.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que las temperaturas del checkpoint difieren de las citadas en la card v0.3 del autor (choice 1,055; score 1,008; noul 1,047), y que los metadatos llevan los valores derivados de los tensores a precisión completa.

## Capacidades

- Clasificación zero-shot con opciones tipadas: Choice (selección entre hasta 255 opciones), Score (niveles 2–10) y Noul (sí/no).
- Salida de probabilidades calibradas por opción, con abstención disponible solo para Choice.
- Confianza calculada como uno menos la entropía normalizada (expuesta en Score y Noul).
- Manejo de estados en formato dict y list, y de texto en tailandés, inglés y mixto.
- Procesamiento de una pregunta independiente por fila, sin generación de texto.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de agentes.
- No tiene modo thinking ni capacidades de visión o audio.

## Casos de uso

- Clasificación de tickets de soporte en tailandés e inglés: dado un estado con el texto del ticket y una pregunta Choice con categorías, el modelo devuelve la probabilidad de cada categoría para enrutar al equipo adecuado.
- Moderación de contenido con umbral de abstención: usando Noul con descripciones de falso/verdadero, se obtiene la probabilidad de que un texto viole una política, y el slot de abstención permite derivar a revisión humana cuando la confianza es baja.
- Puntuación de calidad en pipelines de datos: con Score de 2–10 niveles, se asigna una probabilidad a cada nivel para filtrar o priorizar muestras sin generar texto.
- Decisión on-device en aplicaciones iOS/macOS: al ejecutarse como bundle `.aimodel` en GPU o Neural Engine, permite clasificar estados localmente sin enviar datos a la nube.
- Enrutamiento de consultas en asistentes bilingües: Choice sobre un conjunto de intenciones predefinidas decide qué habilidad activar, con contexto de 4.096 tokens para estados largos.
- Evaluación de hipótesis en experimentos de decisión: la API de Score y Noul permite medir probabilidades y confianza en encuestas o tests A/B sin coste de generación.
- Verificación de consistencia en sistemas de extracción: dado un estado y una pregunta Noul sobre si un campo cumple una condición, se obtiene una probabilidad de sí que puede usarse como señal de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de la conversión frente al oráculo fp32 del autor, medidas en Apple M4 Max GPU con macOS 27.0 (26A428), el 2026-09-23:

| Métrica | fp16 (referencia) | int8lin (envío) |
|---|---:|---:|
| argmax de opción = oráculo fp32 del autor | 50/50 | 50/50 |
| argmax con margen de oráculo ≥ 0,02 | 49/49 | 49/49 |
| máx. \|Δp\| sobre probabilidades de opción | 0,005059 | 0,020813 |
| media de la media por fila de \|Δp\| | 0,000225 | 0,000659 |
| máx. \|Δabstención\| | 0,016488 | 0,018837 |
| primer token Swift (pipelined) = argmax de slot decodificado | 50/50 | 50/50 |
| primer token Swift (secuencial) = argmax de slot decodificado | 50/50 | 50/50 |
| reinicio de estado, logits de fila 1 idénticos bit a bit | sí | sí |

El conjunto de fixtures contiene 18 peticiones (48 filas del kit: 24 Choice, 14 Noul, 10 Score; más dos filas del zoo con 40 y 255 opciones) y cubre tailandés, inglés, texto mixto, estados dict y estados list. La única fila por debajo del margen de 0,02 es `r18-slot` (0,009739), que coincide en ambos bundles. La mayor diferencia de probabilidad en int8lin es `r05-dry`, una fila Noul de dos opciones con margen de oráculo 0,061681. La API de una sola pasada del autor, que coloca varias preguntas en una secuencia causal, puede diferir de las filas independientes hasta \|Δp\| 0,375453 en estas peticiones.

## Requisitos de hardware

- Ejecución prevista en el runtime Core AI de Apple (iOS 27 / macOS 27) sobre GPU o Neural Engine; el repo ocupa 2,6 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo (2,6 GB) da una cota superior orientativa para el bundle.
- GPU recomendadas: Apple Silicon (la medición se realizó en M4 Max GPU); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: exportación con `coreai-torch` (`coreai.llm.export`) a bundles `.aimodel`, runtime Python de Core AI con `SpecializationOptions.default()` y `llm-runner` (Release) con `COREAI_CHUNK_THRESHOLD=1`.
- Latencia y throughput: no se publican cifras para este modelo. La card cita, como referencia del runtime, Qwen3-8B 4-bit a 94 tok/s en M4 Max GPU (MLX 90) bajo el mismo protocolo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai-SystemOne-CoreAI | base 0.8B (total no disponible) | 4.096 | Decisión por slots (Choice/Score/Noul) | Apache-2.0 | `.aimodel` |
| iapp/OpenThai-SystemOne (original) | base 0.8B | no disponible | Decisión por slots, API de una pasada | no disponible | no disponible |
| Qwen3.5-0.8B-Base | 0.8B | no disponible | Generación de texto | no disponible | safetensors (presumiblemente) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto; solo produce probabilidades sobre slots. Cualquier uso que espere texto libre es inadecuado.
- La abstención solo está expuesta para Choice; Score y Noul no ofrecen ese slot en la API del autor.
- La API de una sola pasada del autor puede dar respuestas distintas a las filas independientes (hasta \|Δp\| 0,375453 en los fixtures), por lo que el modo de ensamblado afecta al resultado.
- Las temperaturas del checkpoint difieren de las de la card v0.3 del autor; usar los valores de la card antigua introduce desviaciones.
- Los índices de slot no son ids de vocabulario; confundirlos produce lecturas incorrectas.
- Idiomas limitados a tailandés e inglés; no se documenta cobertura de otros idiomas.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez fuera de los fixtures de conversión.
- La licencia Apache-2.0 permite uso comercial, pero la información disponible no detalla obligaciones adicionales del modelo base ni del runtime Core AI de Apple.
- El modelo depende del ecosistema Core AI (iOS 27 / macOS 27), lo que limita su despliegue a plataformas Apple.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/OpenThai-SystemOne-CoreAI
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne/tree/f3709948b5e3cc9606a57e74ba62b7a639d17dd3
- Fixtures: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/openthai-systemone/fixtures-openthai-systemone.json
- Transcripción fp16: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/openthai-systemone/gate-openthai-systemone-readout-fp16.json
- Transcripción int8lin: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/openthai-systemone/gate-openthai-systemone-readout-int8lin.json
- Transcripción de motores fp16: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/openthai-systemone/gate-openthai-systemone-engine-fp16.js
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
