# gong0907/Qwen4-35B-A3B-StructTrace-LoRA

## Resumen

Qwen4-35B-A3B-StructTrace-LoRA es un adaptador LoRA experimental publicado por el usuario gong0907 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer multimodal de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no modifica la arquitectura del modelo base: entrena unicamente la matriz de proyeccion final (`lm_head` no atada), con un total de 2.002.944 parametros entrenables en rango 8 y alpha 16. El resto de pesos (transformer, atencion, expertos, embeddings y torre de vision) permanecen congelados en BF16.

El objetivo del adaptador es mejorar la conformidad de las respuestas del modelo en tareas de salida estructurada en chino, es decir, que el modelo devuelva directamente objetos JSON parseables sin envoltorios Markdown, claves duplicadas ni truncamientos. Sobre un conjunto de evaluacion independiente de 216 preguntas, la tasa de exito estricto pasa de 59/216 (27,3 %) con el modelo base a 148/216 (68,5 %) con el adaptador cargado, un incremento de 41,2 puntos porcentuales. En el conjunto de validacion de tablas (64 ejemplos) el paso es de 4/64 (6,2 %) a 14/64 (21,9 %).

La relevancia de esta publicacion es doble: por un lado, documenta un caso de ajuste extremadamente ligero (solo la capa de salida) para mejorar la usabilidad de un modelo grande en pipelines que requieren JSON estricto; por otro, incluye un control de formato que revela que buena parte de la mejora observada se debe a la eliminacion de vallas de codigo Markdown, no a una mejora del razonamiento aritmetico. El adaptador se entreno en una unica GPU MetaX C550 de 64 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE multimodal (Qwen4-35B-A3B); solo se entrena la capa `lm_head` no atada |
| Parametros totales | 2.002.944 parametros entrenables en el adaptador; el modelo base tiene 35.000 millones totales |
| Parametros activos | 3.000 millones en el modelo base (MoE); el adaptador no anade parametros activos adicionales |
| Longitud de contexto | No disponible para el adaptador; el modelo base soporta contexto largo (no cuantificado en la informacion) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y el base se usa en BF16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT); requiere el modelo base en BF16 por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado exclusivamente a la matriz `lm_head` no atada del modelo base, que es un transformer MoE multimodal con 35.000 millones de parametros totales y 3.000 millones activos por token. No se entrena atencion, ni expertos, ni embeddings, ni la torre de vision. El entrenamiento se realizo en una sola GPU MetaX C550 con 64 GB de VRAM, con la CPU encargada de las tablas de embeddings grandes y parte de los pesos congelados, y una Mac M4 de 32 GB para empaquetado de datos, evaluacion y publicacion. El modelo base en BF16 ocupa aproximadamente 105,84 GiB, por lo que se requiere descarga separada.

El conjunto de entrenamiento consta de 844 registros que cubren 112 familias de tareas: 615 ejemplos corregidos por programa y 229 ejemplos nativos positivos. La perdida se calculo solo sobre 26.959 tokens objetivo validos. Se fijaron tres epocas con 318 pasos en total; la NLL media en desarrollo bajo de 0,10568 a 0,09329, con minimo de 0,08831 en la primera epoca, y se publica el punto final de la tercera. No se aplico RLHF ni DPO; el ajuste es supervisado sobre la capa de salida. La evaluacion se realizo con decodificacion greedy, semilla 1412, razonamiento desactivado y sin restricciones JSON, con un maximo de 192 tokens nuevos para las 64 preguntas de validacion y 96 para las 216 del benchmark abierto.

## Capacidades

- Generacion de texto en chino con salida estructurada JSON directamente parseable, sin vallas de codigo Markdown en la mayoria de los casos.
- Mejora de la conformidad de tipos y claves en objetos JSON: claves, valores y tipos correctos segun el protocolo de evaluacion.
- Reduccion de truncamientos: de 13 a 2 en el benchmark abierto de 216 preguntas, y de 1 a 0 en la validacion de tablas.
- Razonamiento aritmetico basico en el modelo base (despacho, redondeo, medianas, calendario), aunque el adaptador no mejora la aritmetica en si, solo el formato de salida.
- Soporte de etiquetas think en el modelo base (razonamiento desactivado en la evaluacion del adaptador).
- Capacidades multimodales heredadas del modelo base (torre de vision congelada), no entrenadas ni verificadas en este adaptador.
- Soporte de tool calling y function calling: no verificado en este adaptador; el autor indica explicitamente que no se valido.
- Capacidades multilingues: solo chino declarado; no se verifican otros idiomas.
- Modo de pensamiento (thinking) del modelo base: no evaluado con el adaptador.

## Casos de uso

- Extraccion de datos estructurados en pipelines de ingestion: el adaptador devuelve objetos JSON directamente parseables en chino, lo que reduce la necesidad de post-procesado con expresiones regulares para eliminar vallas Markdown. Adecuado para volcar respuestas a bases de datos o colas de mensajes.
- Generacion de respuestas de API en produccion: en servicios que exigen JSON estricto con tipos correctos (enteros, cadenas, booleanos), el adaptador mejora la tasa de exito estricto de 27,3 % a 68,5 % en el benchmark abierto, lo que reduce reintentos y errores en el cliente.
- Automatizacion de informes tabulares: para tareas de validacion de tablas con campos definidos, el adaptador mejora de 6,2 % a 21,9 %, util en generacion de resumenes estructurados a partir de datos tabulares, aunque sigue fallando 50 de 64 casos, por lo que requiere validacion posterior.
- Procesamiento de lenguaje natural administrativo en chino: tareas de despacho, calendario y preservacion de terminos tecnicos en chino, donde el adaptador mejora el despacho de 34/96 a 82/96 y la preservacion de chino tecnico de 19/48 a 39/48.
- Clasificacion y etiquetado con esquema fijo: cuando el esquema de salida es conocido y estable, el ajuste de la capa de salida reduce la deriva de formato en respuestas de multiples turnos, aunque el contexto maximo no esta verificado.
- Prototipado rapido de agentes que consumen JSON: el adaptador se puede cargar con PEFT sobre el base y desactivar con `model.disable_adapter()` para comparar comportamiento, lo que facilita la experimentacion A/B en entornos de investigacion.
- Evaluacion de metodos de ajuste ligero: como caso de estudio reproducible (resultados por ID en `results.jsonl`, script `format_control.py`), sirve para investigar cuanto de la mejora en salida estructurada proviene del formato y cuanto del contenido.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador | Nuevos aciertos | Regresiones |
|---|---:|---:|---:|---:|
| Validacion de tablas (64) | 4/64 (6,2 %) | 14/64 (21,9 %) | 11 | 1 |
| StructTrace Bench (216) | 59/216 (27,3 %) | 148/216 (68,5 %) | 91 | 2 |

| Familia de benchmark | Base correcto | Adaptador correcto |
|---|---:|---:|
| decimal | 0/24 | 0/24 |
| dispatch | 34/96 | 82/96 |
| positive_median | 6/24 | 10/24 |
| rollover | 0/24 | 17/24 |
| zh_preserve | 19/48 | 39/48 |

Control de formato (eliminando solo una valla Markdown externa que envuelve toda la respuesta, sin cambiar el resto de comprobaciones): el base pasa a 197/216 y el adaptador a 200/216. En las preguntas decimales, ambos obtienen 0/24 en estricto y 24/24 tras eliminar la valla. Esto indica que la mayor parte de la ganancia observada se debe a la usabilidad directa del JSON, no a una mejora del calculo. El autor advierte que las muestras son pequenas y estan relacionadas con plantillas, por lo que no establecen significacion estadistica ni mejoras generales de capacidad.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 ocupa aproximadamente 105,84 GiB, por lo que la inferencia requiere al menos 106 GB de VRAM o descarga parcial a CPU. El adaptador anade solo 2.002.944 parametros, un coste despreciable.
- GPU recomendadas: el entrenamiento se realizo en una MetaX C550 de 64 GB con descarga a CPU; para inferencia en BF16 se necesitan GPUs con 80 GB o mas (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no en BF16; se requeriria cuantizacion del modelo base, no verificada por el autor para este adaptador.
- Opciones de despliegue: PEFT + Transformers + Accelerate; el autor menciona vLLM-MetaX para la ejecucion medida, aplicando la actualizacion exportada en el procesador de logits. No se valido GGUF, FP8, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: se necesitan dos copias de pesos (base y adaptador) o bien fusionar, aunque el autor recomienda mantener ambas y usar `disable_adapter()` para comparar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StructTrace-LoRA | 35B totales / 3B activos + 2M adaptador | No disponible | LoRA en `lm_head` para JSON en chino | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | MoE multimodal generalista | Apache 2.0 (segun base) | Hugging Face |
| Adaptadores LoRA de salida estructurada genericos | Variable | Variable | LoRA en capas de atencion o salida | Variable | Multiples repositorios |
| Modelos especializados en JSON (p. ej. variantes instruct) | Variable | Variable | Ajuste supervisado completo | Variable | Multiples repositorios |

No se dispone de datos de benchmarks comparativos con otros adaptadores de salida estructurada en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El adaptador solo modifica la capa de salida; no mejora el razonamiento aritmetico. En preguntas decimales, tanto base como adaptador obtienen 0/24 en estricto; la mejora tras eliminar la valla es de formato, no de calculo.
- La mayor parte de la ganancia observada (de 59/216 a 148/216) se explica por la eliminacion de vallas Markdown; el control de formato eleva al base a 197/216 y al adaptador a 200/216, reduciendo la diferencia real a 3 casos.
- El adaptador sigue fallando 50 de 64 tareas de validacion de tablas, por lo que no es apto como unica garantia de conformidad en produccion.
- Solo se declara chino como idioma; no se verifican capacidades multilingues.
- No se validaron tool calling, function calling, contexto largo, GGUF, FP8 ni regresiones generales de capacidad o seguridad.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada; el adaptador no introduce datos nuevos, pero hereda los del modelo base.
- Las muestras de evaluacion son pequenas y relacionadas con plantillas; el autor advierte que no establecen significacion estadistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe descargarse por separado y cumple su propia licencia; verificar terminos del base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion experimental sin validacion externa.
- El adaptador no debe usarse como evidencia de ejecucion de herramientas, rendimiento en contexto largo, edicion factual persistente ni preparacion para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-StructTrace-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/gong0907/StructTrace-Qwen4-Repair
- Benchmark abierto: https://huggingface.co/datasets/gong0907/StructTrace-Bench
- Estados ocultos BF16 en cache: https://huggingface.co/datasets/gong0907/StructTrace-Qwen4-Hidden-States
- Salidas emparejadas: results.jsonl (en el repositorio del modelo)
- Script de control de formato: format_control.py (en el repositorio del modelo)
- Coleccion StructTrace: https://huggingface.co/collections/gong0907/structtrace-qwen4-structured-output-6b1fd27671bfb89b0621f480
