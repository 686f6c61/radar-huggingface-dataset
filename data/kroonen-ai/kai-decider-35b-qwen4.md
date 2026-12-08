# kroonen-ai/kai-decider-35b-qwen4

## Resumen

kai-decider-35b-qwen4 es un modelo de decisión desarrollado por kroonen-ai, construido como un ajuste fino (LoRA fusionado) sobre Qwen/Qwen4-35B-A3B en la revisión `e45bb95`. A diferencia de un modelo generativo al uso, no escribe texto: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de cada pregunta, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para tareas de clasificación estructurada y gating con incertidumbre calibrada.

El modelo se presenta como parte de la competición White Circle Halo y se ha construido con la herramienta Halo. Su relevancia radica en el enfoque: en lugar de generar razonamiento en lenguaje natural, expone directamente probabilidades calibradas (con una temperatura por tipo de pregunta ajustada sobre un split de calibración), lo que facilita su integración en sistemas de decisión automatizados donde se necesita una señal numérica fiable más que una respuesta en prosa.

El checkpoint declara 56.823.261.843 parámetros totales en safetensors, aunque el modelo base se denomina "35B-A3B" (lo que sugiere una arquitectura MoE con aproximadamente 3B parámetros activos). El repositorio ocupa 113,7 GB y la licencia es `muse-spark-open` (licencia "other"). Solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B); ajuste fino LoRA fusionado con cabeza de decisión |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre del base sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (existe una versión GGUF publicada por terceros) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `muse-spark-open` (categoría "other") |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE), y se ajusta mediante supervisión con la pérdida aplicada únicamente sobre el turno de respuesta. El ajuste usa LoRA con r=64 y alpha=128 sobre las proyecciones de atención, 1 época con learning rate 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1.0, entrenado en una única GPU RTX PRO 6000. El adaptador se fusiona en los pesos base. La cabeza de decisión no viene incluida en el checkpoint: transformers 5.26 o superior la construye a partir de `decision.json` y `decision_template.jinja`.

Los datos de entrenamiento suman 117.870 filas en seis familias, publicadas como `kroonen-ai/kai-decider-data`. Cada etiqueta procede de la anotación gold de un dataset o de la construcción de la fila (el código que genera la fila fija su etiqueta), nunca del juicio de un modelo. Las familias incluyen decisiones tipadas recastadas de datasets públicos (30.000 filas), veredictos de política con pares de intercambio de política (23.999), gating de llamadas a herramientas (23.998), enrutamiento con intenciones no vistas en entrenamiento (20.000), decisiones tipadas sintéticas (13.879) y severidad ordinal (5.994). Se reservan 6.726 filas de test y 1.886 de calibración, separadas por grupo, con tipos de escenario e intenciones que el entrenamiento no ve. El profesor (Muse Spark Open sobre Baseten) escribe el texto de los escenarios sintéticos y una segunda llamada descarta los que no coinciden con su especificación.

## Capacidades

- Clasificación estructurada mediante preguntas tipadas: `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel más valor esperado).
- Soporte de hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Entrada de estado en texto plano o JSON.
- Probabilidades calibradas con una temperatura por tipo de pregunta (`choice` 0,973; `noul` 1; `score` 0,91).
- Gating de llamadas a herramientas: decidir si ejecutar, corregir o bloquear una llamada propuesta.
- Veredictos de política: marcar o permitir contenido según una política escrita en el estado.
- Enrutamiento de mensajes a equipos o escalado, con tabla de enrutamiento en el estado.
- Evaluación de severidad en escala ordinal (niveles 2 a 10).
- No genera texto libre: su salida es exclusivamente probabilística.
- Soporte de imagen-texto a texto declarado en los tags (`image-text-to-text`), aunque no se detalla su uso.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje y una tabla de equipos en el estado, el modelo devuelve la probabilidad de asignación a cada equipo, permitiendo umbrales de escalado cuando la confianza es baja.
- Validación de facturas y estados de pago: con un estado JSON que describa la factura (proveedor, importe, pagada, vencimiento), se consulta el estado (`paid`/`overdue`/`draft`) y la urgencia como nivel, útil para disparar alertas financieras.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo decide si ejecutarla, corregirla o bloquearla, detectando errores de argumentos o instrucciones inyectadas en resultados de herramientas.
- Moderación de contenido con política configurable: el veredicto cambia según la política escrita en el estado, lo que permite reutilizar el mismo modelo para distintos marcos de moderación sin reentrenar.
- Triaje de severidad: clasificar contenido en una escala ordinal de 2 a 10 y usar el valor esperado para priorizar revisiones humanas.
- Enrutamiento de intenciones en asistentes conversacionales: clasificar la intención de un mensaje frente a una tabla de intenciones conocidas, con la ventaja de que ~10% de las intenciones no aparecen en entrenamiento.
- Señal de confianza en pipelines de decisión: al devolver probabilidades calibradas (ECE 0,0091 en test), puede actuar como capa de abstención cuando ninguna opción supera un umbral.

## Benchmarks y rendimiento

Resultados publicados en la model card (el conjunto de test es in-distribution para el modelo):

| Benchmark | Ítems | Métrica | Valor |
|---|---:|---|---|
| Held-out test interno | 6.726 | Decision score | 82,09 |
| Held-out test interno | 6.726 | Micro accuracy | 87,5% |
| Held-out test interno | 6.726 | ECE (calibration error) | 0,0091 |
| Typed Decisions (test, zero-shot) | 2.000 decisiones | no disponible (texto truncado en la información) | no disponible |

La información proporcionada sobre el benchmark Typed Decisions está truncada y no permite extraer la puntuación ni la posición en la tabla publicada. No se han facilitado resultados de MMLU, HumanEval ni GSM8K, que además no son el tipo de evaluación para el que está diseñado este modelo.

## Requisitos de hardware

- El checkpoint completo en bfloat16 ocupa aproximadamente 113,7 GB, por lo que la inferencia en precisión nativa requiere más de 100 GB de VRAM (varias GPU o una GPU de gran capacidad).
- GPU recomendadas para precisión nativa: A100 80GB (múltiples), H100 80GB, o GPUs con memoria unificada amplia. El entrenamiento se realizó en una RTX PRO 6000.
- No cabe en GPUs de consumo (RTX 4090, 3090) en bfloat16; sería necesario recurrir a cuantización GGUF.
- Existe una versión GGUF publicada por terceros (`rob-x-ai/kai-decider-35b-qwen4-GGUF`) para Ollama y llama.cpp, que podría permitir despliegue en hardware más modesto según el nivel de cuantización.
- Opciones de despliegue: transformers 5.26+ con `pipeline("decision")`, `transformers serve` con el endpoint `POST /v1/systemone`, y Ollama/llama.cpp mediante el repo GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos de decisión en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4 | Modelo de decisión (MoE finetune) | 56,8B (safetensors) | no disponible | muse-spark-open | Salida probabilística calibrada, sin generación de texto |
| Qwen/Qwen4-35B-A3B (base) | LLM generativo MoE | ~35B (nombre) | no disponible | según Qwen | Genera texto; no expone probabilidades por opción de forma nativa |
| Modelos de clasificación BERT-style | Encoder clasificador | 0,1–1B típicamente | 512–8k | variable | Clasificación de etiqueta única, sin calibración por pregunta ni opciones dinámicas |

La comparación con clasificadores encoder tradicionales es limitada porque kai-decider permite opciones definidas en tiempo de inferencia (hasta 255) y varios tipos de pregunta, algo que un clasificador de etiquetas fijas no ofrece.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No genera texto: no sirve para tareas generativas, resumen, diálogo abierto ni razonamiento en prosa.
- La cabeza de decisión no viene en el checkpoint; cargar el modelo con `pipeline("decision", model="...")` directamente construiría una cabeza sin entrenar. Es obligatorio cargar primero el modelo y pasarlo al pipeline.
- El conjunto de test interno es in-distribution; las métricas publicadas (decision score 82,09, micro accuracy 87,5%) pueden sobreestimar el rendimiento en dominios nuevos.
- El ECE bajo (0,0091) corresponde a ese mismo split; la calibración en producción con distribuciones distintas no está garantizada.
- Riesgo de alucinación de etiquetas: al basarse en la distribución del siguiente token sobre las etiquetas, opciones mal formuladas o ambiguas pueden producir probabilidades poco fiables.
- La licencia `muse-spark-open` es de tipo "other"; es necesario revisar el archivo `LICENSE-MUSE-SPARK-OPEN.md` antes de un uso comercial, ya que las condiciones no están resumidas en la información disponible.
- La información sobre el benchmark público Typed Decisions está truncada; no se puede confirmar su posición relativa.
- El número de parámetros en safetensors (56,8B) no coincide con la denominación "35B" del base; conviene verificar el desglose real de parámetros totales y activos antes de dimensionar el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
