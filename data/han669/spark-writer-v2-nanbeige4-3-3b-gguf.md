# han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF

## Resumen

Spark-Writer-v2-Nanbeige4.3-3B-GGUF es un ajuste fino (LoRA) del modelo Nanbeige4.3-3B, desarrollado por el usuario de Hugging Face han669, especializado en la generacion de publicaciones cortas para X/Twitter a partir de notas en bruto en ingles. El problema que resuelve es concreto: convertir ideas dispersas en un unico post de menos de 280 caracteres, incluyendo reacciones de cita (quote tweets) sin copiar literalmente el texto citado. Se distribuye como GGUF cuantizado Q4_K_M pensado para ejecutarse en local con llama.cpp, de modo que el usuario puede generar contenido sin depender de APIs externas ni enviar sus notas a terceros.

El modelo hereda una arquitectura transformer de aproximadamente 3B parametros del modelo base Nanbeige/Nanbeige4.3-3B y se publica bajo licencia Apache-2.0, sujeta a la licencia del modelo original. La longitud de contexto, el numero exacto de parametros del modelo base y los detalles de entrenamiento del ajuste no se detallan en la informacion disponible. Su relevancia actual radica en que ocupa un nicho poco cubierto por modelos generalistas: la escritura de posts breves con restricciones estrictas de longitud y de atribucion, evaluada mediante pruebas ciegas propias frente a alternativas del mismo segmento (distil-qwen3.5-4b-tweet-writer y Inkling-2-Mini-tweet-v5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; ajuste fino con LoRA) |
| Parametros totales | No disponible de forma verificada. La model card menciona "about 4.17 billion loaded base parameters" para el GGUF cargado, sin desglose del modelo base |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2.57 GB); no se listan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, sujeta a la licencia upstream de Nanbeige |
| Formato de pesos | GGUF (llama.cpp); el repositorio tambien contiene safetensors y es compatible con la libreria transformers |
| Tamano del repositorio | 2.7 GB |
| Dataset de entrenamiento | poseljacob/tweet-human-vs-ai-v5 |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Pipeline | text-generation |
| Descargas | 283 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, publicado el 8 de diciembre de 2026, y se ha ajustado mediante LoRA sobre el conjunto de datos poseljacob/tweet-human-vs-ai-v5. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco detalla la arquitectura interna del modelo base mas alla de identificarlo como transformer de aproximadamente 3B parametros, ni informa de innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La diferencia principal de la version v2.1 respecto a la v2 es el conjunto de instrucciones para quote tweets: las notas ordinarias usan las instrucciones originales y las reacciones de cita usan instrucciones separadas, con los mismos pesos. Segun la model card, esto reduce los errores de significado en quote tweets de 41 a 19 y los textos que copian fragmentos de ocho o mas palabras de la publicacion citada de 38 a 7 casos, sobre 93 pruebas de reaccion de cita.

## Capacidades

- Generacion de un unico post de X/Twitter (menos de 280 caracteres) a partir de notas en bruto en ingles.
- Generacion de quote tweets mediante un prompt especifico separado, con menor tendencia a reproducir el texto citado.
- Escritura en ingles; no se declara soporte multilingue.
- Ejecucion local y offline una vez descargado el GGUF, lo que preserva la privacidad de las notas.
- Compatibilidad con llama.cpp y con la libreria transformers.
- No se documentan capacidades de razonamiento multi-paso, tool calling, function calling, vision, audio, modo thinking ni agentes.

## Casos de uso

- **Generacion de posts para gestores de redes sociales**: el modelo convierte notas telegraficas (ideas, enlaces, cifras) en un post final de menos de 280 caracteres, listo para revisar y publicar. Es adecuado porque el entrenamiento se ha orientado especificamente al formato y la longitud de X.
- **Reacciones a noticias o publicaciones ajenas**: mediante el prompt de quote tweet, permite redactar un comentario sobre una publicacion existente sin copiar sus palabras, reduciendo el riesgo de atribucion erronea o plagio involuntario.
- **Automatizacion de calendarios de contenido**: integrado en un script que lee un archivo de notas (por ejemplo, un CSV con ideas por dia) y genera un borrador por fecha, ejecutandose en local con llama.cpp sin coste por token.
- **Flujos de trabajo con datos sensibles**: al poder ejecutarse offline, es apto para redactar sobre asuntos internos que no deberian enviarse a APIs de terceros.
- **Generacion de borradores en herramientas de escritura**: como motor local detras de una interfaz sencilla para que un editor parta de un borrador rapido y lo refine manualmente.
- **Pruebas A/B de mensajes**: generar varias versiones de un post y seleccionar la mejor, con un coste computacional bajo dado el tamano del modelo (2.57 GB, 4.11 GiB de memoria pico declarados en la prueba de CPU de la model card).

## Benchmarks y rendimiento

La model card publica resultados de pruebas ciegas propias, no de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.):

| Comparacion | Metrica | Spark-Writer v2.1 | Alternativa |
|---|---|---|---|
| Frente a distil-qwen3.5-4b-tweet-writer-GGUF | 200 prompts ficticios nuevos | 72,6 % (13 errores de significado) | 56 errores de significado |
| Frente a distil-qwen3.5-4b-tweet-writer-GGUF | 160 prompts dificiles | 66,6 % (19 errores de significado) | 39 errores de significado |
| Frente a Inkling-2-Mini-tweet-v5 | 71 prompts publicos compartidos | 56,7 % (9 errores de significado, 1 post roto) | 21 errores de significado, 8 posts rotos |
| Frente a Inkling-2-Mini-tweet-v5 | 58 posts publicos ordinarios | 58,2 % | No disponible |
| Frente a Inkling-2-Mini-tweet-v5 | 13 casos publicos de quote | Empate en preferencia | Empate en preferencia |
| Frente a la v2 (quote tweets) | 93 pruebas de quote | 19 errores de significado, 2 posts rotos, 7 copias de 8+ palabras | 41 errores, 6 posts rotos, 38 copias |
| Frente a la v2 (quote tweets) | Preferencia por un juez | 58,8 % (40 quotes ficticios nuevos), 53,8 % (40 quotes dificiles), 53,8 % (13 quotes publicos) | — |

Rendimiento en CPU declarado en la model card: 3,48 segundos por post en Spark-Writer v2.1 frente a 0,64 segundos en Tweet Writer LFM3 1.7B.

## Requisitos de hardware

- Tamano del GGUF Q4_K_M: 2,57 GB de descarga; la model card declara 4,11 GiB de memoria pico en la prueba de CPU con llama.cpp.
- Cabe con holgura en GPUs de consumo: cualquier GPU con 6 GB o mas de VRAM puede cargar el Q4_K_M completo; con cuantizaciones menores no listadas en la ficha podria caber en 4 GB, pero no se confirma.
- GPUs recomendadas: no se especifican modelos concretos; por tamano de pesos, es adecuado para RTX 3060, RTX 4060, RTX 4090 o superiores, y funciona en CPU sin GPU.
- Despliegue: llama.cpp (formato y motor explicitamente indicados), transformadores con safetensors, y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia: 3,48 s por post en CPU segun la model card; el throughput y la latencia en GPU no se proporcionan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-Writer v2.1 (han669) | Base Nanbeige4.3-3B; ~4,17B parametros cargados segun model card | No disponible | 72,6 % en 200 prompts ficticios; 66,6 % en 160 dificiles | Apache-2.0 (sujeta a Nanbeige) | GGUF Q4_K_M en Hugging Face |
| distil-qwen3.5-4b-tweet-writer-GGUF | Base Qwen 3.5 4B destilado (parametros exactos no disponibles) | No disponible | 95 errores de significado en 360 prompts frente a 32 del Spark-Writer | No disponible | GGUF en Hugging Face (mradermacher) |
| Inkling-2-Mini-tweet-v5 | No disponible | No disponible | 21 errores de significado en 71 prompts publicos frente a 9 del Spark-Writer | No disponible | Disponible en Hugging Face (poseljacob) |
| Tweet Writer LFM3 1.7B (han669) | 1.7B | No disponible | 0,64 s por post en CPU; 1,10 GB | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Solo escribe en ingles; no se declara soporte de otros idiomas.
- La tarea es de un unico post por generacion: no es un modelo generalista para generacion de texto largo ni para razonamiento complejo.
- Riesgo de alucinacion en contenidos factuales: el modelo redacta a partir de notas y no verifica hechos ni cifras.
- Los benchmarks son evaluaciones ciegas propias del autor, con muestras pequenas y conjuntos de prompts ficticios; no se han publicado resultados estandarizados reproducibles. La comparativa con Inkling-2-Mini-tweet-v5 se califica en la propia model card como evidencia no definitiva.
- La licencia Apache-2.0 esta sujeta a la licencia del modelo upstream Nanbeige; conviene revisar las condiciones del modelo base antes de uso comercial.
- La model card no documenta longitud de contexto, parametros exactos del modelo base ni detalles del ajuste LoRA, lo que limita la planificacion de despliegue.
- No soporta tool calling ni integracion nativa con agentes; cualquier automatizacion debe gestionarse externamente.
- Los recuentos de parametros no estan verificados; no deben usarse para calcular tamano de pesos o VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Alternativa comparada: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Alternativa comparada: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Variante menor (LFM3 1.7B): https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF
- Articulo del autor con la version v2.1: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Evidencia de la evaluacion: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/tree/main/study-v21
- Guia de integracion con llama.cpp: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/blob/main/INTEGRATION.md
