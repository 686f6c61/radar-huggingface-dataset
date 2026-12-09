# kroonen-ai/kai-decider-30b-glimmer

## Resumen

kai-decider-30b-glimmer es un modelo de decisión especializado, desarrollado por kroonen-ai, que parte del modelo base meta-models/Muse-Glimmer-30B (revisión 1297fd7) y se afina mediante LoRA. A diferencia de un modelo generativo convencional, no escribe texto: lee un estado (en texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones.

El modelo resuelve el problema de convertir un modelo de lenguaje grande en un motor de decisión calibrado y determinista, apto para automatizar clasificación, enrutado, gating de llamadas a herramientas y veredictos de política. Con 29.776.626.688 parámetros (unos 29,8 mil millones) y pesos en safetensors, se distribuye bajo la licencia muse-spark-open con un pipeline declarado de text-classification.

Su relevancia actual radica en la calibración: incluye temperaturas por tipo de pregunta ajustadas sobre una partición de calibración reservada (`choice` 1.01, `noul` 0.856, `score` 1.16), lo que permite usar las probabilidades de salida directamente como estimaciones de confianza en sistemas de producción. El modelo está orientado al inglés y se integra con transformers 5.26 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Muse-Glimmer-30B; no se detalla la arquitectura interna del base) |
| Parámetros totales | 29.776.626.688 (29,8 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; existe una versión GGUF de terceros (rob-x-ai) para Ollama y llama.cpp |
| Idiomas soportados | inglés (en) |
| Licencia | muse-spark-open (licencia "other"; enlace a LICENSE-MUSE-SPARK-OPEN.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre meta-models/Muse-Glimmer-30B mediante un ajuste fino supervisado con LoRA (r 64, alpha 128) aplicado a las proyecciones de atención y MLP, con una única época a una tasa de aprendizaje de 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1.0, entrenado en 8 GPUs B200. El adaptador se fusiona en los pesos base. La pérdida se calcula únicamente sobre el turno de respuesta, y la salida se lee de la distribución del siguiente token sobre las etiquetas de las opciones (A a Z, AA a ZZ, hasta 255 por pregunta).

El conjunto de entrenamiento consta de 117.870 filas en seis familias, publicadas como kroonen-ai/kai-decider-data: typed_public (30.000), policy_verdict (23.999), tool_gating (23.998), routing (20.000), typed (13.879) y policy_severity (5.994). Cada etiqueta procede de la anotación gold de un dataset o de construcción (el código que genera la fila fija su etiqueta); ninguna es el juicio de un modelo. El profesor Muse Spark Open (en Baseten) redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada descarta escenarios cuyo texto no coincide con su especificación. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones no vistos en entrenamiento.

## Capacidades

- Decisiones tipadas: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Estados en texto o JSON: acepta el estado de entrada en ambos formatos.
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Calibración integrada: temperaturas por tipo de pregunta ajustadas sobre una partición reservada.
- Veredictos de política: evalúa contenido bajo una política escrita en el estado, con pares de intercambio de política.
- Gating de llamadas a herramientas: decide ejecutar, corregir o bloquear una llamada propuesta (incluye errores de argumentos, llamadas fuera de tarea e instrucciones plantadas en resultados de herramientas).
- Enrutado: dirige un mensaje a un equipo o lo escala, con la tabla de enrutado en el estado; aproximadamente el 10% de las intenciones no aparecen en entrenamiento.
- Severidad ordinal: puntuación en una escala de niveles 2 a 10.
- No genera texto: la salida es siempre una distribución de probabilidad.
- Idiomas: únicamente inglés.

## Casos de uso

- Automatización de cuentas por pagar: el modelo lee un estado JSON con los datos de una factura (proveedor, importe, estado de pago, vencimiento) y devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`) y la urgencia esperada, lo que permite priorizar la cola de revisión sin escribir reglas ad hoc.
- Moderación de contenido con política configurable: dado un texto y una política incluida en el estado, devuelve la probabilidad de que deba marcarse; los pares de intercambio de política permiten verificar que el mismo contenido se permite bajo otra política, útil para auditar reglas de moderación.
- Gating de agentes y llamadas a herramientas: antes de ejecutar una llamada propuesta por un agente, el modelo estima la probabilidad de que sea correcta, tenga errores de argumentos o esté fuera de tarea, y bloquea las que superan un umbral de riesgo.
- Enrutado de tickets y mensajes: con la tabla de equipos en el estado, calcula la probabilidad de cada destino y la de escalado; al cubrir intenciones no vistas en entrenamiento, sirve para bandejas de entrada con colas cambiantes.
- Puntuación de severidad en revisión de contenido: sobre una escala ordinal de 2 a 10, devuelve la distribución de niveles y el valor esperado, lo que permite ordenar casos por gravedad en lugar de aplicar umbrales binarios.
- Decisión con abstención por incertidumbre: al estar calibrado (ECE 0,0082 en el conjunto de test en distribución), las probabilidades pueden usarse para derivar automáticamente los casos de baja confianza a revisión humana, reduciendo falsos positivos en pipelines de clasificación.
- Integración como servicio: `transformers serve` expone las mismas peticiones en `POST /v1/systemone`, lo que facilita desplegarlo detrás de una API interna para múltiples consumidores.

## Benchmarks y rendimiento

Conjunto de test reservado (6.726 filas, en distribución para este modelo): decision score 84,14, exactitud micro 88,4%, ECE 0,0082.

| Benchmark | Ítems | Puntuación | Otras métricas | Posición |
|---|---:|---|---|---|
| Typed Decisions (test, zero-shot) | 2.000 decisiones | exactitud 0,711 | KL 0,379 · Brier 0,140 · ECE 0,040 | 26 de 46 |
| OpenDecisions (1.0.1) | 2.352 | Capability 73,9 | Intelligence 66,2 · Calibration 81,7 · TVD 0,234 | 19 de 26 |
| DecisionPivot (v1.1, core track) | 7.800 | pair accuracy 25,0 | exactitud 59,2 · level-3 pair 11,6 · auto at 5% 10,5 | no disponible (dato truncado en la información) |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 60 GB solo para los pesos (29,8 mil millones de parámetros), más memoria para activaciones y caché KV; el repositorio ocupa 59,6 GB.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB o B200; no cabe en una GPU de consumo de 24 GB en precisión completa.
- GPU de consumo: viable únicamente con cuantización, a través de la versión GGUF de terceros (rob-x-ai/kai-decider-30b-glimmer-GGUF) para Ollama y llama.cpp; el nivel de cuantización concreto no está disponible en la información.
- Opciones de despliegue: pipeline `decision` de transformers 5.26 o superior con `dtype="bfloat16"` y `device_map="auto"`; `transformers serve` con endpoint `POST /v1/systemone`; Ollama y llama.cpp mediante la versión GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas). La model card únicamente ofrece la posición del modelo dentro de las tablas publicadas de cada benchmark de decisión: 26 de 46 en Typed Decisions y 19 de 26 en OpenDecisions.

## Limitaciones y advertencias

- Idiomas: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Sesgos: los datos de entrenamiento provienen de datasets públicos de moderación, atención al cliente y llamadas a funciones, por lo que pueden heredar sesgos de esas fuentes; no se documenta un análisis de sesgo específico.
- Alucinación: el modelo no genera texto, por lo que el riesgo de alucinación textual es nulo; sin embargo, las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento (los resultados publicados en Typed Decisions y OpenDecisions, con ECE de 0,040 y calibración 81,7, son peores que en el test interno).
- Contexto: la longitud de contexto no está documentada; las secuencias de entrenamiento se empaquetaron a 8.192 tokens, lo que sugiere un límite práctico en ese orden.
- Licencia: muse-spark-open es una licencia "other"; deben revisarse las condiciones de uso comercial en LICENSE-MUSE-SPARK-OPEN.md antes de desplegar en producción.
- Integración: requiere transformers 5.26 o superior para leer `decision.json` y `decision_template.jinja`; las versiones GGUF son de terceros y no están cubiertas por la garantía del autor.
- Uso: no es un modelo conversacional ni generativo; emplearlo para generar texto no es su propósito y no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Licencia muse-spark-open: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Versión GGUF de terceros: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Repositorio Halo: https://github.com/whitecircle/halo
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Benchmark OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Benchmark DecisionPivot: https://huggingface.co/datasets/startlux-models/DecisionPivot
