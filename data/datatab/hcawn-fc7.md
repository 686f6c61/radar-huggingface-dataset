# datatab/hcawn-fc7

## Resumen

hCAWN-FC7 es un modelo de lenguaje extremadamente pequeno (5,74 millones de parametros) desarrollado por datatab, disenado especificamente para una unica tarea: convertir una frase en lenguaje natural en una llamada a herramienta (tool call) JSON para una de siete acciones de telefono movil. No es un modelo de proposito general, sino un componente especializado de function calling que prioriza ejecucion local, offline y sin GPU.

El modelo emplea una arquitectura hibrida denominada hCAWN, con seis capas que combinan memoria asociativa recurrente y atencion local, y una ventana de atencion de 4096 bytes. Su vocabulario es byte-level puro (258 simbolos: los 256 bytes UTF-8 mas marcadores de inicio y fin), lo que elimina la necesidad de tokenizador. Con pesos en int8 (6,0 MB) o int4 (3,9 MB) en un formato binario propietario, esta pensado para ejecutarse en una CPU convencional con requisitos de memoria minimos.

Su relevancia reside en el nicho: frente a modelos de miles de millones de parametros que requieren GPU o APIs de pago, hCAWN-FC7 ofrece function calling con un conjunto fijo de herramientas a un coste computacional practicamente nulo y sin enviar datos fuera del dispositivo. La model card reporta un 90,4% de exact match estricto en su conjunto de evaluacion Mobile Actions, aunque con matices importantes sobre que incluye esa cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hCAWN hybrid: 6 capas (4 recurrentes de memoria asociativa + 2 de atencion local), hidden size 128, 4 cabezas, expansion feed-forward x4, ventana de atencion local de 4096 bytes |
| Parametros totales | 5.742.720 (5,74 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Pretraining con secuencias de 1024 bytes; fine-tuning con prompts y respuestas de hasta 2048 bytes; limite practico de 300 caracteres por peticion en el paquete y la demo |
| Tipos de cuantizacion | int8 (6,0 MB) e int4 (3,9 MB), formato binario propietario del motor hCAWN |
| Idiomas soportados | Ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Binario custom (`int8.bin`, `int4.bin`); no cargable con `transformers` |

## Arquitectura y entrenamiento

La arquitectura hCAWN es un hibrido de seis capas que combina cuatro capas recurrentes de memoria asociativa con dos capas de atencion local de ventana 4096 bytes. El tamano oculto es de 128 con 4 cabezas y expansion feed-forward de factor 4. La tabla de embeddings ocupa 33.024 parametros (0,6% del total), de modo que casi toda la capacidad reside en las capas. El vocabulario es byte-level: 256 bytes UTF-8 mas marcadores de inicio y fin, sin tokenizador, y la salida se decodifica byte a byte.

El preentrenamiento consistio en prediccion del siguiente byte sobre una mezcla de texto web en ingles (FinePDFs-Edu, DCLM y FineWeb-Edu), sin datos de function calling. Se uso AdamW con learning rate pico de 5e-4, warmup y decaimiento coseno, con 64 secuencias de 1024 bytes por paso (65.536 bytes). El checkpoint utilizado es el mejor por perdida de validacion, en el paso 241.000 de 300.000 previstos (unos 15.800 millones de bytes vistos), con perdida de validacion en WikiText-103 de 1,068 nats por byte (1,54 bits por byte). El ajuste fino fue supervisado en varias etapas sobre el conjunto Mobile Actions y parafrasis de sus peticiones, con alteraciones aleatorias de la forma de las solicitudes; la ultima etapa ejecuto 6096 pasos (2 epocas sobre 8693 peticiones originales y 16.000 parafraseadas, batch de 8).

## Capacidades

- Generacion de llamadas a herramienta en JSON para un conjunto fijo de siete acciones de telefono: `send_email`, `create_calendar_event`, `create_contact`, `show_map`, `open_wifi_settings`, `turn_on_flashlight` y `turn_off_flashlight`.
- Function calling con argumentos estructurados: extrae valores como destinatario, asunto, cuerpo, titulo, fecha y hora, nombre, telefono o consulta de mapa a partir de la frase del usuario.
- Decodificacion restringida por gramatica: produce siempre JSON valido y solo con herramientas conocidas.
- Anclaje de valores en la consulta (grounding), reglas de fecha y hora, disparadores por palabras clave y una puerta de confianza que puede retener la respuesta.
- Comprension de reformulaciones y parafrasis de peticiones, incluidas variaciones de forma (por ejemplo, eliminacion de comillas).
- Ejecucion offline en CPU, sin red y sin GPU.
- No dispone de modo thinking, vision, audio, razonamiento general ni generacion de texto libre; su alcance es exclusivamente el function calling del conjunto de acciones definido.

## Casos de uso

- Automatizacion de acciones en asistentes moviles: el modelo traduce "It's too dark in here, switch the light on" en `turn_on_flashlight`, lo que permite integrar comandos de voz o texto en una app sin depender de la nube.
- Creacion de eventos de calendario en aplicaciones de productividad: convierte "Add a calendar event Team Sync for next Monday at 2pm" en una llamada `create_calendar_event` con titulo y datetime resueltos, adecuado para apps que necesitan parsing local de lenguaje natural.
- Gestion de contactos y correo en clientes moviles: extrae nombre, telefono y email de una frase y genera `create_contact` o `send_email`, manteniendo los datos del usuario en el dispositivo.
- Busqueda en mapas por lenguaje natural: transforma "Show the Eiffel Tower on the map" en `show_map` con la consulta extraida, util para integrar en apps de navegacion con requisitos de privacidad.
- Despliegue en dispositivos con recursos limitados: con 6,0 MB en int8 y ejecucion en CPU, encaja en entornos embebidos, navegadores o terminales sin acelerador hardware.
- Prototipado y evaluacion de pipelines de function calling: el paquete `hcawn-fc` y el script `verify_fc7.py` permiten reproducir las metricas y comparar capas de gramatica, grounding y puerta de confianza antes de adoptar un modelo mayor.
- Filtrado o enrutamiento previo de intenciones: como clasificador ligero de intencion hacia un conjunto fijo de acciones, puede actuar como primera etapa antes de invocar un modelo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Exact match estricto (int8) | 90,4% | Conjunto Mobile Actions, 961 filas, redaccion original del benchmark, ±2 puntos de ruido; incluye capas de gramatica, grounding, reglas de fecha/hora, palabras clave y puerta de confianza |
| Exact match estricto (int4) | 90,3% | Mismas condiciones que int8 |
| Exact match en peticiones reescritas por GPT-4o-mini | 82,8% | 905 peticiones reescritas; prueba mas natural y dificil |
| Exact match solo modelo + gramatica | 86,5% | Evaluador propio, sin las demas capas |
| Perdida de validacion (WikiText-103) | 1,068 nats/byte (1,54 bits/byte) | Checkpoint de preentrenamiento |

La metrica de exact match exige que el nombre de la herramienta y todos los valores de los argumentos sean correctos. Las cifras del 90,4% y 90,3% se midieron con el paquete publico `hcawn-fc` y son reproducibles mediante `verify_fc7.py`.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- Memoria: los pesos ocupan 6,0 MB (int8) o 3,9 MB (int4); el consumo total de RAM del motor es muy bajo, aunque no se especifica una cifra exacta.
- GPU recomendadas: ninguna; el modelo esta disenado para CPU.
- Compatibilidad con GPU de consumo: no aplica, no necesita GPU.
- Plataformas: el motor local se distribuye para Linux x86-64; en Windows y macOS el paquete funciona como cliente de la demo alojada.
- Despliegue: paquete Python `hcawn-fc` (`pip install hcawn-fc`), CLI `hcawn-fc`, API Python `from hcawn_fc import Local`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa un formato binario propio.
- Latencia y throughput: no se publican cifras concretas; la model card indica que int4 es mas lento en CPU que int8 y que la puerta de confianza lo retiene con mas frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Ejecucion |
|---|---|---|---|---|---|
| hCAWN-FC7 | 5,74 M | 1024-2048 bytes | Function calling fijo (7 acciones), byte-level | CC-BY-4.0 | CPU, offline |
| Modelos de function calling de proposito general (p. ej. familias de 1-8B) | Miles de millones | Miles de tokens | Function calling abierto y generacion general | Variable | GPU o CPU con cuantizacion |
| Clasificadores de intencion ligeros (BERT-small y similares) | Decenas de millones | Cientos de tokens | Clasificacion de intencion | Variable | CPU |

No se dispone de datos publicados de benchmarks comparativos directos con alternativas en la informacion proporcionada; la comparativa anterior es cualitativa. Los modelos de proposito general ofrecen mayor flexibilidad y cobertura de herramientas, mientras que hCAWN-FC7 prioriza tamano, coste y privacidad para un conjunto fijo de acciones.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre siete acciones de telefono predefinidas; no puede anadir herramientas nuevas sin reentrenamiento.
- Solo ingles: no soporta otros idiomas.
- Las cifras del 90,4% y 90,3% incluyen capas externas al modelo (gramatica, grounding, reglas de fecha/hora, palabras clave y puerta de confianza); el modelo y la gramatica solos alcanzan el 86,5%.
- El rendimiento cae al 82,8% con peticiones reescritas por otro LLM, lo que indica sensibilidad a la redaccion de entrada.
- Limite practico de 300 caracteres por peticion en la demo y el paquete, impuesto como medida de seguridad y no como limite del modelo.
- Pesos en formato binario propietario, no cargables con `transformers`; dependencia del motor hCAWN y de su paquete Python.
- El motor local solo se distribuye para Linux x86-64; en Windows y macOS se depende de la demo alojada.
- int4 es mas lento en CPU y la puerta de confianza lo retiene con mas frecuencia que int8.
- Riesgo de alucinacion en los valores de argumentos, mitigado parcialmente por el grounding en la consulta y la decodificacion restringida; no se documentan sesgos especificos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, por lo que la adopcion y el mantenimiento a largo plazo no estan contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/datatab/hcawn-fc7
- Demo: https://cawnai.com
- PyPI: https://pypi.org/project/hcawn-fc/
- GitHub: https://github.com/hCAWNfc/hcawnfc
