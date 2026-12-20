# EryriLabs/DiffusionGemma-26B-A4B-Hev

## Resumen

Hev (DiffusionGemma-26B-A4B-Hev) es un modelo de decisión de tipo "System-One" desarrollado por EryriLabs (Dwain Barnes) que combina un backbone de difusión de texto congelado, `google/diffusiongemma-26B-A4B-it`, con una cabeza de decisión basada en un modelo de espacio de estados bidireccional (Hydra, el primo bidireccional de Mamba). El modelo no genera prosa: recibe un fragmento de texto y un esquema de preguntas tipadas y devuelve probabilidades calibradas para cada opción, por ejemplo `billing 0.88, technical 0.12, sales 0.00`.

La propuesta es relevante porque aplica un SSM (state-space model) dentro de un modelo de decisión tipo Jev/System-One, algo que, según el autor, no se había hecho antes con pesos abiertos. La cabeza es un ensamble de tres semillas (42, 43 y 44) con 44.476.866 parámetros en total y se entrena en minutos; el backbone aporta la lectura del texto y del lienzo JSON de respuesta mediante su encoder y su denoiser bidireccional. Solo soporta inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusión de texto (DiffusionGemma, congelado) + cabeza Hydra (SSM bidireccional, ensamble de 3 semillas) |
| Parametros totales | 44.476.866 en la cabeza Hydra; parámetros del backbone no disponibles (el ID sugiere 26B/A4B, dato sin verificar) |
| Parametros activos | No disponible (el sufijo A4B del backbone sugiere 4B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (recomendado); `load_in_4bit=True` no probado y con ahorro de memoria escaso según el autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con `trust_remote_code` y código custom) |

## Arquitectura y entrenamiento

El modelo tiene dos componentes. El primero es DiffusionGemma de Google, congelado y sin fine-tuning: una pasada de su encoder procesa el texto de entrada y una pasada de su denoiser bidireccional procesa un pequeño lienzo JSON con la respuesta. El segundo es la cabeza Hydra, un modelo de espacio de estados bidireccional que lee conjuntamente todos los tokens del texto y todas las ranuras de respuesta en tiempo lineal y produce probabilidades calibradas. La cabeza es un ensamble de tres semillas (42, 43 y 44) cuyas probabilidades se promedian.

El entrenamiento de la cabeza se realizó sobre el split `train` de `LocalLLaMA/typed-decisions`, con evaluación en el split `test` (400 casos, 2.000 decisiones). No se detallan el número de tokens de entrenamiento ni si hubo RLHF o DPO, ya que el backbone no se fine-tuneó. La innovación declarada por el autor es doble: colocar un SSM sobre las representaciones de un modelo de lenguaje de difusión y usar un modelo de espacio de estados dentro de un modelo de decisión tipo System-One/Jev, frente a los clones abiertos existentes basados en Qwen o Gemma con LoRA o en encoders estilo BERT con cabeza lineal.

## Capacidades

- Decisión tipada con salida probabilística: preguntas de tipo `choice` (clasificación multietiqueta con probabilidades por opción), `noul` (booleano con probabilidad) y `score` (puntuación ordinal con criterios).
- Calibración explícita: el modelo reporta métricas de calibración (ECE, Brier, NLL) sobre el dataset de evaluación.
- Lectura conjunta de texto y esquema de respuesta en una sola pasada del backbone más la cabeza.
- Compatibilidad de API con el endpoint `/v1/systemone` de Jev, de modo que el código cliente existente no requiere cambios.
- Servido local mediante FastAPI y Uvicorn a través de un `build_app` incluido en el repo.
- No es un modelo generativo de texto: no produce prosa ni respuestas abiertas.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Multilingüe: no, solo inglés.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un esquema con preguntas como "¿qué equipo debe gestionarlo?" (`choice`) y "¿es urgente?" (`noul`), y devuelve probabilidades que pueden usarse directamente para enrutar con umbrales configurables.
- Clasificación de alertas de seguridad: dado un log o alerta, se definen preguntas tipadas sobre severidad (`score`) y categoría (`choice`), y las probabilidades calibradas permiten priorizar la cola de incidentes.
- Enrutamiento de logs de agentes: en pipelines de agentes, Hev puede etiquetar cada paso con decisiones estructuradas (tipo de fallo, necesidad de escalado) sin generar texto libre.
- Automatización de decisiones con umbrales de confianza: al devolver probabilidades en lugar de prosa, el sistema puede abstenerse o escalar a revisión humana cuando la probabilidad cae por debajo de un umbral, aprovechando la calibración reportada.
- Sustitución local de APIs de decisión tipo Jev: al compartir la forma de petición y respuesta con `/v1/systemone`, se puede desplegar en local con pesos abiertos y mantener el código cliente.
- Evaluación de calidad de datos etiquetados: usar las probabilidades como señal de confianza para detectar ejemplos ambiguos en un conjunto de entrenamiento o de anotación.
- Filtrado previo en pipelines RAG o de moderación: decidir con una probabilidad si un documento o mensaje pertenece a una categoría antes de invocar un LLM generativo más costoso.

## Benchmarks y rendimiento

Evaluación en el split `test` de `LocalLLaMA/typed-decisions` (400 casos, 2.000 decisiones), en el ajuste "specialist" (cabeza entrenada sobre el split `train`):

| Modelo | n | acc | soft_acc | macro_f1 | kl | tv | brier | nll | ece | score_mae | within_1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DiffusionGemma zero-shot canvas read | 2000 | 0.708 | 0.573 | 0.551 | 1.333 | 0.362 | 0.304 | 2.100 | 0.213 | 0.411 | 0.934 |
| Hev | 2000 | 0.731 | 0.584 | 0.626 | 0.185 | 0.213 | 0.094 | 0.952 | 0.162 | 0.303 | 0.976 |

Según el autor, en el leaderboard del dataset (consultado el 2026-10-02) siete filas ajustadas o fine-tuned sobre `train` superan a Hev en exactitud, desde OpenDecider-large-td con 0.801 hasta Laya con 0.766, y las que reportan Brier están en 0.043-0.045 frente al 0.094 de Hev. Por debajo quedan Bekko System One 400M (0.668 de exactitud, 0.113 de Brier), ModernBERT-base (0.646, 0.119) y MiniLM-L6 (0.587, 0.143). La self-agreement del profesor en el dataset es 0.735, y Hev está en 0.731. En filas zero-shot, meraGPT Decider 1 obtiene 0.768 y 0.052 de Brier, Liquid AI d1 0.742 y 0.155, y TypeSafe Jev 1.13.0 0.727 y 0.148; el dataset card advierte de que no se deben comparar directamente números ajustados con números zero-shot.

## Requisitos de hardware

- VRAM: el autor indica que se necesita una GPU de 80 GB para el backbone en bf16. La cabeza Hydra es pequeña (44,5 M de parámetros) y cabe en cualquier GPU.
- `load_in_4bit=True` está sin probar: los parámetros de expertos fusionados de DiffusionGemma no son `nn.Linear`, por lo que bitsandbytes deja la mayor parte de los pesos en bf16 y el ahorro de memoria es escaso.
- GPU recomendadas: A100 80 GB o H100 80 GB para el backbone en bf16; la cabeza puede ejecutarse en CPU o en cualquier GPU consumer.
- No cabe en GPU consumer para el backbone completo en bf16 según los requisitos indicados.
- Despliegue: `transformers>=5.17` con `trust_remote_code=True`; servido local con FastAPI y Uvicorn mediante `build_app`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Exactitud (test) | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hev (este modelo) | Backbone de difusión congelado + cabeza SSM Hydra | 0.731 | 0.094 | Apache 2.0 | Pesos abiertos en HF |
| OpenDecider-large-td | Fitted sobre `train` del dataset | 0.801 | no disponible | no disponible | Leaderboard del dataset |
| Laya | Fitted sobre `train` del dataset | 0.766 | no disponible | no disponible | Leaderboard del dataset |
| Bekko System One 400M | Fitted sobre `train` del dataset | 0.668 | 0.113 | no disponible | Leaderboard del dataset |
| ModernBERT-base | Fitted sobre `train` del dataset | 0.646 | 0.119 | no disponible | Leaderboard del dataset |
| MiniLM-L6 | Fitted sobre `train` del dataset | 0.587 | 0.143 | no disponible | Leaderboard del dataset |
| TypeSafe Jev 1.13.0 | Zero-shot | 0.727 | 0.148 | no disponible | Servicio/API |
| meraGPT Decider 1 | Zero-shot | 0.768 | 0.052 | no disponible | Leaderboard del dataset |
| Liquid AI d1 | Zero-shot | 0.742 | 0.155 | no disponible | Leaderboard del dataset |

La comparación directa entre filas ajustadas y zero-shot no es válida según el dataset card. Hev destaca por ser el único de los listados que combina un backbone de difusión con una cabeza SSM y que publica pesos abiertos bajo Apache 2.0.

## Limitaciones y advertencias

- Es un especialista: la cabeza se ajustó sobre el split `train` de los mismos cuatro flujos de trabajo con los que se evalúa y no puede responder a esquemas de preguntas para los que no fue entrenado.
- Solo inglés; no hay soporte multilingüe.
- No genera texto libre: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; el ECE reportado es 0.162.
- La exactitud de 0.731 está cerca de la self-agreement del profesor (0.735), lo que según el dataset card sugiere que el modelo puede estar aprendiendo peculiaridades del profesor.
- Licencia Apache 2.0 permite uso comercial, pero el código custom (`trust_remote_code`) debe revisarse antes de desplegar en producción.
- Requiere GPU de 80 GB para el backbone en bf16; la cuantización a 4 bits no está probada y ofrece poco ahorro.
- El tamaño del repo es 52,2 GB, lo que implica una descarga considerable.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir del ID del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/DiffusionGemma-26B-A4B-Hev
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de benchmark: https://huggingface.co/datasets/Praveenrajus/jev-bench
