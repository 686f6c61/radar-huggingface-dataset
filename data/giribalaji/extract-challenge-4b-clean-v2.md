# giribalaji/extract-challenge-4b-clean-v2

## Resumen

`giribalaji/extract-challenge-4b-clean-v2` es un ajuste fino de Qwen/Qwen3.5-4B orientado a la extracción estructurada de datos a partir de documentos en texto (correos, facturas, extractos bancarios y transcripciones de llamadas). El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un objeto JSON que cumple dicho esquema. Lo desarrolla el usuario giribalaji y se distribuye con licencia Apache-2.0, la misma que el modelo base.

Se trata de un checkpoint transformer denso de 4.539 millones de parámetros (4.210 millones en la parte de lenguaje y 0.330 millones en la parte de visión, heredada del base y no reentrenada), con pesos en bf16 de aproximadamente 9 GB. El adaptador LoRA ya está fusionado en los pesos, por lo que se carga como un checkpoint Qwen3.5 estándar sin código personalizado.

Su relevancia radica en el enfoque: entrenamiento con datos sintéticos generados por código (sumas, recuentos y fechas exactas) para una tarea de extracción con esquema, con soporte de modo thinking para realizar operaciones aritméticas intermedias antes de emitir el JSON. Es la segunda pasada de una serie; la primera, sin los registros de práctica, es `giribalaji/extract-challenge-4b-clean`. No dispone de puntuación independiente en un conjunto reservado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.5), con torre de visión heredada del base |
| Parámetros totales | 4.539.265.536 (4.210 M de lenguaje + 0.330 M de visión) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el registro de práctica más largo es de ~28.000 tokens; límite de entrenamiento de 11.000 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint transformers, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B tal como se publicó, un transformer denso con una torre de visión de 0.330 millones de parámetros que no se entrena ni se prueba en este ajuste. El ajuste se realizó con LoRA de rango 16 sobre las capas lineales del modelo de lenguaje, con pérdida calculada únicamente sobre la respuesta, una pasada de 666 pasos y tasa de aprendizaje de 1e-4; el adaptador se fusionó posteriormente en los pesos.

La primera pasada usó 5.000 registros sintéticos generados por código (facturas con GST 30%, hilos de pedidos por correo 25%, llamadas de pedido y soporte 24%, extractos bancarios 21%, en 12 maquetas distintas, cada registro con su propio esquema). Aproximadamente la mitad de los ejemplos se entrenaron con thinking desactivado (respuesta JSON directa) y la otra mitad con thinking activado (razonamiento breve y luego JSON). La segunda pasada, que corresponde a este modelo, parte de la primera y aplica una pasada adicional con tasa 5e-5 sobre 3.900 registros sintéticos nuevos y 113 de los 130 registros de práctica de `interfaze-ai/system-one-extraction` (los otros 17 superaban el límite de 11.000 tokens). Los registros de práctica se usaron con sus respuestas publicadas y en estilo solo JSON. No se usó ningún registro del Structured Output Benchmark (SOB) en ninguna fase.

## Capacidades

- Extracción guiada por esquema: dado un contexto, una pregunta y un JSON schema, emite un objeto JSON conforme al esquema.
- Razonamiento aritmético intermedio en el bloque de thinking (sumas, recuentos, diferencias de fechas) antes de cerrar el bloque y escribir el JSON.
- Dos estilos de respuesta en un mismo modelo: con thinking activado (trabajo previo y luego JSON) o desactivado (solo el objeto JSON), controlable mediante `chat_template_kwargs`.
- Procesamiento de correos, facturas, extractos bancarios y transcripciones de llamadas en formato texto.
- Integración con vLLM y API de chat completions estándar.
- No entrena ni prueba entrada de imagen: la torre de visión existe pero no se usa en esta tarea.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Extracción de campos de facturas: el modelo recibe el texto OCR de una factura y un esquema con número, fecha, base imponible, IVA y total, y devuelve el JSON con los valores; el modo thinking permite verificar sumas antes de emitir la respuesta.
- Procesamiento de extractos bancarios: dado el texto de un extracto y un esquema de movimientos, extrae cada transacción con fecha, concepto e importe; útil para conciliación contable, aunque los totales agregados sobre muchas filas son propensos a error.
- Enriquecimiento de hilos de pedidos por correo: a partir de conversaciones de correo, extrae número de pedido, artículos, cantidades y estado; encaja con el 25% de correos del conjunto de entrenamiento.
- Análisis de transcripciones de llamadas de soporte: extrae motivo de contacto, resultado, importe y fechas; cobertura limitada a llamadas cortas, ya que las reuniones largas apenas están representadas.
- Automatización de pipelines de ingesta documental: desplegado con vLLM, se integra como servicio de extracción con temperatura 0 y 2.048 tokens de salida, devolviendo JSON validable contra el esquema.
- Generación de datos estructurados para sistemas downstream: conversión de texto libre en registros JSON listos para bases de datos o colas de eventos, con control del modo thinking para minimizar latencia cuando no se requiere cálculo.
- Validación y normalización de fechas e importes: el razonamiento intermedio permite calcular diferencias de fechas o sumas parciales antes de emitir el resultado, reduciendo errores en campos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible. El autor indica que la primera pasada obtuvo 99,0% en correos, 76,3% en facturas y extractos bancarios y 48,3% en llamadas y reuniones (precisión de valor, `evaluate.py` de SOB, 130 registros de práctica, invocación directa), pero este modelo se entrenó adicionalmente sobre esos mismos registros, por lo que una puntuación sobre ellos no sería significativa.

| Conjunto | Primera pasada (referencia) | Este modelo |
|---|---|---|
| Correos | 99,0% | no evaluable (datos en entrenamiento) |
| Facturas y extractos | 76,3% | no evaluable (datos en entrenamiento) |
| Llamadas y reuniones | 48,3% | no evaluable (datos en entrenamiento) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16 para los pesos; en cuantización de 8 bits bajaría a ~5 GB y en 4 bits a ~3 GB (cuantizaciones no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción con vLLM; una RTX 4090 (24 GB) es suficiente para bf16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 12 GB o más en bf16; en 8 bits o 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/extract-challenge-4b-clean-v2`), transformers; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0 y un límite de 2.048 tokens de salida; el modo thinking incrementa la latencia al generar razonamiento antes del JSON.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| extract-challenge-4b-clean-v2 | 4.539 M | no disponible | Extracción con esquema, fine-tune de Qwen3.5-4B | Apache-2.0 | Hugging Face |
| giribalaji/extract-challenge-4b-clean | 4.539 M | no disponible | Primera pasada, sin registros de práctica | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4.539 M | no disponible | Modelo base generalista multimodal | Apache-2.0 | Hugging Face |

La comparación con alternativas de extracción estructurada de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sin puntuación en conjunto reservado: los 113 registros de práctica usados en entrenamiento impiden una evaluación independiente.
- La respuesta no es JSON puro salvo que se desactive el thinking en la petición; hay que extraer el texto tras la etiqueta de cierre de razonamiento o el par de llaves más externo.
- Cobertura muy limitada de reuniones: solo se incluyeron las reuniones cortas del conjunto de práctica.
- Los totales sobre muchas filas de extractos bancarios suelen ser incorrectos (por ejemplo, la suma de todos los adeudos UPI).
- El razonamiento extenso en extractos largos puede agotar el límite de 2.048 tokens de salida antes de emitir el JSON.
- Solo texto: los documentos y llamadas llegan como texto OCR y transcripciones; la entrada de imagen no se entrenó ni se probó.
- Entradas largas no medidas: el registro de práctica más largo es de unos 28.000 tokens.
- Idioma limitado al inglés.
- Riesgo de alucinación en campos no presentes en el contexto, inherente a la tarea de extracción.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/extract-challenge-4b-clean-v2
- Primera pasada: https://huggingface.co/giribalaji/extract-challenge-4b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
