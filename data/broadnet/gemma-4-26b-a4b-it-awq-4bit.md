# Broadnet/gemma-4-26B-A4B-it-AWQ-4bit

## Resumen

Broadnet/gemma-4-26B-A4B-it-AWQ-4bit es una cuantizacion de 4 bits en formato AWQ del modelo Google Gemma 4 26B-A4B IT, publicada por el usuario Broadnet para su uso directo en vLLM. El modelo base es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, con capacidad de vision (pipeline image-text-to-text) y entrenado para conversacion e instrucciones. La cuantizacion reduce el peso del fichero a 16,01 GiB, lo que permite servirlo en una GPU de 24 GB como una RTX 3090 con una ventana de 65.536 tokens y cache compartida para multiples usuarios.

La relevancia de esta version radica en que el autor no se limita a aplicar AWQ: entrena las escalas y la capa de clipping capa por capa contra el modelo de 16 bits, mantiene en 16 bits las capas feed-forward compartidas, la cabeza de salida, los embeddings, el router de expertos y la torre de vision, y calibra sobre chat, codigo, razonamiento, llamadas a herramientas, documentos largos y texto en 100 idiomas. La version 2, publicada el 30 de diciembre de 2026, corrige la primera release (que cuantizaba tambien esas capas) y mejora la fidelidad en marcas de citacion poco frecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | 26.000 millones (segun el nombre del modelo base; no verificado) |
| Parametros activos | Aproximadamente 4.000 millones (segun el nombre del modelo base; no verificado) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo con vLLM; el modelo base soporta documentos de hasta 49.000 tokens segun las pruebas del autor |
| Tipos de cuantizacion | AWQ 4 bits (grupos de 32, simetrica) para atencion y todos los expertos; capas compartidas, cabeza de salida, embeddings, router y torre de vision en 16 bits |
| Idiomas soportados | No disponible (calibrado con texto en 100 idiomas; pruebas de traduccion a 12 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM 0.30 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion y todos los expertos cuantizados a 4 bits en grupos de 32 con cuantizacion simetrica. Las capas feed-forward compartidas, la cabeza de salida, los embeddings, el router de expertos y la torre de vision se mantienen en 16 bits. El tokenizador y la plantilla de chat son los originales de Google, sin modificaciones. La cuantizacion AWQ se complementa con un entrenamiento capa por capa de las escalas y de la capa de clipping contra el modelo de 16 bits, calibrado sobre datos de chat, codigo, razonamiento, llamadas a herramientas, documentos largos y texto en 100 idiomas.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el uso de decodificacion especulativa mediante el modelo borrador de Google (metodo MTP, 4 tokens especulativos), que acelera la generacion con razonamiento hasta 229 tokens por segundo para un usuario y 854 tokens por segundo en total con ocho peticiones simultaneas.

## Capacidades

- Generacion de texto conversacional e instrucciones en modo chat.
- Razonamiento y modo de pensamiento (etiquetas think), con parser de razonamiento especifico para Gemma 4 en vLLM.
- Generacion de codigo: 566 de 582 problemas de programacion resueltos en las pruebas del autor.
- Matematicas de nivel escolar: 240 de 250 problemas resueltos.
- Comprension de imagenes y texto (image-text-to-text) mediante la torre de vision en 16 bits.
- Salida JSON estricta cuando se envia un esquema en la peticion: 240 de 240 instrucciones con JSON estricto correctas.
- Llamadas a herramientas y function calling, con parser de tool calling incluido en vLLM.
- Procesamiento de documentos largos: preguntas sobre documentos de 20.000 y 49.000 tokens con 210 de 280 respuestas correctas.
- Citas con marcas especiales (por ejemplo, marcas del tipo ⟦#12⟧): 318 de 318 respuestas con todas las marcas limpias.
- Traduccion a 12 idiomas y dialectos con COMET-22 de 82,70 sobre 2.400 pasajes.
- Capacidades multilingues amplias (calibracion en 100 idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto en una GPU de 24 GB, con 112.000 tokens de cache KV compartida entre usuarios, lo que permite atender varias sesiones simultaneas con historial largo.
- Generacion de codigo en produccion: con 566 de 582 problemas resueltos y soporte de tool calling y parser de Gemma 4 en vLLM, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y automatizacion de tareas de programacion.
- Asistentes con salida estructurada: la tasa de 240 de 240 en JSON estricto lo hace adecuado para extraccion de datos, formularios, clasificacion y cualquier flujo que requiera respuestas parseables con esquema.
- Analisis de documentos largos: con respuestas correctas en 210 de 280 preguntas sobre documentos de 20.000 y 49.000 tokens y solo 8 de 280 respuestas sin terminar, sirve para resumen y QA sobre contratos, informes o expedientes extensos.
- Asistentes multimodales: la torre de vision en 16 bits permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos de soporte tecnico y documentacion.
- Traduccion y localizacion: COMET-22 de 82,70 en 12 idiomas y dialectos lo hace util para traduccion automatica de contenido con control de calidad.
- Agentes con razonamiento multi-paso: el modo de pensamiento con parser de razonamiento y la decodificacion especulativa (hasta 229 tokens por segundo para un usuario) permiten agentes que planifican y llaman a herramientas en produccion.
- Despliegue en hardware de gama alta de consumo: al caber en una RTX 3090 de 24 GB con 16,01 GiB de pesos, es viable para equipos de desarrollo y prototipado sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados medidos por el autor en vLLM sobre una RTX 3090 (350 W), con las mismas peticiones y el muestreo recomendado por Google para Gemma 4 (temperatura 1.0, top_p 0.95, top_k 64).

| Prueba | Este fichero (16,01 GiB) | AWQ 4 bits habitual (16,01 GiB) |
|---|---:|---:|
| Problemas de programacion resueltos, de 582 | 566 | 560 |
| Matematicas de nivel escolar, de 250 | 240 | 238 |
| Instrucciones con JSON estricto, de 240 | 240 | 240 |
| Preguntas sobre documentos de 20.000 y 49.000 tokens, correctas de 280 | 210 | 205 |
| Los mismos documentos, respuestas que nunca terminaron, de 280 | 8 | 18 |
| Respuestas de compra que citan lineas con marcas como ⟦#12⟧, todas limpias, de 318 | 318 | 312 |
| Respuestas juzgadas a ciegas, 72 tareas, 0 a 100 | 74,8 | 77,7 |
| Traduccion a 12 idiomas y dialectos, COMET-22, 2.400 pasajes | 82,70 | 82,66 |

| Velocidad, tokens por segundo (2.048 de entrada, 256 de salida) | Este fichero | AWQ 4 bits habitual |
|---|---:|---:|
| Escritura, una peticion | 141 | 141 |
| Escritura, ocho a la vez | 553 | 553 |
| Lectura del prompt | 9.116 | 8.916 |

Con el modelo borrador de Google activado, generacion con razonamiento: 229 tokens por segundo para un usuario, 171 por usuario con cuatro y 144 por usuario con ocho (854 en total).

## Requisitos de hardware

- VRAM estimada para inferencia: 16,01 GiB de pesos en 4 bits AWQ; en una tarjeta de 24 GB con `--gpu-memory-utilization 0.94` y `--max-model-len 65536` quedan 112.000 tokens de cache KV compartida entre todos los usuarios.
- GPU recomendadas: RTX 3090 de 24 GB validada por el autor; cualquier GPU con al menos 24 GB de VRAM (RTX 4090, A10, L4 de 24 GB, A100, H100). No se proporcionan datos para GPUs de menor capacidad.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB (medida de referencia del autor) y en tarjetas de 24 GB o superiores.
- Opciones de despliegue: vLLM 0.30 (soporte nativo, con parsers `gemma4` para razonamiento y tool calling); decodificacion especulativa con `--speculative-config` y el modelo `google/gemma-4-26B-A4B-it-assistant` (metodo MTP, 4 tokens especulativos). No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 141 tokens por segundo en escritura con una peticion, 553 tokens por segundo con ocho; lectura de prompt a 9.116 tokens por segundo. Con especulacion y razonamiento: 229 tokens por segundo para un usuario, 171 con cuatro y 144 con ocho (854 en total). Con especulacion en 24 GB, limitar a `--max-num-seqs 16`, lo que deja 68.000 tokens de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Broadnet/gemma-4-26B-A4B-it-AWQ-4bit | 26B totales, ~4B activos (no verificado) | 65.536 tokens en la configuracion de ejemplo | AWQ 4 bits, 16,01 GiB | Apache 2.0 | Hugging Face, 51 descargas, 0 likes |
| AWQ 4 bits habitual de Gemma 4 26B-A4B IT | 26B totales, ~4B activos | No disponible | AWQ 4 bits, 16,01 GiB | Apache 2.0 | No disponible |
| google/gemma-4-26B-A4B-it (16 bits) | 26B totales, ~4B activos | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face (modelo base) |
| google/gemma-4-26B-A4B-it-assistant | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo borrador para especulacion) |

En las pruebas del autor, esta cuantizacion supera al AWQ 4 bits habitual en programacion (566 frente a 560), matematicas (240 frente a 238), documentos largos (210 frente a 205), respuestas sin terminar (8 frente a 18) y citas limpias (318 frente a 312), empata en JSON estricto (240) y en velocidad, y queda por debajo en la evaluacion a ciegas (74,8 frente a 77,7). No se dispone de datos de benchmarks de terceros ni de comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La evaluacion a ciegas de 72 tareas arroja 74,8 puntos frente a 77,7 del AWQ 4 bits habitual, por lo que la cuantizacion no es uniformemente mejor en calidad percibida.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es un modelo de lenguaje generativo y no se han publicado tasas de alucinacion.
- En documentos largos, 70 de 280 respuestas fueron incorrectas y 8 de 280 no terminaron, lo que exige validacion en produccion para tareas de QA documental.
- La cuantizacion de 4 bits puede degradar tareas no cubiertas por la calibracion; la calibracion se hizo sobre chat, codigo, razonamiento, tool calls, documentos largos y 100 idiomas, pero no se detallan los conjuntos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Google y de los datos de calibracion.
- El recuento de parametros (26B totales, ~4B activos) procede del nombre del modelo y no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo requiere vLLM 0.30 o superior; no se documenta soporte en otros motores de inferencia.
- La torre de vision y las capas compartidas en 16 bits elevan el consumo de VRAM respecto a una cuantizacion completa a 4 bits, aunque el fichero final sea de 16,01 GiB.
- No se dispone de informacion sobre sesgos conocidos, limitaciones idiomaticas concretas ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-it-AWQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo borrador para decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- BroadNet (operador de mensajeria y seguridad telecom, no relacionado con el autor de la cuantizacion): https://www.broadnet.me/
- Broadnet (plataforma de telefonia y encuestas, no relacionado): https://www.broadnet.com/
- BROADNET Repeater Systems (club de radioaficionados, no relacionado): https://broadnet.club/
- BroadNet (soluciones de radio y camaras corporales, no relacionado): https://www.broadnet.systems/
