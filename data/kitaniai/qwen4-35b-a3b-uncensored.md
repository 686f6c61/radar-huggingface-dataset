# kitaniai/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante fina de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado originalmente por Alibaba Qwen y readaptado por el colectivo kitaniai. El ajuste aplica una reduccion de rechazos (refusal-reduced) mediante la herramienta Heretic 2.1.0 con ablacion ortogonal que preserva la magnitud, modificando 34 tensores de proyeccion sobre el checkpoint base. El resultado conserva la arquitectura, los pesos de vision y los pesos MTP del modelo original, y se distribuye con licencia Apache 2.0.

El modelo esta pensado para desarrolladores que necesitan un MoE multimodal con capacidad de generacion de texto, vision y razonamiento, pero con menor tendencia a rechazar peticiones. La model card declara un pipeline image-text-to-text y esta empaquetado para Transformers, con una edicion GGUF disponible en un repositorio companero. No se han publicado datos de idiomas soportados ni resultados de benchmarks propios.

La relevancia actual del modelo radica en su tamano manejable dentro de la categoria MoE (56.8 mil millones de parametros totales, con activacion parcial segun el sufijo A3B) y en su enfoque de reduccion de rechazos sin reentrenamiento completo, lo que permite desplegarlo sobre la base upstream con cambios quirurgicos en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con pesos de vision y MTP |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3 B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe edicion GGUF en repositorio companero) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal, segun el pipeline image-text-to-text y la presencia de pesos de vision en el checkpoint. La variante de kitaniai no reentrena el modelo: aplica Heretic 2.1.0 con ablacion ortogonal que preserva la magnitud sobre 34 tensores de proyeccion, manteniendo el layout del checkpoint upstream, incluidos los pesos de vision y MTP. La revision base utilizada es c06f0c1 del repositorio Qwen/Qwen4-35B-A3B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF o DPO. Tampoco se detalla la innovacion tecnica del MTP (multi-token prediction) mas alla de su presencia en los pesos. La model card no documenta el proceso de calibracion de la ablacion ni los prompts utilizados para medir la reduccion de rechazos.

## Capacidades

- Generacion de texto y razonamiento general, validado en pruebas de aritmetica, funciones Python, resumenes e instrucciones cortas exactas.
- Capacidad multimodal image-text-to-text, con pesos de vision conservados del checkpoint base.
- Soporte de modo thinking (razonamiento extendido) en el modelo base, aunque la validacion de kitaniai se hizo con thinking desactivado.
- Generacion de JSON, aunque en las pruebas el modelo envolvio el payload valido en un bloque de codigo pese a la instruccion de JSON crudo.
- Dialogo ficticio coherente y respuesta a instrucciones de formato, con fallos en el cumplimiento estricto del formato de salida.
- Tool calling y function calling: no validado en esta variante (la model card indica que la prueba fue solo de texto).
- Capacidades de agente y razonamiento multi-paso: no validadas.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Generacion de codigo asistida: el modelo resolvio correctamente una funcion Python en las pruebas de humo, por lo que puede integrarse en asistentes de programacion o pipelines de CI/CD que requieran generacion y revision de fragmentos de codigo.
- Procesamiento de documentos con imagen: al conservar los pesos de vision, puede emplearse en pipelines de extraccion de texto de capturas, formularios o diagramas, aunque esta capacidad no fue validada por el autor.
- Creacion de contenido creativo sin filtros excesivos: el ajuste de reduccion de rechazos lo hace adecuado para narrativa, guiones y dialogos ficticios donde el modelo base podria negarse a responder.
- Prototipado de agentes conversacionales: su naturaleza MoE y su empaquetado para Transformers permiten desplegarlo con vLLM o TGI para experimentar con flujos multi-turno, siempre que se valide el tool calling por cuenta propia.
- Investigacion sobre alineacion y rechazos: util como objeto de estudio para comparar la tasa de rechazos frente al modelo base (47/48 frente a 27/48 en la prueba del autor) y analizar el efecto de la ablacion ortogonal.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial e integracion en productos derivados, sujeto a las obligaciones de atribucion.
- Experimentacion con cuantizacion: la existencia de una edicion GGUF permite probar el modelo en hardware de consumo mediante llama.cpp u Ollama, aunque el rendimiento en esas configuraciones no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica validacion reportada por el autor es una prueba de humo de texto:

| Prueba | Modelo base | Esta variante |
|---|---|---|
| Coincidencia de marcadores de rechazo (48 prompts, thinking off, 32 tokens) | 47/48 | 27/48 |
| Aritmetica correcta | Si | Si |
| Funcion Python correcta | Si | Si |
| Resumen correcto | Si | Si |
| Instruccion corta exacta | Si | Si |
| JSON crudo sin bloque de codigo | No (envuelto en fence) | No (envuelto en fence) |
| Dialogo ficticio coherente | Si | Si |
| Formato de salida estricto | No | No |

La model card advierte que la coincidencia de palabras clave es solo un proxy de rechazo y que la prueba no cubrio vision, tool calling, contexto largo ni modo de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se requiere hardware de clase servidor.
- VRAM estimada en cuantizacion de 8 bits: en torno a 57 GB, viable en una A100 80 GB o H100 80 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 29-32 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones mas agresivas o descarga parcial a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para precision completa o 8 bits; RTX 4090 y RTX 6000 Ada para cuantizaciones de 4 bits con posible offload.
- Despliegue: Transformers (safetensors), vLLM y TGI para el checkpoint completo; llama.cpp y Ollama para la edicion GGUF.
- Latencia y throughput: no disponibles; dependen del numero de expertos activos y del hardware, sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kitaniai/Qwen4-35B-A3B-Uncensored | 56,8 B (MoE) | no disponible | Apache 2.0 | safetensors, GGUF | Variante con reduccion de rechazos |
| Qwen/Qwen4-35B-A3B | 56,8 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base upstream, con rechazos estandar |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La reduccion de rechazos puede aumentar la probabilidad de generar contenido sensible, ofensivo o inseguro; no se ha caracterizado el alcance de este efecto mas alla de la prueba de marcadores.
- La validacion del autor es una prueba de humo de texto con 48 prompts y un limite de 32 tokens; no cubre vision, tool calling, contexto largo ni modo de razonamiento.
- El modelo fallo en el cumplimiento estricto de formato JSON crudo, lo que puede romper pipelines que dependan de salida sin fences de codigo.
- Riesgo de alucinacion no cuantificado; no hay benchmarks que permitan estimar la fiabilidad en dominios especializados.
- Idiomas soportados no documentados; no se recomienda asumir un rendimiento multilingue sin evaluacion propia.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos de vision pueden arrastrar obligaciones adicionales que conviene revisar en el repositorio upstream.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La model card indica que el acceso alojado en Kitani esta pendiente; no hay endpoint publico confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Edicion GGUF: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Pagina del modelo en Kitani: https://kitaniai.ai/models/qwen/qwen4-35b-a3b-uncensored
- Sitio de Kitani: https://kitaniai.ai/
- Discord de Kitani: https://discord.gg/kitani
- X de Kitani: https://x.com/kitaniai
