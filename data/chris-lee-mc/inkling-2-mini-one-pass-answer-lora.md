# chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA

## Resumen

Inkling-2-Mini One-Pass Answer LoRA es un adaptador LoRA (PEFT) publicado por el usuario chris-lee-mc sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es mejorar la respuesta en un solo paso (one-pass) a preguntas de opción múltiple: el modelo elige una letra en un único forward pass, sin razonamiento escrito. Se entrenó por autodestilación, es decir, para reproducir las propias respuestas del modelo base después de razonar, sin usar etiquetas doradas.

El adaptador está pensado para investigación en cascadas de inferencia: se usa una respuesta rápida cuando el modelo tiene confianza y se deriva a una pasada de razonamiento más lenta cuando la confianza es baja. No obstante, el propio autor advierte que no es para despliegue general ni para decisiones críticas, y que las ganancias grandes se observan en preguntas del mismo estilo que las de entrenamiento, no en opción múltiple en general.

El repositorio tiene 69 descargas y 1 like en el momento de la consulta, con licencia Apache-2.0. Es una publicación de investigación independiente no afiliada a Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base: thinkingmachines/Inkling-2-Mini); el adaptador se funde en los 96 pesos de atención del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base se descarga con 19,5 GB de pesos |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el base usa una configuración modelopt que el cargador PEFT omite con una advertencia |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería PEFT); el script de MLX fusiona el adaptador en memoria sin guardar el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se aplica sobre los 96 pesos de atención del modelo base Inkling-2-Mini y se alinea por revisión fija (5703cc202c340ac1bfcaa761345d5fd4cfc1d21c). El método de entrenamiento es autodestilación: el adaptador aprende a igualar las respuestas del propio modelo base obtenidas tras una pasada de razonamiento, sin emplear etiquetas doradas. La tarea está restringida a preguntas de opción múltiple con formato de letra única, con prompts construidos mediante la plantilla de chat con reasoning_effort=0.0 seguida del prefijo `<|message_model|><|content_text|>`.

Para obtener la confianza usada en el estudio, se dividen los log-probabilidades de las letras por una temperatura ajustada sobre preguntas de desarrollo, se aplica softmax sobre las letras y se toma el máximo. El autor indica que la temperatura y el umbral deben ajustarse con datos propios, aplicando el adaptador en la misma precisión que en producción, porque fusionarlo en 16 bits puede alterar de forma notable las probabilidades de una opción. Hay un adaptador posterior, Typed Answer LoRA, que también responde preguntas de sí/no y de puntuación, aunque sus probabilidades siguen siendo demasiado aproximadas para usarse como probabilidades exactas.

## Capacidades

- Respuesta en un solo paso a preguntas de opción múltiple: elige una letra en un único forward pass, sin razonamiento escrito.
- Salida con log-probabilidades por letra sobre todo el vocabulario, incluyendo las variantes con y sin espacio inicial (A y ` A`).
- Acepta entre 2 y 10 opciones por pregunta.
- Soporte de confianza para enrutamiento en cascada: permite escalar las preguntas dudosas a una pasada de razonamiento más lenta.
- Entrenado en el mismo formato de prompt que usó el estudio (situación o texto a juzgar, pregunta, opciones y consigna de responder solo con la letra).
- El modelo base es multimodal (la clase de carga es AutoModelForMultimodalLM), pero no se documentan capacidades de visión ni de agente en el adaptador.
- Idiomas soportados: no disponibles.

## Casos de uso

- Investigación en cascadas de inferencia: el adaptador permite obtener una respuesta rápida con su confianza asociada y derivar a una segunda pasada de razonamiento cuando la confianza es baja. En el conjunto sealed v4, la precisión en cascada con alrededor del 20 % de escalado pasó de 0,8552 (base) a 0,9143 (adaptador), frente a 0,9419 usando siempre el razonamiento.
- Evaluación de estrategias de enrutamiento por confianza: sirve para estudiar cómo calibrar la temperatura y el umbral de escalado sobre datos propios, ya que el repositorio expone las log-probabilidades necesarias para ello.
- Experimentos de autodestilación: es un artefacto reproducible para estudiar si un LoRA puede igualar la respuesta razonada del base sin etiquetas doradas ni cadena de pensamiento explícita.
- Filtrado rápido de bancos de preguntas de opción múltiple: en pipelines de evaluación se puede usar para descartar o reordenar preguntas triviales o ambiguas antes de pasar el modelo razonador.
- Clasificación de gran volumen en dominios de texto propio: para tareas encuadradas como elección entre 2 y 10 opciones (por ejemplo, asignar una etiqueta a un comentario), el adaptador ofrece una respuesta barata en una sola pasada, siempre que se calibre y se valide en el dominio objetivo.
- Evaluación comparativa de modelos: permite medir el coste/beneficio de dosificar la pasada de razonamiento en lugar de aplicarla siempre, usando el ratio de escalado (20 % en el estudio) como variable de control.
- Banco de pruebas de reproducibilidad: el script merge_mlx.py valida la fusión del adaptador comparando log-probabilidades con las registradas en el estudio, útil para verificar entornos y versiones.

## Benchmarks y rendimiento

| Test | Base | Adaptador | Notas |
|---|---|---|---|
| Precisión one-pass, sealed v4 (n = 2.100) | 0,7614 | 0,8333 | Preguntas escritas por modelos de lenguaje |
| Precisión en cascada al ~20 % de escalado, sealed v4 | 0,8552 | 0,9143 | Usar siempre razonamiento da 0,9419 |
| Precisión one-pass, sealed v2 (n = 296) | 0,6926 | 0,8142 | No se cumplieron todos los objetivos preregistrados; éxito global: falso |
| Test público JevBench (n = 115) | 0,8522 | 0,8870 | El intervalo incluye cero: no se demuestra mejora |
| Opción múltiple general, agrupado (n = 3.000) | 0,8257 | 0,8280 | Se cumple el margen de no inferioridad; sin regresión general grande |
| HellaSwag (n = 500) | 0,8680 | 0,8380 | Peor con el adaptador |
| HellaSwag, otras 2.000 preguntas (añadido el 2026-12-23) | 0,8495 | 0,8410 | Pérdida menor; el intervalo incluye cero; peor al leer cada pregunta en ambos órdenes de opción |

Advertencias del autor sobre las cifras: los conjuntos sealed comparten el estilo de las preguntas de entrenamiento y las familias de preguntas de v4 también aparecen en el pool de entrenamiento; el 41 % de las preguntas sealed v4 incumplía un límite preregistrado de solapamiento textual con otras preguntas de evaluación y, sin ellas, la ganancia en cascada cae de 0,0581 a 0,0328. En matemáticas de texto libre (GSM8K, sin pasada de razonamiento) la puntuación del adaptador es mucho mayor, pero el autor indica explícitamente que no es evidencia de mejor matemática.

## Requisitos de hardware

- Adaptador LoRA sobre un base cuyos pesos ocupan 19,5 GB: al cargar en bfloat16 se requiere memoria de GPU suficiente para rundir el modelo base completo más las activaciones.
- El script de MLX descarga el modelo base a la revisión fijada (19,5 GB) y fusiona el adaptador en memoria, sin guardar copia fusionada.
- GPU recomendadas: no disponible en la información; el base de 19,5 GB no cabe en GPUs de consumo de 16 GB en 16 bits sin cuantización adicional.
- Opciones de despliegue documentadas: PEFT con Transformers (probado en CPU con torch 2.16.0, transformers 5.27.1 y peft 0.22.0) y MLX en Apple silicon (mlx 0.32.5, mlx-metal 0.32.5, mlx-vlm 0.8.4, Python 3.12.16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini One-Pass Answer LoRA (este) | LoRA sobre Inkling-2-Mini | Adaptador sobre base de 19,5 GB | No disponible | One-pass sealed v4: 0,8333; cascada 0,9143 | Apache-2.0 |
| Inkling-2-Mini (base, sin adaptador) | Modelo multimodal | 19,5 GB en pesos | No disponible | One-pass sealed v4: 0,7614; cascada 0,8552 | No disponible |
| Inkling-2-Mini Typed Answer LoRA (seguidor) | LoRA sobre el mismo base | Adaptador | No disponible | Probabilidades más ajustadas en preguntas de probabilidad y toxicidad, pero demasiado aproximadas para usarse como probabilidades exactas | Apache-2.0 |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al estar entrenado con preguntas generadas por modelos de lenguaje, hereda el estilo y los sesgos de ese pool de entrenamiento.
- Riesgo de alucinación: el adaptador elige una letra entre opciones; no genera texto libre y la confianza no debe interpretarse como la probabilidad de que ocurra un evento.
- El 41 % de las preguntas sealed v4 incumplía un límite preregistrado de solapamiento textual; sin ellas la ganancia en cascada baja de 0,0581 a 0,0328.
- Los conjuntos sealed comparten estilo con las preguntas de entrenamiento y las familias de v4 también aparecen en el pool de entrenamiento: las ganancias grandes no se extrapolan a opción múltiple en general.
- En el conjunto sealed v2 no se cumplieron todos los objetivos preregistrados (éxito global: falso).
- En HellaSwag el adaptador empeora: 0,8680 → 0,8380 (n = 500) y 0,8495 → 0,8410 (n = 2.000 adicionales).
- En JevBench público (n = 115) el intervalo de mejora incluye cero.
- En GSM8K sin razonamiento la puntuación sube, pero no es evidencia de mejor capacidad matemática.
- No está destinado a despliegue general, decisiones de seguridad, agentes ni uso informático, ni a modelos base o formatos de tarea distintos de los probados.
- El repositorio solo cubre la respuesta en un paso: no incluye código para la cascada, el umbral de confianza ni la pasada de razonamiento.
- El cargador PEFT emite una advertencia porque la configuración de cuantización modelopt del base es desconocida y se omite.
- Fusionar el adaptador en 16 bits puede alterar de forma apreciable la probabilidad de una opción; la temperatura y el umbral deben calibrarse en la misma precisión de uso.
- Licencia Apache-2.0, pero es una publicación de investigación independiente no afiliada a Thinking Machines Lab.
- Idiomas y longitudes de contexto: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador seguidor (Typed Answer LoRA): https://huggingface.co/chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA
