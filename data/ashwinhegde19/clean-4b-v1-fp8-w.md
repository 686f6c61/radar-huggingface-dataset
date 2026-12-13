# ashwinhegde19/clean-4b-v1-fp8-w

## Resumen

Clean-4B V1 FP8 es una copia cuantizada en FP8 del modelo Clean-4B V1, un ajuste fino mediante LoRA de Qwen3.5-4B orientado a la extraccion de informacion estructurada a partir de documentos de negocio. El modelo recibe texto fuente, una pregunta y un esquema JSON, y devuelve un objeto JSON con los campos solicitados. Esta pensado para correos de pedido, facturas GST, extractos bancarios, transcripciones de llamadas y notas de reunion en ingles. Lo publica el usuario ashwinhegde19 bajo licencia Apache 2.0.

La diferencia principal respecto al modelo base no es el entrenamiento, sino el formato de pesos y la plantilla de chat. Las capas lineales se almacenan en FP8 por bloques (`float8_e4m3fn`, una escala por bloque de 128x128), siguiendo el formato de las publicaciones oficiales FP8 de Qwen3.5, mientras que los embeddings, la cabeza de salida, las normas y las convoluciones de atencion lineal se mantienen en BF16. El repositorio pasa de 8,4 GB a 4,8 GB, lo que reduce los requisitos de VRAM para servir el modelo.

La segunda diferencia es una plantilla de chat con una linea anadida que activa un pequeno "libro mayor" de calculo (ledger) en las preguntas sobre importes de pedidos en correos, y dos avisos especificos para transcripciones de reunion y de llamada. Con 4.205.751.296 parametros y una configuracion que soporta hasta 262.144 posiciones, el modelo se posiciona como una herramienta especializada de extraccion, no como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, con capas de atencion lineal), ajuste LoRA sobre Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones segun configuracion; evaluado localmente con limite de 40.000 tokens |
| Tipos de cuantizacion | FP8 por bloques (`float8_e4m3fn`, escala por bloque 128x128) en capas lineales; embeddings, cabeza de salida, normas y convoluciones de atencion lineal en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer con capas de atencion lineal y mecanismos de atencion completa, del que se conservan las dimensiones y el vocabulario. Sobre esa base se aplico un unico pase de LoRA con 3.743 registros: 2.683 documentos de negocio generados con Kimi, 1.020 ejemplos generados localmente y 40 ejemplos de extraccion estructurada de LiquidAI. No se seleccionaron registros del Structured Output Benchmark para el ajuste, lo que evita contaminacion directa con el conjunto de evaluacion publico.

Esta version FP8 se genero a partir de los pesos congelados de V1 (sha256 `d3999b75…`) sin entrenamiento adicional. La unica modificacion funcional es la plantilla de chat: para transcripciones con tres o mas hablantes anade la instruccion de limitar cada lista a 10 entradas distintas y no repetirlas; para transcripciones de dos hablantes indica devolver `null` en los campos de anticipo si la llamada no los menciona. Ademas, en preguntas sobre importes de pedidos en correos, la plantilla muestra un ejemplo resuelto e inicia un bloque de razonamiento en el que el modelo escribe un ledger linea a linea (cantidad, precio unitario, importe de linea, total acumulado) antes de emitir el JSON. El modo de razonamiento (thinking) esta desactivado por defecto.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de documentos en JSON conforme a un esquema proporcionado por el usuario.
- Comprension de documentos de negocio en ingles: correos de pedido, facturas GST, extractos bancarios, transcripciones de llamadas y notas de reunion.
- Salida JSON valida: en la evaluacion local, las 129 salidas de correo en modo texto libre produjeron JSON valido y ninguna alcanzo el limite de tokens.
- Calculo asistido mediante ledger: en preguntas sobre importes de pedidos en correos, el modelo realiza la aritmetica de linea y el total acumulado dentro de la misma generacion.
- Salida estructurada compatible con `response_format` de tipo `json_schema` en la API compatible con OpenAI de vLLM.
- Soporte de conversacion multi-turno mediante plantilla de chat.
- No dispone de vision ni audio: los escaneos y grabaciones deben convertirse a texto antes de la inferencia.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Extraccion de pedidos desde correos: se envia el cuerpo del correo, una pregunta sobre referencia y cantidad, y un esquema JSON; el modelo devuelve los campos y, en preguntas de importe, escribe el ledger de calculo antes de la respuesta. Es adecuado porque el ajuste se hizo especificamente sobre correos de pedido en ingles.
- Procesamiento de facturas GST: dado el texto de la factura y un esquema con campos fiscales, el modelo extrae los valores solicitados. Requiere validacion posterior porque la aritmetica de impuestos no es fiable.
- Normalizacion de extractos bancarios: se puede pedir la extraccion de movimientos y totales filtrados con un esquema fijo; el modelo es util para la parte de extraccion, pero los sumatorios deben recalcularse de forma independiente.
- Analisis de transcripciones de llamadas: con la plantilla adaptada a dos hablantes, extrae campos de la conversacion y devuelve `null` en anticipos no mencionados, lo que evita ceros espurios en los datos.
- Resumen estructurado de reuniones: con tres o mas hablantes, la plantilla limita las listas a 10 entradas y evita repeticiones; util para actas con acciones y decisiones en formato JSON.
- Pipeline de ingesta documental con vLLM: el modelo se sirve con `vllm serve` y se consume mediante la API compatible con OpenAI, integrable en flujos de automatizacion que necesiten salida JSON validada contra esquema.
- Enriquecimiento de datos en lote: al ocupar 4,8 GB en FP8, permite procesar grandes volumenes de documentos en una sola GPU con contexto de hasta 40.000 tokens en las pruebas realizadas.

## Benchmarks y rendimiento

Evaluacion local con vLLM 0.34.0 en una RTX PRO 6000, decodificacion greedy, limite de contexto de 40.000 tokens, hasta 2.048 tokens de salida y el prompt publico SOB. Se comparan dos modos de decodificacion.

| Modo | Plantilla | Correos practice (30), VA documento | Correos Kimi (99), VA documento | Practice 130 global (mezcla) | Kimi 310 global |
|---|---|---:|---:|---:|---:|
| Texto libre, JSON extraido del primer `{` al ultimo `}` | clean-4b-v1-fp8 | 87,8% | 90,1% | 72,65 | 84,42 |
| Texto libre, JSON extraido del primer `{` al ultimo `}` | este modelo | 95,3% | 93,4% | 75,13 | 86,22 |
| Decodificacion restringida por esquema | clean-4b-v1-fp8 | 87,8% | 89,9% | 74,66 | 84,52 |
| Decodificacion restringida por esquema | este modelo | 86,8% | 89,9% | 74,59 | 84,50 |

En modo texto libre, el ledger corrigio 22 de 27 totales de pedido erroneos en practice y 39 de 72 en el conjunto de retencion Kimi. Los correos enrutados tardaron aproximadamente 1,3 s frente a 0,85 s. Con decodificacion restringida por esquema el modelo no puede escribir el ledger y los resultados son practicamente identicos a clean-4b-v1-fp8. Son mediciones locales sobre conjuntos examinados repetidamente, no una puntuacion de competicion privada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,8 GB en FP8, por lo que la inferencia requiere aproximadamente 6-8 GB de VRAM incluyendo overhead de ejecucion y cache KV; con contexto largo la cache crece de forma proporcional.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluacion local), A100, H100 y GPU consumer con al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 4090, RTX 4080 o RTX 3090, siempre que se limite el contexto y el tamano de lote.
- Despliegue: vLLM 0.34.0 es el entorno documentado y recomendado (`vllm serve ashwinhegde19/clean-4b-v1-fp8-w`); al ser un modelo de transformers con safetensors, tambien puede cargarse con la libreria transformers. No se documentan opciones GGUF ni Ollama.
- Latencia y throughput: en la evaluacion, los correos enrutados con ledger tardaron unos 1,3 s y el resto unos 0,85 s en una RTX PRO 6000 con decodificacion greedy. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| clean-4b-v1-fp8-w (este modelo) | 4,2 B | 262.144 posiciones en configuracion; 40.000 en evaluacion | Apache 2.0 | safetensors FP8 | Plantilla con ledger para importes de pedidos |
| clean-4b-v1-fp8 | 4,2 B | 262.144 posiciones en configuracion | Apache 2.0 | safetensors FP8 | Mismos pesos, plantilla sin ledger |
| clean-4b-v1 | 4,2 B | 262.144 posiciones en configuracion | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, 8,4 GB |
| Qwen3.5-4B | aproximadamente 4 B | no disponible en la informacion | Apache 2.0 | safetensors | Modelo base original del ajuste LoRA |

## Limitaciones y advertencias

- Aritmetica multilinea poco fiable: totales de pedido, sumas filtradas de extractos bancarios, recuentos y descuentos calculados suelen ser incorrectos; deben recalcularse de forma independiente.
- El ledger solo se activa en preguntas sobre importes de pedidos en hilos de correo; otra aritmetica (sumas bancarias, descuentos, impuestos) sigue siendo poco fiable.
- Reuniones largas: pueden aparecer entradas repetidas, errores de atribucion de hablante y JSON truncado; conviene comprobar la completitud de las listas, el motivo de finalizacion y la validez del esquema.
- Las dos pistas de plantilla dependen de etiquetas de hablante con el formato `] SPEAKER_02:`; transcripciones con otro formato reciben el prompt sin modificar.
- Un JSON valido puede contener valores incorrectos; se requiere revision humana en decisiones financieras u operativas.
- La configuracion admite 262.144 posiciones, pero los resultados publicados no demuestran precision ni latencia a esa longitud.
- Idioma limitado al ingles; no hay soporte declarado de vision ni audio, por lo que los escaneos y grabaciones deben transcribirse antes.
- Licencia Apache 2.0, derivada de Qwen3.5-4B bajo la misma licencia; no se documentan restricciones adicionales de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8-w
- Modelo base Clean-4B V1: https://huggingface.co/ashwinhegde19/clean-4b-v1
- Version FP8 sin plantilla modificada: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8
- Licencia Apache 2.0: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8-w/blob/main/LICENSE
