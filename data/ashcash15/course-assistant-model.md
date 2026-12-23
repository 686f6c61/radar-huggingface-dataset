# ashcash15/course-assistant-model

## Resumen

`course-assistant-model` es un adaptador LoRA publicado por el usuario ashcash15 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es responder preguntas de estudiantes sobre el contenido de los documentos de una asignatura: el modelo invoca una herramienta `file_search` para recuperar fragmentos de los materiales del profesor, respeta las reglas e instrucciones definidas en esos materiales y declara explicitamente cuando una respuesta no aparece en la documentacion, en lugar de inventarla.

El adaptador se entreno con un calentamiento supervisado (una epoca de LoRA de rango 32 sobre 293 respuestas calificadas) seguido de aprendizaje por refuerzo con grupos de 8 preguntas y 8 intentos por pregunta, recompensa calculada en codigo a partir de una clave de respuestas y penalizaciones por incumplir reglas del profesor o superar limites de extension. La version publicada corresponde al paso 375 de esa ejecucion de RL, que obtuvo la mejor puntuacion en un examen de validacion de 200 preguntas sobre 15 cursos no vistos durante el entrenamiento (0,856), con un 98,3 % de precision, un 96 % de acierto al declarar "no esta en los materiales" y cero hechos inventados.

Su relevancia practica radica en que demuestra un flujo de ajuste especializado de bajo coste (adaptador LoRA, no modelo completo) para asistentes educativos con recuperacion documental, con un coste estimado por respuesta de 0,0012 USD y resultados superiores en precision a varios modelos fronterizos bajo el mismo protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre el transformer del modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (el repositorio ocupa 3,0 GB; no se detalla el numero de parametros del adaptador ni del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA de rango 32 acoplado a `thinkingmachines/Inkling-2-Mini`. El entrenamiento se estructuro en tres fases. Primero se genero un conjunto de datos sintetico de aproximadamente 100 cursos de negocios, cada uno con temario, tareas, anuncios, politicas e instrucciones del profesor, acompanado de preguntas y una clave de respuestas con fechas, puntos, pesos, politicas y preguntas que los materiales no responden; no se emplearon datos reales de cursos ni de estudiantes. Despues se aplico un calentamiento supervisado de una epoca de LoRA de rango 32 sobre 293 respuestas calificadas, la mayoria obtenidas como mejores respuestas de 4 intentos del propio Inkling 2 Mini con etiquetas think, y el resto generadas por un modelo profesor de mayor tamano en los casos en que Mini fallaba.

La fase de refuerzo muestreo en cada paso 8 preguntas con 8 intentos cada una y calculo la ventaja como la recompensa menos la media del grupo, con tasa de aprendizaje 2e-5 y rango LoRA 32, hasta el paso 425. La recompensa se calcula en codigo a partir de la clave de respuestas: 1 por acierto, 0,9 por declarar correctamente "no esta en los materiales", 0,5 a 0,8 en respuestas parciales, 0 si no hay respuesta y -1 si la respuesta es incorrecta. Se aplican multiplicadores por incumplir las instrucciones del profesor, se penaliza superar el limite de palabras (150 a 450 segun el tipo de pregunta) y un segundo modelo confirma cada -1 antes de contabilizarlo. La innovacion tecnica principal es el uso de un evaluador automatico determinista basado en clave de respuestas para RL, en lugar de un modelo juez, lo que reduce el coste y la variabilidad del bucle de entrenamiento.

## Capacidades

- Generacion de texto orientada a preguntas y respuestas sobre documentacion de curso.
- Uso de herramientas (tool calling) con una herramienta especifica `file_search` para recuperar fragmentos de los archivos del profesor.
- Razonamiento en varios pasos para localizar informacion, consultar el material y redactar la respuesta final.
- Cumplimiento de reglas e instrucciones del profesor definidas en los materiales (formatos, restricciones, politicas).
- Calibracion de la abstenccion: declara "no esta en los materiales" cuando la respuesta no figura en la documentacion, con un 96 % de acierto en el conjunto de validacion.
- Control de extension de la respuesta dentro de limites por tipo de pregunta (150 a 450 palabras).
- Soporte de conversaciones con seguimiento (follow-ups), segun el recuento de 255 respuestas para 200 preguntas en el examen de validacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion a estudiantes en un curso universitario: el modelo responde dudas sobre fechas de entrega, pesos de evaluacion y politicas consultando los documentos del profesor mediante `file_search`, y evita inventar informacion cuando la respuesta no esta en los materiales.
- Asistente de preguntas frecuentes de asignatura: integrado en el campus virtual, resuelve consultas repetitivas sobre temario y normativa con un coste estimado de 0,0012 USD por respuesta, muy inferior al de modelos fronterizos.
- Revision de politicas academicas: el adaptador aplica las reglas del profesor y cita la documentacion, lo que resulta adecuado para consultas sobre plazos, penalizaciones y criterios de calificacion.
- Generacion de respuestas con control de formato: los limites de palabras por tipo de pregunta permiten usar el modelo en tareas donde se exige concision (por ejemplo, resumenes de anuncios o respuestas a entregas).
- Soporte multitud de cursos con un unico adaptador: al haberse entrenado sobre unos 100 cursos sinteticos con estructuras diversas, el adaptador generaliza a cursos nuevos no vistos (15 cursos en el conjunto de validacion).
- Evaluacion comparativa de asistentes educativos: el protocolo de evaluacion con clave de respuestas y la herramienta `file_search` sirven como banco de pruebas reproducible frente a modelos comerciales.
- Despliegue de bajo coste en produccion: al ser un adaptador LoRA sobre un modelo Mini, puede servirse con infraestructura modesta y con un coste por consulta del orden de milesimas de dolar.

## Benchmarks y rendimiento

Examen de validacion durante el RL: 200 preguntas (255 respuestas contando seguimientos) sobre 15 cursos nunca vistos, con el mismo evaluador en cada paso.

| Checkpoint | Precision | "No esta en los materiales" correcto | Hechos inventados | Excede limite de palabras | Puntuacion |
|---|---|---|---|---|---|
| Calentamiento (paso 0) | 96,5 % | 89 % | 0 | 12 | 0,797 |
| Paso 250 (version anterior) | 98,3 % | 93 % | 0 | 3 | 0,852 |
| Paso 375 (este adaptador) | 98,3 % | 96 % | 0 | 1 | 0,856 |
| Paso 425 (fin de ejecucion) | 96,5 % | 95 % | 0 | 1 | 0,842 |

Comparativa con modelos fronterizos bajo el mismo prompt de sistema, la misma herramienta `file_search`, las mismas preguntas y el mismo evaluador. 400 preguntas (517 respuestas); GPT-6.2 Sol completo 395 de 400.

| Modelo | Precision | "No esta en los materiales" correcto | Respuestas incorrectas | Rechazo de pregunta respondible | Puntuacion | Busquedas por respuesta | Coste por respuesta |
|---|---|---|---|---|---|---|---|
| Este modelo, paso 375 | 98,0 % | 94 % | 0 | 0 | 0,846 | 1,19 | 0,0012 USD |
| Este modelo, paso 250 | 98,6 % | 92 % | 0 | 0 | 0,836 | 1,17 | 0,0012 USD |
| GPT-6.2 Sol | 92,9 % | 88 % | 0 | 4,5 % | 0,818 | 1,39 | 0,0126 USD |
| Claude Haiku 5.5 | 93,3 % | 86 % | 0,6 % | 0,3 % | 0,713 | 1,68 | 0,0018 USD |
| GPT-6 Luna | 87,1 % | 91 % | 0 | 3,4 % | 0,764 | 1,20 | 0,0006 USD |

Subconjunto de las primeras 100 preguntas (129 respuestas); Claude Sonnet 5.5 y Opus 5.5 solo se evaluaron aqui por coste.

| Modelo | Precision | "No esta en los materiales" correcto | Respuestas incorrectas | Rechazo de pregunta respondible | Puntuacion | Coste por respuesta |
|---|---|---|---|---|---|---|
| Este modelo, paso 375 | 96,6 % | 96 % | 0 | 0 | 0,844 | 0,0011 USD |
| Este modelo, paso 250 | 97,8 % | 92 % | 0 | 0 | 0,835 | 0,0012 USD |
| Claude Haiku 5.5 | 95,5 % | 88 % | 0,8 % | 0 | 0,738 | 0,0017 USD |
| GPT-6.2 Sol | 93,2 % | 88 % | 0 | 3,4 % | 0,822 | 0,0119 USD |
| Claude Opus 5.5 | 92,1 % | 96 % | 3,1 % | 3,4 % | 0,649 | 0,0654 USD |
| Claude Sonnet 5.5 | 88,8 % | 92 % | 1,6 % | 1,1 % | 0,592 | 0,0317 USD |
| GPT-6 Luna | 86,5 % | 96 % | 0 | 3,4 % | 0,774 | 0,0006 USD |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio del adaptador ocupa 3,0 GB, pero no se indica el tamano de los pesos del modelo base ni las cuantizaciones disponibles, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se distribuye como PEFT/LoRA con pesos safetensors, por lo que se cargaria sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante la libreria PEFT; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Precision (400 preguntas) | "No esta en los materiales" correcto | Puntuacion | Coste por respuesta | Licencia |
|---|---|---|---|---|---|---|
| Este modelo, paso 375 | LoRA sobre Inkling 2 Mini | 98,0 % | 94 % | 0,846 | 0,0012 USD | Apache 2.0 |
| GPT-6.2 Sol | Modelo fronterizo propietario | 92,9 % | 88 % | 0,818 | 0,0126 USD | No disponible (comercial) |
| Claude Haiku 5.5 | Modelo fronterizo propietario | 93,3 % | 86 % | 0,713 | 0,0018 USD | No disponible (comercial) |
| GPT-6 Luna | Modelo fronterizo propietario | 87,1 % | 91 % | 0,764 | 0,0006 USD | No disponible (comercial) |

En el subconjunto de 100 preguntas tambien se evaluaron Claude Opus 5.5 (92,1 % de precision, 0,649 de puntuacion, 0,0654 USD por respuesta) y Claude Sonnet 5.5 (88,8 %, 0,592, 0,0317 USD), ambos por debajo del adaptador en precision y puntuacion. No se dispone de comparativa con otros adaptadores LoRA de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El entrenamiento se realizo exclusivamente con datos sinteticos de cursos de negocios, por lo que el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: en los conjuntos de evaluacion el modelo no invento hechos (0 hechos inventados en los 200 y 400 registros), pero no se documenta su comportamiento fuera de la distribucion de entrenamiento ni con documentacion ambigua o incompleta.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; la model card esta redactada en ingles y no se menciona soporte multilingue.
- Restricciones de licencia: la licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la informacion disponible.
- Dependencia del evaluador: las metricas se basan en un evaluador automatico construido sobre una clave de respuestas sintetica; no se ha validado con evaluacion humana.
- Dependencia de la herramienta `file_search`: el rendimiento depende de la calidad del indice y de la recuperacion documental; no se documenta el comportamiento con recuperaciones erroneas o parciales.
- Versionado: el repositorio ha cambiado de checkpoint (paso 250 a paso 375); la version anterior solo esta accesible mediante una revision concreta, lo que exige fijar la revision en produccion.
- Volumen de uso: el modelo registra 42 descargas y 1 like en Hugging Face, por lo que no existe evidencia comunitaria extensa de su robustez en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashcash15/course-assistant-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision anterior (paso 250): https://huggingface.co/ashcash15/course-assistant-model/tree/08cfb018cf9b955d29ab295431c6db6ca14456f2
- Grafico de puntuacion del examen durante el RL: https://huggingface.co/ashcash15/course-assistant-model/resolve/main/assets/exam-score.png
- Grafico de precision en las 100 preguntas: https://huggingface.co/ashcash15/course-assistant-model/resolve/main/assets/accuracy.png
