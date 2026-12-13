# giribalaji/extract-challenge-4b

## Resumen

extract-challenge-4b es un ajuste fino de Qwen/Qwen3.5-4B orientado a la extraccion estructurada de datos a partir de texto: correos electronicos, facturas, extractos bancarios y transcripciones de llamadas. Lo desarrolla el usuario giribalaji y sigue el formato de peticion del proyecto SOB (interfaze-ai), en el que se entrega un contexto, una pregunta y un esquema JSON, y el modelo devuelve un objeto JSON que lo cumple. El modelo escribe primero unas lineas de trabajo (sumas, recuentos, diferencias de fechas) dentro de su bloque de razonamiento y despues emite el JSON.

Tecnicamente es un transformer multimodal de la familia Qwen3.5 con 4.539.265.536 parametros totales (4,21 mil millones en el modulo de lenguaje y 0,33 mil millones en el modulo de vision, sin cambios respecto al modelo base). Los adaptadores LoRA ya estan fusionados en los pesos, de modo que se carga como un checkpoint Qwen3.5 estandar sin codigo adicional. Los pesos estan en bf16 y el repositorio ocupa 9,1 GB.

Su relevancia es practica: demuestra que un ajuste fino pequeno (LoRA de rango 16 sobre 8.596 ejemplos) puede mejorar de forma notable la precision de extraccion frente al modelo base, sobre todo en correos (98,0 % frente a 70,6 % de valor correcto) y en documentos financieros (76,6 % frente a 50,9 %). La licencia Apache-2.0 y la compatibilidad con vLLM lo hacen desplegable sin friccion, aunque su cobertura de tipos de documento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (modulo de lenguaje mas modulo de vision), con adaptadores LoRA fusionados |
| Parametros totales | 4.539.265.536 (4,21 mil millones de lenguaje y 0,33 mil millones de vision) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el registro de practica mas largo medido ronda los 28.000 tokens) |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint Qwen3.5 estandar, sin necesidad de cargar adaptadores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un modulo de lenguaje de 4,21 mil millones de parametros y un modulo de vision de 0,33 mil millones. El ajuste se realizo con LoRA de rango 16, con la perdida calculada unicamente sobre la respuesta, una sola pasada sobre 8.596 ejemplos y una tasa de aprendizaje de 1e-4. Posteriormente el adaptador se fusiono en los pesos, por lo que el resultado es un checkpoint normal que no requiere codigo personalizado ni carga de adaptadores. La plantilla de chat (`chat_template.jinja`) es la original de Qwen, de modo que el modo de razonamiento queda activado por defecto salvo que la peticion lo desactive.

Los datos de entrenamiento son 8.000 registros sinteticos generados por codigo, de forma que cada suma, recuento y fecha es exacta: hilos de pedidos por correo (26 %), facturas con GST (29 %), extractos bancarios (20 %), llamadas de pedido (13 %) y llamadas de soporte (12 %). Cada registro lleva su propio esquema. Se anaden 600 ejemplos del fichero de entrenamiento de SOB. No se uso ningun documento real ni ningun registro del conjunto de practica. El punto de partida fue la media de pesos de dos ajustes LoRA previos sobre los splits de entrenamiento y validacion de SOB; el primero de ellos es giribalaji/qwen3.5-4b-sob-json. La mitad de los ejemplos sinteticos se entreno con razonamiento desactivado (la respuesta es directamente el JSON) y la otra mitad con razonamiento activado (trabajo y despues el JSON), de modo que un mismo modelo cubre ambos estilos de respuesta.

## Capacidades

- Extraccion guiada por esquema: recibe contexto, pregunta y esquema JSON, y devuelve un objeto JSON que lo cumple.
- Razonamiento intermedio acotado: escribe unas lineas de trabajo (sumas, recuentos, diferencias de fechas) dentro de su bloque de razonamiento antes de cerrar y emitir el JSON.
- Doble modo de respuesta: con razonamiento activado (por defecto) devuelve trabajo mas JSON; con `chat_template_kwargs: {"enable_thinking": false}` devuelve solo el JSON.
- Cumplimiento de formato: tasa de exito JSON del 100 % en correos y documentos y del 86,7 % en llamadas y reuniones; recall de rutas del 100 %, 100 % y 79,8 % respectivamente.
- Seguridad de tipos: 92,3 % en correos, 92,7 % en documentos y 86,2 % en llamadas y reuniones.
- Procesamiento de texto de documentos: facturas, extractos bancarios, correos y transcripciones de llamadas y reuniones, siempre como texto de OCR o transcripcion.
- Compatibilidad con vLLM y con la API estandar de chat completions; etiquetas `endpoints_compatible` en el repositorio.
- Capacidad multilingue: solo ingles declarado.
- Vision: el modulo de vision existe en los pesos, pero no se entreno ni se probo con entrada de imagen.

## Casos de uso

- Extraccion de datos de facturas en un flujo de cuentas por pagar: se envia el texto OCR de la factura, una pregunta sobre los campos necesarios y el esquema JSON; el modelo devuelve importes, fechas, numero de factura e impuestos. Precision de valor del 92,2 % en facturas del conjunto de practica.
- Procesamiento de correos de pedidos: con hilos de correo como contexto, extrae lineas de pedido, cantidades y direcciones de envio. Es el tipo de documento con mejor rendimiento (98,0 % de precision de valor), adecuado para automatizar la entrada de pedidos.
- Conciliacion de extractos bancarios: extrae movimientos y saldos de extractos en texto. Util para preprocesar transacciones, con la advertencia de que las sumas sobre muchas filas suelen fallar (61,0 % de precision de valor).
- Analisis de llamadas de pedido: a partir de la transcripcion, extrae productos, cantidades y datos del cliente (85,3 % de precision de valor en llamadas telefonicas).
- Enriquecimiento de datos en pipelines ETL: al devolver JSON validado contra un esquema, la salida se puede insertar directamente en una base de datos o en un sistema de colas tras extraer el objeto JSON de la respuesta.
- Prototipado rapido de agentes de extraccion: el modelo sirve como componente de extraccion dentro de un agente mayor que orquesta llamadas, valida el JSON y reintenta en caso de fallo de esquema.
- Despliegue en produccion con vLLM: `vllm serve giribalaji/extract-challenge-4b` expone la API de chat completions; con temperatura 0 y 2.048 tokens de salida se obtiene una latencia mediana de 1,5 a 3,6 s por registro en una H200 compartida.

## Benchmarks y rendimiento

Evaluado con `evaluate.py` de SOB sobre los 130 registros del conjunto publico de practica interfaze-ai/system-one-extraction, con vLLM sin flags y sin indicar nada sobre el razonamiento en la peticion. Limite de salida de 2.048 tokens; ninguna respuesta lo alcanzo.

| Precision de valor | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) |
|---|---|---|---|
| Este modelo, llamada simple (trabajo y JSON) | 98,0 % | 76,6 % | 49,2 % |
| Mismos pesos, razonamiento desactivado (solo JSON) | 88,1 % | 65,3 % | 41,2 % |
| Qwen3.5-4B sin ajustar, razonamiento desactivado | 70,6 % | 50,9 % | 38,8 % |

Por tipo de documento, con llamada simple: facturas 92,2 %, extractos bancarios 61,0 %, llamadas telefonicas 85,3 %, reuniones 13,2 %.

Otras metricas con llamada simple (correos, documentos, llamadas y reuniones): tasa de exito JSON 100 %, 100 % y 86,7 %; recall de rutas 100 %, 100 % y 79,8 %; seguridad de tipos 92,3 %, 92,7 % y 86,2 %; respuestas perfectas 83,3 %, 17,1 % y 16,7 %.

Con 130 registros, los intervalos del 95 % son amplios: 96,3 a 99,3 en correos, 72,2 a 80,6 en documentos, 35,2 a 62,2 en llamadas y reuniones.

Sobre los primeros 1.000 registros de texto del split de test de SOB, con razonamiento desactivado, la precision de valor es del 85,9 % y todas las respuestas son un objeto JSON.

Velocidad: mediana por registro con una peticion a la vez de 1,9 s en correos, 3,6 s en documentos y 1,5 s en llamadas y reuniones (medianas de 509, 442 y 265 tokens de salida). Con razonamiento desactivado, los mismos registros tardan unos 0,5 s. Medido con vLLM en una NVIDIA H200 compartida, por lo que son cifras aproximadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para los pesos, mas memoria para el contexto y la cache KV; en la practica conviene reservar 16-24 GB para entradas largas.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones), A100 y H100 para produccion con vLLM; tambien es viable en GPU de consumo con suficiente VRAM.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (por ejemplo RTX 4090 o RTX 3090) en bf16, siempre que la longitud de contexto no sea muy grande. No se documentan cuantizaciones GGUF ni de 4 bits para este checkpoint.
- Opciones de despliegue: vLLM es la via documentada (`vllm serve giribalaji/extract-challenge-4b`); al ser un checkpoint Qwen3.5 estandar con safetensors, tambien es compatible con transformers y con TGI. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: mediana de 1,5 a 3,6 s por registro con una peticion concurrente en H200 compartida; unos 0,5 s con razonamiento desactivado. No se publican cifras de throughput agregado.
- Parametros de generacion recomendados: temperatura 0, 2.048 tokens de salida maximos y respuesta tipica de 250 a 500 tokens. `generation_config.json` fija `do_sample: true` y `top_k: 1`, de modo que sin temperatura explicita se elige el token mas probable en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de valor (practica SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| extract-challenge-4b | 4,54 mil millones | no disponible | 98,0 % correos, 76,6 % documentos, 49,2 % llamadas | Apache-2.0 | Hugging Face, compatible con vLLM |
| Qwen3.5-4B (base sin ajustar) | 4,54 mil millones | no disponible | 70,6 % correos, 50,9 % documentos, 38,8 % llamadas (razonamiento desactivado) | Apache-2.0 | Hugging Face |
| giribalaji/qwen3.5-4b-sob-json | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion directa con el modelo base muestra la ganancia del ajuste: entre 17 y 26 puntos porcentuales en correos y documentos con razonamiento desactivado. El otro ajuste de la misma familia (qwen3.5-4b-sob-json) es el punto de partida del entrenamiento, pero no se publican sus metricas en la informacion disponible.

## Limitaciones y advertencias

- La puntuacion del conjunto de practica es el mejor caso: los datos sinteticos se modelaron sobre el formato de ese conjunto, y no se midieron disenos ni tipos de documento fuera de el.
- La respuesta no es JSON puro salvo que se desactive el razonamiento en la peticion. Un cliente que parsee toda la respuesta como JSON fallara en todos los registros; hay que tomar el texto posterior a la etiqueta de cierre del bloque de razonamiento o el par de llaves mas externo.
- Las reuniones no estan cubiertas: no hubo transcripciones de reuniones en el entrenamiento y la precision de valor en las 15 reuniones de practica es del 13,2 %.
- Las sumas y recuentos sobre muchas filas de extractos bancarios suelen ser incorrectos (por ejemplo, la suma de todos los adeudos UPI o el recuento de filas por encima de un umbral).
- Conjunto de test pequeno: 130 registros, con los intervalos de confianza amplios indicados.
- Solo texto: los documentos y llamadas llegan como texto OCR y transcripciones. La entrada de imagen no se entreno ni se probo, pese a que el modulo de vision este presente en los pesos.
- Las entradas largas no se midieron para este modelo; el registro de practica mas largo ronda los 28.000 tokens.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta medido.
- Riesgo de alucinacion en campos no presentes en el contexto: aunque el formato JSON se cumple, el contenido puede ser incorrecto, especialmente en documentos con muchas filas o en tipos no vistos.
- No se documentan sesgos especificos del ajuste; al heredar los pesos de Qwen3.5-4B, conserva los sesgos del modelo base, no evaluados en esta ficha.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso; conviene revisar los terminos del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/extract-challenge-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ajuste previo de la misma familia: https://huggingface.co/giribalaji/qwen3.5-4b-sob-json
- Conjunto de datos de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Conjunto de datos SOB: https://huggingface.co/datasets/interfaze-ai/sob
