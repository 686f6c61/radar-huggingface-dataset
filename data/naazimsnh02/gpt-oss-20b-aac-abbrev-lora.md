# naazimsnh02/gpt-oss-20b-aac-abbrev-lora

## Resumen

El modelo `naazimsnh02/gpt-oss-20b-aac-abbrev-lora` es un adaptador LoRA entrenado sobre el modelo base `openai/gpt-oss-20b` de OpenAI. Lo desarrolla el usuario naazimsnh02 en el contexto de la competición White Circle Halo, en la categoría `ft-gpt-oss`, y se ha entrenado con la herramienta Halo. Su propósito es muy específico: asistir la escritura abreviada en teclados de seguimiento ocular (eye-gaze keyboards) para personas con comunicación aumentativa y alternativa (AAC). El usuario teclea solo la inicial de cada palabra y el adaptador reconstruye la frase completa a partir del contexto conversacional previo.

El problema que resuelve es tangible en accesibilidad: seleccionar una tecla con la mirada es lento, de modo que reducir pulsaciones tiene un impacto directo en la velocidad de comunicación. El adaptador transforma una entrada de iniciales en una lista ordenada de cinco frases candidatas, y cuando ninguna coincide, el usuario deletrea una palabra y el modelo reintenta. Admite además una línea opcional `Vocabulary:` con palabras propias del usuario (nombres, por ejemplo).

Técnicamente es un adaptador PEFT (LoRA) sobre un modelo base de 20 000 millones de parámetros con arquitectura MoE, servido con vLLM y la plantilla harmony estándar de gpt-oss en esfuerzo de razonamiento `low`. El adaptador en sí ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra que un ajuste fino ligero puede multiplicar por tres la precisión de un modelo generalista en una tarea de accesibilidad muy concreta, sin degradar apenas sus capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b` |
| Parametros totales | no disponible (el adaptador pesa 0,1 GB; el modelo base tiene 20 000 millones) |
| Parametros activos | no disponible (modelo base MoE de gpt-oss-20b) |
| Longitud de contexto | no disponible (heredada del modelo base gpt-oss-20b) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales de gpt-oss |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo PEFT entrenado con supervisión fina (SFT) mediante la herramienta Halo sobre el modelo `openai/gpt-oss-20b`. El modelo base es un transformer con mezcla de expertos (MoE) de 20 000 millones de parámetros, servido con vLLM y la plantilla harmony de gpt-oss en esfuerzo de razonamiento `low`. El conjunto de datos de entrenamiento es `naazimsnh02/aac-abbrev-typing`; se incluyeron filas de replay de tool calls, un detalle importante porque un adaptador anterior entrenado sin ellas solo emitía una llamada a herramienta en el 13,3 % de las peticiones, frente al 100 % tras incluirlas.

El diseño de la tarea es singular: el prompt incluye el historial de conversación, las iniciales tecleadas y, opcionalmente, una línea `Vocabulary:` con palabras del usuario. El modelo genera frases candidatas que se filtran por compatibilidad con las teclas pulsadas y se ordenan por frecuencia de muestreo. En evaluación se generan 24 muestras a temperatura 1, se descartan las que no encajan con las iniciales y se clasifican las restantes. Las ablaciones muestran que el contexto conversacional es crítico (sin él, la precisión en SODA cae del 68,3 % al 28,1 %) y que las pistas tras un fallo aportan la mayor parte del ahorro de pulsaciones en Taskmaster-2 (del 3,6 % al 30,5 %).

## Capacidades

- Reconstrucción de frases a partir de las iniciales de cada palabra, usando el contexto de la conversación previa.
- Generación de cinco frases candidatas ordenadas por probabilidad, pensadas para selección con una sola pulsación adicional.
- Reintento guiado: cuando ninguna candidata es correcta, el usuario deletrea una palabra y el modelo vuelve a proponer.
- Soporte de una línea `Vocabulary:` con palabras propias del usuario (nombres, términos personales) que el modelo incorpora a las candidatas.
- Tool calling / function calling: mantiene el 100 % de acierto en la comprobación de llamadas a herramientas con herramientas no vistas en entrenamiento.
- Razonamiento matemático y conocimiento general prácticamente intactos respecto al modelo base (GSM8K 95,2 %, MMLU 81,5 %).
- Seguimiento de formato e instrucciones a nivel conversacional.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.

## Casos de uso

- Comunicación asistida con teclado de seguimiento ocular: el usuario teclea solo las iniciales y el adaptador devuelve cinco frases candidatas; con una pulsación adicional selecciona la correcta, reduciendo drásticamente el esfuerzo de selección por mirada.
- Reconstrucción de frases con nombres propios: gracias a la línea `Vocabulary:`, el modelo puede incorporar nombres de familiares o cuidadores que de otro modo serían imposibles de inferir a partir de iniciales; en ítems de SODA con nombre, la precisión en top 5 pasa del 7,7 % al 78,4 %.
- Sistemas AAC de baja latencia: con un decodificador greedy el adaptador responde en 0,23 s por petición en una H100 (33,1 % de acierto en top 5), adecuado para interfaces que exigen respuesta inmediata tras cada pulsación.
- Despliegue en hardware moderado: en una L40S logra un 46,6 % en top 5 en 1,71 s con 24 muestras, lo que permite integrarlo en estaciones de trabajo de clínicas o domicilios sin infraestructura de centro de datos.
- Investigación en entrada de texto accesible: sirve como referencia reproducible (código y writeup públicos) para experimentar con decodificadores, filtros de teclas y estrategias de reintento en tareas de abreviación.
- Asistencia conversacional con vocabulario personalizado: cualquier flujo donde el usuario introduzca texto de forma lenta y el sistema deba completar intenciones a partir de señales mínimas y contexto acumulado.
- Evaluación de adaptadores LoRA sobre modelos MoE: el propio model card documenta ablaciones y comparativas que lo convierten en un caso de estudio útil para medir el coste de especializar un modelo generalista.

## Benchmarks y rendimiento

Resultados sobre 500 ítems por conjunto y semilla, tres semillas, servidos con vLLM y plantilla harmony en esfuerzo `low`. Decodificador de 24 muestras a temperatura 1.

| Metrica (media de 3 semillas) | gpt-oss-20b sin ajustar | Con este adaptador |
|---|---|---|
| Ambos conjuntos, frase en top 5 | 15,7 % | 47,2 % |
| SODA, frase en top 5 | 21,3 % | 68,3 % |
| SODA, frase en primera posicion | 12,6 % | 57,5 % |
| SODA, pulsaciones ahorradas | 25,9 % | 64,5 % |
| Taskmaster-2, frase en top 5 | 10,1 % | 26,1 % |
| Taskmaster-2, frase en primera posicion | 6,2 % | 17,9 % |
| Taskmaster-2, pulsaciones ahorradas | -1,8 % | 30,5 % |
| Tokens de salida por peticion | ~8 600 | ~440 |
| Segundos por peticion (H100, 32 en paralelo) | ~12,3 | ~1,0 |

En la semilla 4 de evaluación, construida después del entrenamiento, la frase apareció en top 5 en el 14,5 % de 1 000 ítems sin ajustar y en el 45,6 % con el adaptador.

Impacto de la línea `Vocabulary:` (frase en top 5, tres semillas):

| Condicion | Sin linea | Con linea |
|---|---|---|
| Adaptador, ambos conjuntos | 47,2 % | 52,5 % |
| Adaptador, SODA con nombre | 7,7 % | 78,4 % |
| Adaptador, Taskmaster-2 con nombre | 12,8 % | 29,9 % |
| Sin ajustar, ambos conjuntos | 15,7 % | 7,5 % |

Comparativa de decodificadores (ambos conjuntos, top 5, tres semillas):

| Decodificador | Sin ajustar | Con adaptador |
|---|---|---|
| Una respuesta greedy | 4,1 % (378 tokens, 2,5 s) | 33,1 % (18 tokens, 0,23 s) |
| 5 muestras | 10,6 % (1 785 tokens, 5,3 s) | 39,6 % (92 tokens, 0,35 s) |
| 24 muestras | 15,7 % (~8 600 tokens, 12,3 s) | 47,2 % (442 tokens, 1,0 s) |

En una L40S, semilla 1: 46,6 % en 1,71 s con 24 muestras y 32,6 % en 0,43 s con una respuesta greedy.

Capacidades generales (tres ejecuciones, media y rango):

| Prueba | Sin ajustar | Con adaptador |
|---|---|---|
| GSM8K (200 problemas) | 95,3 % (94,5-96,0) | 95,2 % (95,0-95,5) |
| MMLU (1 000 preguntas) | 83,3 % (83,0-83,6) | 81,5 % (80,8-82,0) |
| Seguimiento de formato (100 prompts) | 98,7 % (98,0-99,0) | 95,0 % (95,0-95,0) |
| Tool calls (60 peticiones) | 100,0 % | 100,0 % |

Ablaciones (adaptador, tres semillas, top 5 / pulsaciones ahorradas):

| Sistema | SODA | Taskmaster-2 |
|---|---|---|
| Completo | 68,3 % / 64,5 % | 26,1 % / 30,5 % |
| Sin contexto de conversacion | 28,1 % / 38,2 % | 10,1 % / -0,3 % |
| Sin filtro de teclas | 67,6 % / 63,8 % | 24,9 % / 27,6 % |
| Sin pistas tras fallo | 68,8 % / 44,8 % | 25,3 % / 3,6 % |

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el coste real de memoria lo determina el modelo base `openai/gpt-oss-20b` (20 000 millones de parámetros), no disponible en detalle en la información proporcionada.
- GPU recomendadas: H100 para el decodificador de 24 muestras con 32 peticiones en paralelo (~1,0 s por petición); L40S como alternativa menor (46,6 % en top 5 en 1,71 s con 24 muestras en la semilla 1).
- Para el modo greedy, una H100 responde en 0,23 s por petición, lo que abre la puerta a GPUs de gama profesional o consumer con memoria suficiente para el modelo base, aunque no se documentan cifras concretas para estas.
- Despliegue: vLLM con la plantilla harmony estándar de gpt-oss en esfuerzo de razonamiento `low` es la configuración validada en el model card.
- Throughput y latencia medidos: ~440 tokens de salida y ~1,0 s por petición con 24 muestras en H100; ~18 tokens y 0,23 s con una respuesta greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-aac-abbrev-lora | Adaptador sobre 20 000 M (MoE) | no disponible | LoRA SFT para abreviación AAC | apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (sin ajustar) | 20 000 M (MoE) | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Adaptador anterior sin replay de tool calls | Adaptador sobre 20 000 M | no disponible | LoRA SFT para abreviación AAC | no disponible | no disponible |

La comparación relevante es contra el modelo base sin ajustar: el adaptador triplica la precisión en top 5 en ambos conjuntos (15,7 % a 47,2 %) y multiplica por más de dos el ahorro de pulsaciones en SODA (25,9 % a 64,5 %), a costa de una pérdida de unos 2 puntos en MMLU y unos 4 en seguimiento de formato. No se dispone de datos de otros adaptadores comparables de la misma competición en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para una única tarea (reconstrucción de frases a partir de iniciales) y no debe esperarse de él un comportamiento generalista mejorado.
- Solo inglés declarado; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Degradación medible en capacidades generales: MMLU baja de 83,3 % a 81,5 % y el seguimiento de formato de 98,7 % a 95,0 %.
- Dependencia fuerte del contexto conversacional: sin él, la precisión en SODA cae del 68,3 % al 28,1 %, por lo que en producción debe mantenerse el historial disponible.
- La línea `Vocabulary:` puede perjudicar al modelo sin ajustar (15,7 % a 7,5 % en ambos conjuntos), lo que indica sensibilidad al formato del prompt.
- Riesgo de alucinación inherente al modelo base gpt-oss-20b; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Evaluación limitada a SODA y Taskmaster-2 con 500 ítems por semilla y una semilla adicional de 1 000 ítems; el rendimiento en dominios distintos puede diferir.
- El adaptador se ha validado con la plantilla harmony y esfuerzo `low`; otros ajustes de inferencia pueden alterar los resultados.
- Licencia Apache 2.0, que permite uso comercial, pero el adaptador hereda las condiciones del modelo base `openai/gpt-oss-20b`, que conviene revisar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naazimsnh02/gpt-oss-20b-aac-abbrev-lora
- Writeup de la competición: https://huggingface.co/spaces/naazimsnh02/aac-abbrev-typing-writeup
- Código (rama ft-gpt-oss): https://github.com/Naazimsnh02/halo/tree/ft-gpt-oss/competition/aac_abbrev
- Dataset de entrenamiento: https://huggingface.co/datasets/naazimsnh02/aac-abbrev-typing
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
