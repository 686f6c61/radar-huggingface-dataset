# ashwinhegde19/clean-4b-v1-fp8

## Resumen

Clean-4B V1 FP8 es una versión cuantizada en FP8 de Clean-4B V1, un modelo de 4.205.751.296 parámetros derivado de Qwen3.5-4B mediante un único pase de LoRA. Su propósito es convertir documentos de negocio en JSON estructurado: recibe el texto de origen, una pregunta y un esquema JSON, y devuelve una extracción que cumple dicho esquema. Está diseñado específicamente para correos de pedidos, facturas GST, extractos bancarios, transcripciones de llamadas y notas de reunión en inglés.

La relevancia de esta variante es puramente operativa: no incorpora entrenamiento nuevo, sino que reduce el peso de los ficheros de 8,4 GB a 4,8 GB almacenando las capas lineales en FP8 con bloques de cuantización de 128x128 (`float8_e4m3fn`, una escala por bloque), al estilo de las publicaciones FP8 oficiales de Qwen3.5. Embeddings, cabeza de salida, normalizaciones y convoluciones de atención lineal permanecen en BF16. Según las mediciones del autor, el tiempo total de una pasada secuencial sobre 440 documentos cae un 30 % (de 1,062 s a 0,741 s de media) con una precisión equivalente dentro del ruido entre ejecuciones.

El modelo se distribuye bajo licencia Apache 2.0, con soporte para vLLM y plantilla de chat compatible con la API de OpenAI, incluyendo `response_format` con `json_schema`. La configuración declara 262.144 posiciones de contexto, aunque el autor advierte que sus evaluaciones no establecen precisión ni latencia a esa longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (tag `qwen3_5_text`), con atención lineal en determinadas capas; capas lineales cuantizadas en FP8 por bloques |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones según configuración; el autor no valida precisión ni latencia a esa longitud |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) con escala por bloque de 128x128 en capas lineales; embeddings, cabeza de salida, norms y convoluciones de atención lineal en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,9 GB; fichero de pesos de 4,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se obtiene mediante un único pase de LoRA sobre 3.743 registros: 2.683 documentos de negocio generados con Kimi, 1.020 ejemplos generados localmente y 40 ejemplos de extracción estructurada de LiquidAI. No se seleccionaron registros del Structured Output Benchmark para el ajuste fino. Esta variante FP8 se produce a partir de los pesos congelados de V1 (sha256 `d3999b75…`) sin entrenamiento adicional.

La cuantización afecta únicamente a las capas lineales, almacenadas en FP8 con una escala por bloque de 128x128, mientras que los componentes sensibles a la precisión (embeddings, cabeza de salida, normalizaciones y convoluciones de atención lineal) se mantienen en BF16. Además de los pesos, se modifica la plantilla de chat con una línea adicional: para transcripciones con tres o más hablantes se añade la instrucción de limitar cada lista a 10 entradas distintas sin repeticiones; para transcripciones de dos hablantes se indica devolver `null` en los campos de anticipo si la llamada no los menciona. El resto de prompts se renderizan igual que en V1. El modo de razonamiento (etiquetas think) está desactivado por defecto.

## Capacidades

- Extracción de información estructurada: genera JSON que cumple un esquema proporcionado por el usuario, con decodificación restringida por esquema en vLLM.
- Comprensión de documentos de negocio en inglés: correos de pedidos, facturas GST, extractos bancarios, transcripciones de llamadas y notas de reunión.
- Generación de texto conversacional con plantilla de chat compatible con la API de OpenAI.
- Salida estructurada mediante `response_format` con `json_schema` en el servidor vLLM.
- Manejo de transcripciones multi-hablante con lógica específica en la plantilla para reuniones y llamadas.
- Modo de razonamiento (etiquetas think) disponible pero desactivado por defecto.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Extracción de datos de facturas GST: se envía el texto de la factura, una pregunta y un esquema con los campos fiscales requeridos; el modelo devuelve el JSON y el pipeline valida los importes recalculándolos de forma independiente, dado que la aritmética multilínea no es fiable.
- Procesamiento de correos de pedidos: con un esquema de referencia y cantidad, el modelo extrae los campos del pedido; el ejemplo de la model card devuelve `{"reference":"PX-308","units":24}` a partir de un texto de compra.
- Análisis de extractos bancarios: extracción de transacciones y metadatos con un esquema definido, adecuado para ingesta por lotes gracias al menor tiempo por documento (0,741 s de media en la evaluación local).
- Resumen estructurado de notas de reunión: para transcripciones con tres o más hablantes, la plantilla limita cada lista a 10 entradas distintas y evita repeticiones, lo que encaja con la generación de actas con acciones y asistentes.
- Procesamiento de transcripciones de llamadas: para diálogos de dos hablantes, la plantilla fuerza `null` en campos de anticipo no mencionados, lo que reduce falsos ceros en la extracción.
- Servicio de extracción de baja latencia en producción: el formato FP8 y el soporte de vLLM permiten desplegar el modelo con `vllm serve` y atender peticiones HTTP con una mediana de 0,756 s en las pruebas del autor.
- Ingesta documental por lotes: la reducción del 30 % en tiempo secuencial total frente a la versión BF16 justifica su uso en pipelines que procesan cientos de documentos.

## Benchmarks y rendimiento

Evaluación local del autor con el mismo arnés, GPU y ajustes para ambas filas: vLLM 0.34.0 en una RTX PRO 6000, decodificación greedy restringida por esquema, razonamiento desactivado, límite de contexto de 40.000 tokens y hasta 2.048 tokens de salida. Tiempos de una pasada secuencial en caliente sobre 440 documentos.

| Modelo | Practice 130, fixed-weight VA | Practice 130, document-mix VA | Kimi 310, fixed-weight VA | Kimi 310, document-mix VA | Tiempo medio | Tiempo mediano | Salidas cortadas a 2.048 tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Clean-4B V1 (BF16), rerun | 85,84 % | 64,38 % | 89,73 % | 86,37 % | 1,062 s | 0,897 s | 3 |
| Clean-4B V1 FP8 (este modelo) | 86,15 % | 65,08 % | 89,54 % | 86,26 % | 0,741 s | 0,643 s | 2 |

El conjunto Practice es el Interfaze practice set; Kimi es un conjunto sintético retenido sin reuniones. La columna fixed-weight asigna aproximadamente el 93 % del peso a texto. El autor indica que las diferencias de precisión están dentro del ruido entre ejecuciones (una repetición de V1 cambió 47 de 440 salidas) y que la diferencia de velocidad sí es significativa. En desglose por tipo de documento, las llamadas de Practice suben del 69,1 % al 73,5 % y las reuniones del 12,7 % al 15,1 % en precisión de valor documental; correos, facturas y extractos se mantienen dentro de un punto. Estas son mediciones locales sobre conjuntos examinados repetidamente, no una puntuación de competición privada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 4,8 GB; con overhead de runtime en vLLM conviene reservar al menos 8-10 GB para el modelo y la caché KV, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación del autor); cualquier GPU con soporte FP8, como H100, A100 (con limitaciones de FP8 nativo), L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 16 GB o más, siempre que se ajuste la longitud de contexto y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM (`vllm serve ashwinhegde19/clean-4b-v1-fp8`), con endpoint compatible con la API de OpenAI; la model card solo documenta vLLM.
- Latencia y throughput: en la evaluación del autor, 0,741 s de media y 0,643 s de mediana por documento sobre 440 documentos en una pasada secuencial; en peticiones HTTP abiertas, mediana de 0,756 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clean-4B V1 FP8 (este modelo) | 4.205.751.296 | 262.144 posiciones declaradas | Apache 2.0 | safetensors FP8 | Cuantizado sin reentrenamiento; 30 % menos tiempo secuencial que BF16 |
| Clean-4B V1 (BF16) | 4.205.751.296 | 262.144 posiciones declaradas | Apache 2.0 | safetensors BF16 | Modelo base; 8,4 GB de pesos; precisión equivalente dentro del ruido |
| Qwen3.5-4B | No disponible en la información proporcionada | No disponible | Apache 2.0 | No disponible | Modelo base original del que deriva Clean-4B V1 |

No se dispone de datos de benchmarks de Qwen3.5-4B ni de otras alternativas en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Aritmética multilínea exacta no fiable: totales de pedidos, sumas filtradas de extractos bancarios y recuentos, y descuentos calculados suelen ser incorrectos; deben recalcularse de forma independiente.
- Reuniones largas: pueden aparecer entradas repetidas, errores de atribución de hablante y JSON truncado; conviene verificar la completitud de listas, el motivo de finalización y la validez del esquema.
- Las dos pistas de la plantilla dependen de etiquetas de hablante con el formato `] SPEAKER_02:`; transcripciones con otro formato reciben el prompt sin modificar.
- Un JSON válido puede contener valores incorrectos; se requiere revisión humana para decisiones con consecuencias financieras u operativas.
- La configuración admite 262.144 posiciones, pero los resultados publicados no establecen precisión ni latencia a esa longitud.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- El modelo está pensado para texto ya digitalizado: es necesario convertir escaneos y grabaciones a texto antes de usarlo.
- Licencia Apache 2.0, derivada de Qwen3.5-4B; se permite uso comercial conforme a los términos de dicha licencia.
- El autor recomienda verificar la integridad del snapshot con `sha256sum -c SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8
- Modelo base Clean-4B V1: https://huggingface.co/ashwinhegde19/clean-4b-v1
- Conjunto de evaluación Interfaze practice set: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Licencia Apache 2.0: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8/blob/main/LICENSE
- Fichero de sumas de verificación: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8/blob/main/SHA256SUMS
