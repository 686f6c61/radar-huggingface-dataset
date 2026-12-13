# GarvinBhati/s1-35b-pruned-fp8

## Resumen

s1-35b-pruned-fp8 es un checkpoint de extracción de texto derivado de Qwen/Qwen3.5-35B-A3B, publicado por el usuario GarvinBhati bajo licencia Apache 2.0. El modelo parte de la arquitectura MoE de Qwen3.5 y aplica una poda de expertos selectiva: conserva 52 expertos enrutados por capa (frente a los 128 originales) y activa 8 por token, además del experto compartido. El resultado es un modelo de 8.974.758.528 parámetros totales en precisión FP8, con un tamaño de repositorio de 10 GB.

El modelo está diseñado específicamente para una tarea: la extracción estructurada de información. Espera como entrada un contexto, una pregunta y un esquema JSON, y devuelve una respuesta que cumple dicho esquema. Está orientado a documentos como facturas, extractos bancarios, correspondencia comercial, pedidos y registros de soporte. No es un modelo de propósito general: el autor lo presenta como un "extraction checkpoint" de System One, con thinking desactivado y temperatura cero como configuración recomendada.

Su relevancia radica en el enfoque de especialización agresiva sobre un modelo base grande: en lugar de servir el modelo completo, se poda el MoE y se ajusta para una única tarea de salida estructurada, reduciendo el coste de inferencia. El autor reporta 65,8% de precisión ponderada de valores y 75,71 en una estimación local de siete métricas sobre 130 casos públicos de práctica, con un tiempo medio de petición secuencial de 0,84 segundos en una RTX PRO 6000 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe_text), 40 capas, 52 expertos enrutados por capa, top-8 + experto compartido |
| Parametros totales | 8.974.758.528 (antes de cuantizacion) |
| Parametros activos | 8 expertos enrutados por token mas experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens (ventana configurada en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 con bloques de 128 x 128 y escalado dinamico de activaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una extracción del Qwen3.5-35B-A3B, un transformer MoE de 40 capas. La poda reduce los expertos enrutados de 128 a 52 por capa, manteniendo la selección top-8 por token más el experto compartido. La selección de expertos se realizó mediante magnitudes de activación ponderadas por la puerta y co-activación sobre ejemplos sintéticos de extracción. Los pesos se cuantizaron a FP8 con bloques de 128 x 128 y escalado dinámico de activaciones, y todos los adaptadores están fusionados en el checkpoint final.

El post-entrenamiento utilizó adaptadores de rango 32 y actualizaciones del router con objetivos JSON sintéticos verificados. La última pasada incorporó distribuciones top-32 del modelo instruct original cuando su siguiente token más probable coincidía con la respuesta verificada, una forma de destilación selectiva. Los datos de entrada incluyeron facturas, extractos bancarios, correspondencia de ventas, pedidos y registros de soporte. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Extracción de información estructurada: recibe contexto, pregunta y esquema JSON, y devuelve una respuesta conforme al esquema.
- Procesamiento de texto, texto OCR y transcripciones.
- Salida estructurada con restricciones de esquema JSON habilitadas.
- Conversación mediante API estándar de chat completions.
- Modo thinking desactivado por diseño (el autor recomienda thinking disabled).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo está orientado a extracción de un solo paso.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles; el modelo es solo texto.

## Casos de uso

- Extracción de datos de facturas: dado el texto OCR de una factura y un esquema JSON con campos como número, fecha, importe e impuestos, el modelo devuelve los valores estructurados. Es adecuado porque fue entrenado con facturas y objetivos JSON verificados.
- Procesamiento de extractos bancarios: a partir de transcripciones o texto OCR de extractos, extrae movimientos, saldos y fechas en un array JSON. El contexto de 262.144 tokens permite procesar documentos largos, aunque el autor advierte de posible pérdida de precisión en documentos muy largos.
- Digitalización de pedidos comerciales: convierte correos de pedido o documentos de compra en líneas de pedido estructuradas (producto, cantidad, precio) para integrarlas en un ERP.
- Gestión de correspondencia de ventas: extrae entidades y datos clave de hilos de correo comercial para alimentar un CRM, usando temperatura cero para maximizar la consistencia.
- Procesamiento de registros de soporte: estructura tickets y conversaciones de soporte en campos JSON (categoría, prioridad, cliente) para su enrutamiento automático.
- Pipelines de ingesta documental: integrado vía vLLM con restricciones de esquema JSON, sirve como paso de normalización en un pipeline ETL de documentos, con un tiempo medio de 0,84 s por petición en RTX PRO 6000.
- Extracción por lotes con contexto largo: el límite de 262.144 tokens permite procesar documentos extensos o múltiples documentos concatenados en una sola petición, verificando después la completitud de arrays.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Precision ponderada de valores | 65,8% | 130 casos publicos de practica (interfaze-ai/system-one-extraction) |
| Overall (estimacion local de siete metricas) | 75,71 | Medición de desarrollo con pesos de modalidad estimados |
| Tiempo medio de peticion secuencial | 0,84 s | RTX PRO 6000 con vLLM |
| Cortes por longitud de generacion | 1 corte | Limite de 2.048 tokens de salida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que estas son mediciones de desarrollo y que el resultado en el reto privado puede diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10 GB en FP8, por lo que se necesita al menos ese espacio para los pesos, más overhead de KV cache y activaciones. Con contexto de 262.144 tokens, la KV cache puede ser muy grande; el autor sugiere `--gpu-memory-utilization 0.90`.
- GPU recomendadas: RTX PRO 6000 (medida por el autor), A100 80 GB, H100 80 GB. Para contextos largos se recomienda VRAM amplia.
- GPU de consumo: los pesos FP8 de ~9 GB podrían caber en GPUs de consumo con 16 GB o más (RTX 4080/4090, RTX 5080/5090), aunque el contexto completo de 262.144 tokens no cabría; sería necesario reducir `--max-model-len`.
- Despliegue: vLLM (comando proporcionado por el autor), transformers. No se mencionan llama.cpp, Ollama ni TGI; al ser FP8, llama.cpp no es la opción natural.
- Latencia y throughput: 0,84 s de media por petición secuencial en RTX PRO 6000 con vLLM, configuración `--max-num-seqs 8`, `--max-num-batched-tokens 16384`, sin prefix caching y con chunked prefill.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| s1-35b-pruned-fp8 | 8.974.758.528 | 262.144 | Apache 2.0 | Extraccion estructurada especializada |
| Qwen/Qwen3.5-35B-A3B (base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo MoE generalista |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable es el modelo base Qwen3.5-35B-A3B, del que este checkpoint deriva mediante poda de expertos, cuantizacion FP8 y ajuste para extraccion. No se dispone de datos de rendimiento del base en la informacion proporcionada para comparar. No se identifican otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de propósito general; su uso previsto es la extracción estructurada con esquema JSON. Fuera de esa tarea su rendimiento no está caracterizado.
- Precisión limitada: 65,8% de precisión ponderada de valores en los casos de práctica, lo que implica un porcentaje significativo de errores en la extracción. El autor recomienda verificar cálculos y completitud de arrays antes de confiar en los datos extraídos.
- Contexto largo: aunque la ventana es de 262.144 tokens, el autor advierte que la precisión de recuperación puede degradarse en documentos largos; es un límite de capacidad, no una garantía de calidad.
- Thinking desactivado: el modelo está pensado para funcionar con thinking disabled y temperatura cero; otros modos no están validados.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Alucinación: al ser un modelo generativo con salida restringida por esquema, puede rellenar campos con valores plausibles pero incorrectos; el esquema JSON no garantiza veracidad.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-35B-A3B, cuyos términos no se detallan en la información proporcionada.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; es un artefacto reciente sin validación comunitaria.
- Medición de desarrollo: los resultados reportados son estimaciones con pesos de modalidad estimados; el propio autor advierte que el resultado real puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset de casos de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
