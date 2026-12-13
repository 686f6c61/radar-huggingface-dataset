# giribalaji/extract-challenge-4b-clean

## Resumen

Extract-challenge-4b-clean es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por el usuario giribalaji para extracción estructurada de datos a partir de texto. El modelo recibe un contexto (correo electrónico, factura, extracto bancario o transcripción de llamada), una pregunta y un esquema JSON, y devuelve un objeto JSON que cumple dicho esquema. Su interés radica en que combina un modo de razonamiento interno (bloque think) con la generación de JSON estricto, lo que permite resolver operaciones aritméticas y de fechas antes de emitir la respuesta final.

El modelo conserva la arquitectura completa de Qwen3.5-4B: 4.539 millones de parámetros totales, de los cuales 4.210 millones corresponden al modelo de lenguaje y 330 millones a la torre de visión, aunque esta última no se ha entrenado ni evaluado. Los pesos están en bf16 (unos 9 GB) e incluyen el adaptador LoRA ya fusionado, por lo que se puede servir con `vllm serve` sin código personalizado.

La relevancia actual del modelo está en su enfoque de entrenamiento: 5.000 registros sintéticos generados por código, sin usar ningún dato real ni el conjunto de práctica del Structured Output Benchmark (SOB). Los resultados publicados sobre ese conjunto de práctica muestran una mejora sustancial frente al modelo base en correos (99,0% frente a 70,6% de precisión de valores), aunque con un rendimiento mucho más discreto en reuniones (12,3%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con torre de visión; ajuste fino LoRA fusionado |
| Parámetros totales | 4.539.265.536 (4,21B lenguaje + 0,33B visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el registro más largo del conjunto de práctica ronda los 28.000 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint estándar de Qwen3.5, adaptador LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B tal y como se publicó. La arquitectura es un transformer denso con una torre de visión de 0,33B parámetros que se mantiene intacta pero no se ha entrenado ni evaluado; el ajuste se aplicó exclusivamente al modelo de lenguaje. El método de entrenamiento fue LoRA con rango 16 sobre las capas lineales del modelo de lenguaje, con la pérdida calculada únicamente sobre la respuesta, una sola pasada de 666 pasos y una tasa de aprendizaje de 1e-4. El adaptador resultante se fusionó en los pesos, de modo que el checkpoint final no requiere cargar adaptadores.

Los datos de entrenamiento son 5.000 registros sintéticos generados por código, lo que garantiza que todas las sumas, recuentos y diferencias de fechas sean exactos. La composición es: facturas con GST (30%), hilos de pedidos por correo (25%), llamadas de pedido y soporte (24%) y extractos bancarios (21%), distribuidos en 12 plantillas de diseño, y cada registro tiene su propio esquema. Aproximadamente la mitad de los ejemplos se entrenaron con el modo de razonamiento desactivado (la respuesta es directamente el objeto JSON) y la otra mitad con razonamiento activado (unas líneas de trabajo y después el JSON). No se utilizó ningún registro del SOB ni documento real en ninguna fase.

## Capacidades

- Extracción guiada por esquema: recibe contexto, pregunta y esquema JSON, y emite un objeto JSON que lo cumple.
- Razonamiento aritmético y de fechas dentro del bloque think: sumas, recuentos y diferencias de fechas antes de responder.
- Doble modo de respuesta: con razonamiento (trabajo y luego JSON) o sin razonamiento (solo JSON), seleccionable mediante `chat_template_kwargs` con `enable_thinking`.
- Cumplimiento estricto de formato: tasa de paso JSON del 100% en correos y documentos, y del 86,7% en llamadas y reuniones según los resultados publicados.
- Procesamiento de texto de documentos y transcripciones: correos, facturas, extractos bancarios y llamadas.
- Compatible con la API de chat completions estándar y con despliegue en vLLM.
- No soporta tool calling ni function calling de forma explícita en la información disponible.
- No soporta agentes multi-paso ni capacidades de audio.
- Capacidad multilingüe limitada al inglés.
- La entrada de imagen no se entrenó ni se probó, pese a conservar la torre de visión.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto OCR de una factura y un esquema con campos como número, fecha, base imponible, IVA y total, y devuelve el JSON. Es adecuado porque el 91,2% de los valores de facturas del conjunto de práctica fueron correctos y el formato JSON se cumplió en el 100% de los casos.
- Procesamiento de hilos de pedido por correo: con una ventana de contexto amplia (el registro más largo del conjunto de práctica ronda los 28.000 tokens) puede manejar conversaciones multi-mensaje y extraer referencias de pedido, direcciones y líneas de producto con un 99,0% de precisión de valores.
- Automatización de soporte telefónico: a partir de transcripciones de llamadas, extrae motivos de contacto, identificadores de cliente y acciones acordadas, con un 84,2% de precisión en llamadas.
- Conciliación de extractos bancarios: extrae movimientos individuales y campos como fecha, importe y concepto; conviene validar los totales agregados porque solo el 39% de los valores calculados sobre extractos resultaron correctos.
- Enriquecimiento de datos en pipelines ETL: al devolver JSON validable contra un esquema, se puede integrar en flujos que alimenten bases de datos o sistemas de gestión documental, con temperatura 0 y 2.048 tokens de salida.
- Prototipado rápido de extracción: al ser un checkpoint estándar servible con `vllm serve` y licencia Apache-2.0, permite montar un servicio de extracción sin entrenamiento adicional para dominios cubiertos por sus 12 plantillas.
- Generación de datos estructurados para pruebas: su modo sin razonamiento produce JSON directo, útil para generar fixtures o respuestas simuladas en entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de práctica público `interfaze-ai/system-one-extraction` (130 registros), servido con `vllm serve` sin flags y sin indicaciones sobre razonamiento en la petición, con límite de salida de 2.048 tokens:

| Precisión de valores | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) |
|---|---|---|---|
| Este modelo (razonamiento y luego JSON) | 99,0% | 76,3% | 48,3% |
| Qwen3.5-4B sin ajuste, sin razonamiento | 70,6% | 50,9% | 38,8% |

Desglose por tipo de documento: facturas 91,2%, extractos bancarios 61,4%, llamadas telefónicas 84,2%, reuniones 12,3%.

Otras métricas (correos, documentos, llamadas y reuniones): tasa de paso JSON 100%, 100% y 86,7%; respuestas perfectas 90,0%, 18,6% y 16,7%. Dos de las 30 respuestas de llamadas y reuniones no fueron objetos JSON. Los intervalos de confianza al 95% son amplios dado el tamaño de 130 registros: 97,7–100,0 en correos, 71,9–80,2 en documentos y 33,8–62,0 en llamadas y reuniones.

Rendimiento: tiempo mediano por registro con una petición a la vez en una NVIDIA H200 compartida con otros servidores: 1,9 s en correos, 3,5 s en documentos y 1,5 s en llamadas y reuniones. Longitud media de salida: 532 tokens en correos, 734 en documentos y 306 en llamadas y reuniones; la respuesta más larga fue de 1.743 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9 GB solo para los pesos, más overhead de KV cache y activaciones; con contexto largo (hasta ~28.000 tokens) el consumo de KV cache crece de forma significativa.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones del autor), A100 o H100 para producción con contexto largo; una RTX 4090 (24 GB) puede alojar los pesos en bf16 pero el contexto largo y el throughput concurrente quedan limitados.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16–24 GB de VRAM para contextos moderados; para contextos cercanos a 28.000 tokens se recomienda 24 GB o más.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/extract-challenge-4b-clean`) es la vía documentada; al ser un checkpoint estándar de Qwen3.5 con safetensors, también es compatible con transformers y, previsiblemente, con llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio).
- Latencia y throughput: mediana de 1,9–3,5 s por registro en H200 con una petición concurrente; no se han publicado datos de throughput con lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de valores (práctica SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giribalaji/extract-challenge-4b-clean | 4,54B | No disponible (~28k en práctica) | 99,0% correos / 76,3% documentos / 48,3% llamadas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base, sin ajuste) | 4,54B | No disponible | 70,6% correos / 50,9% documentos / 38,8% llamadas (sin razonamiento) | Apache-2.0 | Hugging Face |
| Alternativas de extracción estructurada de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es la única disponible con datos publicados; no se han encontrado en la información proporcionada otros ajustes finos comparables de extracción con esquema sobre Qwen3.5-4B.

## Limitaciones y advertencias

- La puntuación sobre el conjunto de práctica representa el mejor caso: los datos sintéticos se modelaron sobre el formato de ese conjunto, y no se midieron diseños ni tipos de documento fuera de él.
- La respuesta no es JSON limpio salvo que se desactive el razonamiento en la petición; hay que extraer el texto tras la etiqueta de cierre think o el par de llaves más externo.
- Las reuniones no están cubiertas: no había transcripciones de reuniones en los datos de entrenamiento y la precisión en ese tipo es del 12,3%.
- Los totales sobre muchas filas de extractos bancarios suelen ser incorrectos (por ejemplo, la suma de todos los adeudos UPI): solo el 39% de los valores calculados sobre extractos son correctos.
- Razonamientos largos en extractos bancarios pueden agotar el límite de 2.048 tokens de salida antes de emitir el JSON.
- El conjunto de evaluación es pequeño (130 registros), con intervalos de confianza amplios.
- El modelo es solo texto: los documentos y llamadas llegan como texto OCR y transcripciones; la entrada de imagen no se entrenó ni se probó.
- No se midieron entradas largas más allá de los ~28.000 tokens del registro más largo del conjunto de práctica.
- Solo soporta inglés, lo que limita su uso en documentos en castellano sin un ajuste adicional.
- Riesgo de alucinación inherente a los modelos generativos: los valores extraídos deben validarse contra el esquema y, en producción, contra reglas de negocio.
- No se han documentado sesgos específicos más allá de los heredados del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/extract-challenge-4b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de práctica del Structured Output Benchmark: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
