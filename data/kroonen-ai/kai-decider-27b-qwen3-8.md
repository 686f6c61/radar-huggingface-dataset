# kroonen-ai/kai-decider-27b-qwen3.8

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión desarrollado por kroonen-ai a partir de un ajuste fino del modelo base Qwen/Qwen3.8-27B (revisión 3756181). A diferencia de un modelo generativo convencional, no produce texto: lee un estado (en formato de texto o JSON) junto con una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción de cada pregunta, una probabilidad extraída directamente de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para su uso en sistemas de decisión automatizada donde se requiere una salida probabilística calibrada en lugar de una respuesta en lenguaje natural.

El modelo se ha construido con la herramienta Muse Spark Open y se presenta como candidato en la White Circle Halo Competition. El ajuste se realizó mediante LoRA (r 64, alpha 128) sobre las proyecciones de atención y MLP, con una única época, y el adaptador se fusionó posteriormente en los pesos base. Cuenta con 27.356.728.560 parámetros totales, un tamaño de repositorio de 54,7 GB y está disponible en formato safetensors para la librería transformers (versión 5.26 o superior).

Su relevancia actual radica en la creciente demanda de modelos que ofrezcan decisiones calibradas y auditables en flujos de trabajo con agentes, enrutamiento, verificación de políticas o control de llamadas a herramientas, donde una probabilidad bien calibrada es más útil que una respuesta generativa. La licencia es de tipo "other", bajo el nombre muse-spark-open, y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), ajuste fino con LoRA fusionado; cabeza de decisión sobre distribución del siguiente token |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una versión GGUF en rob-x-ai/kai-decider-27b-qwen3.8-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.8-27B y se ajusta mediante supervisión con la pérdida calculada únicamente sobre el turno de respuesta. El ajuste LoRA emplea r 64 y alpha 128 sobre las proyecciones de atención y MLP, con una época, tasa de aprendizaje 0,0001 con decaimiento coseno, secuencias empaquetadas de 8.192 tokens y recorte de gradiente en 1.0, sobre una única GPU RTX PRO 6000. El adaptador resultante se fusiona en los pesos base. La innovación principal es la cabeza de decisión: en lugar de generar texto, el modelo lee la distribución sobre las etiquetas de opción (de A a Z, luego AA a ZZ, hasta 255 opciones por pregunta) y aplica temperaturas de calibración por tipo de pregunta (`choice` 1.01, `noul` 1.25, `score` 0.969), ajustadas sobre un conjunto de calibración reservado.

Los datos de entrenamiento suman 117.870 filas en seis familias, publicadas como kroonen-ai/kai-decider-data. Cada etiqueta procede de la anotación gold de un dataset o de la construcción de la fila (el código que genera la fila fija su etiqueta); ninguna es un juicio de un modelo. Las familias son: typed_public (30.000 filas, recastadas de 420 datasets públicos), policy_verdict (23.999 filas, con pares de intercambio de política), tool_gating (23.998 filas, control de llamadas a herramientas), routing (20.000 filas, enrutamiento a equipos con ~10% de intenciones no vistas en entrenamiento), typed (13.879 filas, decisiones tipadas etiquetadas por construcción) y policy_severity (5.994 filas, severidad en escala ordinal de 2 a 10). Se reservaron 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones que el entrenamiento nunca ve.

## Capacidades

- Decisiones tipadas: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados en texto o JSON, incluyendo tablas de enrutamiento, políticas o datos estructurados de facturación.
- Soporte de hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Calibración probabilística por tipo de pregunta mediante temperaturas ajustadas.
- Verificación de políticas: evalúa si un contenido debe marcarse bajo una política dada, con pares de intercambio de política.
- Control de llamadas a herramientas (tool gating): decide si ejecutar, corregir o bloquear una llamada propuesta, incluyendo errores de argumentos, llamadas fuera de tarea e instrucciones inyectadas en resultados de herramientas.
- Enrutamiento de mensajes a equipos o escalado, con tablas de enrutamiento en el estado.
- Evaluación de severidad en escala ordinal.
- No genera texto: la salida es exclusivamente probabilística.
- Capacidades multilingües limitadas al inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) más allá de la arquitectura base.

## Casos de uso

- Gestión de facturas y cobros: el modelo recibe el estado de una factura en JSON y devuelve la probabilidad de cada estado (pagada, vencida, borrador) y la probabilidad de alertar a finanzas, lo que permite automatizar triajes con umbrales calibrados.
- Moderación de contenido con políticas variables: gracias a la familia policy_verdict, puede evaluar el mismo contenido bajo políticas distintas y devolver la probabilidad de marcado, útil en plataformas con normativas por región o cliente.
- Control de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo estima la probabilidad de que sea correcta, tenga errores de argumentos o esté fuera de tarea, y bloquea o corrige en consecuencia.
- Enrutamiento de tickets y mensajes: con la tabla de enrutamiento en el estado, asigna cada mensaje a un equipo o decide escalar, con probabilidades por equipo que permiten umbrales de derivación.
- Evaluación de severidad en sistemas de confianza y seguridad: asigna una probabilidad a cada nivel de una escala ordinal de 2 a 10, útil para priorizar revisiones humanas.
- Decisión binaria calibrada en pipelines: cualquier pregunta de sí/no (por ejemplo, "¿debe aprobarse esta solicitud?") se responde como probabilidad de verdadero, integrable en sistemas de scoring.
- Automatización de backoffice con estados estructurados: al leer JSON directamente, encaja en flujos donde los datos ya están serializados y no se requiere generación de lenguaje.

## Benchmarks y rendimiento

En el conjunto de test reservado (6.726 filas), el modelo obtiene una puntuación de decisión de 84,73, una precisión micro de 88,7% y un error de calibración (ECE) de 0,012. Ese conjunto es in-distribution para el modelo. La evaluación se realizó con el comando de evaluación de la imagen pública de Halo (halo:blackwell-1.3.0, una RTX PRO 6000). La model card menciona benchmarks públicos de decisiones puntuados con el scorer propio de cada benchmark y una tabla con la posición en el ranking publicado el 2026-12-06, pero los datos de esa tabla no están disponibles en la información proporcionada.

| Benchmark | Items | Score | Otras metricas | Posicion |
|---|---:|---|---|---|
| Test reservado (in-distribution) | 6.726 | 84,73 (decision score) | Precisión micro 88,7%; ECE 0,012 | no disponible |
| Typed Decisions (test, zero-shot) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.356 millones de parámetros en bfloat16, se requieren aproximadamente 54,7 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, al menos 60-70 GB de VRAM para inferencia cómoda en precisión completa.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 (la GPU usada en el entrenamiento y la evaluación). No cabe en GPUs de consumo de 24 GB en bfloat16.
- Versión GGUF: existe en rob-x-ai/kai-decider-27b-qwen3.8-GGUF, lo que permite cuantizaciones para llama.cpp y Ollama, aunque los requisitos exactos de VRAM por cuantización no están disponibles.
- Opciones de despliegue: transformers 5.26 o superior (carga con `AutoModelForImageTextToText` y pipeline `decision`), `transformers serve` con endpoint `POST /v1/systemone`, y llama.cpp/Ollama mediante la versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada. El modelo se distingue por su naturaleza de modelo de decisión (salida probabilística sin generación de texto), lo que dificulta la comparación directa con modelos generativos del mismo tamaño como el propio Qwen3.8-27B. Los datos de comparación con alternativas de la misma categoría no están disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- No genera texto: cualquier caso de uso que requiera respuestas en lenguaje natural necesita otro modelo.
- La evaluación principal es in-distribution; el rendimiento en dominios fuera de la distribución de entrenamiento puede degradarse, especialmente en intenciones de enrutamiento no vistas (~10% en entrenamiento).
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de calibración.
- La licencia muse-spark-open es de tipo "other"; es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md para conocer las restricciones de uso comercial antes de desplegar en producción.
- El pipeline `decision` requiere transformers 5.26 o superior y una carga manual del modelo; usar `pipeline("decision", model="...")` directamente construiría una cabeza no entrenada.
- La longitud de contexto no está declarada en la información disponible, lo que limita la planificación de estados de gran tamaño.
- El modelo tiene muy poca tracción en Hugging Face (5 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
