# jordimas/Marco-MT-Algharb-ct2

## Resumen

Marco-MT-Algharb-ct2 es la conversion a CTranslate2 del modelo de traduccion automatica ATH-MaaS/Marco-MT-Algharb, publicada por el usuario jordimas. El modelo original esta construido sobre la arquitectura Qwen3 y esta orientado a traduccion multilingue entre doce idiomas: ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman. Esta version concreta se distribuye cuantizada en bfloat16 y empaquetada con la libreria CTranslate2 para inferencia optimizada en CPU y GPU.

La relevancia de esta ficha radica en que ofrece un formato listo para produccion (CTranslate2) de un modelo de traduccion basado en un LLM moderno, lo que permite desplegarlo con menor huella de memoria y mayor rendimiento que el modelo original en transformers. El repositorio ocupa 29,5 GB y cuenta con 52 descargas en el momento de la consulta, lo que indica un uso incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer decoder-only); el modelo base es ATH-MaaS/Marco-MT-Algharb |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (cuantizacion de la conversion a CTranslate2) |
| Idiomas soportados | en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (ct2), con ficheros de tokenizer en formato transformers (tokenizer.json, vocab.json, merges.txt) |

## Arquitectura y entrenamiento

El modelo base ATH-MaaS/Marco-MT-Algharb emplea una arquitectura Qwen3, segun los tags del repositorio. Se trata, por tanto, de un transformer decoder-only adaptado a tareas de traduccion automatica y utilizado mediante prompts de chat con plantilla de conversacion (el ejemplo de la model card usa `apply_chat_template` con un mensaje de usuario que solicita la traduccion).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a CTranslate2 se realizo con `ct2-transformers-converter` con cuantizacion `bfloat16`, usando CTranslate2 4.9.4 y transformers 5.27.1. No se documentan innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- Traduccion automatica multilingue entre los doce idiomas listados (en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de).
- Generacion de texto condicionada por prompt de chat con plantilla de conversacion.
- Traduccion guiada por instrucciones en lenguaje natural (por ejemplo, "Please translate the following text into Ukrainian").
- Soporte de decodificacion greedy (`sampling_topk=1`) y generacion por lotes (`generate_batch`).
- Inferencia optimizada mediante CTranslate2 en CPU y GPU (`device="auto"`, `compute_type="auto"`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos y manuales entre ingles, aleman, ruso y ucraniano mediante prompts de chat, con inferencia por lotes en CTranslate2 para procesar grandes volumenes de parrafos.
- Localizacion de interfaces de producto: traduccion de cadenas de UI a chino, japones, coreano y arabe usando el modelo en modo batch, aprovechando el formato CTranslate2 para reducir latencia en servidores CPU.
- Traduccion de soporte al cliente: procesamiento de tickets y conversaciones multi-turno en varios idiomas, con la plantilla de chat del modelo para mantener el formato de instruccion.
- Pipelines de traduccion en entornos sin GPU: la conversion a CTranslate2 con bfloat16 permite ejecutar el modelo en CPU con `compute_type="auto"`, adecuado para despliegues en servidores sin acelerador.
- Traduccion de contenido editorial y noticias: uso del modelo para traducir articulos entre ingles y los idiomas eslavos y asiaticos soportados, con evaluacion de calidad mediante BLEU/chrF sobre FLORES-200.
- Investigacion en traduccion automatica: el modelo sirve como punto de partida para experimentos de fine-tuning o comparativas de calidad entre idiomas de bajos recursos como bhojpuri, estonio o serbio.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre FLORES-200 devtest, direccion en-uk, primeras 400 frases, decodificacion greedy:

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases) | BLEU | 30.44 |
| FLORES-200 devtest (en-uk, 400 frases) | chrF | 59.09 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 29,5 GB en bfloat16, por lo que la carga completa requiere del orden de decenas de GB de memoria.
- GPU recomendadas: no especificadas; por el tamano del repositorio, se requiere una GPU con memoria suficiente para el modelo completo (A100 40/80 GB, H100) o cuantizacion adicional para GPUs consumer.
- Cabe en GPU consumer: no disponible; con 29,5 GB en bfloat16 no cabe en GPUs de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: CTranslate2 (libreria principal del repo), con soporte de `device="auto"` y `compute_type="auto"`; tambien es posible usar el modelo base con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marco-MT-Algharb-ct2 (este) | no disponible | no disponible | BLEU 30.44 / chrF 59.09 en FLORES-200 en-uk (400 frases) | Apache 2.0 | Hugging Face, formato CTranslate2 |
| ATH-MaaS/Marco-MT-Algharb | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, formato transformers |
| Otros modelos de traduccion (NLLB, M2M-100) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La evaluacion publicada se limita a una unica direccion (en-uk) y a 400 frases, por lo que la calidad en el resto de idiomas no esta verificada.
- El modelo puede alucinar o producir traducciones inexactas en idiomas de bajos recursos como bhojpuri, estonio o serbio.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma mas alla de los doce idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base ATH-MaaS/Marco-MT-Algharb.
- El repositorio ocupa 29,5 GB, lo que exige recursos de almacenamiento y memoria considerables para su despliegue.
- La conversion a CTranslate2 puede introducir diferencias de calidad frente al modelo original en transformers; no se documenta una comparativa directa.
- El ejemplo de uso de la model card referencia `CTranslate2HQ/Marco-MT-Algharb-ct2`, distinto del ID del repositorio (`jordimas/Marco-MT-Algharb-ct2`), lo que puede requerir ajustar la ruta de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/jordimas/Marco-MT-Algharb-ct2
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-MT-Algharb
- CTranslate2: https://github.com/OpenNMT/CTranslate2
