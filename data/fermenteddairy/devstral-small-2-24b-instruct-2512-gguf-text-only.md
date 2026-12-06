# fermentedDairy/Devstral-Small-2-24B-Instruct-2512-GGUF-Text-Only

## Resumen

Devstral-Small-2-24B-Instruct-2512 es un modelo de lenguaje de 23.572 millones de parámetros (23,57B) especializado en tareas de ingeniería de software y uso de agentes, desarrollado por Mistral AI. Esta ficha concreta corresponde a la variante GGUF publicada por el usuario fermentedDairy bajo el identificador `fermentedDairy/Devstral-Small-2-24B-Instruct-2512-GGUF-Text-Only`, que es una conversión a formato GGUF (con cuantización Q4_K_M, según la model card) del modelo original de Mistral AI, derivada a su vez del repositorio de cuantizaciones de unsloth.

El modelo resuelve el problema de disponer de un LLM capaz de operar como agente de código (code agent) en entornos reales: edición de ficheros, ejecución de comandos, uso de herramientas y razonamiento multi-paso sobre repositorios. Su tamaño de ~24B lo sitúa en la franja de modelos que pueden desplegarse en hardware de gama alta de consumo o en una sola GPU profesional, lo que lo hace relevante para equipos que quieren ejecutar agentes de programación en local sin depender de APIs externas.

La relevancia de esta ficha concreta es acotada: se trata de una cuantización comunitaria (0 descargas, 0 likes en el momento de la consulta) pensada como prueba ("test only variant") de la cuantización Q4_K_M. Para uso en producción conviene referirse al modelo original de Mistral AI o al repositorio de cuantizaciones de unsloth, que son las fuentes canónicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; la model card indica Q4_K_M como variante de prueba |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna más allá de que se trata de un modelo de la familia Mistral (tags `mistral`, `mistral-common`) con 23,57B parámetros y pesos en safetensors en el modelo base. No se especifica si emplea atención con ventana deslizante, GQA, ni la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta (decodificación especulativa, atención lineal, etc.) en la información disponible.

Lo que sí puede afirmarse con los datos aportados es que el modelo base es `mistralai/Devstral-Small-2-24B-Instruct-2512`, un modelo de la línea Devstral orientada a agentes de software, y que esta ficha es una conversión GGUF derivada de la cuantización de unsloth. La model card del autor es mínima y se limita a indicar que es una "Q4_K_M test only variant". Cualquier detalle sobre el entrenamiento (número de tokens, mezcla de datos de código, fases de instrucción) debe consultarse en la model card del modelo original de Mistral AI, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional e instruccional (tag `conversational`).
- Orientación a tareas de código y agentes de software, por herencia del modelo base Devstral.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada, aunque es esperable en un modelo de la familia Devstral orientado a agentes.
- Razonamiento multi-paso y uso en pipelines de agentes: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles; no se listan idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el formato GGUF es compatible con endpoints de inferencia estándar.

## Casos de uso

- Asistente de programación en local: al ser un GGUF de ~24B en Q4_K_M, puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con GPU de gama alta, ofreciendo autocompletado y generación de código sin enviar el código a servicios externos.
- Agente de refactorización sobre repositorios: el modelo base está orientado a edición de ficheros y razonamiento sobre código; esta cuantización permite probar flujos de agente en local antes de escalar a infraestructura mayor.
- Revisión de código automatizada en CI: integrado en un pipeline que invoque el modelo vía API local (por ejemplo, con un servidor compatible con OpenAI), puede generar comentarios de revisión sobre diffs.
- Prototipado de agentes multi-paso: útil para validar orquestaciones de herramientas (lectura de ficheros, ejecución de comandos) en un entorno controlado antes de desplegar el modelo sin cuantizar.
- Evaluación de cuantizaciones: al ser una variante "test only", sirve para comparar la calidad de Q4_K_M frente al modelo original en tareas de código, midiendo la degradación introducida por la cuantización.
- Docencia y experimentación: permite a investigadores reproducir experimentos con un modelo de ~24B en hardware asequible, sin necesidad de GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, un modelo de 23,57B ocupa aproximadamente 13-15 GB de pesos, más overhead de contexto KV; se recomienda prever 16-20 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto razonable; A100 40/80 GB o H100 para el modelo sin cuantizar o contextos largos.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 3090, 4090) con Q4_K_M; en GPUs de 16 GB puede requerir offload parcial a CPU o cuantizaciones más agresivas (Q3, Q2), no incluidas en esta ficha.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o servidores con soporte de endpoints compatibles). vLLM y TGI no son la vía natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Devstral-Small-2-24B-Instruct-2512 (esta ficha, GGUF Q4_K_M) | 23,57B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria "test only" |
| mistralai/Devstral-Small-2-24B-Instruct-2512 (original) | 23,57B | no disponible | Apache 2.0 | safetensors | Modelo base canónico de Mistral AI |
| unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF | 23,57B | no disponible | Apache 2.0 | GGUF | Repositorio de cuantizaciones de referencia |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de otros fabricantes; la comparación se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Cuantización de prueba: la propia model card la describe como "Q4_K_M test only variant", por lo que no debe tratarse como un artefacto validado para producción.
- Repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- Degradación por cuantización: Q4_K_M introduce pérdida de precisión frente al modelo en safetensors; el impacto en tareas de código y agentes no está medido en la información disponible.
- Idiomas no declarados: no se especifica qué idiomas soporta; el uso en castellano no está garantizado.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo LLM, puede generar código o APIs inexistentes.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base original de Mistral AI, ya que esta ficha es una derivación.
- Tamaño del repo (388,6 GB): inusualmente grande para una sola cuantización Q4_K_M, lo que sugiere que el repositorio puede contener múltiples ficheros o artefactos adicionales; conviene revisar la lista de ficheros antes de descargar.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/fermentedDairy/Devstral-Small-2-24B-Instruct-2512-GGUF-Text-Only
- Modelo base original: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
