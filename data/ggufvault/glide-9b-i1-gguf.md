# ggufvault/GLiDE-9B-i1-GGUF

## Resumen

GLiDE-9B-i1-GGUF es una version cuantizada en formato GGUF del modelo fastino/GLiDE-9B, publicada por ggufvault el 27 de diciembre de 2026. El modelo base es un transformer causal de tipo decoder-only con arquitectura Qwen3_5 (clase `Qwen3_5ForCausalLM`, `qwen3_5_text`), orientado a generacion de texto conversacional y clasificacion/toma de decisiones, con una ventana de contexto maxima de 262.144 tokens.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 9B parametros con contexto muy largo en hardware de consumo mediante cuantizacion no lineal IQ4_NL generada con imatrix de llama.cpp. El repositorio incluye la plantilla de chat ChatML embebida en los metadatos del GGUF, con soporte para modo razonamiento configurable (niveles xhigh, medium y low) y para llamadas a herramientas.

El modelo cuenta con 8.953.803.264 parametros en pesos completos (los metadatos de la model card indican 7,94B, lo que sugiere discrepancia entre el conteo del Hub y la ficha del cuantizador). La licencia es "other", sin terminos comerciales explicitados en la informacion disponible, por lo que cualquier uso en produccion requiere revisar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, Qwen3_5ForCausalLM (`qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (metadatos Hub); la model card indica 7,94B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL (cuantizacion no lineal con proteccion Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); repo de 6,5 GB |
| Modelo base | fastino/GLiDE-9B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), embebida en `tokenizer.chat_template` (8.952 caracteres) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Runtimes compatibles | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5 para modelos de texto, es decir, un transformer causal decoder-only con atencion completa estandar y soporte nativo de plantilla ChatML. La model card del cuantizador no detalla el numero de capas, dimensiones ocultas, cabeceras de atencion ni si se emplea atencion lineal o hibrila; estos datos no estan disponibles en la informacion proporcionada. El contexto de 262.144 tokens es el valor declarado por el cuantizador y coincide con las capacidades habituales de la familia Qwen3_5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de post-entrenamiento del modelo base fastino/GLiDE-9B. La unica innovacion tecnica documentada en esta ficha es la cuantizacion: se emplea imatrix (matriz de importancia) junto con cuantizacion no lineal IQ4_NL de llama.cpp, con proteccion Q8_0 en los tensores de salida y embedding para preservar calidad en capas sensibles. La plantilla de chat incluye soporte para niveles de esfuerzo de razonamiento configurables (xhigh por defecto, medium y low) mediante el parametro `reasoning_effort`, lo que sugiere que el modelo base fue entrenado con modo de razonamiento y etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento configurable mediante el parametro `reasoning_effort` (xhigh, medium, low); el nivel xhigh induce cadenas de razonamiento mas extensas.
- Soporte de tool calling / function calling mediante el formato `<tools>` en el mensaje de sistema y `<tool_call>` en la respuesta del asistente.
- Clasificacion y toma de decisiones (etiquetas `decision-model` y `classification` en el repositorio).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones de muchas iteraciones.
- Capacidades de vision y video: la plantilla Jinja2 incluida contempla elementos `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, lo que indica que el modelo base soporta entradas multimodales; no obstante, no se especifica en la model card del cuantizador si esta version GGUF conserva los pesos del proyector multimodal.
- Capacidades multilingues: no disponibles (no se listan idiomas en los metadatos).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar historiales completos de cliente, politicas internas y base de conocimiento sin truncamiento agresivo.
- Analisis de documentos extensos: clasificacion y resumen de contratos, informes tecnicos o expedientes largos, aprovechando la ventana de 256K tokens y el modo de razonamiento configurable para tareas de alta precision.
- Agentes con tool calling en local: integracion en flujos de automatizacion donde el modelo invoca funciones externas mediante el formato `<tool_call>` y decide el siguiente paso en funcion del resultado.
- Clasificacion y enrutamiento de tickets: el modelo esta etiquetado como `decision-model` y `classification`, por lo que es adecuado para asignar categorias, prioridades o departamentos a partir de texto libre.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: al estar cuantizado en IQ4_NL (6,5 GB de repo), puede ejecutarse en portatiles con 8-16 GB de RAM o VRAM mediante Ollama o LM Studio, con soporte de plantilla de chat ya embebida.
- Generacion de codigo y asistencia de programacion en IDE: el modelo puede integrarse en asistentes locales tipo Open WebUI o Jan para autocompletado y explicacion de codigo, siempre que se valide su rendimiento en tareas de codigo (no hay benchmarks disponibles).
- Procesamiento por lotes en pipelines de texto: generacion de resumenes, extraccion de entidades o generacion de respuestas a partir de corpus largos en entornos con requisitos de privacidad, donde los datos no pueden salir a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 6,5 GB, correspondiente a la cuantizacion IQ4_NL. Se estima un consumo de entre 6 y 8 GB de VRAM o memoria unificada para pesos, mas el espacio de la cache KV, que crece linealmente con la longitud de contexto y puede requerir decenas de GB adicionales si se usa la ventana completa de 262.144 tokens.
- GPU recomendadas: no se especifican en la model card. Por tamano (9B en IQ4_NL), cabria en GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090, y en GPUs de datacenter como A10, L4, A100 o H100 para contextos largos.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM para contextos moderados; para contextos cercanos a 256K se requiere hardware con mas memoria o tecnicas de offloading de cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun los tags y la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/GLiDE-9B-i1-GGUF | 8,95B (7,94B segun ficha) | 262.144 | IQ4_NL (imatrix) | other | Hugging Face (GGUF) |
| fastino/GLiDE-9B (base) | no disponible en esta ficha | 262.144 segun el cuantizador | pesos completos | other | Hugging Face |
| Modelos Qwen3_5 de tamano similar | no disponible en esta ficha | no disponible | varias | no disponible | Hugging Face |

No se dispone de datos de rendimiento (benchmarks) ni de especificaciones detalladas de modelos comparables en la informacion proporcionada para realizar una comparativa cuantitativa. La comparativa se limita a parametros, contexto y licencia declarados.

## Limitaciones y advertencias

- Licencia "other": no se explicitan los terminos de uso comercial; es obligatorio revisar la licencia del modelo base fastino/GLiDE-9B antes de usar en produccion.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados, por lo que la calidad en castellano no esta garantizada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de alucinacion; en tareas de decision y clasificacion se recomienda validacion humana.
- La cuantizacion IQ4_NL introduce perdida de precision respecto a los pesos completos; el impacto exacto en calidad no esta documentado.
- La ventana de 262.144 tokens es el maximo declarado, pero el uso efectivo de contextos muy largos puede degradar el rendimiento y requiere gran cantidad de memoria para la cache KV.
- El soporte multimodal (vision/video) aparece en la plantilla Jinja2 del modelo base, pero no se confirma que el GGUF cuantizado incluya los pesos del proyector; no debe asumirse la capacidad de vision sin verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el mismo dia de la ficha; se recomienda validar la integridad de los archivos antes de desplegar.
- Discrepancia entre el numero de parametros declarado en los metadatos del Hub (8.953.803.264) y en la model card (7,94B); conviene comprobar el conteo real al cargar el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GLiDE-9B-i1-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
