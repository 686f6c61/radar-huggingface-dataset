# han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF

## Resumen

Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF (comercializado como Tweet Writer v2.1) es un modelo de lenguaje pequeno especializado en la redaccion de publicaciones para X/Twitter. Lo desarrolla el usuario de Hugging Face han669 y se distribuye como fine-tune del modelo base Nanbeige/Nanbeige4.3-3B, un modelo de aproximadamente 4.170 millones de parametros cargados segun la propia model card. Su proposito es convertir notas en bruto en ingles en un unico post de menos de 280 caracteres, incluyendo reacciones de tipo quote tweet sin copiar los textos citados.

El modelo esta orientado a ejecucion local y privada: se publica como GGUF Q4_K_M de 2,57 GB listo para llama.cpp, con licencia Apache 2.0 sujeta a la licencia del modelo base. Su relevancia ahora radica en que ocupa un nicho de generacion de contenido social de bajo coste, donde un SLM de 3B puede ejecutarse offline en hardware modesto y competir con alternativas mayores como Qwen 3.5 4B Tweet Writer en pruebas ciegas.

La version v2.1 no cambia los pesos respecto a la v2: la mejora se concentra en un conjunto de instrucciones separado para quote tweets que reduce los errores de atribucion y la copia literal de fragmentos del texto citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3B nominales (nombre del modelo); 4.170 millones de parametros cargados del modelo base segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,57 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, sujeta a la licencia del modelo base Nanbeige |
| Formato de pesos | GGUF (llama.cpp), safetensors (repo con transformers), LoRA como parte del proceso de fine-tune |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo base Nanbeige4.3-3B ni sobre su composicion de datos de preentrenamiento. Lo unico documentado es que este modelo es un fine-tune de Nanbeige4.3-3B creado el 8 de diciembre de 2026 en Hugging Face, y que el proceso utilizo LoRA y un dataset especifico: poseljacob/tweet-human-vs-ai-v5.

La innovacion tecnica de la version v2.1 es de prompt engineering, no de pesos: las notas ordinarias usan el conjunto de instrucciones original, mientras que las reacciones quote usan instrucciones separadas. Segun la model card, esta separacion reduce los errores de significado de 41 a 19 y los casos de copia literal de runs de 8 o mas palabras de 38 a 7 en una bateria de 93 pruebas de quote reaction. Tambien se declara el uso de etiquetas think en el proceso del modelo base, sin detallar su efecto en este fine-tune.

## Capacidades

- Generacion de un unico tweet o post de X a partir de notas en bruto, con limite de 280 caracteres.
- Redaccion de quote-tweet reactions con instrucciones dedicadas y control de atribucion frente al texto citado.
- Ejecucion offline y privada en llama.cpp tras la descarga.
- Uso en ingles exclusivamente.
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, vision ni audio.
- No se documenta un modo de pensamiento explicito especifico para este fine-tune mas alla de la mencion a las etiquetas think del modelo base.

## Casos de uso

- Redaccion personal de tuits: a partir de notas telegraficas del usuario, el modelo devuelve un post final bajo 280 caracteres, lo que permite publicar rapido manteniendo la voz propia.
- Gestion de cuentas de marca en X: los equipos de social media pueden generar varias propuestas de post desde un breve con datos clave y elegir la mejor, con coste cero por inferencia al correr en local.
- Quote-tweet reactions editoriales: el prompt separado de quote permite reaccionar a un tuit ajeno sin reproducir literalmente sus palabras, util en medios o cuentas que comentan noticias de terceros.
- Automatizacion con privacidad: al ejecutarse offline con llama.cpp, encaja en entornos donde las notas o el texto citado no pueden salir a una API externa.
- Prototipado de herramientas sociales: desarrolladores que construyen bots o dashboards pueden integrar el GGUF con llama.cpp o un servidor compatible mediante su integracion documentada en INTEGRATION.md.
- Edicion de borradores: el modelo sirve como capa de reescritura para condensar notas extensas en una version publicable, revisando y aprobando antes de publicar.
- Comparacion de calidad/velocidad en pipelines: frente a su hermano Tweet Writer LFM3 1.7B, v2.1 puede usarse como fase de calidad cuando el tiempo de respuesta no es critico (3,48 s en el test de CPU documentado frente a 0,64 s del 1.7B).

## Benchmarks y rendimiento

Los datos disponibles provienen de pruebas ciegas documentadas en la model card, no de benchmarks estandar como MMLU o HumanEval.

| Prueba | Spark-Writer v2.1 | Qwen 3.5 4B Tweet Writer | Inkling-2-Mini-tweet-v5 | v2 antiguo |
|---|---|---|---|---|
| Nuevos prompts ficticios (200) | 72,6 % | no disponible | no disponible | no disponible |
| Prompts mas dificiles (160) | 66,6 % | no disponible | no disponible | no disponible |
| Prompts publicos compartidos (71) | 56,7 % | no disponible | no disponible | no disponible |
| Posts publicos ordinarios (58) | 58,2 % | no disponible | no disponible | no disponible |
| Errores de significado (360 prompts vs Qwen) | 32 | 95 | no disponible | no disponible |
| Errores de significado (71 prompts vs Inkling) | 9 | no disponible | 21 | no disponible |
| Quote reactions: errores de significado | 19 | no disponible | no disponible | 41 |
| Quote reactions: posts rotos | 2 | no disponible | no disponible | 6 |
| Quote reactions: copia de 8+ palabras | 7 | no disponible | no disponible | 38 |
| Preferencia de jueces en quotes (nuevos ficticios, 40) | 58,8 % | no disponible | no disponible | no disponible |
| Preferencia de jueces en quotes (dificiles, 40) | 53,8 % | no disponible | no disponible | no disponible |
| Preferencia de jueces en quotes (publicos, 13) | 53,8 % | no disponible | no disponible | no disponible |

Rendimiento en CPU declarado: 4,11 GiB de memoria pico y 3,48 segundos por post para v2.1, frente a 1,81 GiB y 0,64 segundos de Tweet Writer LFM3 1.7B.

## Requisitos de hardware

- El archivo Q4_K_M ocupa 2,57 GB en disco; el repo completo mide 2,7 GB.
- Memoria pico declarada en la prueba de CPU: 4,11 GiB.
- Cabe en GPU de consumo como RTX 4090, RTX 3090 y, por consumo inferior a 6 GB, probablemente tambien en tarjetas de 6-8 GB; no se documentan gamas concretas probadas.
- Despliegue via llama.cpp (formato GGUF) y transformers (safetensors); la tarjeta declara compatibilidad con endpoints.
- Latencia de referencia: 3,48 s por post en CPU; no se reportan metricas de GPU ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Spark-Writer v2.1 / Tweet Writer v2.1 | 3B nominales (4,17 B cargados) | GGUF Q4_K_M, safetensors | en | Apache 2.0 | Hugging Face, 283 descargas, 1 like | Mejor calidad de la familia segun la model card |
| Tweet Writer LFM3 1.7B | 1.7B | GGUF | no disponible | no disponible | Hugging Face (han669) | Mas pequeno y rapido (1,10 GB, 0,64 s CPU), menor calidad |
| Inkling-2-Mini-tweet-v5 | no disponible | no disponible | no disponible | no disponible | Hugging Face (poseljacob) | Varios errores de significado y posts rotos en la comparacion |
| Qwen 3.5 4B Tweet Writer (distil) | 4B (distilado) | GGUF | no disponible | no disponible | Hugging Face (mradermacher) | Superado en preferencia y con mas errores de significado |

## Limitaciones y advertencias

- Solo idioma ingles; cualquier uso en castellano u otros idiomas queda fuera del alcance documentado.
- La ventaja frente a Inkling-2-Mini-tweet-v5 es probable pero no concluyente: la muestra publica es pequena (71 prompts) y la model card lo reconoce explicitamente.
- No hay datos de benchmarks estandar ni de contexto maximo, lo que dificulta evaluar entradas largas.
- La licencia Apache 2.0 esta sujeta a la licencia del modelo base Nanbeige; deben revisarse sus condiciones antes de uso comercial en produccion.
- El modelo genera publicaciones para redes sociales en un unico intento, sin mecanismos de verificacion factologica; requiere revision humana.
- Las comparativas son pruebas realizadas por el propio autor del modelo, con prompts ficticios y datos parcialmente publicos; conviene tratarlas con cautela.
- La model card menciona etiquetas think del modelo base; en producción hay que confirmar que el fine-tune no emite razonamiento no deseado en la salida.
- Los pesos son identicos a v2: quien haya descargado v2 solo necesita el nuevo conjunto de instrucciones para quote tweets, no una re-descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Descarga directa GGUF Q4_K_M: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/resolve/main/Tweet-Writer-v2.1-Nanbeige4.3-3B.Q4_K_M.gguf?download=true
- Guia de integracion con llama.cpp: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/blob/main/INTEGRATION.md
- Evidencia y estudios: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF/tree/main/study-v21
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de fine-tune: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Alternativa Inkling-2-Mini-tweet-v5: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Alternativa Qwen 3.5 4B Tweet Writer: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Hermano pequeno Tweet Writer LFM3 1.7B: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF
