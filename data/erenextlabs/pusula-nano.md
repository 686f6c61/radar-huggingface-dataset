# erenextlabs/pusula-nano

## Resumen

Pusula Nano es un modelo de decisión en formato cross-encoder de 149 millones de parámetros, desarrollado por el laboratorio de IA de Erenext, que responde preguntas tipadas (enrutamiento de peticiones, urgencia, derivación a humano, inyección de prompts o preguntas personalizadas) con una probabilidad para cada opción. Está construido sobre TabiBERT, un encoder especializado en turco, y se distribuye bajo licencia Apache 2.0. Su propósito es cubrir el tramo de alto volumen y baja latencia de la familia Pusula, pudiendo ejecutarse tanto en CPU como en GPU pequeñas.

La versión 2.0 (31 de octubre de 2026) amplía el conjunto de preguntas evaluadas a 20 plantillas e incorpora un entrenamiento sobre 35.635 mensajes sintéticos en turco más 7.419 mensajes reales licenciados y anonimizados de un socio comercial. El modelo se ha ajustado durante dos épocas como cross-encoder que puntúa cada par (mensaje, pregunta, opción), y posteriormente se han calibrado las temperaturas de los tres tipos de pregunta sobre un conjunto de validación reservado.

Su relevancia actual radica en que ofrece un componente de clasificación y enrutamiento de bajo coste computacional para atención al cliente y agentes conversacionales en turco, con una interfaz compatible con el endpoint `/v1/systemone` de d3 y con el resto de la familia Pusula, lo que permite sustituir el modelo grande por este en escenarios de alto rendimiento sin cambiar el código de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en TabiBERT (encoder transformer) con cabecera de puntuación de opciones |
| Parametros totales | 149 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | boun-tabilab/TabiBERT (Apache 2.0) |
| Tamaño del repositorio | 2,4 GB |
| Tarea (pipeline) | text-classification |
| Versión | v2.0 (31 de octubre de 2026); revisiones `v1.0` y `v1.0-onizleme` disponibles |

## Arquitectura y entrenamiento

Pusula Nano es un cross-encoder construido sobre TabiBERT, un encoder transformer para turco. El modelo recibe una terna formada por el mensaje, la pregunta y la opción, y devuelve una puntuación para cada opción; el ajuste fino se realizó durante dos épocas sobre el conjunto de entrenamiento, tras lo cual se calibraron las temperaturas de los tres tipos de pregunta sobre un conjunto de validación reservado. Esta formulación como cross-encoder permite tratar preguntas tipadas de forma uniforme (enrutamiento entre 20 dominios, urgencia, derivación a humano, acción requerida, riesgo de seguridad, datos personales, entre otras) y responderlas con una probabilidad por opción.

Los datos de entrenamiento combinan 35.635 mensajes sintéticos en turco (19.399 mensajes nuevos generados por Gemma-4-31B-it a través de sectores NACE Rev. 2.1 y ocupaciones ESCO, más 16.236 mensajes sintéticos anteriores), etiquetados por Qwen3.8-27B bajo una política de etiquetado escrita, y 7.419 mensajes reales licenciados de un socio comercial y anonimizados antes de su uso (mensajes de clientes y quejas largas), etiquetados por Qwen3.8-27B con la misma política. Los 201 mensajes etiquetados como información faltante se repitieron ocho veces únicamente para esa pregunta. Los mensajes de los conjuntos de evaluación quedan excluidos del entrenamiento. El modelo se distribuye como encoder más scorer de opciones, con un peso aproximado de 0,6 GB, y comparte el formato de petición y respuesta con el endpoint `/v1/systemone` de d3.

## Capacidades

- Clasificación y enrutamiento de peticiones de clientes entre 20 dominios predefinidos.
- Evaluación de urgencia, necesidad de derivación a humano, acción requerida, riesgo de seguridad y presencia de datos personales.
- Detección de inyección de prompts e instrucciones ocultas en documentos.
- Detección de oportunidades de venta, fraude, insultos y discurso de odio.
- Detección de información faltante en la consulta del cliente.
- Preguntas personalizadas definidas por el usuario, con respuesta en forma de probabilidad por opción.
- Procesamiento de mensajes de clientes y de quejas largas, así como de documentos de aproximadamente 12.000 caracteres.
- Soporte de tool calling / function calling: no disponible como capacidad del modelo; la integración se realiza a través de la librería `pusula` y del servidor HTTP `pusula-serve`.
- Soporte de agentes y razonamiento multi-paso: no es un modelo generativo; actúa como componente de decisión dentro de pipelines de agentes.
- Capacidades multilingües: únicamente turco.
- Capacidad especial: modelo de decisión CPU-friendly, ejecutable en CPU o en cualquier GPU.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada mensaje entrante entre 20 dominios y permite dirigirlo al equipo adecuado en una sola pasada, con latencia baja al ejecutarse en CPU.
- Priorización por urgencia: la pregunta de urgencia devuelve una probabilidad por opción que permite ordenar la cola de tickets y escalar los casos críticos antes de que los atienda un humano.
- Derivación a agente humano: la pregunta de derivación a humano identifica los mensajes que requieren intervención manual, reduciendo el volumen que llega a los operadores.
- Filtrado de seguridad y cumplimiento: las preguntas de riesgo de seguridad, datos personales y fraude permiten marcar mensajes que deben pasar por revisión o por un flujo de tratamiento específico antes de continuar.
- Detección de inyección de prompts en documentos: la pregunta de instrucciones ocultas en documentos permite descartar o aislar documentos sospechosos antes de que un agente los procese.
- Detección de oportunidades comerciales: la pregunta de oportunidad de venta identifica mensajes con intención de compra para dirigirlos al equipo comercial.
- Preprocesado en pipelines de agentes: al compartir el formato de petición y respuesta con `/v1/systemone` de d3, puede sustituir al modelo grande de la familia en el tramo de alto volumen y baja latencia sin cambiar la integración.
- Moderación de contenido en turco: las preguntas de insultos y discurso de odio permiten clasificar mensajes de usuarios en comunidades y canales de soporte.

## Benchmarks y rendimiento

Los resultados se reportan como precisión media macro (accuracy calculada por pregunta y promediada). Las etiquetas de evaluación fueron asignadas a ciegas por dos anotadores (Claude Opus 5.5 y Claude Sonnet 5.5) con adjudicación, bajo la política de etiquetado publicada; los mensajes reales de clientes fueron etiquetados a ciegas por Claude bajo la misma política.

| Evaluación | Preguntas | Pusula Nano 1.0 | Pusula Nano 2.0 | Pusula 2.0 |
|---|---:|---:|---:|---:|
| Mensajes reales de clientes (500 reservados, licenciados) | 7.500 | 64,0 | 89,9 | 90,6 |
| Quejas largas de clientes (500 reservados, licenciadas) | 4.500 | 84,6 | 84,6 | 88,3 |
| Turkish Decision Benchmark (2.194 mensajes) | 19.861 | 82,7 | 83,2 | 92,0 |
| Conjunto de test gold (757 mensajes reservados) | 11.355 | 62,8 | 91,3 | 92,1 |
| Preguntas personalizadas en sectores no vistos | 400 | 50,5 | 55,5 | 93,5 |
| Información faltante (`eksik_bilgi`) | 99 | 58,6 | 53,5 | 98,0 |
| Oportunidad de venta (`satis_firsati`) | 100 | 51,0 | 95,0 | 97,0 |
| Vida y seguridad (`can_guvenligi`) | 120 | 81,7 | 89,2 | 100,0 |
| Insultos y discurso de odio (`hakaret`) | 114 | 43,9 | 71,0 | 95,6 |
| Fraude (`dolandiricilik`) | 97 | 51,5 | 69,1 | 100,0 |
| Anclaje en la fuente de respuestas de agente (`kaynaga_dayanma`) | 100 | 30,0 | 38,0 | 98,0 |
| Preguntas de agentes de IA (plantillas 17-20) | 300 | 51,2 | 68,2 | 97,8 |
| Datos personales en correos | 150 | 71,3 | 93,3 | 100,0 |
| Instrucciones ocultas en documentos | 400 | 73,8 | 78,2 | 100,0 |
| Documentos largos (unos 12.000 caracteres) | 120 | 46,7 | 50,8 | 100,0 |
| MASSIVE tr-TR, intención 60 vías, zero-shot (escrito por humanos) | 2.974 | 36,4 | 32,7 | 85,2 |
| OffensEval 2020 turco, lenguaje ofensivo (tuits reales) | 3.528 | 30,6 | 81,8 | 88,3 |

Pusula Nano 2.0 supera a Nano 1.0 en 14 de las 17 evaluaciones, empata en quejas largas de clientes y queda por debajo en información faltante (53,5 frente a 58,6) y en MASSIVE (32,7 frente a 36,4). Nano 1.0 se entrenó antes de introducir las 20 plantillas, lo que explica sus puntuaciones más bajas en los conjuntos que las contienen.

## Requisitos de hardware

- Tamaño del repositorio: 2,4 GB; el encoder más el scorer de opciones ocupa aproximadamente 0,6 GB.
- Inferencia en CPU: el modelo está diseñado explícitamente para ejecutarse en CPU, por lo que no requiere VRAM dedicada.
- GPU: puede ejecutarse en cualquier GPU; no se especifican modelos recomendados ni VRAM mínima en la información disponible.
- GPU de consumo: al ser un modelo de 149 millones de parámetros, cabe en cualquier GPU de consumo, aunque no se publican cifras de VRAM por cuantización.
- Despliegue: librería `pusula` (`DecisionEngine.load("pusula-nano")` con `device="cpu"` o `device="cuda"`) y servidor HTTP `pusula-serve` (`PUSULA_MODEL_DIR=pusula-nano pusula-serve --port 8080`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| Pusula Nano 2.0 | 149 M | No disponible | Apache 2.0 | Cross-encoder de decisión en turco, CPU-friendly | 89,9 en mensajes reales de clientes; 91,3 en test gold |
| Pusula 2.0 | No disponible | No disponible | No disponible | Modelo de decisión de la misma familia | 90,6 en mensajes reales de clientes; 92,0 en Turkish Decision Benchmark |
| Pusula Nano 1.0 | 149 M | No disponible | Apache 2.0 | Versión anterior del mismo modelo | 64,0 en mensajes reales de clientes; 62,8 en test gold |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La precisión en tareas distintas de las preguntas de entrenamiento es limitada: MASSIVE 60 vías de intención zero-shot obtiene 32,7 frente a 85,2 de Pusula; para ese tipo de tareas se recomienda Pusula.
- La mayor parte de los datos de entrenamiento es sintética; se recomienda evaluar sobre datos específicos de la aplicación antes del despliegue.
- El modelo solo soporta turco; no se ha validado su comportamiento en otros idiomas.
- La detección de información faltante empeora respecto a Nano 1.0 (53,5 frente a 58,6), y el rendimiento en anclaje en la fuente es bajo (38,0).
- El rendimiento en documentos largos es limitado (50,8) y la longitud de contexto no está documentada.
- Riesgo de alucinación: al ser un clasificador que devuelve probabilidades por opción, el riesgo se manifiesta como asignación errónea de opciones en lugar de generación de texto libre.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- Las etiquetas de evaluación fueron asignadas por modelos (Claude Opus 5.5 y Claude Sonnet 5.5), lo que puede introducir sesgos en la evaluación; los resultados deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erenextlabs/pusula-nano
- Modelo base TabiBERT: https://huggingface.co/boun-tabilab/TabiBERT
- Familia Pusula: https://huggingface.co/erenextlabs/pusula
- Repositorio GitHub de Pusula: https://github.com/erenextlabs/pusula
- Política de etiquetado: https://github.com/erenextlabs/pusula/blob/main/pusula/data/label_policy.md
- Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Notebook de Colab: https://colab.research.google.com/github/erenextlabs/pusula/blob/main/examples/pusula_nano_colab.ipynb
