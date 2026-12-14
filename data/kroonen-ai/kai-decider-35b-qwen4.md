# kroonen-ai/kai-decider-35b-qwen4

## Resumen

kai-decider-35b-qwen4 es un modelo de decisión desarrollado por kroonen-ai, construido como un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B mediante LoRA y posterior fusión de pesos. A diferencia de un modelo generativo convencional, no escribe texto: lee un estado (en texto o JSON) junto con una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para tareas de clasificación y decisión estructurada, no para generación libre.

El modelo se distribuye con licencia propia "muse-spark-open" y está vinculado a la competición White Circle Halo. Su relevancia radica en el enfoque: en lugar de pedir a un LLM que "razone" y emita una respuesta textual que luego hay que parsear, expone directamente probabilidades calibradas por tipo de pregunta (temperaturas ajustadas sobre un conjunto de calibración reservado), lo que facilita su integración en sistemas de decisión automatizados donde se necesita una señal numérica fiable.

El checkpoint declara 56.823.261.843 parámetros en los metadatos del Hub, aunque el nombre comercial hace referencia a "35B" y a una arquitectura MoE (mezcla de expertos) heredada de Qwen4-35B-A3B. El repositorio ocupa 113,7 GB y solo soporta inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B), ajuste fino con LoRA fusionado; cabeza de decisión sobre distribución de siguiente token |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nombre comercial "35B" |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el número de activos en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (nativo); GGUF (via rob-x-ai); MLX 4-bit y 8-bit (via rob-x-ai) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia propia, enlace en el repo) |
| Formato de pesos | safetensors; GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revisión e45bb95), una arquitectura MoE, y se ajusta mediante LoRA con rango 64 y alpha 128 aplicado sobre las proyecciones de atención, durante 1 época con tasa de aprendizaje 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y gradient clipping. La pérdida se calcula únicamente sobre el turno de respuesta. Posteriormente los pesos LoRA se fusionan en el checkpoint final.

La innovación principal es el paradigma de "modelo de decisión": en lugar de generar texto, el modelo produce una distribución de probabilidad sobre etiquetas de opciones (de A a Z, luego AA a ZZ, hasta 255 opciones por pregunta). El repositorio incluye `decision.json` y `decision_template.jinja`, que transformers 5.26 o superior lee para mapear el modelo a una cabeza de decisión. Las probabilidades están calibradas con una temperatura por tipo de pregunta (`choice` 0,973; `noul` 1; `score` 0,91) ajustada sobre un split de calibración reservado.

Los datos de entrenamiento son 117.870 filas en seis familias (typed_public, policy_verdict, tool_gating, routing, typed, policy_severity), publicadas como kroonen-ai/kai-decider-data. Todas las etiquetas provienen de anotaciones gold de conjuntos públicos o de construcción (el código que genera la fila fija su etiqueta), nunca del juicio de un modelo. El profesor Muse Spark Open escribe el texto de los escenarios sintéticos según una especificación, y una segunda llamada descarta escenarios cuyo texto no coincide con la especificación. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones que el entrenamiento no ve.

## Capacidades

- Decisiones tipadas: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel más valor esperado).
- Entrada de estado en texto o JSON.
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y AA a ZZ.
- Probabilidades calibradas por tipo de pregunta.
- Clasificación de texto (pipeline_tag `text-classification`).
- Veredictos de política (flagged/no flagged) con pares de intercambio de política.
- Gating de llamadas a herramientas: ejecutar, corregir o bloquear una llamada propuesta.
- Enrutamiento de mensajes a equipos o escalado, con tabla de enrutamiento en el estado.
- Evaluación de severidad en escala ordinal de niveles 2 a 10.
- No genera texto libre; no es un modelo conversacional.
- Soporte de imagen-texto-a-texto según los tags (`image-text-to-text`), aunque la model card no detalla capacidades de visión.

## Casos de uso

- Clasificación de facturas y estados de pago: dado un JSON con datos de factura (proveedor, total, pagado, vencimiento), el modelo devuelve la probabilidad de cada estado (pagada, vencida, borrador) y una puntuación de urgencia, lo que permite priorizar cobros de forma automática y auditable.
- Veredicto de moderación de contenido bajo política: con la política escrita en el estado, el modelo devuelve la probabilidad de que un contenido sea marcado, y los pares de intercambio de política permiten comprobar que el mismo contenido se permite bajo otra política, útil para sistemas de moderación configurables.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo evalúa si debe ejecutarse, corregirse o bloquearse (por errores de argumentos, desvío de tarea o instrucciones inyectadas en resultados de herramientas), añadiendo una capa de seguridad determinista y probabilística.
- Enrutamiento de tickets y mensajes: con la tabla de enrutamiento en el estado, el modelo asigna un mensaje a un equipo o decide escalar, con capacidad de manejar intenciones no vistas en entrenamiento (alrededor del 10% de las intenciones nunca aparecen en training).
- Evaluación de severidad en contenido dañino: sobre una escala ordinal de 2 a 10, el modelo devuelve la probabilidad de cada nivel y su valor esperado, útil para priorizar revisiones humanas.
- Automatización de decisiones de negocio con probabilidades calibradas: al exponer probabilidades en lugar de texto, se integra directamente en umbrales y reglas de negocio, y el endpoint `POST /v1/systemone` de `transformers serve` permite servirlo como servicio HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de un split de test de 6.726 filas y de calibración de 1.886 filas, pero no presenta métricas (exactitud, AUC, calibración) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 113,7 GB, por lo que requiere al menos esa cantidad de memoria para carga completa en precisión nativa; las versiones cuantizadas (GGUF, MLX 4-bit/8-bit) reducen el requisito de forma significativa, aunque no se detalla el tamaño exacto en la informacion proporcionada.
- GPU recomendadas: para bfloat16 completo se necesita hardware de clase H100/A100 de 80 GB en configuración multi-GPU o con descarga parcial; para cuantizaciones, GPU consumer de gama alta (RTX 4090, etc.) podrían ser viables, aunque no se especifica.
- Cabe en consumer GPU: sí, en versiones cuantizadas (GGUF, MLX 4-bit/8-bit), según las opciones publicadas por rob-x-ai; no se detalla qué GPU concretas.
- Opciones de despliegue: transformers 5.26 o superior (con `decision.json` y `decision_template.jinja`), `transformers serve` con endpoint `POST /v1/systemone`, Ollama, llama.cpp, MLX en Apple silicon. vLLM 0.35.0 no soporta aún esta arquitectura en su endpoint de decisión; SGLang no fue comprobado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4 | 56,8B (metadatos) | no disponible | Modelo de decisión con probabilidades calibradas | muse-spark-open | Hugging Face, Ollama, GGUF, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | LLM generativo MoE | según Qwen | Hugging Face |
| Modelos de clasificación BERT-like | típicamente <1B | típicamente 512 tokens | Clasificación supervisada | variable | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión con salida probabilística estructurada) no está disponible en la informacion proporcionada. El modelo base Qwen4-35B-A3B es la referencia natural por herencia, pero no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no hay soporte multilingüe declarado.
- No genera texto: no es apto para tareas conversacionales, resumen o generación libre.
- Riesgo de alucinación: aunque las etiquetas de entrenamiento son gold o por construcción, el modelo puede asignar alta probabilidad a opciones incorrectas en estados fuera de distribución.
- La calibración de temperaturas se ajustó sobre un split específico; puede degradarse en dominios distintos.
- Licencia "muse-spark-open" (licencia propia): es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md para conocer las restricciones de uso comercial antes de desplegarlo en producción.
- vLLM 0.35.0 no soporta esta arquitectura en su endpoint de decisión; SGLang no fue comprobado, lo que limita las opciones de servido de alto rendimiento en NVIDIA.
- El número de parámetros declarado en los metadatos (56,8B) no coincide con el nombre comercial "35B"; conviene verificar el tamaño real antes de planificar el hardware.
- Alrededor del 10% de las intenciones de enrutamiento no aparecen en entrenamiento, lo que puede afectar a la cobertura en producción.
- El modelo está vinculado a una competición (White Circle Halo) y tiene muy pocas descargas (141) y likes (1), lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Ollama: https://ollama.com/kroonen-ai/kai-decider-35b-qwen4
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
