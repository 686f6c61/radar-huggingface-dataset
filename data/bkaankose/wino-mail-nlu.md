# bkaankose/wino-mail-nlu

## Resumen

Wino NLU es un modelo pequeno de lenguaje natural para correo electronico desarrollado por bkaankose, el creador de la aplicacion de correo open source Wino Mail. El modelo resuelve tres tareas concretas sobre texto de correo: extraccion de entidades nombradas (fechas, horas, personas, lugares, importes, codigos), clasificacion de intencion en texto de anadido rapido (quick-add) y extraccion de filtros de busqueda y senales en correos. Su proposito principal es ofrecer acciones utiles de correo en dispositivos de gama baja, ejecutandose en CPU y en local.

El modelo deriva de microsoft/Multilingual-MiniLM-L12-H384, un encoder de 6 capas con 384 unidades ocultas y un vocabulario de 100.000 piezas de palabra, con una longitud de entrada maxima de 256 tokens. Se distribuye en formato ONNX cuantizado a int8 (49,7 MB, mas un tokenizador de 6,8 MB) y soporta 11 idiomas, incluidos el espanol, el ingles, el turco, el aleman, el ruso, el frances, el italiano, el polaco, el ucraniano, el japones y el chino tradicional. Su licencia Apache-2.0 facilita su integracion en productos comerciales.

Su relevancia actual radica en que demuestra un patron de despliegue en el propio dispositivo (on-device) para tareas de procesamiento de correo: un modelo de decenas de megabytes que no necesita GPU ni conexion a internet, lo que encaja con aplicaciones de escritorio y moviles con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer de 6 capas, 384 unidades ocultas, vocabulario de 100.000 piezas de palabra (base: microsoft/Multilingual-MiniLM-L12-H384) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 (formato ONNX cuantizado) |
| Idiomas soportados | en, tr, de, ru, es, fr, it, pl, uk, ja, zh (chino tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime), cuantizado a int8 |

## Arquitectura y entrenamiento

Wino NLU se construye sobre Multilingual-MiniLM-L12-H384 de Microsoft, un encoder transformer de 6 capas y 384 dimensiones de representacion con un vocabulario multilingue de 100.000 piezas de palabra. El modelo original tiene un tamano habitual en el rango de 118 millones de parametros, aunque la model card no explicita el numero exacto de parametros. El modelo se distribuye unicamente como grafo ONNX cuantizado a int8 para su ejecucion con onnxruntime en CPU.

Segun la model card, el entrenamiento combino datos sinteticos con una parte de un buzon de correo privado, y el conjunto de datos de entrenamiento no se publica. No se detalla el numero de tokens de entrenamiento, la composicion exacta del conjunto de datos ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo unicamente marca el texto (etiquetado de spans e intenciones); la normalizacion de expresiones como "aymañana a la 1 PM" a fechas de calendario reales debe implementarla el codigo del usuario.

## Capacidades

- Extraccion de entidades (**NER**) en tres tareas: `quickadd`, `email` y `search`.
- Tipos de spans detectados: `DATE`, `TIME`, `DATE_RANGE`, `TIME_RANGE`, `DURATION`, `RECURRENCE`, `PERSON`, `LOCATION`, `PRIORITY`, `AMOUNT` y `CODE`.
- Clasificacion de intencion en quick-add: `task`, `event`, `reminder` o `none`.
- Deteccion de senales en correos: `attachment_mention`, `commitment`, `deadline`, `meeting_request` y `question`.
- Extraccion de filtros de busqueda en lenguaje natural: remitente, destinatario, asunto, palabra clave, fecha, adjunto, carpeta, no leido, marcado y tamano.
- Soporte multilingue en 11 idiomas.
- Ejecucion en CPU y en local con onnxruntime; no requiere GPU.
- No dispone de generacion de texto libre, razonamiento multi-paso ni tool calling al estilo de los modelos de chat.

## Casos de uso

- Clasificacion de correos entrantes en la bandeja de entrada: el modelo extrae senales como `deadline`, `meeting_request` o `question` en correos subunitarios y permite al cliente de correo priorizar o etiquetar automaticamente los mensajes entrantes.
- Anadido rapido de tareas y eventos desde el correo: transforma el texto libre de un campo de quick-add ("Comida con Anna manana a la 1 PM") en spans `PERSON`, `DATE` y `TIME` mas una intencion, que el cliente traduce a una tarea, evento o recordatorio.
- Busqueda en lenguaje natural en el buzon: convierte consultas como "facturas no leidas de Mehmet" en filtros estructurados (remitente, no leido, palabra clave, adjunto), aprovechando la deteccion de `AMOUNT`, `DATE` y `PERSON`.
- Recordatorios de fechas limite y compromisos: la senal `commitment` y el span `DATE` permiten generar alertas automaticas cuando un correo menciona una fecha de vencimiento o una promesa de accion.
- Deteccion de menciones de adjuntos: la senal `attachment_mention` advierte al usuario cuando el cuerpo del correo cita un archivo adjunto aunque el adjunto no este presente, reduciendo envios olvidados.
- Clientes de correo para dispositivos de gama baja: con 56,5 MB en disco (modelo int8 mas tokenizador) y ejecucion en CPU, el modelo cabe en portatiles antiguos, moviles y entornos embebidos sin GPU.
- Automatizacion de bandejas con scripts o plugins: al exponerse como ONNX, puede invocarse desde Python con onnxruntime para enriquecer correos antes de filtros o reglas de servidor.

## Benchmarks y rendimiento

La model card publica metricas de F1 sobre correo real y sobre datos sinteticos:

**Correo real (564 correos fuera del entrenamiento, etiquetas de referencia automaticas):**

| Entidad | F1 |
|---|---|
| Amounts | 0.977 |
| Times | 0.952 |
| Dates | 0.906 |
| Names | 0.720 |
| Codes | 0.686 |
| Durations | 0.637 |
| Places | 0.308 |

**Prueba sintetica (11 idiomas):**

| Metrica | Rango |
|---|---|
| Spans (F1) | 0.959–0.981 |
| Exactitud de intencion quick-add | 0.929–0.996 |
| Senales de correo (F1) | 0.882–0.972 |

No se han publicado resultados para benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo no esta disenado para tareas generativas o de razonamiento general.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse en CPU con onnxruntime; no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU por defecto). En almacentamiento, 49,7 MB del modelo int8 mas 6,8 MB del tokenizador.
- GPU recomendadas: no aplica; si se usa GPU, no hay configuracion documentada.
- Cabe en GPU consumer y en dispositivos de gama baja: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: onnxruntime (biblioteca nativa declarada), con ejemplo Python incluido en el README (`pip install -r requirements.txt` y `python example.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible. La model card no publica cifras de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| Wino NLU | NER y clasificacion de intencion sobre correo, 11 idiomas | 256 tokens | Apache-2.0 | ONNX int8, 49,7 MB |
| microsoft/Multilingual-MiniLM-L12-H384 | Encoder multilingue general, base de Wino NLU | 512 tokens (en el modelo base original) | MIT | safetensors / PyTorch |
| Modelos NER multilingues tipo XLM-R / mBERT | NER generica multilingue | 512 tokens | MIT / Apache-2.0 (segun modelo) | PyTorch / ONNX |

El modelo base de Microsoft es la referencia directa, pero no incluye cabeceras de clasificacion especificas de correo ni la cuantizacion int8. Los modelos NER genericos multilingues (XLM-R, mBERT) son considerablemente mayores y no estan especializados en las senales de correo (`attachment_mention`, `commitment`, etc.) que aporta Wino NLU. No se dispone de datos comparativos de rendimiento entre Wino NLU y otras alternativas especificas de NLU de correo.

## Limitaciones y advertencias

- Lugares con rendimiento bajo en correo real (F1 0.308); codigos, nombres y duraciones tambien tienen errores significativos.
- No soporta expresiones relativas complejas como "final de mes" o "viernes alternos".
- No soporta chino simplificado; solo chino tradicional (`zh`).
- No detecta spam, phishing ni categorias de correo.
- No genera texto ni resuelve tareas de razonamiento o generacion; solo etiqueta spans e intenciones.
- La salida contiene marcas de texto (offsets y tipo), no fechas normalizadas; el codigo del usuario debe convertir expresiones como "manana" en fechas reales.
- El contexto de 256 tokens obliga a fragmentar correos largos en partes, lo que puede romper entidades que crucen limites de fragmento.
- El conjunto de entrenamiento no es publico (datos sinteticos mas parte de un buzon privado), por lo que la reproducibilidad del entrenamiento es limitada.
- El repositorio tiene 0 descargas y 0 likes, y la model card no incluye informacion sobre sesgos demograficos o linguisticos; conviene validar con datos propios antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` y los avisos de copyright del modelo base (MIT de Microsoft).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bkaankose/wino-mail-nlu
- Aplicacion Wino Mail: https://www.winomail.app
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
