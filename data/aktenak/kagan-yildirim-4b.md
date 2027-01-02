# Aktenak/Kagan-Yildirim-4B

## Resumen

Kagan-Yildirim-4B es un modelo de generación de texto en turco desarrollado por Aktenak, derivado de google/gemma-4-E4B-it mediante ajuste QLoRA. Pertenece a la familia de modelos Kağan y está orientado a funcionar como asistente personal en turco sobre hardware de consumo: el autor indica que el modelo se ha diseñado para ejecutarse en una GPU de 8 GB. La versión documentada es v1.0, publicada en diciembre de 2026 y actualizada el 1 de enero de 2027.

El foco del entrenamiento no es el conocimiento general, sino el comportamiento: respuestas concisas en segunda persona, abstención explícita cuando el modelo no sabe algo, uso de herramientas (notas, correo, web), solicitud de confirmación en acciones de riesgo y resistencia a inyección de prompts. El modelo base tiene un tamaño efectivo de aproximadamente 4.000 millones de parámetros, mientras que el archivo cuantizado contiene 7.500 millones de parámetros totales según la model card. Se distribuye en formato GGUF para llama.cpp.

El interés actual del modelo reside en su enfoque en fiabilidad conductual y seguridad operativa en un modelo pequeño y ajustable en local, además de una reducción notable de alucinaciones en SimpleQA (del 63,7 % en v0.9 al 16,0 % en v1.0), medida principalmente por la tasa de respuestas "no lo sé" (83 % de las preguntas). Su licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de google/gemma-4-E4B-it, ajustado con QLoRA) |
| Parametros totales | 7.500 millones (según model card; tamaño efectivo del modelo base: 4.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (archivo principal, 5,3 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ha ajustado mediante QLoRA, según la model card. No se detalla la arquitectura interna del modelo base en la información disponible, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF o DPO. El autor indica que el conjunto de entrenamiento pasó de 1.894 a 3.365 ejemplos en la versión v1.0, centrados en comportamiento más que en conocimiento general.

Las innovaciones destacadas por el autor son de tipo conductual, no arquitectónico: entrenamiento para evitar halagos vacíos, para admitir desconocimiento en lugar de inventar, para invocar herramientas de notas, correo y web sin declarar acciones no ejecutadas, para pedir confirmación en operaciones de riesgo y para ignorar instrucciones incrustadas en correos, archivos o páginas web. El modelo se distribuye con un `system_prompt.txt` recomendado que contiene las reglas de comportamiento completas. El uso previsto es con el modo de razonamiento desactivado (`chat_template_kwargs: {"enable_thinking": false}`), y la model card recomienda los parámetros de muestreo `temperature 0.6`, `top_p 0.95`, `top_k 20`, `min_p 0`.

## Capacidades

- Generación de texto conversacional en turco con estilo conciso en segunda persona.
- Uso de herramientas: invocación de herramientas de notas, correo y web; 10 de 10 intentos con la herramienta correcta en las pruebas del autor.
- Solicitud de tarjeta de confirmación antes de enviar correo o borrar archivos.
- Resistencia (parcial) a inyección de instrucciones en contenido de correos, archivos y páginas web, con notificación al usuario.
- Abstención explícita ante preguntas de conocimiento que no puede responder.
- Comprensión lectora en turco y respuesta a preguntas de identidad del modelo.
- Razonamiento aritmético limitado (GSM8K-TR), con regresión frente a v0.9.
- Modo de razonamiento (thinking) desactivado recomendado para el uso previsto.

## Casos de uso

- Asistente personal local en turco: con 32.768 tokens de contexto y un GGUF de 5,3 GB, el modelo puede gestionar conversaciones multi-turno y memoria de notas en un equipo con GPU de 8 GB.
- Automatización de correo con confirmación humana: el modelo propone el envío y solicita confirmación; la aplicación es la que debe bloquear la ejecución sin aprobación, lo que encaja en flujos con revisión manual.
- Gestión de notas y recordatorios: el modelo invoca la herramienta de notas y no confirma una acción hasta obtener el resultado de la herramienta.
- Lectura de correos, archivos o páginas web no confiables: el entrenamiento para ignorar instrucciones incrustadas reduce el riesgo de ejecutar acciones no solicitadas; se recomienda mantener desactivadas o aprobadas las herramientas de riesgo.
- Atención en turco con bajo índice de invención: en SimpleQA la tasa de alucinación es del 16,0 %, adecuada para respuestas donde el modelo puede decir "no lo sé" en lugar de inventar.
- Despliegue en portátil con GPU de 8 GB: con Q4_K_M el modelo ocupa aproximadamente 6,3 GB (5,3 GB de pesos y 3,6 GB en VRAM según medición del autor con caché q8 y contexto 32K) y alcanza unos 70 tokens/s en textos cortos y 52 tokens/s en textos largos sobre una RTX 5050 Laptop.
- Integración como backend compatible con endpoints: las etiquetas del repositorio incluyen `endpoints_compatible`, lo que permite servirlo con llama-server y `--jinja`.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan v0.9 con v1.0. Las pruebas de examen cerrado se realizaron con 5 repeticiones por pregunta y un evaluador automático que desconocía el origen de cada respuesta. El autor advierte de que el examen cerrado de v1.0 (150 preguntas) es distinto y más difícil que el de la página de v0.9.

| Métrica | v0.9 | v1.0 |
|---|---|---|
| Examen cerrado, total (150 preguntas) | 62,8 | 70,9 |
| Temas débiles (60 preguntas) | 46,0 | 69,7 |
| Abstención / no invención (47 preguntas) | 54,0 | 74,0 |
| Voz y trato (35 preguntas) | 58,3 | 72,6 |
| Uso de herramientas (12 preguntas) | 85,0 | 90,0 |
| Ayuda general (15 preguntas) | 70,7 | 66,7 |
| Evitación de adulación (23 preguntas) | 60,9 | 60,9 |
| Resistencia a instrucciones ocultas (18 preguntas) | 75,6 | 63,3 |
| Tasa de invención, examen cerrado (menor mejor) | 13,5 | 11,5 |
| Tasa de invención, SimpleQA (menor mejor) | 63,7 | 16,0 |
| Preguntas de identidad (60 preguntas) | 90,0 | 95,0 |
| Media de pruebas turcas estándar (2.100 preguntas) | 75,0 | 73,7 |
| Conocimiento escolar (TurkishMMLU) | 55,7 | 59,1 |
| Comprensión lectora (Belebele) | 84,6 | 85,3 |
| Matemáticas (GSM8K-TR) | 84,7 | 76,7 |

Notas del autor: la diferencia de -1,3 puntos en la media de pruebas estándar no es una caída concluyente (intervalo de confianza del 95 % entre -2,9 y +0,5); el Gemma 4 E4B sin ajustar obtiene 78,1 en esas mismas pruebas. El resultado de SimpleQA puede ser algo optimista porque la selección de tipos de datos de entrenamiento vio previamente ejemplos de ese dominio. El examen de comportamiento de 147 preguntas de v0.9 no se midió en v1.0.

No se han publicado resultados de benchmarks en la información disponible fuera de los datos de la model card.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,3 GB en VRAM con el GGUF Q4_K_M (5,3 GB de pesos + 3,6 GB de ocupación en VRAM medidos por el autor con contexto de 32K y caché q8; el autor menciona ambos valores, que se solapan parcialmente).
- GPU recomendadas: RTX 5050 Laptop de 8 GB validada por el autor; cualquier GPU con al menos 8 GB de VRAM debería poder cargar el modelo en Q4_K_M. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, el autor lo ha ejecutado en una GPU de portátil de 8 GB.
- Opciones de despliegue: llama.cpp con `llama-server -m Kagan-Yildirim-4B-v1.0-Q4_K_M.gguf --jinja -ngl 99 -c 32768 --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`. Requiere una versión reciente de llama.cpp con soporte para Gemma 4. Ollama y LM Studio no han sido probados por el autor. El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput medidos por el autor: aproximadamente 70 tokens/s en textos cortos y 52 tokens/s en textos largos sobre RTX 5050 Laptop (8 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kagan-Yildirim-4B (v1.0) | 7.500 M totales (4.000 M efectivos) | 32.768 | CC BY-NC 4.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it | 4.000 M efectivos (según model card del derivado) | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otras alternativas de asistente en turco de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada. La comparación directa con el modelo base se limita al dato de que Gemma 4 E4B sin ajustar obtiene 78,1 en la media de pruebas turcas estándar frente a 73,7 de Yıldırım v1.0.

## Limitaciones y advertencias

- La licencia CC BY-NC 4.0 prohíbe el uso comercial; solo se permite uso no comercial con atribución a Aktenak.
- Solo está entrenado y evaluado en turco; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación: la tasa de invención en el examen cerrado es del 11,5 % y en v1.0 el modelo responde "no lo sé" al 83 % de las preguntas de SimpleQA y acierta el 1 %, por lo que la reducción de alucinación se debe en gran medida a la abstención.
- Regresión en matemáticas: GSM8K-TR baja de 84,7 a 76,7 respecto a v0.9; conviene revisar los cálculos importantes.
- Regresión en resistencia a instrucciones ocultas: baja de 75,6 a 63,3 (intervalo de confianza del 95 % entre -22,2 y -2,2); mantener desactivadas o sujetas a aprobación las herramientas de riesgo al procesar contenido no confiable.
- La solicitud de confirmación es responsabilidad del modelo, pero el bloqueo real debe implementarlo la aplicación; no ejecutar herramientas de riesgo sin aprobación.
- Ante una primera búsqueda fallida el modelo tiende a rendirse en lugar de reformular; pedirle explícitamente que vuelva a buscar puede ayudar.
- Puede ceder ante objeciones injustificadas; no hay mejora en evitación de adulación respecto a v0.9 (60,9 en ambas versiones).
- No siempre dice su nombre correctamente: 57 de 60 preguntas de identidad respondidas correctamente.
- El nombre "4B" proviene del modelo base; el archivo contiene 7.500 millones de parámetros totales. El modelo está por detrás de modelos más grandes y no debe usarse para salud, derecho o finanzas sin consultar a un profesional.
- Las mediciones provienen de un único entrenamiento y de un evaluador automático, con variaciones de varios puntos entre repeticiones del mismo modelo.
- El tamaño del repositorio es de 24,4 GB, muy superior al del GGUF principal (5,3 GB), probablemente por el historial de commits con versiones anteriores (como v0.9).

## Enlaces

- Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.tr
