# Mass121/laya-typed-decisions-v2

## Resumen

Laya (laya-typed-decisions-v2) es un modelo de 421 millones de parámetros publicado por Mass121 y desarrollado por Convai Innovations, especializado en lo que el autor denomina "decisiones tipadas" (typed decisions) y "system-one": clasificación estructurada y calibrada sobre estados de flujo de trabajo. El modelo está afinado sobre el conjunto de entrenamiento del benchmark independiente LocalLLaMA/typed-decisions (1.200 casos, 6.000 decisiones) y se evalúa sobre un conjunto de test oficial de 400 casos (2.000 decisiones) repartidos en cuatro dominios: observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad.

Su relevancia radica en que aborda un problema concreto de los sistemas agénticos en producción: tomar decisiones discretas y bien calibradas (con nivel de confianza asociado) en un único forward pass, en lugar de encadenar generación de texto libre. Según la model card, alcanza 0,788 de accuracy y 0,089 de Brier score, superando al modelo general TypeSafe Jev 1.13.0 (0,727) y al techo de autoacuerdo del profesor (0,735), con una latencia mediana de 141,9 ms y coste cero en autoalojamiento.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 4,2 GB y compatibilidad con la librería `transformers` y con endpoints del Hub. No se especifican en la información disponible la arquitectura base exacta, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer para clasificacion de texto; arquitectura base no especificada) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, dimensión oculta ni mecanismo de atención). Los metadatos del Hub indican que es un modelo de 421 millones de parámetros en safetensors, cargable con `transformers` y con la librería propia `laya` (`pip install laya`), y que su tarea principal es clasificación de texto (`text-classification`) sobre el benchmark "System One Decision Benchmark".

El entrenamiento se realizó mediante fine-tuning sobre los 1.200 casos de entrenamiento (6.000 decisiones) del conjunto LocalLLaMA/typed-decisions. La model card menciona las etiquetas "rlcd" (probablemente *reinforcement learning from calibrated decisions*) y "calibrated-decisions" como parte de la metodología, aunque no se aporta detalle sobre el algoritmo de ajuste, la composición del dataset ni el uso de RLHF o DPO. La innovación declarada es la predicción en un único forward pass de respuestas tipadas y calibradas ante un estado de flujo de trabajo y un conjunto de preguntas estructuradas (`agent.predict(state, questions)`), lo que evita la generación autoregresiva y reduce la latencia.

## Capacidades

- Clasificación de texto y toma de decisiones estructuradas sobre estados de flujo de trabajo, con salidas tipadas (typed decisions).
- Predicción calibrada con puntuaciones de confianza (Brier score de 0,089 y ECE de 0,022 según el autor).
- Evaluación de múltiples preguntas sobre un mismo estado en un único forward pass.
- Soporte de dominios específicos evaluados en el benchmark: observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad.
- Integración con la librería `laya` mediante `laya.load(...)` y `agent.predict(state, questions)`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponible.
- Tool calling, agentes multi-paso, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Observabilidad de agentes: el modelo puede evaluar trazas de ejecución de agentes y decidir si una traza es correcta, anómala o requiere intervención, aprovechando su entrenamiento específico en el dominio "Agent Trace Observability" del benchmark.
- Enrutamiento en atención al cliente: dado el estado de una conversación y un conjunto de preguntas tipadas, el modelo decide la siguiente acción (escalar, responder, cerrar) con una confianza calibrada, lo que permite fijar umbrales de derivación a humano.
- Procesamiento de facturas: clasificación de documentos y decisiones sobre campos o estados de aprobación en pipelines de cuentas por pagar, con la ventaja de una latencia mediana de 141,9 ms por caso.
- Triaje de incidentes de seguridad: el modelo evalúa el estado de un incidente y decide severidad o acción recomendada, un dominio incluido explícitamente en el conjunto de test.
- Control de calidad en pipelines de datos: evaluación automática de decisiones previas de un sistema (por ejemplo, etiquetado o moderación) para detectar desviaciones respecto a criterios tipados.
- Sustitución de llamadas a API en producción: al ser autoalojable con coste cero por caso y latencia inferior a la de alternativas como TypeSafe Jev 1.13.0 (710 ms), es adecuado para volúmenes altos de decisiones discretas donde el coste por llamada de API sería prohibitivo.
- Evaluación de conformidad en flujos regulados: registro de decisiones con puntuación de confianza y error de calibración bajo (ECE 0,022), útil para auditar decisiones automatizadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false` en el model-index). Conjunto de test oficial de 400 casos (2.000 decisiones):

| Modelo | Tipo | Accuracy | Soft Acc | Brier Score | ECE | Score MAE | Within 1 Level | Latencia (p50) | Coste/caso |
|---|---|---|---|---|---|---|---|---|---|
| Laya (fine-tuned) | fine-tuned | 0,788 | 0,622 | 0,089 | 0,022 | 0,247 | 0,993 | 141,9 ms | 0,00 USD (autoalojado) |
| TypeSafe Jev 1.13.0 | general | 0,727 | 0,580 | 0,148 | 0,144 | 0,391 | 0,952 | 710 ms | 0,0004 USD (API) |
| ModernBERT-base (149M) | specialist | 0,646 | 0,542 | 0,119 | 0,179 | 0,444 | 0,931 | 349 ms | 0,00 USD |
| Teacher Self-Agreement | techo | 0,735 | - | - | - | - | - | - | - |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 421 millones de parámetros en fp16 se estiman aproximadamente 0,85 GB de pesos; en fp32, unos 1,7 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, el modelo es viable en GPUs de consumo como RTX 3090 o RTX 4090, e incluso en GPUs con 8 GB de VRAM en fp16, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 421 millones de parámetros, aunque no se especifica soporte de cuantización ni requisitos mínimos.
- Opciones de despliegue: librería `laya` (`pip install laya`), `transformers`, endpoints del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 141,9 ms por caso según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya (laya-typed-decisions-v2) | 421M | no disponible | 0,788 | Apache 2.0 | Hugging Face (Mass121/laya-typed-decisions-v2) |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,727 | no disponible | API (coste 0,0004 USD/caso) |
| ModernBERT-base | 149M | no disponible | 0,646 | no disponible | no disponible |

La comparativa se limita a los tres modelos incluidos por el autor en la model card. No hay datos de parámetros, contexto ni licencia para TypeSafe Jev 1.13.0 ni para ModernBERT-base en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); no hay validación independiente en la información disponible.
- El modelo está afinado sobre un benchmark concreto (LocalLLaMA/typed-decisions) y puede degradarse fuera de los cuatro dominios evaluados (observabilidad de agentes, atención al cliente, facturas, seguridad).
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su comportamiento en entradas largas o multilingües.
- Riesgo de alucinación: al ser un modelo de clasificación de decisiones tipadas, el riesgo se traslada a decisiones incorrectas con confianza alta; el ECE de 0,022 es una métrica declarada por el autor y no verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del dataset de entrenamiento ni de la librería `laya`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en octubre de 2026; se trata de un modelo muy reciente y sin adopción pública documentada.
- No se especifican requisitos de hardware, formatos de cuantización ni opciones de despliegue estándar (vLLM, llama.cpp, Ollama), lo que limita la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mass121/laya-typed-decisions-v2
- Dataset del benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Organización del autor: https://huggingface.co/convaiinnovations
