# mesutfelat/Kervan-Bilge-9B-Instruct-GGUF

## Resumen

Kervan-Bilge-9B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Kervan-Bilge-9B-Instruct, un modelo de chat de 9.031.693.312 parametros afinado por el autor de la comunidad mesutfelat a partir de Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Esta pensado para generacion de texto conversacional en turco como idioma principal, con soporte adicional de ingles, y anade modo de razonamiento opcional (etiquetas think) y llamadas a herramientas (tool calling).

El repositorio publica cuatro ficheros cuantizados (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para su uso con llama.cpp, ademas de la referencia a los pesos completos de 18,1 GB. La relevancia practica es doble: por un lado, permite ejecutar un modelo de 9B en hardware de consumo o en servidores modestos; por otro, el autor documenta de forma inusual y transparente las perdidas de cuantizacion frente al original en precision completa, con metricas de coincidencia de siguiente token, peticiones de herramientas, conocimiento y chat.

La ficha debe leerse con cautela: el autor advierte explicitamente de defectos conocidos (repeticiones, errores en tool calls, confusión sobre su propio origen y consejos potencialmente inseguros) y de que el modelo no es una version oficial de Bilge ni esta respaldado por TÜBİTAK o TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base Bilge-9B pertenece a la familia Bilge-9B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 9.031.693.312 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en los metadatos; los ejemplos oficiales usan -c 8192 |
| Tipos de cuantizacion | Q8_0 (9,6 GB), Q6_K (7,4 GB), Q5_K_M (6,4 GB), Q4_K_M (5,5 GB); referencia a pesos completos de 18,1 GB |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, que incorpora Apache 2.0 con terminos adicionales) |
| Formato de pesos | GGUF (convertidos desde los safetensors del modelo base; no se publican safetensors en este repo) |

Otros datos del repositorio: tamano total del repo 29,0 GB; libreria gguf; pipeline text-generation; creado el 24 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se publican en la informacion disponible detalles sobre la arquitectura interna del modelo base Bilge-9B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, metodo de alineacion como RLHF o DPO). Lo que si se documenta es que el modelo deriva de Bilge-9B-base de TÜBİTAK BİLGEM y que la version Kervan-Bilge-9B-Instruct fue convertida a GGUF y cuantizada por el autor, sin aplicar matriz de importancia (importance matrix) en el proceso de cuantizacion.

Los cambios tecnicos respecto a una conversion estandar son dos: la plantilla de chat ya escribe el token de inicio, por lo que no se anade automaticamente; y los tokens de tool call se marcan como visibles para que los programas no los eliminen. El tokenizer y la plantilla de chat se verificaron contra el original: 2.412 textos en turco produjeron los mismos tokens y 85 conversaciones (con y sin herramientas y razonamiento) generaron el mismo prompt.

## Capacidades

- Generacion de texto en formato conversacional multi-turno, con soporte de system prompt (la plantilla añade uno por defecto con nombre y origen del modelo si el usuario no proporciona el suyo).
- Modo de razonamiento opcional mediante etiquetas think; en llama.cpp viene activado por defecto y se desactiva con `--reasoning off` o con `"chat_template_kwargs": {"enable_thinking": false}` por peticion.
- Tool calling / function calling: se envian herramientas a `/v1/chat/completions` y las llamadas se devuelven en `tool_calls`; el autor recomienda revisar cada llamada antes de ejecutarla.
- Especializacion en turco (idioma principal) con capacidad adicional en ingles.
- Resolucion de cuestiones de matematicas e instrucciones basicas, aunque con rendimiento modesto (34 de 60 en matematicas y 35 de 60 en instrucciones para Q4_K_M en las pruebas del autor).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en turco: el modelo esta disenado como chat en turco con plantilla validada contra el original, por lo que sirve para atencion al usuario en aplicaciones cuyo publico principal use turco, siempre con limite de tokens fijado para contener las repeticiones conocidas.
- Integracion de tool calling en backend: a traves de `llama-server` y el endpoint `/v1/chat/completions`, el modelo devuelve `tool_calls` en formato interpretable, lo que permite conectarlo a funciones internas (consultas a bases de datos, creacion de tickets, etc.) validando cada llamada antes de ejecutarla.
- Prototipado local en portatil o estacion de trabajo: con Q4_K_M (5,5 GB) o Q5_K_M (6,4 GB) se puede ejecutar con llama.cpp en GPU de consumo de 8-12 GB, util para desarrolladores que quieran probar un modelo turco sin depender de la nube.
- Clasificacion y extraccion de informacion en turco: las pruebas del autor sobre 200 preguntas de conocimiento y 90 de chat con respuestas greedy y sin razonamiento indican un comportamiento util para tareas acotadas de respuesta directa, aunque no para conocimiento abierto fiable.
- Generacion de contenido en turco con system prompt personalizado: si se define un system prompt propio, la plantilla no anade el predeterminado, lo que permite fijar el rol, idioma y restricciones del asistente en aplicaciones editoriales o de soporte.
- Evaluacion y comparacion de cuantizaciones: el repositorio documenta coincidencia de siguiente token (94,9% para Q4_K_M, 96,8% para Q5_K_M, 97,2% para Q6_K, 99,1% para Q8_0) y puntuaciones de herramientas, conocimiento y chat por fichero, lo que permite elegir el trade-off de memoria frente a fidelidad de forma empirica.
- Entrenamiento o evaluacion de pipelines de agentes: como soporta razonamiento opcional y herramientas, sirve de banco de pruebas para agentes multi-paso sencillos, siempre con control estricto de bucles y verificacion de llamadas.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica, en cambio, resultados internos de control de calidad por cuantizacion frente al modelo original en precision completa. Todos con respuestas greedy y razonamiento desactivado; el original se ejecuto en MLX y vLLM y los ficheros GGUF en llama.cpp.

| Fichero | Tamano | Coincidencia siguiente token | Peticiones de herramientas | Conocimiento | Chat |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,6 GB | 99,1% | 128/160 | 116/200 | 54/90 |
| Q6_K | 7,4 GB | 97,2% | 129/160 | 115/200 | 51/90 |
| Q5_K_M | 6,4 GB | 96,8% | 128/160 | 116/200 | 49/90 |
| Q4_K_M | 5,5 GB | 94,9% | 127/160 | 114/200 | 54/90 |
| Original, precision completa | 18,1 GB | - | 130/160 | 115/200 | 54/90 |

Datos adicionales de Q4_K_M: 34 de 60 en matematicas (original 35 de 60) y 35 de 60 en instrucciones (original 34 de 60). El autor insiste en que estas cifras son controles para detectar danos por cuantizacion, no un benchmark; diferencias de unas pocas respuestas son normales.

La comparacion publicada con Defne se ejecuto sobre los pesos originales, no sobre estos ficheros GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q4_K_M, 6,4 GB para Q5_K_M, 7,4 GB para Q6_K y 9,6 GB para Q8_0, a lo que hay que sumar 1-2 GB de margen para el contexto segun recomienda el autor.
- GPU recomendadas: para Q8_0 caben tarjetas de 16-24 GB (RTX 4090, A10, L4); para cuantizaciones Q4_K_M a Q6_K basta una GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 con margen amplio).
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 8 GB de VRAM usando Q4_K_M y contexto moderado; tambien es viable la ejecucion en CPU via llama.cpp, con la penalizacion de rendimiento habitual.
- Opciones de despliegue: llama.cpp (obligatorio build del 11 de diciembre de 2026 o posterior; probado con b13368); `llama-cli` y `llama-server`. Ollama y LM Studio no han sido probados por el autor y requieren una version que incluya el soporte de Bilge (Ollama 0.40.22 y anteriores carecen de el).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Comandos de referencia del autor: `llama-cli -hf mesutfelat/Kervan-Bilge-9B-Instruct-GGUF:Q4_K_M --reasoning off` y `llama-server -hf mesutfelat/Kervan-Bilge-9B-Instruct-GGUF:Q4_K_M --reasoning off -c 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kervan-Bilge-9B-Instruct-GGUF | 9,03B | No disponible (ejemplos con -c 8192) | Herramientas 127-129/160; conocimiento 114-116/200; chat 49-54/90 en GGUF | bilge-community-1.0 | GGUF en Hugging Face |
| Kervan-Bilge-9B-Instruct (original) | 9,03B | No disponible | Herramientas 130/160; conocimiento 115/200; chat 54/90 | bilge-community-1.0 | Pesos completos en Hugging Face |
| Defne | No disponible | No disponible | Referenciado en la comparativa publicada del autor, sin cifras en la informacion disponible | No disponible | No disponible |

La unica comparacion adicional mencionada por el autor es con Defne, pero los resultados y especificaciones de ese modelo no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Repeticion: el modelo se repite a veces; el autor recomienda fijar un limite de tokens en la generacion.
- Errores en tool calls: las llamadas a herramientas pueden ser incorrectas; hay que verificar cada llamada antes de ejecutarla.
- Confusion de origen: el modelo puede equivocarse sobre su propio origen y, de hecho, la plantilla inyecta un system prompt por defecto con nombre y origen si el usuario no define uno propio.
- Consejos potencialmente inseguros: el autor advierte de que el modelo puede dar recomendaciones no seguras.
- Alucinacion: con 114-116 respuestas correctas de 200 preguntas de conocimiento, la tasa de error es notable; no es adecuado para tareas que exijan fiabilidad factual alta.
- Razonamiento y comparativas: todos los resultados que comparan Kervan con otros modelos se obtuvieron con el modo de razonamiento desactivado; activarlo cambia el comportamiento y no esta documentado en las pruebas.
- Restricciones de licencia: la licencia bilge-community-1.0 incorpora Apache 2.0 con terminos adicionales (ficheros LICENSE, NOTICE y TRADEMARK.md copiados del modelo base) y sus terminos de uso aceptable aplican tanto al modelo como a sus salidas; revisarlos antes de uso comercial.
- Independencia: es un modelo comunitario, no una version oficial de Bilge ni aprobado, probado, certificado o respaldado por TÜBİTAK o TÜBİTAK BİLGEM.
- Compatibilidad de runtime: requiere llama.cpp del 11 de diciembre de 2026 o posterior; versiones anteriores fallan con `unknown pre-tokenizer type: 'bilge'`. Ollama 0.40.22 y anteriores tampoco lo soportan.
- Cobertura idiomatica: solo tr y en; no hay informacion sobre otros idiomas.
- Cuantizacion: los ficheros se generaron sin importance matrix, lo que puede afectar de forma desigual a capas concretas.
- Repositorio recien creado (24 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion independiente de la comunidad.

## Enlaces

- GGUF en Hugging Face: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-GGUF
- Modelo base (pesos completos): https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Licencia Bilge: https://bilge.gov.tr/license
- Ficheros de licencia en el repo: LICENSE, NOTICE, TRADEMARK.md (en la raiz del repositorio)
- Ficheros GGUF: Kervan-Bilge-9B-Instruct-Q8_0.gguf, Kervan-Bilge-9B-Instruct-Q6_K.gguf, Kervan-Bilge-9B-Instruct-Q5_K_M.gguf, Kervan-Bilge-9B-Instruct-Q4_K_M.gguf
