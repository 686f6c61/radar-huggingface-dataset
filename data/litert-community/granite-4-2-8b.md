# litert-community/granite-4.2-8b

## Resumen

`litert-community/granite-4.2-8b` es una cuantización en formato LiteRT-LM del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicada por la comunidad LiteRT (antigua TFLite) de Google AI Edge. Su objetivo es ejecutar un modelo de 8.000 millones de parámetros en dispositivos locales (portátiles, equipos de sobremesa y, en teoría, dispositivos móviles) mediante el runtime LiteRT-LM, sin necesidad de servidores en la nube.

El artefacto es un único fichero `granite-4.2-8b_int4.litertlm` de 5.155.864.576 bytes (aproximadamente 5,16 GB) con pesos cuantizados a int4 y embeddings de entrada en int8. La arquitectura subyacente es un transformer denso de 40 capas, con tamaño oculto de 4096, MLP de 12800 y atención con 32 cabezas de consulta sobre 8 cabezas de clave/valor (GQA). El contexto efectivo está limitado a 4096 tokens por el motor de ejecución.

La relevancia de esta ficha radica en que permite evaluar el modelo para despliegues de inferencia local con presupuesto de memoria ajustado, con la advertencia de que la cuantización int4 introduce divergencia respecto al modelo bf16 original y de que el soporte de tool calling no está verificado en este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, hidden size 4096, MLP 12800, GQA 32/8 cabezas, head size 128 |
| Parametros totales | 8.000 millones (modelo base granite-4.2-8b) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (límite del motor LiteRT-LM; la caché KV reserva 4099 posiciones) |
| Tipos de cuantizacion | int4 con una escala por cada 32 pesos (clipping OCTAV) en todas las capas fully connected y en la cabeza de salida; embedding de entrada en int8 con una escala por fila |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`granite-4.2-8b_int4.litertlm`, 5,16 GB) |
| Vocabulario | 100.352 tokens |
| Runtime | LiteRT-LM (probado con `litert-lm-api` 0.21.0) |
| Modelo base | `ibm-granite/granite-4.2-8b` (commit `a7042144125ce5ae64f89610e8289647fc000b9a`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con 40 capas, dimensión oculta de 4096, tamaño de MLP de 12800 y atención con 32 cabezas de consulta y 8 de clave/valor (GQA), con tamaño de cabeza 128 y vocabulario de 100.352 tokens. La versión publicada aquí no es un reentrenamiento: es una exportación cuantizada del modelo original mediante `litert-torch` 0.11.1 y `litert-converter` 0.6.0.

En el grafo exportado, las proyecciones de query, key y value están fusionadas en una sola operación, y las proyecciones gate y up del MLP también están fusionadas. La posición rotatoria, SwiGLU, la actualización de la caché KV y la atención usan operaciones compuestas del runtime LiteRT-LM en GPU. El grafo principal define siete firmas: prefill con longitudes 1024, 256, 64, 16, 4 y 1, más una firma de decode. Los metadatos del fichero incluyen marcadores de rol ChatML, el token de parada `<|im_end|>` y un canal `thought` delimitado por etiquetas think; el prefijo de prompt del asistente abre ese canal antes de la generación. No se dispone de información sobre los datos de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y, presumiblemente, otros idiomas del modelo base (no verificados en esta ficha).
- Razonamiento explícito mediante un canal `thought` separado del contenido de respuesta; el modelo razona antes de cada respuesta en las pruebas realizadas.
- Razonamiento aritmético básico: en las pruebas del autor, la pregunta "17 más 25" devolvió 42 tras razonar en el canal `thought`.
- Respuestas a preguntas cortas y a hechos contenidos en prompts largos (se probó un hecho dentro de un prompt de 1539 tokens).
- Soporte de tool calling: no verificado en este fichero (el autor indica explícitamente que no se probó).
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento desactivable: el parámetro `enable_thinking` de `create_conversation` no produjo diferencias observables entre `True` y `False` en las pruebas del autor.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente local de preguntas y respuestas en portátiles Apple Silicon: el fichero se ejecuta en GPU en un Mac con M4 Max mediante `litert-lm-api`, con un pico de memoria física de aproximadamente 6,5 GB, lo que permite un asistente offline sin llamadas a API externas.
- Procesamiento de documentos cortos con razonamiento: con 4096 tokens de contexto y un presupuesto de salida de al menos 2048 tokens, el modelo puede resumir o responder preguntas sobre fragmentos de documentación técnica de hasta unas 1500 palabras.
- Prototipado de pipelines de razonamiento en CPU x86-64: en Linux sin GPU visible, el backend CPU con 4 hilos respondió correctamente a 8 de 8 preguntas, lo que sirve para validar flujos antes de moverlos a GPU.
- Evaluación de cuantización int4 frente a bf16: la coincidencia de elección de siguiente token fue del 70,61 % sobre 2048 posiciones frente al modelo bf16 en Transformers, un dato útil para decidir si la pérdida de precisión es aceptable en una tarea concreta.
- Inferencia en entornos aislados o sin conectividad: al ser un único fichero de 5,16 GB con licencia Apache 2.0, se puede distribuir en equipos de campo o laboratorios con red restringida.
- Integración en aplicaciones de escritorio mediante la API de Python `litert_lm`: el ejemplo del autor crea un `Engine` con backend GPU y una conversación, y separa la respuesta (`reply.contents`) del razonamiento (`reply.channels.get("thought")`), lo que facilita mostrar solo la respuesta final al usuario.
- Banco de pruebas de fallos del runtime: el fichero documenta errores concretos (adaptador Vulkan por software `llvmpipe`, límite de 10 minutos en `send_message`, fallo en cascada tras desbordamiento de contexto) que sirven para diseñar la gestión de errores en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de evaluación cualitativa son los del autor:

| Prueba | Entorno | Resultado |
|---|---|---|
| 9 preguntas fijas (8 cortas y 1 hecho en prompt de 1539 tokens) | Mac, GPU, `litert-lm-api` 0.21.0 | 9/9 correctas; cada respuesta cerró su razonamiento y dio la respuesta |
| 8 preguntas | x86-64 Linux, CPU, 4 hilos, `litert-lm-api` 0.21.0 | 8/8 correctas, sin errores de token inválido en el log |
| Coincidencia de siguiente token frente a bf16 en Transformers | Linux | 70,61 % de 2048 posiciones |
| Pico de memoria física | Mac, dos procesos | 6,47 GB y 6,49 GB |

## Requisitos de hardware

- VRAM o memoria: el fichero ocupa 5,16 GB; en Mac con GPU el pico de memoria física muestreado fue de aproximadamente 6,5 GB. En CPU se necesita al menos esa cantidad de RAM más el overhead del runtime.
- GPU recomendadas: Apple Silicon (probado en M4 Max con backend GPU); no se probaron GPU NVIDIA ni AMD.
- GPU de consumidor: no hay datos de RTX 4090, RTX 3090 ni similares; el único entorno GPU verificado es Apple M4 Max.
- CPU: x86-64 Linux con backend CPU (probado con 4 hilos). En máquinas sin GPU visible, el backend GPU falla porque selecciona el adaptador Vulkan por software `llvmpipe` y la creación del motor lanza `LiteRtLmError` con el mensaje de buffer de -205520896 bytes frente a un máximo de 134217728 bytes.
- Móviles Android: no se ejecutó. El fichero de 5,16 GB supera el mayor fichero que ha funcionado en el Galaxy S26 (Snapdragon SM8850) del autor, que fue de 4,54 GB.
- iPhone: no probado. Windows y otras GPU: no probados.
- Despliegue: el runtime soportado es LiteRT-LM (`litert-lm-api` 0.21.0). No hay información sobre vLLM, llama.cpp, Ollama o TGI para este fichero.
- Latencia y throughput: no disponibles. El autor advierte de un límite de 10 minutos en `send_message` bloqueante en versiones anteriores del runtime (0.18.1 a 0.20.0) con otros ficheros, no comprobado con este.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `litert-community/granite-4.2-8b` | 8.000 M | 4096 tokens (motor LiteRT-LM) | `.litertlm` int4/int8 | Apache 2.0 | Cuantizado, orientado a dispositivo, sin tool calling verificado |
| `ibm-granite/granite-4.2-8b` | 8.000 M | No disponible en esta ficha | bf16 (Transformers) | Apache 2.0 | Modelo base de referencia; el cuantizado coincide en el 70,61 % de elecciones de siguiente token |

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens: una petición de `max_num_tokens=838861` se rebajó a 4096 con un aviso en el log y el motor se abrió sin error, lo que puede pasar desapercibido si no se revisan los logs.
- Presupuesto de salida insuficiente: el modelo razona antes de cada respuesta; el autor recomienda al menos 2048 tokens de salida. Presupuestos menores pueden truncar el razonamiento o la respuesta.
- Pérdida de fidelidad por cuantización: la coincidencia de siguiente token con el modelo bf16 es del 70,61 %, lo que implica divergencias apreciables en tareas sensibles a la precisión.
- Tool calling no verificado: el autor indica explícitamente que este fichero no se probó con llamadas a herramientas; no debe asumirse su funcionamiento en producción.
- Fallo en cascada tras desbordamiento de contexto: con otros ficheros y LiteRT-LM 0.18.1, 0.19.1 y 0.19.2, tras un mensaje que no cabía en el contexto, el siguiente mensaje de la misma conversación falló con `Task failed with state: 7`; una conversación nueva en el mismo motor sí funcionó. No comprobado con este fichero.
- Límite de 10 minutos: en versiones 0.18.1, 0.19.0 y 0.20.0 del runtime, `send_message` bloqueante falló con `DEADLINE_EXCEEDED` si la respuesta seguía generándose pasados 10 minutos; no comprobado con este fichero.
- Relleno del razonamiento: con la configuración por defecto `filter_channel_content_from_kv_cache` en LiteRT-LM 0.19.0 y 0.19.1, una respuesta con canal `thought` provoca un rebobinado de la caché KV y un relleno sin ese razonamiento antes de marcar la respuesta como terminada; en 0.20.0 el runtime informa de la respuesta como terminada a un cliente en streaming antes del prefill de relleno en segundo plano. Leído en el código fuente (`runtime/conversation/conversation.cc`), no comprobado con este fichero.
- `enable_thinking` sin efecto observable: en las pruebas del autor, pasar `False` produjo el mismo razonamiento y la misma respuesta que `True`.
- Sin ejecución en móviles: no se ha probado en Android ni en iPhone; el tamaño del fichero excede el máximo verificado en el Galaxy S26 del autor.
- GPU por software: en equipos sin GPU visible, el backend GPU falla; hay que usar el backend CPU.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del modelo base ni tasas de alucinación en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes del runtime LiteRT-LM.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/litert-community/granite-4.2-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Organización LiteRT Community en Hugging Face: https://huggingface.co/litert-community
