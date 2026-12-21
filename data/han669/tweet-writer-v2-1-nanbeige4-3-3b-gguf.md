# han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF

## Resumen

Tweet Writer v2.1 es un ajuste fino (LoRA) del modelo base Nanbeige4.3-3B, orientado a la generación de publicaciones para X/Twitter a partir de notas en bruto en inglés. Lo publica el usuario han669 en Hugging Face y se distribuye principalmente como GGUF Q4_K_M de 2,57 GB para ejecutarse con llama.cpp de forma local y sin conexión. La licencia es Apache-2.0, sujeta a la licencia del modelo base.

El modelo resuelve un problema muy concreto: convertir apuntes desestructurados en un único post de menos de 280 caracteres, o en una reacción de cita (quote tweet) sin copiar literalmente las palabras de la persona citada. La versión 2.1 mantiene los pesos de la v2 y mejora el conjunto de instrucciones para las citas, reduciendo errores de significado y copias de fragmentos largos.

Es relevante porque ofrece una alternativa pequeña (3B de base, 2,57 GB en Q4_K_M) y ejecutable en CPU, con calidad declarada superior a modelos de la misma familia como distil-qwen3.5-4b-tweet-writer o Inkling-2-Mini-tweet-v5 en pruebas ciegas del propio autor. No hay datos publicados de arquitectura interna ni de longitud de contexto del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; arquitectura interna no detallada) |
| Parametros totales | 3B nominales del modelo base; la model card indica "about 4.17 billion loaded base parameters" (dato del autor, no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,57 GB); no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, sujeta a la licencia del modelo base Nanbeige |
| Formato de pesos | GGUF (llama.cpp); el repo tambien incluye safetensors segun los tags |
| Modelo base | Nanbeige/Nanbeige4.3-3B (finetune) |
| Dataset de entrenamiento | poseljacob/tweet-human-vs-ai-v5 |
| Pipeline | text-generation |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Nanbeige4.3-3B, un modelo de 3B parámetros del que no se detallan en la información disponible ni la arquitectura interna (tipo de atención, número de capas, dimensiones) ni la longitud de contexto. El ajuste se realizó con el dataset poseljacob/tweet-human-vs-ai-v5, orientado a distinguir y generar tweets humanos frente a generados por IA. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación destacable de la versión 2.1 no está en los pesos (idénticos a la v2) sino en el conjunto de instrucciones: se separan las instrucciones para notas ordinarias y para reacciones de cita. Según el autor, esto reduce los errores de significado de 41 a 19 y los borradores que copian fragmentos de 8 o más palabras de la publicación citada de 38 a 7, sobre 93 pruebas de quote-reaction. El modelo se distribuye como GGUF Q4_K_M para llama.cpp y funciona sin conexión tras la descarga.

## Capacidades

- Generación de texto en inglés orientada a un único post de X/Twitter de menos de 280 caracteres a partir de notas en bruto.
- Generación de quote tweets (reacciones a una publicación citada) mediante un prompt específico, con menor tendencia a copiar el texto original.
- Conversión de apuntes desestructurados en texto publicable y conciso.
- Ejecución local y offline con llama.cpp tras la descarga del GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la librería transformers.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés según el campo language de la model card.

## Casos de uso

- Redacción de publicaciones para X/Twitter a partir de notas: el usuario introduce apuntes breves y el modelo devuelve un post único de menos de 280 caracteres, adecuado para cuentas personales o de marca que quieren agilizar la publicación sin salir del entorno local.
- Reacciones de cita (quote tweets): con el prompt específico de cita, el modelo redacta un comentario sobre una publicación ajena sin reproducir literalmente sus palabras, útil para community managers que citan contenido de terceros.
- Generación privada de contenido en local: al ejecutarse en llama.cpp sin conexión, permite escribir borradores de tweets sin enviar notas a servicios en la nube, lo que encaja en flujos con requisitos de privacidad.
- Prototipado de automatizaciones de redes sociales: el GGUF puede integrarse en scripts o pipelines que reciben notas de un formulario o base de datos y producen borradores para revisión humana antes de publicar.
- Herramientas de escritura para creadores: integrado en un editor o extensión local, el modelo sugiere una versión publicable de una idea escrita de forma telegráfica.
- Evaluación comparativa de modelos pequeños de escritura: por su tamaño reducido y su formato GGUF, sirve como referencia para probar calidad de redacción frente a alternativas como Qwen 3.5 4B Tweet Writer o Inkling-2-Mini-tweet-v5 en pruebas ciegas.
- Ejecución en equipos sin GPU dedicada: con 2,57 GB de descarga y unos 4,11 GiB de memoria pico según el autor, puede usarse en portátiles o servidores modestos para generar borradores en CPU.

## Benchmarks y rendimiento

Los datos proceden de pruebas ciegas del propio autor publicadas en la model card; no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino evaluaciones de preferencia y conteo de errores sobre prompts de tweets.

| Prueba | Tweet Writer v2.1 | Modelo comparado | Notas |
|---|---|---|---|
| 200 prompts ficticios nuevos frente a distil-qwen3.5-4b-tweet-writer | 72,6 % | Qwen 3.5 4B Tweet Writer | Errores de significado: 13 vs 56 |
| 160 prompts más difíciles frente a distil-qwen3.5-4b-tweet-writer | 66,6 % | Qwen 3.5 4B Tweet Writer | Errores de significado: 19 vs 39 |
| 71 prompts públicos compartidos frente a Inkling-2-Mini-tweet-v5 | 56,7 % | Inkling-2-Mini-tweet-v5 | Errores de significado: 9 vs 21; posts rotos: 1 vs 8 |
| 58 posts públicos ordinarios frente a Inkling | 58,2 % | Inkling-2-Mini-tweet-v5 | — |
| 13 casos públicos de cita frente a Inkling | Empate en preferencia | Inkling-2-Mini-tweet-v5 | Muestra pequeña |
| 93 pruebas de quote-reaction: v2.1 vs v2 | 19 errores de significado, 2 posts rotos, 7 copias de 8+ palabras | v2: 41 errores, 6 posts rotos, 38 copias | Mejora atribuida al conjunto de instrucciones |
| 40 citas ficticias nuevas: v2.1 vs v2 | 58,8 % de preferencia | v2 | — |
| 40 citas más difíciles y 13 citas públicas: v2.1 vs v2 | 53,8 % en ambos | v2 | — |

Rendimiento en CPU declarado por el autor: 3,48 segundos por post y 4,11 GiB de memoria pico para v2.1, frente a 0,64 segundos y 1,81 GiB para Tweet Writer LFM3 1.7B.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q4_K_M ocupa 2,57 GB en disco; el autor reporta 4,11 GiB de memoria pico en la prueba en CPU. No se publican cifras de VRAM para GPU.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Cabe en GPU de consumo: no se confirma explícitamente, pero por tamaño (2,57 GB en Q4_K_M) es compatible con tarjetas de gama media; el dato no está verificado en la model card.
- Opciones de despliegue: llama.cpp (formato principal, GGUF), transformers (tags safetensors y transformers), endpoints compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 3,48 segundos por post en la prueba en CPU del autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Calidad declarada | Licencia | Formato |
|---|---|---|---|---|---|
| Tweet Writer v2.1 (Nanbeige4.3-3B) | 3B | No disponible | 72,6 % y 66,6 % frente a Qwen; 56,7 % frente a Inkling en prompts públicos | Apache-2.0 (sujeta a base) | GGUF Q4_K_M, safetensors |
| distil-qwen3.5-4b-tweet-writer-GGUF | 4B | No disponible | Inferior en las dos pruebas grandes del autor; 95 errores de significado frente a 32 | No disponible en la informacion | GGUF |
| Inkling-2-Mini-tweet-v5 | No disponible | No disponible | 56,7 % para Tweet Writer en 71 prompts públicos; más errores de significado (21 vs 9) | No disponible en la informacion | No disponible |
| Tweet Writer LFM3 1.7B | 1,7B | No disponible | Menor calidad que v2.1; 1,10 GB, 1,81 GiB pico y 0,64 s en CPU | No disponible en la informacion | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con un dataset de tweets humanos frente a IA, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: en tareas de escritura creativa el riesgo es bajo en cuanto a hechos, pero el autor reporta errores de significado e intención (19 en 93 pruebas de cita en v2.1), por lo que requiere revisión humana antes de publicar.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada, y el modelo está diseñado para salidas de menos de 280 caracteres, no para textos largos.
- Restricciones de licencia: Apache-2.0 sujeta a la licencia del modelo base Nanbeige; conviene revisar los términos upstream antes de uso comercial.
- Caveats para producción: los benchmarks son pruebas ciegas del propio autor, no benchmarks estándar ni revisados por terceros; las muestras públicas son pequeñas (13 citas públicas, 71 prompts compartidos). El recuento de parámetros del repo no está verificado y la model card menciona "about 4.17 billion loaded base parameters", cifra que no debe usarse para inferir VRAM. El modelo está diseñado para una única salida por petición y no documenta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/resolve/main/Tweet-Writer-v2.1-Nanbeige4.3-3B.Q4_K_M.gguf?download=true
- Evidencias de la evaluación: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/tree/main/study-v21
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Alternativa Inkling-2-Mini-tweet-v5: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Alternativa Qwen 3.5 4B Tweet Writer: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Alternativa Tweet Writer LFM3 1.7B: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF
- Guía de integración con llama.cpp: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/blob/main/INTEGRATION.md
