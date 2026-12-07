# BryceTRussell/tinycron

## Resumen

tinycron es un modelo minúsculo especializado en convertir frases en inglés que describen una programación temporal en una línea de cron de Linux de cinco campos. Lo desarrolla BryceTRussell y se publica bajo licencia Apache 2.0 en Hugging Face. No es un modelo de lenguaje generativo: es un clasificador de texto que predice directamente la estructura de la línea cron o una de tres clases de rechazo (`UNSUPPORTED`, `INCOMPLETE`, `INVALID`) cuando la petición no es expresable o está incompleta.

La relevancia del modelo está en su tamaño y coste de despliegue: 1,6 MB (1,9 MB con tokenizador), formato ONNX con cuantización int8, ejecución en CPU en 2-4 ms por petición y funcionamiento totalmente offline. Esto lo hace adecuado para integrarse en herramientas de DevOps, asistentes locales o interfaces de configuración de tareas programadas sin depender de una API de un modelo grande.

Arquitectura de tipo GRU a nivel de carácter, entrenada para predicción estructurada, con salida de una a tres líneas cron estándar (Vixie cron y cronie, domingo = 0) y una puntuación de confianza entre 0 y 1 por respuesta. Solo soporta inglés y no admite segundos, años, `L`, `W`, `#` ni atajos `@`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU a nivel de carácter (character-level), predicción estructurada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU que opera sobre caracteres, no sobre tokens subword, y que se entrena como un problema de clasificación/predicción estructurada: dado un texto de entrada, emite una o varias líneas cron o una clase especial de rechazo. El artefacto distribuido es un único `model.onnx` cuantizado a int8, pensado para inferencia en CPU con onnxruntime 1.19 o superior, y también validado con onnxruntime-web 1.20.1 (WebAssembly) con respuestas idénticas.

La model card no detalla el número de parámetros, el volumen de tokens de entrenamiento ni la composición exacta del dataset. Sí indica que se usaron datos de `AmazonScience/massive`, que los errores en conjuntos de prueba como `tinycron-ai`, `tinycron-probes` y `tinycron-github` guiaron la construcción de datos de entrenamiento (sin entrenar sobre ellos), y que algunos conjuntos (`tinycron-fresh`, `tinycron-long`) se emplearon para seleccionar el modelo. No se menciona RLHF ni DPO, algo coherente con un modelo de este tamaño y tarea.

## Capacidades

- Conversión de texto en inglés a líneas cron de cinco campos (de una a tres líneas por petición).
- Detección de peticiones no expresables en cron (`UNSUPPORTED`), incompletas (`INCOMPLETE`) o que no son una programación (`INVALID`).
- Puntuación de confianza de 0 a 1 por respuesta, con umbral configurable (95 % por defecto en `config.json`).
- Descomposición de peticiones compuestas en varias líneas cron, por ejemplo "at 7am on weekdays and 9am on weekends".
- Aplicación de valores por defecto documentados para peticiones vagas (sin hora = medianoche, "morning" = 9:00, horas de 1 a 6 sin indicación = tarde salvo alarmas, "weekly" = domingo a medianoche, "monthly" = día 1).
- Ejecución offline en CPU y en WebAssembly, sin GPU ni servicios externos.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador de un solo paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Configuración de tareas programadas desde una interfaz de usuario: un formulario en lenguaje natural que llama a tinycron para rellenar el campo de cron, con validación mediante la confianza y el umbral del 95 %.
- Asistentes de DevOps y CLI: integrar el modelo en una herramienta de línea de comandos que traduzca "every weekday at 9am" a `0 9 * * 1-5` sin salir del entorno del desarrollador ni enviar texto a un servicio externo.
- Documentación y plantillas de infraestructura: generar entradas de cron para Ansible, Terraform o imágenes Docker a partir de descripciones en lenguaje natural durante la revisión de un cambio.
- Chatbots de soporte técnico: detectar cuándo un usuario pide una programación, convertirla y devolver `UNSUPPORTED` o `INCOMPLETE` con una pregunta de aclaración cuando falte información.
- Aplicaciones web offline o de escritorio: al ejecutarse en WebAssembly con onnxruntime-web, puede desplegarse en el navegador sin backend y con las mismas respuestas que la versión Python.
- Filtrado y normalización de textos reales: procesar textos de foros, issues de GitHub o preguntas y respuestas para extraer programaciones expresadas en lenguaje natural (exact match del 88,1 % en `tinycron-real-text` y 78,1 % en `tinycron-github`).
- Pruebas y validación de pipelines: usar `examples.jsonl` como vectores de prueba para verificar portes a otros lenguajes o runtimes.

## Benchmarks y rendimiento

Resultados declarados por el autor (exact match; ninguna fila está en los datos de entrenamiento según la model card):

| Conjunto de evaluación | Filas | Exact match | Errores por 1.000 |
|---|---|---|---|
| Template requests | 2.598 | 98,7 % | 13 |
| Harder template requests, nuevo en 1.4.0 | 1.934 | 74,5 % | 255 |
| Real alarm and reminder requests (TOPv2) | 1.510 | 96,6 % | 34 |
| Real assistant requests de cinco datasets | 745 | 95,7 % | no disponible |
| Fresh requests escritas por un modelo de IA (ayudó a elegir el modelo) | no disponible | 94,5 % | no disponible |
| Long requests con varias cláusulas (ayudó a elegir el modelo) | no disponible | 78,2 % | no disponible |
| Hand-written tricky requests (no entrenado; errores guiaron datos) | no disponible | 96,8 % | no disponible |
| Real text de código, foros y sitios de Q&A | no disponible | 88,1 % | no disponible |
| GitHub issue sentences (nunca entrenado; errores guiaron datos) | no disponible | 78,1 % | no disponible |

Rendimiento de inferencia declarado: 2-4 ms por petición en CPU de escritorio, carga del modelo de aproximadamente 0,5 s (una sola vez). El autor indica que las respuestas por encima del umbral del 95 % fueron correctas el 95 % de las veces en el conjunto de desarrollo, contando `UNSUPPORTED` e `INVALID` como una sola respuesta.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 1,6 MB (1,9 MB con tokenizador) y está cuantizado a int8.
- CPU: cualquier CPU de escritorio moderna; latencia de 2-4 ms por petición.
- GPU: no necesaria ni mencionada; no hay datos de aceleración por GPU.
- Despliegue: onnxruntime 1.19 o superior en Python (probado con Python 3.12) y onnxruntime-web 1.20.1 para WebAssembly.
- Cabe en cualquier dispositivo, incluido navegador; el coste dominante es la carga inicial de unos 0,5 s.
- Throughput: no publicado; puede estimarse a partir de la latencia por petición, pero el autor no aporta cifras agregadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, tinycron se sitúa frente a alternativas genéricas:

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinycron | GRU character-level, ONNX int8 | 1,6 MB | no disponible | Apache 2.0 | Hugging Face |
| LLM generativo grande (p. ej. familia de 7B) | Transformer decoder | miles de millones de parámetros | miles de tokens | variable | requiere GPU o API |
| Parser de reglas / expresiones regulares | determinista | no aplica | no aplica | según implementación | local |

La ventaja de tinycron es el coste casi nulo y la ejecución offline; su desventaja es la cobertura limitada a inglés, a cron de cinco campos y a las convenciones de valores por defecto documentadas.

## Limitaciones y advertencias

- Solo inglés; no hay soporte declarado para otros idiomas.
- Solo cron de cinco campos: nunca emite segundos, años, `L`, `W`, `#` ni atajos `@`.
- No expresa peticiones como "every other week" o "the last day of the month"; las clasifica como `UNSUPPORTED`.
- Ignora zonas horarias.
- Aplica valores por defecto que pueden no coincidir con la intención del usuario (sin hora = medianoche, horas de 1 a 6 = tarde salvo alarmas, "weekly" = domingo a medianoche).
- Riesgo de error en peticiones largas con varias cláusulas: 78,2 % de exact match en `tinycron-long` y 74,5 % en las plantillas más difíciles de la versión 1.4.0.
- La confianza no es una garantía: el umbral del 95 % se calibró en el conjunto de desarrollo y el autor recomienda marcar como dudosas las respuestas por debajo de ese umbral.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (`AmazonScience/massive`, TOPv2) si se redistribuyen datos derivados.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BryceTRussell/tinycron
- Dataset citado: https://huggingface.co/datasets/AmazonScience/massive
- TOPv2 (conjunto de evaluación de alarmas y recordatorios): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
