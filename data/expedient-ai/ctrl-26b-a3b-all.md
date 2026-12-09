# expedient-ai/CTRL-26B-A3B-All

## Resumen

CTRL-26B-A3B-All es un ajuste fino (finetune) de Inkling-2-Mini, un modelo de mezcla de expertos (MoE) con vision y capas intermedias repetidas, desarrollado por expedient-ai. El modelo base, creado por Thinking Machines, cuenta con 26.400 millones de parametros totales y 3.400 millones activos por token, y esta especializado en conocimiento de soporte tecnico de la propia organizacion Expedient. Esta variante "All" se entrena sobre la totalidad de los conjuntos de datos de Expedient (2.814 filas de entrenamiento), no solo sobre las filas de primera parte, lo que amplia la cobertura de conocimiento frente a la version CTRL-26B-A3B original.

La relevancia de este lanzamiento radica en su combinacion de caracteristicas tecnicas poco habituales: un contexto de 1 millon de tokens, capacidades de vision (pipeline image-text-to-text) y una arquitectura MoE con "looping" (las capas intermedias se ejecutan tres veces). Ademas, el checkpoint conserva el formato original del modelo base, con tensores de expertos en NVFP4 y MXFP8, lo que permite cargarlo en cualquier infraestructura compatible con el modelo base.

El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y esta pensado para tareas de atencion al cliente, recuperacion de conocimiento documental y asistentes tecnicos con necesidades de contexto largo y entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas intermedias repetidas (looped) y torre de vision |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4, MXFP8 (expertos); BF16 (atencion); GGUF Q8_0 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 19,5 GB), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo se basa en Inkling-2-Mini de Thinking Machines, una arquitectura de mezcla de expertos (MoE) con 24 capas en la que las capas intermedias se ejecutan tres veces (looping), lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Incorpora una torre de vision que habilita la entrada image-text-to-text, y utiliza cabezas de prediccion multi-token (MTP). Los tensores de los expertos enrutados se almacenan en NVFP4 y MXFP8, mientras que las proyecciones de atencion se mantienen en BF16.

El ajuste fino de CTRL-26B-A3B-All se realizo mediante LoRA (rango 32, alpha 32) sobre las proyecciones de query, key, value y salida con puerta de la atencion en las 24 capas, inicializado desde el adaptador de CTRL-26B-A3B. El entrenamiento consto de 2 epocas adicionales (352 pasos) sobre 2.814 filas unicas, con 16 ejemplos por paso y una tasa de aprendizaje de 1e-4. La perdida en el conjunto de validacion (held-out) fue de 1,974 en el paso 264 y 1,966 al final. El adaptador se fusiono en los tensores BF16 del checkpoint original, manteniendo los tensores de expertos NVFP4 y MXFP8 identicos byte a byte al modelo base. Los datos de entrenamiento incluyen 2.623 filas del conjunto expedient-agent-dataset, 239 filas de documentacion de Cohesity y 1 fila de expedient-engram, con 49 filas reservadas para validacion. Se utilizo la plantilla de chat de Inkling con esfuerzo de razonamiento minimo, calculando la perdida unicamente sobre la respuesta y sus tokens de fin de turno.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagenes y texto combinados (image-text-to-text), gracias a la torre de vision integrada.
- Razonamiento con esfuerzo configurable mediante la plantilla de chat: none, minimal, low, medium, high, xhigh, max (por defecto high).
- Conocimiento especializado en servicios de Expedient, base de conocimiento interna y respuestas de soporte tecnico.
- Conocimiento de documentacion de proveedores, como Cohesity (respaldo y recuperacion).
- Capacidad de responder sobre historia y politica a partir del registro documentado, heredada del modelo base (Propaganda_Eval fact mean 3,98/5).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno sobre servicios de Expedient y su base de conocimiento, respondiendo con esfuerzo de razonamiento minimo para respuestas factuales rapidas y directas, gracias a los 1M tokens de contexto que permiten incluir historiales largos y documentacion de referencia.
- Asistente de soporte tecnico interno: entrenado sobre respuestas de soporte y documentacion de proveedores (Cohesity), puede resolver consultas sobre respaldo y recuperacion de datos, integrandose en herramientas internas de helpdesk.
- Recuperacion aumentada de conocimiento (RAG) con contexto largo: la ventana de 1M tokens permite inyectar grandes volumenes de documentacion tecnica sin truncar, adecuado para consultas que requieren cruzar multiples documentos.
- Procesamiento de documentacion con imagenes: al aceptar entrada image-text-to-text, puede interpretar capturas de pantalla, diagramas de infraestructura o documentacion escaneada junto con la consulta textual.
- Generacion de respuestas de soporte para revision humana: el modelo produce respuestas factuales breves con esfuerzo minimo, utiles como borradores que un agente humano valida antes de enviar.
- Despliegue en infraestructura con GPU unica: el checkpoint de 19,5 GB en formato original y la version GGUF Q8_0 permiten servirlo con llama-server o transformers en entornos con recursos moderados, usando cuantizacion de expertos NVFP4 para reducir requisitos de memoria.

## Benchmarks y rendimiento

La model card indica que la evaluacion held-out de Expedient esta en curso y sus puntuaciones se anadiran proximamente. La tabla publicada muestra valores "pending" para Inkling 2 Mini (base), CTRL-26B-A3B y CTRL-26B-A3B-All en las 300 preguntas de validacion.

| Modelo | Correctas | Puntuacion media (0-2) |
|---|---:|---:|
| Inkling 2 Mini (base) | pendiente | pendiente |
| CTRL-26B-A3B | pendiente | pendiente |
| CTRL-26B-A3B-All | pendiente | pendiente |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en formato original ocupa 19,5 GB; al cargar con transformers 5.26, los expertos NVFP4 se expanden a BF16, requiriendo aproximadamente 53 GB de memoria.
- La version GGUF Q8_0 permite inferencia con llama-server; el comando de ejemplo usa `-ngl 99` para descargar todas las capas en GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de memoria, se requiere al menos una GPU con 24 GB para el formato original cuantizado y del orden de 48-80 GB para la expansion BF16 (A100 80GB, H100 80GB).
- Cabe en GPU de consumo: no disponible de forma explicita; el checkpoint original de 19,5 GB podria caber en GPUs de 24 GB (RTX 4090) si se mantiene el formato NVFP4 sin expansion, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-server con GGUF, y cualquier runtime compatible con el modelo base Inkling-2-Mini.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|---|
| CTRL-26B-A3B-All | 26,4B | 3,4B | 1M | Si | Apache-2.0 | Entrenado sobre todos los datasets de Expedient (2.814 filas) |
| CTRL-26B-A3B | 26,4B | 3,4B | 1M | Si | Apache-2.0 | Solo filas de primera parte (551 filas); perdida held-out 2,08 |
| CTRL-15B-A2.5B | 15B | 2,5B | 512K | No | Apache-2.0 | Atencion completa, historia documentada |
| CTRL-35B-A3B | 35B | 3B | 1M | Si | Apache-2.0 | Version preview, historia documentada |

## Limitaciones y advertencias

- El modelo esta especializado en conocimiento de Expedient y documentacion de Cohesity; su utilidad fuera de ese dominio depende del conocimiento general heredado de Inkling-2-Mini.
- Riesgo de alucinacion en consultas fuera del dominio de entrenamiento, especialmente con esfuerzo de razonamiento minimo, que prioriza respuestas breves sobre verificacion.
- La evaluacion held-out de Expedient aun no esta publicada, por lo que no hay metricas objetivas de calidad disponibles en el momento de la ficha.
- El conjunto de entrenamiento es muy reducido (2.814 filas), lo que limita la generalizacion y puede provocar sobreajuste a los formatos de respuesta de Expedient.
- Idiomas soportados no especificados; se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- La expansion de los expertos NVFP4 a BF16 al cargar con transformers incrementa los requisitos de memoria hasta unos 53 GB, lo que puede impedir el despliegue en GPUs de consumo.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Inkling-2-Mini y de los datos de terceros (documentacion de Cohesity) incluidos en el entrenamiento.
- El uso de la plantilla de chat y del parametro reasoning_effort es necesario para obtener el comportamiento esperado; ignorarlo puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Version GGUF: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All-GGUF
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- CTRL-26B-A3B (version first-party): https://huggingface.co/expedient-ai/CTRL-26B-A3B
- CTRL-0.6B: https://huggingface.co/expedient-ai/CTRL-0.6B
- CTRL-2B: https://huggingface.co/expedient-ai/CTRL-2B
- CTRL-15B-A2.5B: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- CTRL-27B: https://huggingface.co/expedient-ai/CTRL-27B
- CTRL-35B-A3B-Preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Repositorio de archivos: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All/tree/main
