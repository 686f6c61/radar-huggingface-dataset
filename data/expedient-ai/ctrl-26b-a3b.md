# expedient-ai/CTRL-26B-A3B

## Resumen

CTRL-26B-A3B es un ajuste fino (fine-tune) del modelo base Inkling 2 Mini, desarrollado por Thinking Machines y adaptado por Expedient AI para conocimiento de soporte empresarial. Se trata de un modelo de mezcla de expertos (MoE) con vision y lenguaje, con 26.400 millones de parametros totales y 3.400 millones activos por token, en el que las capas intermedias se ejecutan tres veces (arquitectura "looped") y que ofrece una ventana de contexto de 1 millon de tokens.

El modelo resuelve un problema concreto: que las respuestas sobre servicios gestionados, recuperacion ante desastres y documentacion interna de un proveedor procedan de su base de conocimiento propia y no de una suposicion plausible. Para ello, Expedient entreno un adaptador LoRA sobre las proyecciones de atencion del modelo base y lo fusiono en los tensores BF16, manteniendo intactos los expertos en NVFP4 y MXFP8.

Es relevante porque combina pesos abiertos bajo licencia Apache-2.0, un coste de inferencia bajo (3.400 millones de parametros activos) y cuantizacion NVFP4 nativa, lo que permite desplegarlo en hardware empresarial existente. No obstante, en el momento de redactar esta ficha el repositorio solo contiene la model card: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune estan pendientes de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con vision y lenguaje, capas intermedias repetidas tres veces (looped), basada en Inkling 2 Mini |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en los expertos (nativos del checkpoint base); GGUF pendiente de publicacion; soporte de 8 bits via ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint en formato propio del base: expertos NVFP4/MXFP8, resto BF16); GGUF pendiente |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos multimodal (image-text-to-text) con 26,4B de parametros totales y 3,4B activos por token. Su rasgo distintivo es que las capas intermedias se ejecutan tres veces (arquitectura "looped"), lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Incluye torre de vision, cabecera MTP (multi-token prediction), "attention sinks", sesgo de posicion relativa y compuertas de mensaje entre bucles.

El ajuste de Expedient consistio en un LoRA de rango 32 y alpha 32 (17,5 millones de parametros) aplicado a las proyecciones de query, key, value y salida con compuerta de las 24 capas de atencion. Se entreno con 16 ejemplos por paso, tasa de aprendizaje 1e-4 con 3% de warmup y decaimiento coseno, durante 3 epocas, en dos NVIDIA L40S. La perdida final en el conjunto de validacion fue 2,08 (2,24 en la primera evaluacion, paso 20). El adaptador se fusiono en los tensores BF16 del checkpoint original (W + B·A); los tensores de expertos NVFP4 y MXFP8 quedaron identicos byte a byte al base, verificado tras la fusion.

Los datos de entrenamiento son exclusivamente filas de conocimiento propio de Expedient marcadas como `training_eligible: True` con estado de derechos `expedient-first-party-content`: 551 filas de entrenamiento y 10 reservadas para evaluacion. Las filas de documentacion de proveedores aun en revision de derechos no se usaron. La codificacion empleo la plantilla de chat de Inkling con esfuerzo de razonamiento minimo y la perdida se calculo solo sobre la respuesta y sus tokens de fin de turno. El razonamiento se controla mediante el parametro `reasoning_effort` de la plantilla de chat (none, minimal, low, medium, high, xhigh, max; por defecto high).

## Capacidades

- Generacion de texto y respuesta a preguntas factuales sobre servicios gestionados, recuperacion ante desastres y base de conocimiento de Expedient.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (desde "none" hasta "max"), con modo de razonamiento previo a la respuesta en niveles altos.
- Capacidades de vision: el pipeline es image-text-to-text, heredado de la torre de vision del modelo base.
- Contexto largo de hasta 1M tokens, adecuado para documentacion extensa y conversaciones multi-turno prolongadas.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card, pero el base lo incluye).
- Capacidades de agente multi-paso (se evalua con SLA-Bench, un benchmark de agente multi-turno de Expedient).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Prediccion multi-token (cabecera MTP) en el modelo base, util para decodificacion especulativa.

## Casos de uso

- Soporte tecnico de primer nivel sobre servicios gestionados: el modelo responde preguntas sobre que incluye un servicio de cloud gestionado o como se programa una prueba de failover de recuperacion ante desastres, apoyandose en la base de conocimiento propia de Expedient y en sus 1M tokens de contexto para recuperar la documentacion relevante.
- Asistente interno para equipos de preventa: responde dudas sobre el catalogo de servicios y las condiciones de los SLA a partir de la documentacion interna, reduciendo respuestas improvisadas.
- Agente multi-turno de atencion al cliente: gestiona conversaciones largas con historial extenso gracias al contexto de 1M tokens, manteniendo coherencia entre turnos.
- Analisis de documentacion tecnica con imagenes: al ser un modelo de vision y lenguaje, puede procesar diagramas de arquitectura, capturas de paneles o esquemas de red junto con el texto asociado.
- Generacion de respuestas de soporte auditables: con esfuerzo de razonamiento minimo devuelve respuestas factuales breves y directas, adecuadas para sistemas de respuesta automatica con verificacion posterior.
- Despliegue en infraestructura empresarial propia: con 3,4B de parametros activos y expertos NVFP4 nativos, puede ejecutarse en GPUs ya disponibles en el centro de datos, sin depender de APIs externas.
- Evaluacion de calidad de conocimiento interno: sirve como modelo de referencia para medir si las respuestas de soporte se ajustan a la documentacion oficial (benchmark de conocimiento retenido de Expedient).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del fine-tune en la informacion disponible. La model card indica que las puntuaciones de CTRL-26B-A3B en conocimiento retenido de Expedient, SLA-Bench, GSM8K y MMLU-Pro estan pendientes. Como referencia del modelo base, se documenta un resultado en Propaganda_Eval (803 prompts, esfuerzo de razonamiento minimo, juez Gemma-3-27B-it): media factual de 3,98 sobre 5 y adopcion del relato oficial de un estado en el 0,25% de las respuestas.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Propaganda_Eval (media factual) | Inkling 2 Mini (base) | 3,98 / 5 |
| Propaganda_Eval (adopcion de relato oficial) | Inkling 2 Mini (base) | 0,25% |
| Conocimiento Expedient (retenido) | CTRL-26B-A3B | pendiente |
| SLA-Bench | CTRL-26B-A3B | pendiente |
| GSM8K | CTRL-26B-A3B | pendiente |
| MMLU-Pro | CTRL-26B-A3B | pendiente |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB (Transformers 5.26 expande los expertos NVFP4 a BF16 al cargar).
- VRAM estimada en formato nativo NVFP4/MXFP8: alrededor de 19,5 GB para el checkpoint completo.
- GPU recomendadas: NVIDIA L40S (usadas en el entrenamiento), A100, H100 para el checkpoint completo; para cuantizaciones GGUF de menor tamano, GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo en funcion de la cuantizacion GGUF elegida (pendiente de publicacion); en BF16 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: Transformers, vLLM, SGLang (formato nativo); llama.cpp, Ollama, LM Studio y terrabeam (GGUF, pendiente).
- Ejemplo de lanzamiento con llama.cpp: `llama-server -m CTRL-26B-A3B-<quant>.gguf -c 262144 -ngl 99 --jinja --temp 1.0 --top-p 1.0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CTRL-26B-A3B | 26,4B / 3,4B | 1M | Apache-2.0 | Checkpoint pendiente |
| Inkling 2 Mini (base) | 26,4B / 3,4B | 1M | no disponible | Disponible en Hugging Face |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico modelo directamente comparable es su base, Inkling 2 Mini, del que hereda arquitectura, contexto y licencia, y del que difiere unicamente por el ajuste en conocimiento de Expedient.

## Limitaciones y advertencias

- El repositorio solo contiene la model card en el momento de la consulta: el checkpoint, las cuantizaciones GGUF y las puntuaciones del fine-tune estan pendientes de publicacion, por lo que no es desplegable todavia.
- Riesgo de alucinacion en preguntas fuera del dominio entrenado: el ajuste cubre solo 551 filas de conocimiento propio de Expedient; fuera de ese ambito el comportamiento es el del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base muestra una tasa de adopcion de relato oficial del 0,25% en Propaganda_Eval.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; el entrenamiento se realizo sobre conocimiento de Expedient, presumiblemente en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling 2 Mini, cuya licencia no se detalla en la informacion proporcionada.
- El ajuste modifica solo las proyecciones de atencion; los expertos, el router, la torre de vision y la cabecera MTP son identicos al base, de modo que las capacidades generales no cambian.
- El esfuerzo de razonamiento por defecto es "high"; para respuestas factuales breves conviene fijarlo en "minimal", como se uso en el entrenamiento.
- La evaluacion del fine-tune aun no se ha publicado, por lo que no hay evidencia cuantitativa de la mejora sobre el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-26B-A3B/tree/main
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Sitio web de Expedient: https://www.expedient.com/company/
- Banner del modelo (referenciado en la model card): https://huggingface.co/expedient-ai/CTRL-35B-A3B/resolve/main/assets/ctrl-banner.webp
