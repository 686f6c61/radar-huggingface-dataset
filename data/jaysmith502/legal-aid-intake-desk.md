# JaySmith502/legal-aid-intake-desk

## Resumen

Intake Desk es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por JaySmith502, disenado para convertir relatos de solicitantes de asistencia juridica (en primera persona y con lenguaje informal) en una ficha estructurada de admision en formato JSON. El modelo resuelve un problema muy concreto: extraer de forma fiable y local campos como el tipo de problema legal, fechas de juzgado, plazos, banderas de aviso, composicion del hogar y preguntas de seguimiento, sin que la historia del cliente salga del equipo.

Se distribuye como adaptador LoRA (130 MB) sobre Qwen3.5-4B y como modelo fusionado cuantizado a Q4_K_M en GGUF (2,74 GB), ejecutable con llama.cpp en un PC Windows convencional. Su relevancia radica en dos factores: el enfoque de privacidad (inferencia completamente offline) y la combinacion de extraccion estructurada con codigo determinista para el calculo de fechas. El autor lo publica explicitamente como demostracion, no como herramienta para clientes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA/PEFT |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de llama-server indicada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 2,74 GB); adaptador LoRA en precision original (130 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se aplica sobre el modelo base y puede cargarse con PEFT en Transformers o convertirse en un GGUF fusionado para llama.cpp. La model card no detalla hiperparametros de entrenamiento, numero de tokens ni composicion del dataset, pero si indica que todos los datos de entrenamiento son historias sinteticas inventadas (synthetic-data) y que el entrenamiento se realizo con el prompt de sistema completo y el formato de entrada exacto que se documenta en la tarjeta.

La innovacion principal no es arquitectonica, sino de diseno del sistema: el modelo copia literalmente las palabras del solicitante para las fechas ("this Wednesday", "2/11") en lugar de intentar calcularlas, y un fichero de reglas externo (no incluido en el repositorio) convierte esas expresiones en fechas de calendario, asigna la urgencia y anade preguntas de seguimiento estandar. Segun los resultados publicados, esta separacion entre lectura (modelo) y calculo (codigo) mejora sustancialmente la precision en fechas y urgencia. El entrenamiento tambien se realizo con el modo de razonamiento (thinking) desactivado y temperatura 0.

## Capacidades

- Extraccion de informacion estructurada: genera un unico objeto JSON con nueve campos definidos (issue, court_date, court_date_words, other_deadline, other_deadline_type, other_deadline_words, warning_flags, urgency, children_in_home, other_adults_in_home, what_happened, ask_next).
- Normalizacion de fechas ambiguas: cuando el relato no fija un dia concreto ("next Friday", "10 days to appeal"), el modelo devuelve "unclear" en lugar de inventar una fecha.
- Deteccion de banderas de aviso (warning_flags) y evaluacion de urgencia (urgency).
- Extraccion de composicion del hogar: numero de ninos y otros adultos presentes.
- Generacion de preguntas de seguimiento (ask_next) para el personal de asistencia juridica.
- Salida estructurada (structured-output) compatible con endpoints de chat completions.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles; el modelo esta disenado para una unica pasada de extraccion con thinking desactivado.
- Capacidades multilingues: solo ingles.
- Modo thinking: el modelo base lo soporta, pero el ajuste se entreno y evaluo con thinking desactivado (enable_thinking=False, --reasoning off).

## Casos de uso

- Admision en servicios de asistencia juridica: el modelo recibe el relato del solicitante junto con la fecha de recepcion y el canal de entrada, y devuelve una ficha JSON lista para que un trabajador social o abogado la revise. Es adecuado porque reduce el tiempo de triaje inicial y estandariza los campos que el personal debe revisar.
- Despliegue offline en equipos de oficina: al ejecutarse con llama.cpp en un PC Windows convencional (2,74 GB de GGUF), permite procesar historias de clientes sin enviar datos a servicios en la nube, cumpliendo requisitos de confidencialidad de despachos y ONG.
- Clasificacion de urgencia y banderas de aviso: el campo urgency y warning_flags permiten priorizar casos (por ejemplo, desahucios con fecha inminente o presencia de menores) en una cola de atencion.
- Extraccion de plazos y fechas de juzgado: combinado con el fichero de reglas de fechas, el modelo alimenta un sistema de recordatorios y calendario para el personal, copiando las palabras literales del solicitante para que el codigo calcule la fecha.
- Generacion de preguntas de seguimiento: el campo ask_next sugiere al operador que preguntas hacer al solicitante para completar la ficha (por ejemplo, "Has the money order been cashed, and by whom?").
- Prototipado de pipelines de extraccion estructurada: sirve como referencia para desarrolladores que quieran construir un sistema de information extraction con un modelo pequeno, LoRA y salida JSON validada, replicando el patron de separar lectura y calculo.
- Formacion y evaluacion de personal: al generar fichas estandarizadas a partir de casos sinteticos, puede usarse en entornos de practica para ensenar a nuevos voluntarios que campos deben verificar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 50 historias sinteticas no vistas en entrenamiento (aciertos sobre 50). Todas las columnas usan las mismas instrucciones completas.

| Metrica | Qwen3.5-4B base | Este modelo | Base + codigo de fechas | Este modelo + codigo de fechas | GGUF 2,74 GB + codigo de fechas |
|---|---|---|---|---|---|
| Fecha de juzgado | 44 | 44 | 48 | 49 | 47 |
| Urgencia | 35 | 34 | 34 | 46 | 46 |
| Banderas de aviso | 31 | 48 | 31 | 48 | 49 |
| Tipo de problema | 43 | 48 | 43 | 48 | 48 |
| Ninos en el hogar | 32 | 48 | 32 | 48 | 47 |
| Otros adultos en el hogar | 31 | 49 | 31 | 49 | 48 |
| Preguntas de seguimiento estandar | 5 | 31 | 28 | 47 | 45 |
| Otro plazo | 41 | 46 | 44 | 46 | 44 |
| Tipo de plazo | 39 | 43 | 39 | 43 | 42 |
| Todos los nueve campos (porcentaje correcto) | 67% | 87% | 73% | 94% | 92% |

Comparacion con modelos frontera sobre las mismas 50 historias, instrucciones, codigo de fechas y evaluacion (diciembre de 2026, razonamiento medio):

| Metrica | GGUF 2,74 GB en PC | Claude Opus 5.6 | GPT-6.3 Astra |
|---|---|---|---|
| Fecha de juzgado | 47 | 50 | 49 |
| Urgencia | 46 | 49 | 48 |
| Banderas de aviso | 49 | 49 | 48 |
| Tipo de problema | 48 | 47 | 45 |
| Ninos en el hogar | 47 | 46 | 43 |
| Otros adultos en el hogar | 48 | no disponible en el extracto | no disponible en el extracto |

Notas del autor: el entrenamiento no mejoro la extraccion de fechas de juzgado (el modelo base ya obtenia 44); el LoRA mejoro banderas de aviso y composicion del hogar, y el codigo de fechas mejoro fechas y urgencia. Sin el codigo de fechas, el GGUF de 2,74 GB obtiene 44 en fecha de juzgado, 37 en urgencia y 31 en preguntas estandar. Velocidad: aproximadamente 2,2 segundos por historia en un PC Windows.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El GGUF Q4_K_M ocupa 2,74 GB en disco; el adaptador LoRA pesa 130 MB y requiere cargar el modelo base Qwen3.5-4B (4B parametros) en precision completa o cuantizada.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que el modelo esta pensado para ejecutarse offline en un PC Windows convencional con llama.cpp, lo que sugiere que cabe en GPU de consumo, aunque no se especifica el modelo exacto.
- Cabe en GPU de consumo: si, segun el diseno declarado (PC Windows ordinario, inferencia offline), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server, probado con v1.2.0 build b13368), Transformers + PEFT, y cualquier runtime compatible con GGUF o con adaptadores LoRA.
- Latencia y throughput estimados: aproximadamente 2,2 segundos por historia con el GGUF de 2,74 GB en un PC Windows (un solo hilo de generacion, temperatura 0, max_tokens 700). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intake Desk (este modelo) | Base 4B + LoRA | 8192 tokens | Extraccion JSON para admision legal, offline | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Claude Opus 5.6 | No disponible | No disponible | Modelo frontera generalista (API) | Propietaria | Servicio en la nube |
| GPT-6.3 Astra | No disponible | No disponible | Modelo frontera generalista (API) | Propietaria | Servicio en la nube |

En la comparacion publicada por el autor, el GGUF de 2,74 GB en un PC local obtiene resultados cercanos a los modelos frontera en las nueve metricas (92% frente a los porcentajes de los modelos en la nube), con la ventaja de privacidad y coste cero por inferencia, pero con el limite de estar especializado en una unica tarea y un unico idioma.

## Limitaciones y advertencias

- Es una demostracion: el autor indica explicitamente que no debe usarse con clientes reales. Todos los datos de entrenamiento son inventados y ningun trabajador de asistencia juridica los ha revisado.
- Riesgo de alucinacion en fechas: el modelo comete errores relevantes, incluido el calculo de fechas de juzgado incorrectas. Una persona debe revisar cada ficha.
- No ofrece asesoramiento legal: la salida es una ficha de admision, no una recomendacion juridica.
- Dependencia del prompt de sistema: el modelo necesita el fichero instructions-full.txt completo; sin el, el comportamiento no esta garantizado.
- Dependencia del codigo de fechas: sin el fichero de reglas externo (no incluido en el repositorio), la precision en fechas, urgencia y preguntas de seguimiento cae de forma notable (por ejemplo, urgencia de 46 a 37 y preguntas estandar de 45 a 31 en el GGUF).
- Solo ingles: no soporta otros idiomas, lo que limita su uso con solicitantes hispanohablantes.
- Contexto limitado a 8192 tokens: historias muy largas pueden requerir truncado o division.
- Modo thinking desactivado: el ajuste se entreno y evaluo con thinking off; activarlo puede degradar el formato de salida.
- Licencia Apache 2.0: permite uso comercial, pero el aviso del autor sobre no usar con clientes reales debe respetarse como advertencia etica y de responsabilidad.
- Sin soporte verificado de tool calling ni de agentes multi-paso en la informacion proporcionada.
- Recuento de parametros del repo no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaySmith502/legal-aid-intake-desk
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp (runtime recomendado): no se proporciona URL especifica en la informacion disponible
- Ficheros incluidos en el repo: adapter/, laptop/intake-desk-4b-Q4_K_M.gguf, instructions-full.txt, results.md, training-log.json y ficheros .jsonl de test.
