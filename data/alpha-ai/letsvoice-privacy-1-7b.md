# alpha-ai/LetsVoice-Privacy-1.7B

## Resumen
LetsVoice-Privacy-1.7B es un ajuste fino (finetune) del modelo Qwen3-1.7B desarrollado por Alpha AI para la plataforma LetsVoice. Su propósito es operar sobre texto en el que las entidades sensibles (nombres, importes, fechas, organizaciones, identificadores) ya han sido sustituidas por marcadores del tipo `[PERSON_7F2A]` o `[AMOUNT_C9]`, de modo que el modelo pueda resumir, redactar, extraer información y responder preguntas sin exponer datos personales. La aplicación cliente es la responsable de enmascarar antes de la inferencia y de restaurar los valores reales después, por lo que el modelo no protege nada por sí mismo: implementa divulgación selectiva, no cifrado.

Con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), es un modelo pequeño pensado para ejecución en dispositivo (on-device) y despliegues de bajo coste. Está afinado específicamente para mantener la coherencia referencial sobre marcadores, algo que los modelos base tienden a romper: según la model card, Qwen3-1.7B con texto enmascarado completa el 50,4 % de las tareas, frente al 83,5 % del modelo ajustado.

Es relevante ahora porque la mayoría de pipelines de asistentes conversacionales envían texto sin tratar a APIs externas, y este modelo propone una arquitectura alternativa: el enmascarado ocurre en el cliente y el modelo razona sobre placeholders. Soporta inglés, hindi, hinglish, español, francés y alemán, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M mencionado en la model card; no se detalla el conjunto completo |
| Idiomas soportados | en, hi (incluye hinglish), es, fr, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (Q5_K_M referenciado) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se afina mediante finetune supervisado sobre datos construidos por el propio equipo. La model card indica que los datos de entrenamiento y evaluación son sintéticos o escritos por el mismo equipo que generó los datos de entrenamiento; no se emplearon conversaciones reales de clientes. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal no es arquitectónica sino de flujo: el modelo se entrena para razonar sobre marcadores enmascarados, reproducir identificadores exactamente (97,0 % frente a 77,2 % del base) y reducir la invención de identificadores (0,1 % frente a 2,8 %). Cuando una operación requiere valores numéricos ocultos, el modelo emite una solicitud de cálculo estructurada en JSON (por ejemplo, `{"calculation_request": {"operation": "min", "operands": [...]}}`) que la aplicación resuelve, devolviendo el valor pero no la asociación con el nombre, que debe resolver el cliente. La model card menciona una segunda ronda de entrenamiento diseñada tras analizar los fallos de la primera.

## Capacidades
- Generación de texto conversacional y resúmenes sobre texto enmascarado.
- Extracción de elementos de acción (action items) con asignatario y fecha.
- Redacción de mensajes y correos manteniendo los marcadores en su posición.
- Salida estructurada en JSON y tool calling / function calling.
- Emisión de solicitudes de cálculo cuando los operandos están ocultos (min, y presumiblemente otras operaciones descritas en la card).
- Razonamiento multi-turno sobre quién hizo qué, preservando la coherencia de los identificadores.
- Capacidades multilingües en inglés, hindi, hinglish, español, francés y alemán.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso
- Resumen de llamadas de atención al cliente: la aplicación enmascara nombres, importes y fechas antes de enviar la transcripción; el modelo devuelve un resumen y una lista de acciones con los marcadores intactos, y el cliente restaura los valores reales. Adecuado por su alta tasa de reproducción exacta de identificadores (97,0 %).
- Redacción de correos de cobro o seguimiento: el modelo genera borradores que respetan los placeholders de importe, factura y fecha, evitando que datos financieros salgan del perímetro del cliente.
- Extracción de action items en reuniones de equipo: a partir de notas o transcripciones enmascaradas, produce asignatario, tarea y plazo en formato estructurado.
- Asistente interno sobre bases de datos de tickets enmascarados: responde preguntas del tipo "¿quién gestiona el caso [ID_2C9F]?" sin que el modelo vea la identidad real del cliente.
- Procesamiento en dispositivo para aplicaciones de voz: el tamaño de 1,7B y la disponibilidad de GGUF Q5_K_M permiten ejecución local en portátiles o dispositivos con recursos moderados, reduciendo la exposición de datos en tránsito.
- Soporte multilingüe en centros de contacto de India, España, Francia y Alemania: la card reporta 89,6 % de éxito en tareas en hindi, hinglish, español, francés y alemán, útil para resúmenes y borradores en esos idiomas.
- Enrutado y tool calling en pipelines de agentes: la salida JSON permite integrar el modelo como primer eslabón que decide qué herramienta invocar sin exponer parámetros sensibles.

## Benchmarks y rendimiento
Datos publicados en la model card. "Éxito de tarea" significa que todas las comprobaciones automáticas pasaron; decodificación greedy; el modelo original recibió su mejor prompt de tres, elegido sobre validación separada.

| Conjunto de prueba | Tareas | Qwen3-1.7B texto original | Qwen3-1.7B texto enmascarado | LetsVoice-Privacy-1.7B texto enmascarado |
|---|---|---|---|---|
| Tareas estándar held-out | 480 | 68,4 % | 50,4 % | 83,5 % |
| Mismas tareas como transcripciones de voz | 473 | 65,2 % | 42,5 % | 83,1 % |
| Hindi, hinglish, español, francés, alemán | 250 | 54,0 % | 52,4 % | 89,6 % |
| Casos escritos a mano | 24 | – | 66,7 % | 79,2 % |
| Casos nuevos escritos a mano | 27 | – | 51,9 % | 92,6 % |
| Habilidad general (sin enmascarar) | 20 | – | 90,0 % | 95,0 % |

| Sobre el conjunto estándar | Qwen3-1.7B | LetsVoice-Privacy-1.7B |
|---|---|---|
| Identificadores esperados reproducidos exactamente | 77,2 % | 97,0 % |
| Identificadores inventados | 2,8 % | 0,1 % |
| Tipos de tarea nunca vistos en entrenamiento | 49,0 % | 65,7 % |

Con enmascarado real en el bucle (detector propio, respuesta restaurada y comparada con los valores originales):

| Entrada | Tareas comparadas | Enmascarado perfecto | Detector real |
|---|---|---|---|
| Tareas estándar held-out | 393 | 92,9 % | 80,7 % |
| Mismas tareas como transcripciones de voz | 393 | 92,6 % | 85,2 % |
| Hindi, hinglish, español, francés, alemán | 200 | 99,5 % | 90,5 % |

Estas ejecuciones no incluyen tareas de cálculo. La card corrige cifras anteriores (94,0 %, 93,7 %, 99,6 %) porque contabilizaban como éxito una solicitud de cálculo correcta aunque el usuario aún no tuviera la respuesta.

## Requisitos de hardware
- VRAM estimada: alrededor de 3,5 GB en fp16 para los 1,72B parámetros; aproximadamente 1,2-1,5 GB con cuantización Q5_K_M (el archivo citado en la card).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para cuantización Q5_K_M; RTX 3060, RTX 4060, RTX 4090 para fp16 sin problemas; A100 y H100 sobredimensionadas para este tamaño, útiles solo en despliegues de alta concurrencia.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 4 GB o más en cuantización, y con 4-6 GB en fp16.
- Opciones de despliegue: transformers (código de ejemplo en la card), llama.cpp/Ollama mediante GGUF Q5_K_M, TGI (tag `text-generation-inference`), vLLM para servir por API compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LetsVoice-Privacy-1.7B | 1,72B | no disponible | Finetune para texto enmascarado y PII | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos pequeños de privacidad (p. ej. clasificadores PII) | variable | no disponible | Detección/anonimización, no generación | variable | no disponible |

La comparación directa más relevante es con su modelo base: LetsVoice-Privacy-1.7B mejora en 33,1 puntos el éxito de tarea sobre texto enmascarado y multiplica por casi 35 la reducción de identificadores inventados (0,1 % frente a 2,8 %). Frente a clasificadores PII tradicionales, la diferencia es funcional: aquellos detectan y enmascaran, este genera sobre el resultado enmascarado.

## Limitaciones y advertencias
- El modelo no protege nada por sí mismo: el enmascarado debe implementarse en la aplicación cliente antes de la inferencia. Es divulgación selectiva, no cifrado, y no garantiza privacidad.
- En preguntas del tipo "¿cuál es más barato?", el modelo devuelve el valor calculado pero no resuelve la asociación con el nombre; esa correspondencia debe hacerla la aplicación.
- Los datos de entrenamiento y prueba son sintéticos o escritos por el mismo equipo; no se usaron conversaciones reales. El rendimiento en tráfico real puede diferir.
- El conjunto estándar comparte estilo con los datos de entrenamiento, y los conjuntos escritos a mano son pequeños (24 y 27 casos).
- La puntuación multilingüe (89,6 %) está favorecida por plantillas de entrenamiento; en habla libre cabe esperar un rendimiento inferior.
- Los resultados con detector real de PII caen a 80,7 %-90,5 %, por lo que los errores del detector afectan directamente al resultado final.
- Riesgo de alucinación inherente a modelos de 1,7B; la card no documenta evaluaciones de sesgo.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de casos con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B y de la plataforma LetsVoice.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LetsVoice: https://www.letsvoice.biz
- Alpha AI: https://www.alphaai.biz
- Imagen de portada: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B/resolve/main/cover.png
