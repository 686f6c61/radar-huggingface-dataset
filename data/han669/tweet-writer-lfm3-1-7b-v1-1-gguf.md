# han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF

## Resumen

Tweet Writer LFM3 1.7B v1.1 es un modelo de lenguaje de 1,73 mil millones de parametros, desarrollado por el usuario han669, que consiste en un ajuste fino (fine-tune) de LiquidAI/LFM3-1.7B orientado a la generacion de publicaciones y reacciones (quote tweets) para X/Twitter a partir de notas en bruto en ingles. El modelo resuelve un problema acotado: convertir apuntes breves y desordenados en un unico post conciso y publicable, ejecutandose de forma local y privada en llama.cpp con un archivo GGUF Q4_K_M de 1,10 GB.

Su relevancia actual radica en su perfil de recursos: en la prueba de CPU del autor, el archivo ocupa 1,10 GB, alcanza un pico de memoria de 1,81 GiB y genera un post en 0,64 segundos. Se posiciona como la variante rapida y de bajo consumo de la familia Tweet Writer del mismo autor, frente a la alternativa de mayor calidad Tweet Writer v2.1 Nanbeige 4.3 3B. La version v1.1 incluye prompts y ajustes propios, y el autor reporta mejoras en la tasa de errores factuales respecto a v1.0 en sus conjuntos de evaluacion. El modelo esta etiquetado unicamente para ingles y se distribuye bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B; el autor lo describe como modelo de lenguaje local de 1,73 mil millones de parametros, sin detallar la arquitectura interna) |
| Parametros totales | 1,73 mil millones (1.73B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version distribuida); no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm-open-license-v1.0) |
| Formato de pesos | GGUF (llama.cpp); el repositorio tambien incluye safetensors y referencias a transformers |

Datos adicionales del repositorio: tamano del repo 2,3 GB; pipeline text-generation; biblioteca transformers; compatibilidad con endpoints; dataset de entrenamiento poseljacob/tweet-human-vs-ai-v5; modelo base LiquidAI/LFM3-1.7B con relacion finetune; descargas 175; likes 1; creado el 2026-12-21 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento

El modelo es un fine-tune de LiquidAI/LFM3-1.7B, segun los metadatos de la model card (base_model: LiquidAI/LFM3-1.7B, base_model_relation: finetune). La informacion proporcionada no detalla la arquitectura interna del modelo base ni el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del repositorio mencionan "lora", lo que sugiere que el ajuste fino se realizo mediante LoRA, aunque no se especifican hiperparametros ni configuracion del entrenamiento.

El dataset citado es poseljacob/tweet-human-vs-ai-v5. La model card describe el entrenamiento orientado a dos tareas concretas: transformar notas en bruto en un unico post de X y generar reacciones a quote tweets. La version v1.1 incorpora prompts y ajustes propios de integracion (archivo integration.json y README especifico de la version), distintos de los de v1.0. El autor indica que en 90 notas nuevas, 67 de los borradores de v1.1 se mantuvieron cercanos a la redaccion de las notas originales.

## Capacidades

- Generacion de texto en ingles orientada a la redaccion de un unico tweet o post de X a partir de notas en bruto.
- Generacion de reacciones a quote tweets mediante un formato especifico descrito en la model card.
- Redaccion enfocada en observaciones personales, contratiempos y opiniones, segun el autor.
- Ejecucion local y offline una vez descargado, con privacidad de los datos.
- Inferencia en llama.cpp mediante GGUF Q4_K_M.
- Modelo conversacional (etiqueta conversational) con pipeline text-generation.
- No se documentan capacidades de razonamiento multi-paso, tool calling, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Redaccion rapida de borradores personales en X: el modelo convierte notas breves en un post conciso en 0,64 segundos en CPU, adecuado para flujos donde la velocidad importa mas que la calidad maxima del texto.
- Gestion de cuentas con gran volumen de publicaciones: al usar 1,81 GiB de pico de memoria en la prueba de CPU, permite generar borradores en maquinas de bajos recursos sin depender de servicios en la nube.
- Redaccion privada de contenido sensible: al ejecutarse offline en local, los apuntes y contexto del usuario no salen del equipo, lo que resulta util para notas internas o personales.
- Respuesta a quote tweets: el modelo dispone de un formato especifico para reacciones, por lo que puede integrarse en herramientas de gestion de X para proponer respuestas breves a publicaciones ajenas.
- Integracion en aplicaciones de escritorio o extensiones: la distribucion en GGUF para llama.cpp y la existencia de un integration.json con ajustes de agente facilitan su inclusion en clientes locales de escritorio.
- Generacion de borradores en pipelines editoriales pequenos: sirve como primera pasada barata antes de una revision humana, especialmente cuando el coste de memoria y latencia es un requisito duro.
- Pruebas y prototipado de asistentes de escritura: por su tamano pequeno, es adecuado para prototipar funcionalidades de reescritura de notas en entornos de desarrollo con GPU consumer o solo CPU.

## Benchmarks y rendimiento

La model card incluye evaluaciones comparativas del autor, aunque no son benchmarks estandar (MMLU, HumanEval, GSM8K). Se recogen a continuacion los datos publicados.

| Evaluacion | v1.1 | Comparado | Observaciones del autor |
|---|---|---|---|
| 90 notas nuevas | 65,6% de los puntos frente a v1.0 | v1.0 | - |
| 90 notas nuevas | 65,8% frente a Qwen 3.5 4B Tweet Writer | Qwen 3.5 4B Tweet Writer | - |
| 30 reacciones nuevas (quote) | 1 error factual | v1.0: 8 errores | Juez factual |
| 71 ejemplos publicos | 55,3% frente a v1.0 | v1.0 | Errores senalados: de 34 a 6; puntuacion compatible con empate; los ejemplos publicos informaron el desarrollo |
| 71 ejemplos publicos | 39,1% frente a Nanbeige v2.1 | Nanbeige v2.1 | - |
| 71 ejemplos publicos | 39,4% frente a Inkling | Inkling | - |
| 200 prompts ficticios nuevos | 69,0% (intervalo 63,0%-74,8%) | distil-qwen3.5-4b-tweet-writer-GGUF | 22 errores de significado o intencion frente a 55 de Qwen; 1 post roto frente a 9 |
| 71 prompts publicos v5 | 28,2% | Qwen | Mas errores factuales que Qwen en esta prueba |
| 71 prompts compartidos | 26,1% | Inkling-2-Mini-tweet-v5 | - |

Los resultados de la tabla de "Benchmark results" de la model card corresponden a v1.0 salvo los indicados como v1.1; el autor remite al documento study/december-2026.md para el seguimiento de diciembre. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para Q4_K_M: archivo de 1,10 GB; pico de memoria de 1,81 GiB medido en la prueba de CPU del autor.
- GPU recomendadas: no se especifican en la informacion proporcionada.
- GPU consumer: no se indica compatibilidad concreta con modelos como RTX 4090; por el tamano del archivo (1,10 GB) y el pico de memoria reportado, es un modelo de baja huella compatible con entornos con poca memoria, pero el autor no publica pruebas en GPU.
- Despliegue: llama.cpp y llama-cpp (etiquetas del repositorio); el repositorio tambien declara compatibilidad con endpoints y biblioteca transformers. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 0,64 segundos por post en la prueba de CPU del autor; 3,48 segundos para Nanbeige v2.1 en la misma maquina. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano/archivo | Memoria pico (prueba CPU) | Latencia por post (prueba CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tweet Writer LFM3 1.7B v1.1 | 1,73B | GGUF Q4_K_M de 1,10 GB | 1,81 GiB | 0,64 s | LFM Open License v1.0 | Hugging Face (han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF) |
| Tweet Writer v2.1 Nanbeige 4.3 3B | No disponible | GGUF de 2,57 GB | 4,11 GiB | 3,48 s | No disponible | Hugging Face (han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF) |
| distil-qwen3.5-4b-tweet-writer-GGUF | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF) |
| Inkling-2-Mini-tweet-v5 | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (poseljacob/Inkling-2-Mini-tweet-v5) |

Segun la comparativa del autor: LFM3 se recomienda por velocidad y memoria (1,10 GB, 1,81 GiB y 0,64 s frente a 2,57 GB, 4,11 GiB y 3,48 s de Nanbeige); Nanbeige v2.1 se recomienda cuando prima la calidad de escritura y el manejo seguro de quote tweets. Frente a distil-qwen3.5-4b-tweet-writer-GGUF, LFM3 gano en 200 prompts ficticios nuevos (69,0%), pero obtuvo 28,2% en los 71 prompts publicos v5. Frente a Inkling-2-Mini-tweet-v5, LFM3 obtuvo 26,1% en los 71 prompts compartidos.

## Limitaciones y advertencias

- Idiomas: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Alcance muy acotado: el modelo esta entrenado para generar un unico post o reaccion a quote tweet; no se documentan capacidades generales de razonamiento, codigo, matematicas ni tool calling.
- Alucinacion y errores factuales: en la prueba de 30 reacciones nuevas, el juez factual marco 1 error en v1.1 (8 en v1.0); en los 71 prompts publicos, los errores senalados bajaron de 34 a 6, pero siguen existiendo.
- Riesgo de copiar las notas: en 90 notas nuevas, 67 borradores de v1.1 quedaron cercanos a la redaccion original, lo que puede limitar la reescritura creativa.
- Evaluaciones sesgadas: la comparacion frente a v1.0 no discrimina con fuerza (55,3% en los 71 ejemplos publicos, puntuacion compatible con empate segun el propio autor), y los ejemplos publicos informaron el desarrollo.
- Rendimiento inferior en los prompts publicos: 28,2% frente a Qwen y 26,1% frente a Inkling en los 71 prompts compartidos, con mas errores factuales que Qwen en esa prueba.
- Licencia: LFM Open License v1.0 con umbral de uso comercial; el autor advierte de consultar dicho umbral antes de un uso comercial.
- Repositorio no oficial: se trata de un modelo subido por un usuario (han669) con base LiquidAI/LFM3-1.7B; conviene verificar la licencia y los pesos del modelo base.
- Datos no disponibles: longitud de contexto, cuantizaciones alternativas, requisitos de GPU y benchmarks estandar no aparecen en la informacion proporcionada.
- Produccion: la model card remite a prompts y ajustes especificos por version (integration.json); usar prompts de v1.0 con v1.1 no esta garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF
- Descarga v1.1 Q4_K_M: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/resolve/main/v1.1/Tweet-Writer-LFM3-1.7B-v1.1.Q4_K_M.gguf
- Descarga v1.0 Q4_K_M: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/resolve/main/Tweet-Writer-LFM3-1.7B.Q4_K_M.gguf
- README de v1.1: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/blob/main/v1.1/README.md
- Ajustes de agente v1.1: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/blob/main/v1.1/integration.json
- Estudios y benchmarks (diciembre 2026): https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/tree/main/study
- Documento de benchmark de diciembre: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/blob/main/study/december-2026.md
- Integracion con llama.cpp: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/blob/main/INTEGRATION.md
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f72dfe953f534820b0cbbbff63b003fd2d43ced5/LICENSE
- Alternativa de mayor calidad: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Modelo comparable Qwen: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Modelo comparable Inkling: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Referencias arXiv citadas en las etiquetas: https://arxiv.org/abs/2308.08998 y https://arxiv.org/abs/2308.06259
