# 0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix-gguf

## Resumen

Ministral-3-3B-Instruct-2512-abliterix-gguf es una distribucion de cuantizaciones GGUF del modelo 0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix, una variante "abliterated" (sin censura, con las direcciones de rechazo suprimidas) de un modelo Ministral de 3B parametros afinado para instrucciones. El autor de la publicacion es el usuario 0xA50C1A1, que actua como redistribuidor del modelo base en formato GGUF optimizado para llama.cpp, con pesos de proyecciones de atencion, embeddings y capas de salida retenidos en Q8_0 para preservar calidad.

El modelo resuelve el problema de desplegar un modelo de 3B parametros en hardware modesto manteniendo el comportamiento de un modelo instructivo sin restricciones de rechazo, algo relevante para investigadores que estudian alineamiento, para desarrolladores que necesitan un modelo local sin filtros de contenido y para entornos de inferencia en CPU o GPU consumer. El repositorio incluye ademas un proyector de vision en Q8_0, lo que sugiere que el modelo base incorpora capacidad multimodal.

La relevancia actual radica en su tamano contenido (3.429.006.336 parametros reales), su licencia Apache 2.0 y la disponibilidad de cuantizaciones agresivas (IQ4_NL de 2,5 GB) que permiten ejecucion en equipos con poca VRAM. No se dispone de informacion detallada sobre la longitud de contexto, los datos de entrenamiento ni los idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral; detalles no disponibles) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (2,5 GB), NVFP4/FP8 (2,9 GB), Q8_0 (proyector de vision, 460 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de una variante de Ministral de 3B parametros. El nombre "Ministral-3-3B-Instruct-2512" sugiere una version de la familia Ministral (Mistral AI) de 3B parametros, afinada para instrucciones y con fecha de referencia 2512. La variante "abliterix" indica que se ha aplicado una tecnica de abliteration, que consiste en identificar y suprimir las direcciones en el espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos tipos de contenido.

El repositorio es una redistribucion en GGUF: no se ha reentrenado el modelo, sino que se han generado cuantizaciones con llama.cpp. La model card indica que los embeddings de tokens, las capas de salida y las proyecciones de atencion se mantienen en Q8_0 para preservar calidad, mientras que el resto de pesos se cuantiza a IQ4_NL o NVFP4/FP8. La presencia de un proyector de vision (mmproj) en Q8_0 indica que el modelo base incorpora un encoder visual, aunque no se detalla su arquitectura ni los datos de entrenamiento multimodal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Capacidad multimodal: el repositorio incluye un proyector de vision (mmproj) en Q8_0, lo que permite entrada de imagenes junto con texto si se usa el binario adecuado de llama.cpp.
- Comportamiento "abliterated": el modelo no aplica los rechazos tipicos del modelo instructivo original ante peticiones sensibles.
- Inferencia compatible con llama.cpp y con endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo instructivo tras eliminar las direcciones de rechazo, comparando respuestas con el modelo base original en experimentos controlados.
- Despliegue local en equipos con poca VRAM: la cuantizacion IQ4_NL (2,5 GB) permite ejecutar el modelo en GPUs consumer de 4-6 GB o incluso en CPU con llama.cpp, ideal para prototipos y demos offline.
- Procesamiento de documentos con imagenes: gracias al proyector de vision, se puede usar para extraer informacion de capturas, diagramas o formularios escaneados en un pipeline local sin dependencia de APIs externas.
- Generacion de texto sin filtros en entornos de investigacion creativa: escritura de ficcion, guiones o contenido que el modelo original rechazaria por sus politicas de seguridad, siempre que el uso cumpla la legislacion aplicable.
- Evaluacion de cuantizaciones: el repositorio ofrece IQ4_NL y NVFP4/FP8 con capas criticas en Q8_0, lo que permite comparar perdida de calidad frente al modelo en precision completa en tareas de generacion y vision.
- Asistente conversacional embebido: al ser un modelo de 3B con licencia Apache 2.0, se puede integrar en aplicaciones de escritorio o moviles que requieran un chatbot local con contexto conversacional, sin coste de API.
- Pruebas de robustez frente a jailbreaks: util para equipos de seguridad que quieran evaluar como responde un modelo sin censura a ataques adversariales y disenar defensas en capas superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con IQ4_NL, 2,9 GB con NVFP4/FP8 y en torno a 3,5-4 GB con Q8_0 (estimacion a partir del tamano de los ficheros; no confirmada por el autor).
- Proyector de vision: 460 MB adicionales en Q8_0 si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas; tambien en CPU gracias a llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-abliterix-gguf | 3,43 B | no disponible | Apache 2.0 | GGUF | Variante abliterated con vision; cuantizaciones IQ4_NL y NVFP4/FP8 |
| Ministral-3B-Instruct (original) | ~3 B | no disponible | no disponible | safetensors | Modelo base sin abliteration; rechaza contenido sensible |
| Llama 3.2 3B Instruct | 3,21 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con vision; licencia mas restrictiva |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0 sin vision en la variante de 3B |

La comparativa con Llama 3.2 3B y Qwen2.5-3B se ofrece como referencia de categoria (modelos de ~3B parametros), pero no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo es una variante abliterated: ha sido modificado para eliminar los rechazos de seguridad, lo que implica que puede generar contenido sensible, ofensivo o legalmente restringido. El uso en produccion requiere filtros y politicas de moderacion externas.
- La abliteration puede degradar capacidades generales (razonamiento, coherencia, instruction following) respecto al modelo instructivo original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion: como todo modelo de 3B parametros, la precision factografica es limitada y puede inventar datos, citas o referencias.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto; no se debe asumir un contexto largo sin verificarlo.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre difamacion, propiedad intelectual o material sensible; la responsabilidad recae en el desplegador.
- El repositorio es una redistribucion de terceros (usuario 0xA50C1A1) y no procede del desarrollador original del modelo base; la trazabilidad de la cadena de cuantizacion no esta verificada.
- El proyector de vision requiere una version de llama.cpp con soporte multimodal y el binario adecuado; no todos los frontends lo soportan.
- No se han publicado benchmarks ni evaluaciones de calidad de las cuantizaciones IQ4_NL o NVFP4/FP8 frente al modelo en precision completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix-gguf
- Modelo base: https://huggingface.co/0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix
- GGUF IQ4_NL: https://huggingface.co/0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-3B-Instruct-2512-abliterix-IQ4_NL.gguf
- GGUF NVFP4/FP8: https://huggingface.co/0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-3B-Instruct-2512-abliterix-nvfp4.gguf
- Proyector de vision Q8_0: https://huggingface.co/0xA50C1A1/Ministral-3-3B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-3B-Instruct-2512-abliterix-mmproj-Q8_0.gguf
