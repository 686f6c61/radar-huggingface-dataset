# ashwinhegde19/qwen3.5-4b-sob-extract-k4

## Resumen

qwen3.5-4b-sob-extract-k4 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario ashwinhegde19, especializado en la extraccion de valores estructurados desde documentos no estructurados (correos electronicos, transcripciones de llamadas, facturas, extractos bancarios y actas de reuniones) hacia JSON que cumple un esquema proporcionado. El modelo resuelve el problema de la extraccion fiable de datos en pipelines documentales, donde la conformidad estricta con un JSON Schema es critica para la integracion aguas abajo.

Con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y una ventana de contexto de 262.144 tokens, el modelo esta pensado para procesar documentos largos en una sola pasada. Se distribuye bajo licencia Apache-2.0, la misma que el modelo base, y esta empaquetado en formato safetensors para su uso con la libreria transformers y su despliegue con vLLM. El autor lo construyo para el Interfaze System One Extraction Challenge, que evalua sobre una variante privada del Structured Output Benchmark (SOB).

La relevancia actual del modelo radica en su enfoque en la decodificacion restringida por esquema (schema-constrained decoding): segun la model card, con `response_format` y un `json_schema` la conformidad con el esquema alcanzo el 100% en sus pruebas internas. Esto lo hace interesante para equipos que necesitan convertir documentos heterogeneos en datos estructurados sin post-procesado fragil. El modelo tiene un volumen de descargas muy bajo (3) y ningun "like", lo que sugiere que es un artefacto reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 por defecto; no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros con soporte de contexto largo (262.144 tokens) y una plantilla de chat que incluye un modo de razonamiento controlable mediante etiquetas think. El ajuste fino se realizo con LoRA en varias etapas que posteriormente se fusionaron en los pesos finales. Las etapas iniciales consistieron en SFT de extraccion estilo SOB y mezclas de adaptadores (adapter soups), seguidas de un entrenamiento en formato de practica con una ronda correctiva.

La etapa final fue un SFT por destilacion de conocimiento sobre documentos sinteticos en formato de practica: el texto de los documentos lo genero un LLM y cada respuesta se calculo mediante codigo y se verifico de forma cruzada. Se mezclaron ademas registros de entrenamiento de SOB, documentos de LiquidAI y transcripciones de reuniones de SOB. El autor indica que ningun documento de evaluacion se uso en el entrenamiento, verificado por identificador y por solapamiento de 12 palabras. La plantilla de chat desactiva el razonamiento (`enable_thinking=false`) por defecto, de modo que las respuestas son JSON directo salvo que se active explicitamente.

## Capacidades

- Extraccion de valores desde documentos a JSON conforme a un esquema proporcionado.
- Generacion de texto conversacional (pipeline `text-generation`).
- Salida estructurada con decodificacion restringida por esquema; segun el autor, 100% de conformidad con `response_format` y `json_schema` en sus pruebas.
- Procesamiento de documentos largos gracias a la ventana de 262.144 tokens.
- Manejo de documentos heterogeneos: correos, transcripciones de llamadas, facturas, extractos bancarios y actas de reuniones.
- Modo de razonamiento controlable mediante etiquetas think (desactivado por defecto).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de la factura y un esquema JSON con campos como numero, fecha, emisor, lineas y total, y devuelve el JSON conforme al esquema. Es adecuado porque la decodificacion restringida garantiza la estructura y los valores copiados del documento son fiables segun el autor.
- Procesamiento de extractos bancarios: convertir transacciones en una lista JSON de movimientos (fecha, concepto, importe, saldo) para su carga en un sistema contable, aprovechando el contexto largo para extractos extensos.
- Analisis de transcripciones de llamadas: extraer entidades y datos de contacto, motivos de llamada y resultados hacia un CRM, usando el formato de practica con el que se entreno el modelo.
- Procesamiento de correos electronicos: extraer pedidos, incidencias o solicitudes de un buzon y volcarlos en un sistema de tickets, con salida JSON validada por esquema.
- Resumen estructurado de actas de reuniones: extraer acuerdos, asistentes y acciones a partir de transcripciones, aprovechando que el autor mezclo transcripciones de reuniones de SOB en el entrenamiento.
- Pipelines de ingestion documental con vLLM: desplegar el modelo con `vllm serve` y usarlo como extractor en lote; la latencia reportada de 0,92 s de mediana y 1,35 s de p90 por registro (una peticion a la vez, BF16) es adecuada para procesamiento por lotes.
- Validacion de documentos en tiempo casi real: con generacion greedy y salida directa en JSON, el modelo puede integrarse en flujos donde se requiere respuesta inmediata y estructura estricta.

## Benchmarks y rendimiento

Resultados internos del autor (decodificacion restringida por esquema, BF16, una RTX PRO 6000):

| Conjunto | Metrica | Resultado |
|---|---|---|
| Conjunto de practica del reto, mitad abierta (66 registros) | Puntuacion global ponderada SOB | 81,2 |
| 310 documentos sinteticos en formato de practica reservados | Puntuacion global | 86,0 |
| Latencia por registro (una peticion a la vez) | Mediana / p90 (segundos) | 0,92 / 1,35 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, mas memoria para KV cache y overhead; en la practica se recomienda al menos 16-24 GB para contexto moderado.
- GPU recomendadas: A100, H100 y RTX PRO 6000 (esta ultima usada por el autor en sus pruebas). Una RTX 4090 (24 GB) deberia poder alojar el modelo en BF16 con contexto limitado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en BF16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 12-16 GB, aunque el autor no documenta cuantizaciones alternativas.
- Opciones de despliegue: vLLM (`vllm serve ashwinhegde19/qwen3.5-4b-sob-extract-k4`), transformers. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 0,92 s y p90 de 1,35 s por registro con una peticion a la vez en una RTX PRO 6000; el throughput en lote no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-sob-extract-k4 | ~4,2 B | 262.144 | Extraccion JSON con esquema | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | 262.144 | Generacion de texto general | Apache-2.0 | Hugging Face |
| Alternativas especializadas en extraccion JSON | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo documentado es el modelo base Qwen/Qwen3.5-4B, del que este fine-tune hereda arquitectura, contexto y licencia, pero al que supera en conformidad con esquemas para extraccion segun las pruebas internas del autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los totales que requieren sumar tres o mas importes suelen ser erroneos (por ejemplo, el valor de un pedido calculado como cantidad x precio sumado sobre 3-8 lineas); los productos individuales casi siempre son correctos.
- Los valores copiados directamente del documento son fiables; los calculados no.
- Riesgo de alucinacion en campos que requieren computo o inferencia, no en la copia literal.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; el entrenamiento se describe en ingles y no se detalla cobertura multilingue.
- La conformidad del 100% con el esquema se obtuvo con decodificacion restringida; sin `response_format` y `json_schema` no se garantiza la misma tasa.
- El modelo se entreno para el formato de prompt especifico de SOB (mensaje de sistema de SOB y mensaje de usuario con `Context:`, `Question:` y el esquema); desviarse de ese formato puede degradar el rendimiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Volumen de adopcion muy bajo (3 descargas, 0 likes) y validacion limitada a conjuntos internos del autor; no hay evaluacion independiente.
- El modo de razonamiento esta desactivado por defecto; activarlo puede cambiar el formato de salida y romper la conformidad con el esquema si no se gestiona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Interfaze System One Extraction Challenge: no disponible
- Structured Output Benchmark (SOB): no disponible
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
