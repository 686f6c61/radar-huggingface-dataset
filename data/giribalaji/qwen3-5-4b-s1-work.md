# giribalaji/qwen3.5-4b-s1-work

## Resumen

Qwen3.5-4B S1 Work es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por el usuario giribalaji y publicado bajo licencia Apache-2.0. El modelo está entrenado para extracción estructurada guiada por esquema (schema-guided extraction) a partir de texto: recibe un contexto, una pregunta y un esquema JSON, y devuelve un objeto JSON con los campos extraídos. Su especialización principal es el procesamiento de correos, facturas, extractos bancarios y transcripciones de llamadas.

El modelo tiene 4.539 millones de parámetros (4,21 mil millones de la parte de lenguaje y 0,33 mil millones de la parte de visión, heredada sin cambios del modelo base) y se distribuye en bf16 con un tamaño de repositorio de 9,1 GB. Los adaptadores LoRA ya están fusionados en los pesos, por lo que no requiere código personalizado ni carga de adaptadores adicionales. Su relevancia radica en que demuestra cómo un ajuste fino con datos sintéticos generados por código puede mejorar de forma sustancial una tarea de extracción estructurada en un modelo de 4B, con resultados medidos frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con parte de lenguaje y parte de visión |
| Parametros totales | 4.539.265.536 (4,21B lenguaje + 0,33B visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el registro de práctica más largo ronda los 28.000 tokens, no medido para este modelo) |
| Tipos de cuantizacion | No disponible explicitamente; pesos publicados en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint estándar de Qwen3.5, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con una parte de lenguaje de 4,21 mil millones de parámetros y una parte de visión de 0,33 mil millones que permanece sin cambios. El ajuste fino se realizó mediante LoRA de rango 16, con pérdida calculada únicamente sobre la respuesta, una pasada sobre 8.596 ejemplos, tasa de aprendizaje 1e-4, y el adaptador fue fusionado posteriormente en los pesos. El punto de partida fue el promedio de pesos de dos ajustes LoRA previos sobre los splits de entrenamiento y validación de texto del dataset SOB (el primero de ellos, giribalaji/qwen3.5-4b-sob-json).

Los datos de entrenamiento son 8.000 registros sintéticos generados por código (de modo que sumas, recuentos y fechas son exactos) más 600 ejemplos del archivo de entrenamiento de SOB. La composición sintética es: hilos de pedidos por correo (26%), facturas GST (29%), extractos bancarios (20%), llamadas de pedidos (13%) y llamadas de soporte (12%). Cada registro tiene su propio esquema. No se utilizaron documentos reales ni registros del conjunto de práctica. La mitad de los ejemplos sintéticos se entrenó con el modo de razonamiento desactivado (respuesta JSON directa) y la otra mitad con razonamiento activado (unas líneas de trabajo y después el JSON). El modelo base usa la plantilla de chat propia de Qwen, por lo que el razonamiento está activado por defecto salvo que se desactive en la petición.

## Capacidades

- Extracción estructurada guiada por esquema: recibe contexto, pregunta y esquema JSON, y devuelve un objeto JSON.
- Modo de razonamiento opcional: escribe unas líneas de trabajo (sumas, recuentos, diferencias de fechas) antes del JSON cuando el razonamiento está activado; con el razonamiento desactivado devuelve solo el JSON.
- Cumplimiento de esquemas JSON: tasa de aprobación JSON del 100% en correos y documentos y del 86,7% en llamadas y reuniones (medido con razonamiento activado).
- Procesamiento de texto de correos, facturas, extractos bancarios y transcripciones de llamadas.
- Soporte de despliegue con vLLM mediante la API estándar de chat completions.
- Capacidad de visión heredada del modelo base, aunque no fue entrenada ni probada para esta tarea.
- No soporta tool calling ni agentes multi-paso de forma específica (no documentado).
- Multilingüe: solo inglés.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto OCR de una factura GST junto con un esquema JSON y devuelve campos como importes, fechas e identificadores fiscales. En el conjunto de práctica alcanza un 92,2% de precisión en facturas, lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento de extractos bancarios: extracción de movimientos, saldos y fechas a partir del texto de extractos. Rendimiento del 61,0% en el conjunto de práctica, útil para tareas de conciliación donde se tolera revisión humana posterior.
- Clasificación y extracción de correos de pedidos: los hilos de correo son el caso con mejor rendimiento (98,0% de precisión), adecuado para extraer datos de pedidos de bandejas de entrada de forma automática.
- Transcripción de llamadas de pedidos y soporte: extracción de datos estructurados de transcripciones telefónicas (85,3% en llamadas), aplicable a centros de atención al cliente que necesitan registrar pedidos o incidencias.
- Generación de JSON conforme a esquema en pipelines de integración: el modelo puede usarse como paso de normalización en un flujo ETL, convirtiendo texto libre en JSON validable antes de insertarlo en una base de datos o API.
- Evaluación de calidad de extracción: al comparar el modo con razonamiento (mayor precisión) frente al modo sin razonamiento (más rápido, ~0,5 s por registro frente a 1,5-3,6 s), puede emplearse en entornos donde se prioriza latencia o precisión según el caso.
- Procesamiento por lotes con vLLM: el modelo se sirve con `vllm serve` y admite la API de chat completions, lo que facilita el despliegue en producción con colas de peticiones y límite de 2.048 tokens de salida.

## Benchmarks y rendimiento

Resultados medidos con el script `evaluate.py` de SOB sobre los 130 registros del conjunto de práctica público interfaze-ai/system-one-extraction, con vLLM y sin indicar nada sobre el razonamiento en la petición:

| Precisión de valores | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) |
|---|---|---|---|
| Este modelo, llamada directa (razonamiento + JSON) | 98,0% | 76,6% | 49,2% |
| Mismos pesos, razonamiento desactivado (solo JSON) | 88,1% | 65,3% | 41,2% |
| Qwen3.5-4B sin ajustar, razonamiento desactivado | 70,6% | 50,9% | 38,8% |

Por tipo de documento (llamada directa): facturas 92,2%, extractos bancarios 61,0%, llamadas telefónicas 85,3%, reuniones 13,2%.

Otras métricas (correos, documentos, llamadas y reuniones): tasa de aprobación JSON 100%, 100%, 86,7%; recall de rutas 100%, 100%, 79,8%; seguridad de tipos 92,3%, 92,7%, 86,2%; respuestas perfectas 83,3%, 17,1%, 16,7%.

Con 130 registros, los intervalos de confianza del 95% son amplios: 96,3 a 99,3 en correos, 72,2 a 80,6 en documentos, 35,2 a 62,2 en llamadas y reuniones.

En los primeros 1.000 registros de texto del conjunto de test de SOB, con razonamiento desactivado, la precisión de valores es del 85,9% y todas las respuestas son objetos JSON.

Velocidad (mediana por registro, una petición a la vez, vLLM sobre NVIDIA H200 compartida): 1,9 s en correos, 3,6 s en documentos, 1,5 s en llamadas y reuniones (medianas de 509, 442 y 265 tokens de salida). Con razonamiento desactivado, aproximadamente 0,5 s por registro.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo de 4,54B parámetros ocupa aproximadamente 9 GB de pesos, por lo que se necesitan al menos ~10-12 GB de VRAM para inferencia con margen para la caché KV.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones de velocidad), A100, H100. Cualquier GPU con 16 GB o más de VRAM debería poder ejecutarlo en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo RTX 4090 de 24 GB, RTX 4080 de 16 GB) en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/extract-challenge-4b`), transformers (librería declarada en el Hub). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 1,5-3,6 s por registro con razonamiento activado y ~0,5 s con razonamiento desactivado, con una petición a la vez sobre H200 compartida. No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (extraccion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giribalaji/qwen3.5-4b-s1-work | 4,54B | No disponible | 98,0% correos / 76,6% documentos / 49,2% llamadas (con razonamiento) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4,54B | No disponible | 70,6% correos / 50,9% documentos / 38,8% llamadas (sin razonamiento) | Apache-2.0 | Hugging Face |
| giribalaji/qwen3.5-4b-sob-json | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La puntuación del conjunto de práctica es el mejor caso: los datos sintéticos se modelaron según el formato del conjunto de práctica, y no se midieron diseños ni tipos de documento fuera de ese formato.
- La respuesta no es JSON puro salvo que se desactive el razonamiento en la petición; un cliente que intente parsear toda la respuesta como JSON fallará en todos los registros. Hay que tomar el texto posterior a la etiqueta de cierre de razonamiento o el par de llaves más externo.
- Las reuniones no están cubiertas: no había transcripciones de reuniones en los datos de entrenamiento y la precisión en las 15 reuniones de práctica es del 13,2%.
- Los totales sobre muchas filas de extractos bancarios suelen ser incorrectos (por ejemplo, la suma de todos los débitos UPI o el recuento de filas por encima de un umbral).
- Conjunto de test pequeño (130 registros), con intervalos de confianza amplios.
- Solo texto: los documentos y llamadas llegan como texto OCR y transcripciones; la entrada de imagen no fue entrenada ni probada.
- Las entradas largas no se midieron para este modelo; el registro de práctica más largo ronda los 28.000 tokens.
- Solo inglés: no hay soporte multilingüe documentado.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y riesgos de alucinación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/qwen3.5-4b-s1-work
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ajuste previo: https://huggingface.co/giribalaji/qwen3.5-4b-sob-json
- Dataset de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
