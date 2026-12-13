# ashwinhegde19/qwen3.5-4b-sob-extract-k4-fp8

## Resumen

Qwen3.5-4B SOB Extract K4 FP8 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario ashwinhegde19 en Hugging Face. Su proposito es convertir documentos de negocio (correos de pedido, llamadas de dos interlocutores, facturas y extractos bancarios) en JSON estructurado conforme a un esquema JSON Schema que se le suministra en la peticion. El autor lo distribuye como una copia en FP8 por bloques de su modelo K4, pensada para servirse directamente con `vllm serve`.

El modelo resuelve un problema muy concreto: la extraccion de informacion fiable desde texto no estructurado hacia un formato consumible por pipelines. Segun la model card, K4 se entreno en varias etapas supervisadas, empezando por el split de entrenamiento del Structured Output Benchmark (SOB) y continuando con documentos de negocio sinteticos y escritos por Kimi. Por tanto, es un modelo entrenado sobre SOB, no un modelo generalista.

Con 4.205.751.296 parametros y un repositorio de 4,9 GB, se posiciona en la gama de modelos pequenos desplegables en una sola GPU. Su interes actual radica en que combina un formato de pesos de baja precision (FP8) con una plantilla de chat especifica que fuerza al modelo a escribir un pequeno libro de calculo antes de emitir el JSON, lo que mejora la exactitud de los importes en correos y llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques (block-wise FP8); el modelo base admite otras cuantizaciones, no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con 4.205 millones de parametros. La version publicada es una conversion a FP8 por bloques de los pesos originales de K4, lo que reduce el espacio en disco y la memoria de inferencia a costa de una posible perdida minima de precision. El repositorio incluye un fichero `SHA256SUMS` que cubre los ficheros del mismo.

El entrenamiento de K4 se realizo en varias etapas supervisadas. Las primeras etapas usaron el split de entrenamiento del Structured Output Benchmark (SOB); las posteriores emplearon documentos de negocio sinteticos y documentos escritos por Kimi. No se detalla el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion destacable no esta en la arquitectura sino en la plantilla de chat: para correos de pedido y llamadas de dos interlocutores cuyo esquema pide un valor de pedido, total o importe de anticipo, la plantilla inserta un ejemplo resuelto inventado y abre un bloque de razonamiento (etiquetas think) para que el modelo escriba un libro de calculo (`quantity=… unit_price=… line_amount=… running_total=…`, mas una linea `advance=…` en llamadas) antes de la respuesta JSON. En llamadas anade ademas una instruccion para devolver null en lugar de 0 cuando el anticipo no se menciona. El resto de peticiones se renderizan igual que con la plantilla original de K4.

## Capacidades

- Generacion de JSON estructurado a partir de un JSON Schema suministrado en la peticion.
- Extraccion de informacion de correos de pedido, llamadas de dos interlocutores, facturas y extractos bancarios.
- Calculo aritmetico interno en una sola generacion (cantidad por precio unitario, importe de linea, total acumulado, anticipo).
- Modo de texto libre con extraccion del JSON entre la primera `{` y la ultima `}`.
- Razonamiento previo mediante etiquetas think en los casos cubiertos por la plantilla de chat.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue con vLLM.
- No consta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de pedidos desde correo electronico: el modelo recibe el cuerpo del correo y un esquema con los campos de pedido, y devuelve JSON con cantidades, precios unitarios e importes. La plantilla de chat activa el libro de calculo para que los importes se calculen en la misma generacion.
- Procesamiento de llamadas comerciales de dos interlocutores: transcripcion mas esquema, con devolucion de null cuando no se menciona anticipo, lo que evita ceros espurios en el CRM.
- Digitalizacion de facturas: extraccion de lineas, descuentos e importes a un esquema contable, con validacion posterior obligatoria por la limitacion conocida en descuentos.
- Enriquecimiento de pipelines de datos: su salida JSON validada contra esquema permite insertar directamente en bases de datos o colas de mensajes sin parseo adicional.
- Automatizacion de back office financiero: lectura de extractos bancarios para sumas y recuentos, con la advertencia de que estas operaciones siguen siendo poco fiables y requieren validacion.
- Servicio de extraccion de baja latencia: con vLLM y pesos FP8, el autor reporta un tiempo medio de 1,27 s por documento en su comprobacion local, adecuado para procesamiento por lotes o APIs internas.
- Prototipado rapido de esquemas: al aceptar el JSON Schema en la peticion, permite iterar el contrato de datos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta unicamente mediciones locales en modo de texto libre, sobre correos y llamadas, comparando K4 con estos pesos FP8:

| Metrica | K4 | FP8 (este modelo) |
|---|---|---|
| Correos de practica, exactitud del valor del documento | 88,8 % | 95,0 % |
| Correos sinteticos reservados, exactitud del valor del documento | 89,5 % | 94,1 % |
| Llamadas reservadas, exactitud | 87,8 % | 94,5 % |
| Llamadas de practica, exactitud | 77,7 % | 78,2 % |
| Salidas con JSON valido (238 salidas) | no disponible | 100 % |
| Salidas que alcanzan el limite de 2.048 tokens | no disponible | 0 |
| Tiempo medio por documento | 0,53 s | 1,27 s |

El autor advierte que son mediciones locales y no una puntuacion de competicion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB solo para pesos en FP8; con cache KV y overhead de runtime, el consumo real sera mayor y depende de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo (H100, H200, L40S, Ada Lovelace en adelante) para aprovechar el formato; en GPUs sin FP8 nativo el rendimiento sera inferior.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM, como RTX 4060 Ti 16 GB, RTX 4070 en adelante o RTX 4090, siempre que el runtime soporte FP8.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve ashwinhegde19/qwen3.5-4b-sob-extract-k4-fp8`); tambien es compatible con transformers. No se confirma soporte de llama.cpp, Ollama ni TGI para estos pesos FP8.
- Latencia y throughput: el autor reporta 1,27 s de media por documento en su comprobacion local; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B SOB Extract K4 FP8 | 4,2 B | no disponible | Apache 2.0 | Extraccion a JSON con esquema |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible en la informacion | Modelo generalista |
| K4 (version original del autor) | 4,2 B | no disponible | no disponible en la informacion | Mismo ajuste en precision original |

No se dispone de datos de benchmarks comparativos con otras alternativas de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- Sumas y recuentos de extractos bancarios, descuentos de facturas y transcripciones largas de reuniones siguen siendo poco fiables; el autor recomienda validar los valores antes de usarlos en decisiones financieras u operativas.
- Riesgo de alucinacion en campos no presentes en el documento; la plantilla mitiga parcialmente el caso del anticipo ausente devolviendo null.
- Solo soporta ingles.
- La plantilla de chat modifica el comportamiento solo en correos de pedido y llamadas de dos interlocutores; el resto de peticiones usan la plantilla original.
- El ejemplo resuelto que inserta la plantilla es inventado; puede inducir sesgos hacia el formato o los valores del ejemplo en documentos ambiguos.
- No consta soporte de tool calling ni de agentes.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias del autor sobre exactitud en produccion.
- Las metricas publicadas son mediciones locales del autor, no una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-k4-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
