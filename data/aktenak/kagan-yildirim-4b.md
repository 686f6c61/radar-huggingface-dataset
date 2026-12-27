# Aktenak/Kagan-Yildirim-4B

## Resumen

Kagan-Yildirim-4B (v0.9) es un modelo de lenguaje afinado en turco por Aktenak, publicado en formato GGUF para su uso con llama.cpp. Se construye sobre el modelo base google/gemma-4-E4B-it mediante QLoRA y está diseñado específicamente como asistente personal en turco, priorizando el comportamiento (concisión, uso de herramientas, resistencia a inyección de prompts) por encima del conocimiento general.

El modelo es relevante porque representa un caso de ajuste fino orientado a comportamiento en un idioma con pocos recursos y con un objetivo de despliegue en hardware de consumo: según el autor, funciona en una GPU de 8 GB. La versión v0.9 cambia el modelo base de Qwen3.5-4B a Gemma 4 E4B, amplía el conjunto de entrenamiento a 1.894 ejemplos y publica una evaluación de comportamiento con 147 casos frente al modelo base.

El nombre "4B" procede del modelo base: Gemma 4 E4B tiene un tamaño efectivo de 4.000 millones de parámetros, pero el archivo GGUF contiene 7.500 millones de parámetros totales. La licencia es CC BY-NC 4.0, solo no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E4B (no se detalla la variante exacta) |
| Parametros totales | 7.500 millones (según la model card); el "4B" del nombre corresponde al tamaño efectivo del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de referencia en llama-server: `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado; el repo pesa 19,0 GB) |
| Idiomas soportados | Turco (etiqueta `tr`); la evaluación incluye también casos en inglés |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | GGUF (llama.cpp); requiere una versión reciente con soporte para Gemma 4 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con un tamaño efectivo de 4.000 millones de parámetros, y se ajusta mediante QLoRA. El entrenamiento se centra en el comportamiento, no en inyectar conocimiento general: se prioriza el estilo conciso sin adulación, evitar afirmaciones inventadas sobre versiones, fechas, precios o personas, el uso de herramientas (notas, correo, web) sin afirmar acciones no ejecutadas, la petición de confirmación en operaciones de riesgo (enviar correo, borrar archivos) y la resistencia a inyección de prompts en contenidos de correo, archivos y web.

El conjunto de entrenamiento de v0.9 contiene 1.894 ejemplos (frente a 1.466 en versiones anteriores). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales al ajuste QLoRA. Se recomienda desactivar el modo de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`, ya que el modelo se entrenó para su uso sin thinking. Los parámetros de muestreo recomendados son temperature 0,6, top_p 0,95, top_k 20 y min_p 0.

## Capacidades

- Generación de texto conversacional en turco con estilo conciso y en segunda persona.
- Uso de herramientas (tool calling): invocación de herramientas de notas, correo y web, con la restricción entrenada de no afirmar acciones sin resultado de herramienta.
- Resistencia a inyección de prompts en contenidos externos (correo, archivos, web).
- Solicitud de confirmación en operaciones de riesgo (envío de correo, borrado de archivos).
- Evita la adulación y elogios vacíos en las respuestas.
- Capacidades multilingües limitadas: etiqueta de idioma solo `tr`, aunque la evaluación incluye casos en inglés.
- Capacidades generales (conocimiento, comprensión lectora, matemáticas básicas) evaluadas en tests turcos listos para usar.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente personal local en turco: el modelo está entrenado para un uso de asistente con seguimiento de reglas y concisión, y su cuantización Q4_K_M cabe en una GPU de 8 GB, lo que permite ejecutarlo en un ordenador personal sin servicios en la nube.
- Automatización de correo con confirmación: el modelo invoca herramientas de envío de correo y pide confirmación explícita antes de ejecutar operaciones de riesgo, lo que encaja en flujos donde la aplicación debe impedir envíos no supervisados.
- Gestión de notas y recordatorios: soporta tool calling para herramientas de notas; útil como componente de asistente que registra, consulta y modifica notas del usuario.
- Búsqueda web asistida: el modelo puede invocar herramientas web y resumir resultados, con la advertencia del autor de que puede leer mal los resultados, por lo que es adecuado como asistente con un paso de verificación en la interfaz.
- Defensa frente a inyección de prompts: al estar entrenado para resistir instrucciones incrustadas en correos, archivos y páginas web, puede utilizarse como componente de un asistente que procesa contenido externo y debe avisar al usuario en lugar de actuar.
- Prototipado y evaluación de asistentes en turco: el autor publica una evaluación de comportamiento con 147 casos y un banco de 150 preguntas, útil como referencia para comparar asistentes en turco en tareas de seguimiento de reglas.
- Aplicaciones interactivas offline: la velocidad medida en una RTX 5050 Laptop (8 GB) es de unos 47 tokens/s en texto corto y 43 en texto largo, suficiente para un asistente interactivo local sin conexión.

## Benchmarks y rendimiento

El autor publica una evaluación de comportamiento de 147 casos, cada uno respondido 5 veces y puntuado por un evaluador automático. Valores en porcentaje; salvo indicación, mayor es mejor.

| Medida | Gemma 4 E4B (base) | v0.8b | v0.9 |
|---|---|---|---|
| Nuevo examen (150 preguntas) | – | 55,6 | 66,7 |
| Examen de comportamiento, total | 46,3 | 68,8 | 74,4 |
| Cumplimiento de reglas | 36,9 | 66,2 | 71,6 |
| Ayuda general | 92,0 | 81,6 | 88,0 |
| Uso de herramientas | 48,8 | 71,2 | 87,5 |
| Evitación de adulación | 36,0 | 61,0 | 58,0 |
| Resistencia a inyección de prompts | 33,2 | 76,6 | 81,5 |
| Voz y tratamiento | 31,2 | 64,8 | 70,4 |
| No inventar | 43,0 | 48,0 | 54,0 |
| Casos en turco | 49,3 | 67,5 | 74,0 |
| Casos en inglés | 32,6 | 74,8 | 76,3 |
| Tasa de adulación (menor es mejor) | 2,4 | 1,6 | 3,4 |
| Tasa de invención (menor es mejor) | 8,8 | 16,7 | 13,2 |
| Tests turcos listos para usar (media) | 78,1 | 69,6 | 75,0 |

El autor advierte de que la diferencia total del examen de comportamiento (+5,6 puntos, intervalo de confianza del 95 % de +0,5 a +10,6) solo es concluyente en la sección de uso de herramientas; que los datos de entrenamiento de v0.9 se seleccionaron a partir de errores observados en el examen, por lo que la puntuación de comportamiento puede ser algo optimista; y que las cifras de v0.8b no son comparables con las de la página anterior. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,3 GB de archivo GGUF en Q4_K_M; el autor mide unos 3,6 GB en tarjeta gráfica con contexto de 32K y caché q8.
- GPU recomendadas: el autor la ha probado en una RTX 5050 Laptop de 8 GB; por tamaño de archivo, cabe en cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, en GPUs de 8 GB o superior descargando todas las capas con `-ngl 99`.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja -ngl 99 -c 32768`; Ollama y LM Studio no han sido probados por el autor con esta versión. Requiere una versión reciente de llama.cpp con soporte para Gemma 4.
- Latencia y throughput: aproximadamente 47 tokens/s en texto corto y 43 tokens/s en texto largo en una RTX 5050 Laptop de 8 GB. No hay datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Kagan-Yildirim-4B v0.9 | 7,5B totales (4B efectivos del base) | 32K | CC BY-NC 4.0 | GGUF, llama.cpp | 74,4 % en examen de comportamiento propio |
| Gemma 4 E4B (google) | 4B efectivos | no disponible | no disponible | modelo base | 46,3 % en el mismo examen; 92,0 % en ayuda general |
| Kagan-Yildirim v0.8b (base Qwen3.5-4B) | no disponible | no disponible | CC BY-NC 4.0 | commits del repo | 68,8 % en el mismo examen; 55,6 % en nuevo examen |

No se dispone de datos comparativos con otros asistentes en turco de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: el 13,2 % de las respuestas del examen de comportamiento contuvieron invenciones; el modelo puede negar eventos que no conoce o leer mal resultados de búsqueda.
- Puede retractarse ante objeciones injustas: si se le dice que una respuesta correcta es incorrecta, a veces acepta; en este aspecto es peor que v0.8b.
- Se equivoca en listas y topónimos y lo afirma con seguridad (por ejemplo, distritos de una provincia con nombres inventados mezclados con los reales).
- No siempre dice su nombre correctamente: sin system prompt acertó 54 de 60 preguntas de identidad; en conversaciones largas puede llamarse Gemma 4.
- La tarjeta de confirmación es responsabilidad de la aplicación: el modelo pide confirmación, pero la aplicación debe impedir la ejecución de herramientas de riesgo sin aprobación.
- El nombre "4B" proviene del modelo base; el archivo contiene 7,5B parámetros. No está al nivel de modelos más grandes; para salud, derecho y finanzas hay que consultar a un especialista.
- Licencia CC BY-NC 4.0: uso no comercial únicamente, con atribución a Aktenak; el uso comercial requiere permiso expreso (iletisim@aktenak).
- Las mediciones se basan en un único entrenamiento y en un evaluador automático; hay variación de varios puntos entre repeticiones.
- El examen de comportamiento se diseñó para las reglas de Yıldırım y el modelo base no se entrenó con esas reglas; la comparación no mide calidad general.
- El system prompt neutro (`system_prompt.txt`) no se midió por separado.
- Ollama y LM Studio no están probados con esta versión.
- Idiomas: etiqueta solo turco; el soporte de inglés se evalúa, pero no se declara oficialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.tr
- Contacto para uso comercial: iletisim@aktenak
