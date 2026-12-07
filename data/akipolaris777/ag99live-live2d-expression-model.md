# AkiPolaris777/ag99live-live2d-expression-model

## Resumen

AG99 Live2D Expression Model es un adaptador LoRA (PEFT) publicado por AkiPolaris777 que convierte diálogo en lenguaje natural en JSON de intención de movimiento para el motor de animación AG99live. No es un modelo de propósito general: es un componente especializado que recibe un prompt de sistema con el contrato `engine.motion_intent.v4` y devuelve una estructura `motion_steps[]` con valores de eje semántico (`head_pitch`, `head_yaw`, `gaze_x`, etc.) que el runtime de AG99live mapea a parámetros Live2D concretos (`ParamAngleX`, `ParamEyeBallX`) según el perfil del personaje activo.

El adaptador se entrena sobre `XHToken/Spark-X2.6-1.7B-Base`, un modelo base de 1.700 millones de parámetros, y se distribuye en formato safetensors bajo la librería `peft`. Su función es estrictamente acotada: no genera los parámetros finales de Live2D ni controla VTube Studio directamente, sino que produce una representación intermedia validable, limitada por el perfil semántico del personaje. Esto permite que un mismo adaptador sirva para distintos modelos Live2D siempre que cada uno tenga su propio perfil de mapeo.

La relevancia del proyecto es doble: por un lado, demuestra un patrón de adaptación de un LLM pequeño a un dominio estructurado muy específico (generación de JSON de animación con restricciones de esquema); por otro, forma parte del ecosistema AG99live, un proyecto de código abierto para VTubers animados por IA. El repositorio acumula 68 descargas y 1 like en el momento de la consulta, y su versión recomendada es `v7-20261102`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `XHToken/Spark-X2.6-1.7B-Base` |
| Parámetros totales | 1.700 millones (modelo base); el adaptador LoRA añade un número no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible (los ejemplos de la model card están en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre un transformer decoder-only de 1.700 millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención) ni el rango, alpha o módulos objetivo del LoRA. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base `XHToken/Spark-X2.6-1.7B-Base`, que requiere `trust_remote_code=True`, lo que sugiere que el modelo base incluye código personalizado no estándar.

El entrenamiento se orienta a una tarea de generación estructurada: dado un prompt de sistema con el contrato `engine.motion_intent.v4`, el perfil semántico del personaje y el contexto conversacional, el modelo debe emitir JSON con `motion_steps` (1 a 4 pasos), `duration_weight` por paso, `duration_hint_ms` opcional e `intent_tags` opcionales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La model card indica que el repositorio no contiene los registros de chat originales, las bases de datos de grabación de parámetros VTS ni el dataset completo de entrenamiento.

El proyecto usa versionado por tags dentro del mismo repositorio: cada versión se entrena de forma incremental sobre el adaptador anterior, no desde el modelo base. La versión actual es `v7-20261102`, descrita como LoRA de producción estable y punto de partida para entrenamientos posteriores. `main` apunta a la versión recomendada.

## Capacidades

- Generación de JSON estructurado de intención de movimiento para el contrato `engine.motion_intent.v4`.
- Producción de `motion_steps` con 1 a 4 pasos ordenados, cada uno con `axis_values` y `duration_weight`.
- Emisión de `duration_hint_ms` como pista opcional de duración.
- Emisión de `intent_tags` como metadatos de entrenamiento o recuperación.
- Generación de poses estables (un solo paso) y de movimientos continuos, repetidos, de ida y vuelta o secuenciados (2 a 4 pasos).
- Respeto de las restricciones del perfil semántico: solo usa IDs de eje permitidos y valores dentro de `value_range`.
- Adaptación a distintos personajes Live2D mediante perfiles de mapeo, sin reentrenar el adaptador.
- No emite `axis_levels` ni `axis_values` a nivel raíz; el adapter de AG99live añade `schema_version`, `model_id`, `profile_id` y `profile_revision`.
- Soporte de tool calling, agentes, visión o audio: no disponible.
- Capacidades multilingües: no disponible; los ejemplos de la model card están en chino.

## Casos de uso

- Animación de VTuber en directo: el adaptador recibe el contexto de la conversación y devuelve un JSON de movimiento que el runtime de AG99live valida, limita y reproduce sobre el modelo Live2D del personaje. Es adecuado porque la salida está restringida al perfil del personaje y no puede generar parámetros fuera de rango.
- Reacción expresiva a mensajes de chat: integrado en el pipeline de AG99live, traduce un mensaje del público en una secuencia breve de gestos (asentir, mirar alrededor, inclinar la cabeza) con duración acotada, manteniendo la coherencia con el estado emocional previo.
- Adaptación multi-personaje con un solo adaptador: al separar la intención semántica del mapeo a parámetros Live2D, el mismo LoRA puede servir a varios modelos Live2D siempre que cada uno tenga su perfil `semantic.v1` con sus ejes y rangos.
- Prototipado de comportamiento expresivo: investigadores o desarrolladores pueden generar secuencias de movimiento en JSON para analizar patrones de gesto sin necesidad de un motor de animación completo, usando el adaptador como generador de intenciones.
- Pruebas automatizadas de runtime de animación: el JSON generado sirve como entrada reproducible para validar la lógica de mapeo, limitación y reproducción del runtime de AG99live en pipelines de integración continua.
- Generación de poses estáticas para retratos o avatares: con un solo paso y `duration_weight` unitario, el modelo produce una pose estable que puede usarse como estado base o frame clave en herramientas de captura.
- Investigación en generación estructurada con modelos pequeños: el adaptador es un caso de estudio de ajuste fino de un LLM de 1.700 millones de parámetros a un esquema JSON estricto con restricciones dinámicas por perfil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 1.700 millones de parámetros en FP16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; el adaptador LoRA añade una cantidad pequeña no especificada.
- GPU recomendadas: no disponible. Por tamaño, el modelo base es apto para GPUs de consumo con suficiente VRAM, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo base sugiere que sí en GPUs con 8 GB o más en cuantización de 8 bits, pero es una estimación, no un dato del autor.
- Opciones de despliegue: la model card muestra un ejemplo de llamada mediante la API compatible con OpenAI de Ollama (`http://127.0.0.1:11434/v1`), y la carga del adaptador mediante `peft` y `transformers`. No se documentan vLLM, TGI ni llama.cpp para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para generación de movimiento Live2D a partir de lenguaje natural).

## Limitaciones y advertencias

- El adaptador no genera parámetros Live2D finales ni controla VTube Studio; depende del runtime de AG99live para mapear, validar, limitar y reproducir la salida.
- La salida está restringida al perfil semántico activo; fuera de ese contrato el modelo no es fiable.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base de origen chino y con ejemplos en chino, el comportamiento en otros idiomas no está verificado.
- Riesgo de alucinación en la estructura JSON: el runtime debe validar el esquema y rechazar salidas malformadas o valores fuera de rango.
- El repositorio no incluye el dataset de entrenamiento, los registros de chat originales ni las bases de datos de grabación de parámetros VTS, lo que limita la reproducibilidad.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor del modelo base.
- El proyecto tiene muy poca tracción (68 descargas, 1 like) y un único mantenedor, lo que supone un riesgo de mantenimiento a largo plazo.
- La longitud de contexto no está documentada; secuencias de movimiento largas o contextos conversacionales extensos pueden degradar la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkiPolaris777/ag99live-live2d-expression-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- Repositorio AG99live: https://github.com/murphys7017/AG99live
