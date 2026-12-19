# Airavat-ai/erawan-2

## Resumen

Erawan-2 es un ajuste fino (fine-tune) del modelo base Ornith-1.5-9B, desarrollado por Airavat AI y publicado con licencia MIT. Se trata de un modelo de 9.653 millones de parámetros orientado a generación de texto y conversación, con arquitectura basada en Qwen3.5 (según las etiquetas del repositorio) y capacidad declarada de procesamiento de imagen y texto (pipeline image-text-to-text en los metadatos de Hugging Face), aunque la model card se centra en tareas de texto y razonamiento.

El modelo se entrena mediante QLoRA (base cuantizada en 4 bits NF4 con adaptadores LoRA que posteriormente se fusionan en pesos BF16) sobre los pesos originales de Ornith-1.5-9B, con una mezcla de datos de matemáticas, ciencia, lógica, código, tareas sintéticas y ejemplos de identidad escritos a mano. Su propuesta principal es mejorar la eficiencia en presupuestos de salida limitados: según las mediciones del autor, un mayor porcentaje de respuestas se completan dentro del límite de tokens, lo que eleva la precisión observada en benchmarks como LogiQA 2.0 y MATH-500.

Es relevante ahora porque aborda un problema práctico en producción: los modelos de razonamiento consumen muchos tokens antes de responder, y en entornos con límites de salida estrictos muchas respuestas quedan truncadas. Erawan-2 busca reducir ese truncamiento sin cambiar la arquitectura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en el repositorio); no se detalla la variante exacta |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la evaluación se realizó con 32K de contexto |
| Tipos de cuantizacion | FP8 (usado en evaluación con vLLM); GGUF (archivos publicados para llama.cpp); BF16 (pesos fusionados tras el entrenamiento) |
| Idiomas soportados | No disponible; la evaluación se realizó únicamente con prompts en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Tamano del repositorio | 19,3 GB |
| Libreria | transformers |
| Pipeline | text-generation (metadatos Hub: image-text-to-text) |

## Arquitectura y entrenamiento

Erawan-2 mantiene la misma arquitectura y plantilla de chat que Ornith-1.5-9B, por lo que las instrucciones de despliegue del modelo base son aplicables. El ajuste se realizó con QLoRA: una base cuantizada en 4 bits NF4 con adaptadores LoRA, entrenada desde los pesos originales de Ornith-1.5-9B con una tasa de aprendizaje máxima de 5e-5, y posteriormente fusionada en pesos BF16. Se trata de la tercera ronda de entrenamiento, y la ronda 3 partió de nuevo de los pesos originales.

Los datos de entrenamiento combinan prompts de conjuntos públicos y generadores por script, con respuestas muestreadas del propio modelo base (autodestilación) y verificadas cuando existía una comprobación automática, además de ejemplos de identidad escritos a mano. Las porciones incluyen matemáticas (MATH train niveles 4 y 5, y GSM8K train, en proporción aproximada de tres a uno), ciencia (ARC-Challenge y ARC-Easy train), lógica (LogiQA 2.0 train, solo preguntas que el modelo base resolvía a veces), datos sintéticos (puzles lógicos, tareas de contexto largo, uso de herramientas, abstención, restricciones de instrucciones), una pequeña cantidad de prompts de código (nvidia/OpenCodeInstruct) y ejemplos de identidad. También se incluyeron porciones de repetición (replay) de matemáticas y prompts generales para evitar regresiones. No se entrenó con ningún conjunto de test de benchmarks y cada fila se comprobó contra los prompts de evaluación. La ronda 3 reutiliza los datos de la ronda 2 con las filas de LogiQA reseleccionadas (se eliminaron las preguntas que el modelo base siempre resolvía) y una nueva porción de identidad.

## Capacidades

- Generación de texto y razonamiento de estilo "thinking", con respuestas que pueden extenderse varios miles de tokens en problemas difíciles.
- Razonamiento matemático: evaluación en MATH-500 con un 93,0 % de precisión observada con un límite de salida de 8K tokens.
- Razonamiento lógico: evaluación en LogiQA 2.0 con un 73,8 % de precisión observada con un límite de 4K tokens.
- Razonamiento científico: evaluación en GPQA Diamond con un 46,7 % de precisión observada con un límite de 4K tokens.
- Formato de llamada a herramientas (tool-call format): evaluado según la model card, aunque sin resultados numéricos publicados en la información disponible.
- Capacidad de abstención: evaluada mediante prompts sintéticos, sin resultados numéricos publicados.
- Seguimiento de instrucciones y restricciones: evaluado mediante prompts sintéticos, sin resultados numéricos publicados.
- Contexto largo: se realizaron pruebas de contexto largo, aunque no se publican resultados numéricos.
- Identidad propia: el modelo se identifica como "Erawan-2, a model built by Airavat AI", con un prompt de sistema recomendado para reforzar esa identidad.
- Capacidades multilingües: no evaluadas; la model card indica explícitamente que no se evaluaron idiomas distintos del inglés.

## Casos de uso

- Preguntas y respuestas de razonamiento con presupuesto de salida limitado: el modelo está diseñado para completar más respuestas dentro de un límite de tokens (por ejemplo, 4K u 8K), lo que resulta adecuado en entornos donde el coste por respuesta o la latencia están acotados y el truncamiento penaliza la precisión observada.
- Resolución de problemas matemáticos de nivel competitivo: con un límite de 8K tokens alcanza un 93,0 % en MATH-500 según la evaluación del autor, por lo que puede integrarse en herramientas educativas o de asistencia en cálculo donde se requiera razonamiento paso a paso.
- Razonamiento lógico y preguntas de opción múltiple: su mejora en LogiQA 2.0 (73,8 % con límite de 4K) lo hace apto para sistemas de evaluación de lógica o preparación de exámenes con respuestas acotadas.
- Asistentes conversacionales de dominio general: la plantilla de chat y el prompt de sistema recomendado permiten desplegarlo como asistente conversacional en inglés, con presets de muestreo diferenciados para tareas generales (temperatura 1.0) y precisas (temperatura 0.6).
- Integración en pipelines con llamada a herramientas: la model card indica que se evaluó el formato de tool-call, lo que permite su uso en flujos donde el modelo debe emitir llamadas estructuradas a funciones, aunque no se publican tasas de éxito numéricas.
- Tareas de contexto largo: la evaluación se realizó con 32K de contexto y se probaron tareas sintéticas de contexto largo, por lo que puede emplearse en resúmenes o análisis de documentos extensos, siempre que se respete el presupuesto de salida.
- Despliegue local con llama.cpp: al publicarse archivos GGUF, es posible ejecutar el modelo en entornos locales o con hardware limitado mediante llama.cpp, aunque no se detallan los tamaños de cuantización disponibles.

## Benchmarks y rendimiento

Los resultados publicados comparan Erawan-2 con Ornith-1.5-9B original sobre conjuntos de preguntas idénticos, con el mismo motor (vLLM 0.34.0, pesos FP8 por tensor, contexto de 32K), los mismos presets de muestreo y una sola muestra por ítem (semilla 0). Las comparaciones son pareadas por ítem y corresponden a ejecuciones únicas; no se midió la varianza entre ejecuciones.

| Benchmark | Limite de salida | Ornith 1.5 original | Erawan-2 | Cambio | Cambio en items completados por ambos (IC 95 %) |
|:---|---:|---:|---:|---:|:---|
| LogiQA 2.0 (500 items) | 4K | 69,6 % | 73,8 % | +4,2 (Holm p = 0,007) | +0,3 (-0,7 a +1,2) en 366 items |
| MATH-500 (500 items) | 8K | 89,4 % | 93,0 % | +3,6 | +0,0 (-1,4 a +1,4) en 448 items |
| GPQA Diamond (198 items) | 4K | 43,2 % | 46,7 % | +3,5 (no confirmado, aproximadamente 1 error estándar) | -1,6 (-6,9 a +3,7) en 64 items |

El autor señala que las ganancias principales provienen de completar más respuestas dentro del límite, no de un mejor razonamiento en las respuestas que ambos modelos completan. Solo LogiQA fue un objetivo de mejora pre-registrado. Como advertencia sobre el presupuesto, la precisión de Ornith original en GPQA subió del 44 % al 64 % y al 72 % (25 ítems, una muestra) al aumentar el límite de 4K a 16K y a unos 32K, con un 20 % de respuestas aún truncadas a 32K; Erawan-2 no se midió con límites mayores, por lo que su ventaja en esos escenarios es desconocida y podría ser menor.

La model card del modelo base Ornith-1.5-9B reporta GPQA Diamond 86,4 (promedio de cinco ejecuciones, sin ajustes de muestreo ni límites de tokens indicados) y SWE-bench Verified 70,6 (arnés OpenHands, temperatura 1.0, top_p 0.95, contexto de 256K, promedio de cinco ejecuciones). Estas cifras son del modelo base, no de Erawan-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, un modelo de 9,65 mil millones de parámetros en BF16 requiere aproximadamente 19,3 GB de pesos (coincide con el tamaño del repositorio); en FP8, aproximadamente la mitad; en cuantizaciones GGUF de 4 bits, del orden de 5-6 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas en la información disponible. La evaluación se realizó con vLLM 0.34.0 y pesos FP8, lo que sugiere el uso de GPU con soporte para FP8 (por ejemplo, GPUs de centro de datos de la generación Hopper o superior), aunque el autor no detalla el hardware empleado.
- ¿Cabe en GPU de consumo? No se indica. Dado el tamaño de 9,65B parámetros, es plausible en GPUs de consumo con cuantización GGUF (por ejemplo, RTX 4090 con cuantizaciones de 4-8 bits), pero no hay confirmación en la documentación.
- Opciones de despliegue: vLLM 0.34.0 (probado con pesos FP8) y llama.cpp b10472 (probado con los archivos GGUF). La model card indica que las instrucciones de servicio de Ornith-1.5-9B son aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erawan-2 | 9,65B | No disponible (evaluado a 32K) | LogiQA 2.0 73,8 % (4K), MATH-500 93,0 % (8K), GPQA Diamond 46,7 % (4K) | MIT | Hugging Face (Airavat-ai/erawan-2) |
| Ornith-1.5-9B | 9B (aproximado, segun nombre) | 256K (segun evaluacion SWE-bench del modelo base) | GPQA Diamond 86,4, SWE-bench Verified 70,6 (cifras del modelo base) | No disponible en la informacion proporcionada | Hugging Face (ornith-ai/Ornith-1.5-9B) |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa con datos es frente a Ornith-1.5-9B, su modelo base. No se dispone de información sobre otros modelos de tamaño similar para establecer una comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. El modelo se entrenó y evaluó únicamente con prompts en inglés, por lo que su comportamiento en otros idiomas es desconocido.
- Riesgo de alucinación: no se han publicado evaluaciones de seguridad, abuso o fiabilidad factual; la model card indica explícitamente que no se evaluó el comportamiento ante usos indebidos.
- Limitaciones de contexto o idioma: la evaluación se realizó con contexto de 32K y únicamente en inglés. No se evaluaron pipelines de generación aumentada por recuperación (RAG) ni sesiones agénticas de código largas.
- Restricciones de licencia: la licencia del modelo es MIT, pero los datos de entrenamiento incluyen LogiQA 2.0, cuya licencia es CC BY-NC-SA 4.0 (no comercial), lo que puede plantear dudas sobre el uso comercial del modelo derivado. La model card no aclara si esto afecta a la distribución del modelo.
- Caveat de presupuesto de salida: las mejoras reportadas son específicas de los límites de salida medidos (4K y 8K). Con límites mayores, la ventaja frente al modelo base es desconocida y podría reducirse; el autor advierte que en GPQA la precisión del modelo base sigue subiendo con límites mayores.
- Caveat estadístico: las comparaciones son de una sola ejecución por ítem (semilla 0) y no se midió la varianza entre ejecuciones. La mejora en GPQA no está confirmada (aproximadamente 1 error estándar) y solo LogiQA fue un objetivo pre-registrado.
- Identidad del modelo: el modelo se identifica como "Erawan-2, a model built by Airavat AI"; se recomienda usar el prompt de sistema correspondiente, aunque es una recomendación y no un requisito.
- No se evaluaron capacidades de visión, pese a que los metadatos del Hub incluyen la etiqueta image-text-to-text; la model card solo documenta tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Airavat-ai/erawan-2
- Modelo base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset MATH-lighteval: https://huggingface.co/datasets/SevenAIGmbH/MATH-lighteval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset LogiQA 2.0: https://github.com/csitfun/LogiQA2.0
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
