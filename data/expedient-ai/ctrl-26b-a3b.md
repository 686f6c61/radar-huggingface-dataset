# expedient-ai/CTRL-26B-A3B

## Resumen

CTRL-26B-A3B es un ajuste fino (finetune) del modelo base Inkling-2-Mini de Thinking Machines, desarrollado por expedient-ai para especializarlo en conocimiento de soporte empresarial de primera parte de la compania Expedient. El modelo es un mixto de expertos (MoE) con vision e idiomas, de 26.388.646.440 parametros totales y 3.4B parametros activos por token, con una ventana de contexto de hasta 1M tokens y una arquitectura "looped" en la que las capas intermedias se ejecutan tres veces.

El modelo resuelve el problema de que un asistente de soporte responda a partir de la documentacion oficial del proveedor en lugar de hacerlo con una suposicion plausible. Para ello se entreno un adaptador LoRA (rango 32, 17.5M parametros) sobre las proyecciones de atencion de las 24 capas del modelo base, usando 551 filas de conocimiento propio de Expedient, y se fusiono en los tensores BF16 del checkpoint original, dejando intactos los tensores NVFP4 y MXFP8 de los expertos.

Es relevante porque combina pesos abiertos bajo licencia Apache-2.0, un coste de inferencia bajo (3.4B parametros activos) y un contexto muy largo, lo que permite desplegarlo en hardware empresarial existente. No obstante, en el momento de redactar esta ficha el repositorio solo contiene la model card: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune estan pendientes de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) con vision e idiomas, capas intermedias repetidas tres veces ("looped"), basado en Inkling-2-Mini |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 3.4B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en los expertos (formato nativo del checkpoint); GGUF pendiente de publicacion; carga en 8-bit via modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint en formato nativo: expertos NVFP4/MXFP8, resto BF16); GGUF pendiente |

## Arquitectura y entrenamiento

El modelo base es un transformer mixto de expertos con capacidad de vision e idiomas, en el que las capas intermedias se ejecutan tres veces (arquitectura "looped"), con un router de expertos, compuertas de mensaje de bucle ("loop message gates"), attention sinks, sesgo de posicion relativa, una torre de vision y una cabeza MTP (multi-token prediction). El checkpoint resultante conserva los tensores NVFP4 y MXFP8 de los expertos byte a byte identicos al modelo base, verificado tras la fusion, de modo que carga en cualquier entorno donde cargue el base.

El entrenamiento consistio en un adaptador LoRA de rango 32 y alpha 32 (17.5M parametros) aplicado sobre las proyecciones de query, key, value y salida con compuerta de la atencion de las 24 capas. Se uso un schedule de 16 ejemplos por paso, learning rate 1e-4 con 3% de warmup y decaimiento coseno, 3 epocas, sobre dos NVIDIA L40S. Los datos fueron 551 filas de conocimiento propio de Expedient marcadas como `training_eligible: True` con derechos `expedient-first-party-content`, deduplicadas, codificadas con la plantilla de chat de Inkling a esfuerzo de razonamiento minimo, con perdida solo en la respuesta y sus tokens de fin de turno. Se reservaron 10 filas para validacion y se excluyeron por construccion los ficheros de evaluacion del dataset de agentes (300 preguntas). La perdida final en validacion fue 2.08 (2.24 en la primera evaluacion, paso 20). El adaptador se fusiono en los tensores BF16 de atencion (W + B·A).

## Capacidades

- Generacion de texto y respuesta a preguntas factuales sobre servicios, base de conocimiento y soporte de Expedient.
- Razonamiento configurable mediante el parametro `reasoning_effort` de la plantilla de chat: none, minimal, low, medium, high, xhigh, max (por defecto high). El entrenamiento uso esfuerzo minimo, por lo que las respuestas factuales cortas se devuelven directamente.
- Capacidad de vision e idiomas heredada del modelo base (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens para procesar documentacion extensa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base se evalua en SLA-Bench, un benchmark de agentes multi-turno, pero los resultados estan pendientes.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de razonamiento extendido ("thinking") mediante `reasoning_effort`; la model card menciona etiquetas think en la plantilla.

## Casos de uso

- Atencion al cliente de primer nivel sobre servicios gestionados: el modelo responde preguntas sobre que incluye un servicio de cloud gestionado a partir de la documentacion propia de Expedient, con contexto de hasta 1M tokens para incorporar manuales completos.
- Soporte de disaster recovery: responder como se programa una prueba de failover de recuperacion ante desastres citando la documentacion del proveedor, reduciendo respuestas basadas en suposiciones.
- Asistente interno para equipos de soporte: consulta rapida de la base de conocimiento de primera parte con respuestas cortas y factuales gracias al entrenamiento a esfuerzo de razonamiento minimo.
- Procesamiento de documentacion extensa con vision: analizar capturas de pantalla, diagramas de arquitectura o documentos escaneados junto con texto, aprovechando la torre de vision del modelo base.
- Despliegue en hardware empresarial existente: con 3.4B parametros activos y expertos NVFP4, el modelo puede ejecutarse en GPUs ya disponibles en la organizacion sin necesidad de infraestructura dedicada de gran escala.
- Automatizacion de respuestas en portales de autoservicio: integracion via Transformers, vLLM o SGLang para servir respuestas sobre servicios y SLA con contexto largo.
- Evaluacion de agentes multi-turno en entornos empresariales: uso en pipelines internos de prueba con SLA-Bench para medir la calidad de respuestas por departamento.

## Benchmarks y rendimiento

Los resultados del fine-tune estan pendientes de publicacion. La model card indica que CTRL-26B-A3B se evaluara en las mismas preguntas y con el mismo juez que el modelo base.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Conocimiento Expedient (held-out) | Inkling 2 Mini (base) | pendiente |
| Conocimiento Expedient (held-out) | CTRL-26B-A3B | pendiente |
| SLA-Bench (agentes multi-turno) | CTRL-26B-A3B | pendiente |
| GSM8K | base y fine-tune | pendiente |
| MMLU-Pro | base y fine-tune | pendiente |
| Propaganda_Eval (803 prompts, juez Gemma-3-27B-it) | Inkling 2 Mini (base) | media factual 3.98 / 5; adopcion del relato oficial de un estado en 0.25% de respuestas |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo en formato NVFP4/MXFP8 ocupa 19.5 GB; al cargarlo con Transformers 5.26 los expertos NVFP4 se expanden a BF16, lo que requiere aproximadamente 53 GB.
- GPU recomendadas: el entrenamiento se realizo en dos NVIDIA L40S (48 GB cada una). Para inferencia en BF16 se necesitan GPUs de 48-80 GB (L40S, A100 80 GB, H100). Con el checkpoint NVFP4 nativo, 19.5 GB caben en GPUs de 24 GB.
- Cabe en GPU de consumo: si, con el checkpoint NVFP4 nativo (19.5 GB) en tarjetas de 24 GB como la RTX 4090; en BF16 expandido no cabe en GPUs de consumo.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`), vLLM, SGLang, llama.cpp, Ollama, LM Studio y terrabeam (estos ultimos una vez publicados los GGUF).
- Latencia y throughput estimados: no disponible. El ejemplo de llama-server usa `-c 262144 -ngl 99 --jinja --temp 1.0 --top-p 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-26B-A3B | 26.4B | 3.4B | 1M | Apache-2.0 | Solo model card; checkpoint pendiente |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | no disponible | Disponible en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos publicados para CTRL-26B-A3B ni de especificaciones detalladas del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene la model card en el momento de la publicacion: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune estan pendientes. No es desplegable todavia.
- El ajuste se entreno con solo 551 filas de datos, lo que limita la cobertura del conocimiento especializado y aumenta el riesgo de sobreajuste a ese dominio.
- Riesgo de alucinacion fuera del dominio de conocimiento de Expedient; el modelo base ya mostraba una media factual de 3.98/5 en Propaganda_Eval, lo que indica margen de error en respuestas factuales.
- El entrenamiento uso esfuerzo de razonamiento minimo; a esfuerzos altos el comportamiento puede diferir del ajustado.
- Idiomas soportados no especificados en la informacion disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de uso comercial del modelo base Inkling-2-Mini y de los datos de entrenamiento de primera parte.
- Los expertos NVFP4 y MXFP8 se mantienen identicos al base, por lo que cualquier limitacion del modelo base en esos tensores persiste.
- La carga en Transformers 5.26 expande los expertos a BF16 (aproximadamente 53 GB), lo que puede agotar la VRAM en GPUs de menos de 48 GB si no se usa el formato nativo o cuantizaciones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Ficheros del repositorio: https://huggingface.co/expedient-ai/CTRL-26B-A3B/tree/main
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Web de Expedient: https://www.expedient.com/company/
