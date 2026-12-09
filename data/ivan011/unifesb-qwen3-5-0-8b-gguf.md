# Ivan011/UniFesb-Qwen3.5-0.8B-GGUF

## Resumen

UniFesb-Qwen3.5-0.8B-GGUF es un modelo de lenguaje de 772.845.888 parametros (aproximadamente 0,8 mil millones) publicado por el usuario Ivan011 en Hugging Face. Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, fusionado en los pesos originales y cuantizado a Q4_K_M para su uso con llama.cpp. El modelo esta disenado especificamente como asistente on-device para UniFesb, la aplicacion no oficial para estudiantes de la Facultad de Ingenieria Electrica, Mecanica y Naval (FESB) de Split (Croacia).

El problema que resuelve es acotado y concreto: responder preguntas de estudiantes en croata o ingles llamando a las herramientas propias de la aplicacion (horario, proxima clase, tareas y plazos, notas, examenes, saldo de X-ica, menu de la cantina, asistencia) y proponer cambios que el estudiante confirma despues en la app. Toda la inferencia ocurre en el telefono, sin enviar datos a ningun servidor, lo que resulta relevante para la privacidad de datos academicos personales.

La relevancia actual del modelo reside en su enfoque: un modelo pequeno (sub-1000 millones de parametros) especializado mediante tool calling con un formato propio, con rechazo explicito de peticiones de IA general, y con un conjunto de datos exclusivamente sintetico. Segun la model card, la version v3 alcanza un 99 % de acierto en la seleccion de herramienta correcta y un 96 % en la respuesta con el dato correcto sobre un conjunto de evaluacion manual de 89 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), con capas de atencion, gated-delta y MLP; 24 capas de texto |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Croata (hr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros con 24 capas de texto. Sobre esa base se aplico un ajuste fino LoRA con r=16 y alpha=32 sobre todas las proyecciones de atencion, gated-delta y MLP de las 24 capas de texto. El entrenamiento consistio en 2 epocas con tasa de aprendizaje 3e-4, calculando la perdida unicamente sobre los tokens de respuesta, con aproximadamente 11.000 muestras. Posteriormente el adaptador se fusiono en los pesos originales y se convirtio a GGUF con llama.cpp build b11446.

Los datos de entrenamiento son exclusivamente sinteticos: conversaciones generadas sobre estudiantes creados aleatoriamente mediante el script `ai/assistant/make_data.py` del repositorio de la aplicacion, con respuestas redactadas a partir de los datos generados. No se utilizo ningun dato real de estudiantes. El formato de llamada a herramientas es propio de la aplicacion: un system prompt `# Alati` y el formato XML de Qwen3.5 con etiquetas tool_call y function. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en croata e ingles, respondiendo en el idioma en que se formula la pregunta.
- Tool calling con el formato XML propio de Qwen3.5 (`<tool_call><function=…>`), sobre el conjunto de herramientas de la app: horario, proxima clase, tareas y plazos, notas, examenes, saldo de X-ica, menu de la cantina y asistencia.
- Propuesta de acciones que el estudiante confirma en la app: crear tarea o nota, marcar como hecha, posponer.
- Respuestas fundamentadas exclusivamente en los resultados de las herramientas, indicando explicitamente cuando estas no devuelven nada.
- Resolucion de preguntas de seguimiento a partir de los resultados de la pregunta anterior (por ejemplo, "a tko to predaje?").
- Redaccion de correos electronicos a profesores a partir de los datos de la app.
- Rechazo educado de peticiones de IA general (conocimiento general, codigo, ensayos, publicaciones, deberes, traduccion), indicando que si puede hacer.
- Capacidad multilingue limitada a croata e ingles.

## Casos de uso

- Consulta de horario y proxima clase: el estudiante pregunta en lenguaje natural y el modelo invoca la herramienta de horario o de proxima clase y responde con el dato exacto devuelto por la app, sin inventar asignaturas ni profesores.
- Gestion de tareas y plazos: el modelo consulta las tareas pendientes, propone crear una nueva tarea o posponer una existente, y el estudiante confirma la accion en la interfaz de la app.
- Consulta de notas y examenes: el estudiante pregunta por sus calificaciones o por los examenes proximos y el modelo responde unicamente con lo que devuelve la herramienta correspondiente.
- Consulta de saldo de X-ica y menu de la cantina: el modelo recupera el saldo o el menu del dia mediante tool calling y responde en el idioma de la consulta.
- Redaccion de correos a profesores: el modelo genera un correo a partir de los datos academicos de la app (asignatura, plazos, etc.), util para solicitudes formales sin salir del entorno on-device.
- Asistente de privacidad para datos academicos: al ejecutarse integramente en el telefono con un GGUF de aproximadamente 542 MB, permite consultar informacion personal academica sin transmitirla a ningun servidor.
- Seguimiento conversacional: el estudiante encadena preguntas sobre el mismo tema y el modelo reutiliza los resultados de herramientas de la pregunta anterior, con un 95 % de acierto reportado en preguntas de seguimiento.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto de evaluacion manual de 89 preguntas (3 estudiantes generados cada una), con el modelo eligiendo sus propias herramientas:

| Metrica | v2 | v3 |
|---|---|---|
| Herramienta correcta | 73 % | 99 % |
| Respuesta contiene el dato correcto (sin profesor inventado) | 64 % | 96 % |
| Preguntas nucleares (horario, tareas, notas, X-ica, menza…) | 95 % | 97 % |
| Rechazo de peticiones de IA general | 8 % | 100 % |
| Correos a profesores | 0 % | 100 % |
| Preguntas en ingles respondidas en ingles | 0 % | 100 % |
| Preguntas de seguimiento | 62 % | 95 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 542 MB, por lo que la huella de memoria es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para ejecucion en CPU en dispositivos moviles mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- Opciones de despliegue: llama.cpp (build b11446 o posterior, usado en la conversion), y por extension las herramientas compatibles con GGUF como Ollama o interfaces basadas en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniFesb-Qwen3.5-0.8B-GGUF | 772.845.888 | No disponible | Asistente academico con tool calling, croata/ingles | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | Aproximadamente 0,8 mil millones | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de proposito general de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que no es posible establecer una comparacion cuantitativa mas alla del modelo base.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo esta entrenado para las herramientas y el dominio de la app UniFesb; fuera de ese contexto rechaza peticiones de IA general de forma deliberada.
- Riesgo de alucinacion mitigado pero no eliminado: la model card reporta un 96 % de respuestas con el dato correcto y sin profesor inventado, lo que implica un margen de error residual en produccion.
- Idiomas limitados a croata e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Datos de entrenamiento exclusivamente sinteticos: el rendimiento sobre distribuciones reales de estudiantes puede diferir del conjunto de evaluacion manual.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones muy largas.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo depende del modelo base Qwen3.5-0.8B y de sus terminos.
- Un unico archivo cuantizado (Q4_K_M): no se ofrecen variantes de mayor o menor precision para ajustar calidad frente a memoria.
- Modelo de nicho con 111 descargas y 0 likes en el momento de la consulta: comunidad pequena y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivan011/UniFesb-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la aplicacion (referenciado en la model card como `ai/assistant/make_data.py`): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
