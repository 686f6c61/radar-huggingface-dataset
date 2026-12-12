# kroonen-ai/kai-decider-30b-glimmer

## Resumen

kai-decider-30b-glimmer es un modelo de decisión derivado de meta-models/Muse-Glimmer-30B mediante un fine-tuning con LoRA que posteriormente se fusiona con los pesos base. No es un modelo generativo al uso: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción, una probabilidad extraída directamente de la distribución del siguiente token sobre las etiquetas de las opciones. No escribe texto. Lo desarrolla kroonen-ai en el marco de la competición White Circle Halo.

El modelo resuelve el problema de convertir un LLM en un clasificador y evaluador probabilístico calibrado con múltiples opciones (hasta 255 por pregunta) sin necesidad de generar cadenas de texto ni de parsear salidas. Las probabilidades están calibradas con una temperatura por tipo de pregunta ajustada sobre un conjunto de calibración reservado (`choice` 1.01, `noul` 0.856, `score` 1.16), lo que lo hace relevante para pipelines de decisión automatizada donde importa la confianza y no solo la etiqueta.

Cuenta con 29.776.626.688 parámetros reales según los safetensors, un repositorio de 59,6 GB y licencia propia muse-spark-open. Está pensado exclusivamente para inglés y su uso previsto son tareas de clasificación y decisión estructurada, no la generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse-Glimmer-30B), fine-tuning LoRA fusionado |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (entrenamiento con secuencias empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | bfloat16 (pesos principales); GGUF (repo rob-x-ai/kai-decider-30b-glimmer-GGUF); MLX 4-bit y 8-bit |
| Idiomas soportados | en |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B en la revisión `1297fd7` y se ajusta con supervisión (SFT) aplicando la pérdida únicamente sobre el turno de respuesta. El adaptador LoRA tiene rango 64 y alpha 128 sobre las proyecciones de atención y MLP, se entrena 1 época con tasa de aprendizaje 0.0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1.0 sobre 8 GPU B200. Posteriormente el adaptador se fusiona en los pesos base.

Los datos de entrenamiento son 117.870 filas en seis familias publicadas como kroonen-ai/kai-decider-data: `typed_public` (30.000), `policy_verdict` (23.999), `tool_gating` (23.998), `routing` (20.000), `typed` (13.879) y `policy_severity` (5.994). Todas las etiquetas proceden de anotaciones gold de datasets públicos o de construcción (el código que genera la fila fija su etiqueta); ninguna es un juicio de un modelo. El profesor Muse Spark Open sobre Baseten redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada descarta escenarios cuyo texto no coincide con ella. Se reservan 6.726 filas de test y 1.886 de calibración, divididas por grupo e incluyendo tipos de escenario e intenciones que el entrenamiento no ve.

La innovación técnica principal es el formato de decisión: las opciones se etiquetan de A a Z y de AA a ZZ (hasta 255 por pregunta) y la probabilidad se lee de la distribución del siguiente token sobre esas etiquetas, con temperaturas de calibración por tipo de pregunta almacenadas en `decision.json` y una plantilla `decision_template.jinja`.

## Capacidades

- Decisiones tipadas `choice`: probabilidad de cada criterio de una pregunta de elección múltiple.
- Decisiones tipadas `noul`: probabilidad de que una afirmación sea verdadera.
- Decisiones tipadas `score`: probabilidad de cada nivel de una escala ordinal y su valor esperado.
- Lectura de estados en texto plano o JSON, con hasta 255 opciones por pregunta.
- Calibración probabilística por tipo de pregunta ajustada sobre un split reservado.
- Veredictos de política (`policy_verdict`), incluidos pares de intercambio de política que marcan el mismo contenido bajo una política y lo permiten bajo otra.
- Gating de llamadas a herramientas (`tool_gating`): ejecutar, corregir o bloquear una llamada propuesta, incluida la detección de instrucciones inyectadas en resultados de herramientas.
- Enrutamiento de mensajes a equipos o escalado (`routing`), con la tabla de enrutamiento en el estado y con intenciones no vistas en entrenamiento.
- Puntuación de severidad en escala ordinal de niveles 2 a 10 (`policy_severity`).
- Servicio vía `pipeline("decision")` de transformers 5.26 o superior y endpoint `POST /v1/systemone` con `transformers serve`.
- No genera texto libre; no se documentan capacidades de visión, audio, tool calling generativo ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de facturas y documentos financieros: el modelo recibe el estado JSON de una factura y devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`) y una puntuación de urgencia con valor esperado, lo que permite fijar umbrales de escalado en lugar de depender de una etiqueta única.
- Moderación de contenido con política explícita: con `policy_verdict` se escribe la política en el estado y el modelo devuelve la probabilidad de marcado; los pares de intercambio de política permiten auditar si el sistema marca el mismo contenido de forma distinta según la política aplicada.
- Gating de agentes con herramientas: antes de ejecutar una llamada propuesta por un agente, el modelo evalúa si debe ejecutarse, corregirse o bloquearse, incluyendo casos de argumentos erróneos, llamadas fuera de tarea e instrucciones plantadas en resultados de herramientas.
- Enrutamiento de tickets y correo entrante: con la tabla de enrutamiento incluida en el estado, el modelo asigna el mensaje a un equipo o lo escala, y su entrenamiento con intenciones no vistas al ~10% lo hace adecuado para colas con vocabulario cambiante.
- Priorización de colas de revisión: la salida `score` con valor esperado permite ordenar casos por severidad (niveles 2 a 10) y asignar revisores humanos donde la probabilidad de nivel alto es mayor.
- Automatización de triaje en atención al cliente: clasificación probabilística de la intención y del estado de la conversación para decidir respuesta automática, escalado o espera, con confianza calibrada para fijar umbrales.
- Evaluación de riesgo en pipelines de decisión: al no generar texto, la salida es directamente consumible por sistemas de reglas y permite registrar la distribución completa de probabilidades para auditoría.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (6.726 filas):

| Metrica | Valor |
|---|---|
| Decision score | 84.11 |
| Micro accuracy | 88.4% |
| Error de calibración | no disponible (el dato aparece truncado en la información proporcionada) |

No se han publicado en la información disponible resultados por familia de tarea ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 60 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB por GPU.
- GPU recomendadas: B200 (usadas en entrenamiento), H100 80 GB y A100 80 GB para bfloat16; para cuantizaciones GGUF o MLX, GPU consumer con suficiente memoria.
- En GPU consumer: las variantes GGUF (llama.cpp/Ollama) y MLX 4-bit y 8-bit permiten ejecución en Apple silicon y en GPUs NVIDIA con memoria reducida; el tamaño exacto por cuantización no está disponible en la información proporcionada.
- Opciones de despliegue: transformers 5.26 o superior con `pipeline("decision")` y `transformers serve` (`POST /v1/systemone`); Ollama (`ollama pull kroonen-ai/kai-decider-30b-glimmer`); llama.cpp con los GGUF de rob-x-ai/kai-decider-30b-glimmer-GGUF; MLX en Apple silicon.
- vLLM 0.35.0 no soporta todavía esta arquitectura en su endpoint de decisión, y SGLang 1.0.0 carga el modelo pero devuelve respuestas de decisión incorrectas (verificado en OpenDecisions, JevBench y Typed Decisions). En GPU NVIDIA se recomienda Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos de decisión con salida probabilística sobre etiquetas). Como referencia de tamaño y base:

| Modelo | Parametros | Contexto | Tipo de salida | Licencia |
|---|---|---|---|---|
| kai-decider-30b-glimmer | 29,78 B | no disponible | Probabilidades por opción (choice, noul, score) | muse-spark-open |
| Muse-Glimmer-30B (base) | no disponible | no disponible | Texto generativo | no disponible |
| Alternativas de clasificación tipo LLM | no disponible | no disponible | Texto o etiqueta | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- No genera texto: cualquier caso de uso que requiera explicaciones o salidas redactadas necesita otro modelo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente fuera de las distribuciones de entrenamiento; las temperaturas de calibración se ajustaron en un split concreto y pueden no transferirse a dominios muy distintos.
- Sesgos heredados de los datasets de origen (`civil_comments`, `measuring-hate-speech`, `Aegis-AI-Content-Safety-Dataset-2.0`, `DynaBench`, entre otros) y del profesor que redactó los escenarios sintéticos.
- La licencia muse-spark-open es una licencia propia con condiciones que deben revisarse antes de uso comercial; el enlace está en el repositorio.
- vLLM y SGLang no son opciones viables actualmente para el endpoint de decisión (sin soporte o con respuestas incorrectas), lo que limita el despliegue a gran escala en infraestructura NVIDIA a Ollama o llama.cpp.
- El dato de error de calibración en test aparece truncado en la información disponible; conviene consultar la model card completa antes de fijar umbrales de producción.
- El modelo se publicó en el contexto de una competición (White Circle Halo) y tiene un volumen de descargas bajo (131), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia muse-spark-open: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
- GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Ollama: https://ollama.com/kroonen-ai/kai-decider-30b-glimmer
