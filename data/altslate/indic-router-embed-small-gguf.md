# altslate/indic-router-embed-small-GGUF

## Resumen

`indic-router-embed-small-GGUF` es la version cuantizada en formato GGUF de `altslate/indic-router-embed-small`, un modelo de embeddings de 140 millones de parametros disenado especificamente para enrutamiento semantico de mensajes de usuario hacia rutas (flujos, agentes, herramientas o LLM) descritas en ingles sencillo. El modelo esta pensado para usuarios que escriben en lenguas indias, Hinglish o ingles, y devuelve la etiqueta `other` cuando ninguna ruta encaja.

La relevancia practica reside en su eficiencia: al ser un encoder pequeno (mmBERT-small) con una capa densa final de 384 a 1024 dimensiones, permite enrutar cada mensaje con una pasada de encoder y un producto escalar, sin reentrenar cuando cambia la lista de rutas. En pruebas retenidas con 8 rutas candidatas obtiene 0.720 de media en hindi, hinglish, bengali, kannada, malayalam, tamil, telugu y urdu, frente a 0.578 del mejor modelo abierto de su tamano probado, y 0.900 en CLINC150.

Esta version GGUF esta preparada para ejecutarse con `llama.cpp` y `llama-server`, con ficheros Q8_0 (164 MB) y F16 (296 MB), mas un `dense.npz` que contiene la capa lineal final que debe aplicarse manualmente en numpy tras obtener el vector medio-pooled del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con capa densa final 384 a 1024 con sesgo |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrenado y evaluado hasta 128 tokens) |
| Tipos de cuantizacion | Q8_0, F16 |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, F16) + `dense.npz` (float32) |

## Arquitectura y entrenamiento

El modelo es un router de embeddings basado en el encoder mmBERT-small, con 140 millones de parametros, seguido de una capa lineal final de 384 a 1024 dimensiones con sesgo (`2_Dense`). El flujo de inferencia consiste en codificar las descripciones de ruta (formato `"<name>: <description>"`) una sola vez y almacenar sus vectores; despues, cada mensaje del usuario se codifica con una pasada del encoder, se aplica la capa densa y se normaliza, y la ruta se elige por producto escalar con un umbral por defecto de 0.375 (calibrado en dev sets donde el 15 % de los mensajes no tenia ruta correcta). Si la puntuacion maxima queda por debajo del umbral, la salida es `other`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado y evaluado con entradas de hasta 128 tokens y que la lista de rutas puede modificarse por peticion sin reentrenamiento. Los ficheros GGUF se convirtieron desde la revision `430009b` con `convert_hf_to_gguf.py` de llama.cpp (commit `ef7927c`), probados con la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13` (build 13326).

## Capacidades

- Enrutamiento semantico de mensajes de usuario hacia rutas definidas en ingles sencillo (flujos, agentes, herramientas o LLM).
- Clasificacion de intenciones con etiqueta de rechazo `other` cuando ninguna ruta encaja.
- Soporte multilingue para 12 idiomas: ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marati, gujarati, urdu, punyabi y oriya.
- Manejo de Hinglish (mezcla hindi-ingles) como caso de uso explicito.
- Generacion de embeddings de similitud semantica (`sentence-similarity`) con pooling medio.
- Compatibilidad con `llama-server` mediante el endpoint nativo `/embedding` con `embd_normalize: -1` para obtener el vector crudo antes de aplicar la capa densa.
- No soporta tool calling nativo, agentes multi-paso ni razonamiento generativo: es un modelo de embeddings, no un generador de texto.

## Casos de uso

- Enrutamiento de atencion al cliente en India: el modelo clasifica cada mensaje entrante (en hindi, hinglish, bengali, tamil, etc.) hacia rutas como `recharge`, `bill_payment`, `complaint` o `talk_to_agent`, con una latencia de 6,9 ms por mensaje en CPU Arm con Q8_0, lo que permite integrarlo en el front de un chatbot sin coste perceptible.
- Orquestacion de agentes y herramientas: cada mensaje del usuario se enruta a un agente especializado o a una herramienta concreta; al cambiar la lista de rutas basta con re-embeder las descripciones, sin reentrenar el modelo.
- Deteccion de intencion fuera de dominio: el umbral configurable (0.375 por defecto) permite derivar a `other` los mensajes que no encajan en ninguna ruta, evitando respuestas erroneas en produccion.
- Moderacion y triaje de tickets: clasificacion rapida de quejas, incidencias tecnicas o consultas de facturacion en soporte multiidioma, usando el vector de similitud frente a descripciones predefinidas.
- Enrutamiento en asistentes de voz o IVR: al ser un encoder de 140M con latencia de milisegundos, es adecuado para decidir el siguiente paso en un arbol de dialogo antes de invocar un LLM generativo, reduciendo coste y latencia.
- Clasificacion de consultas en comercio electronico: separar mensajes de seguimiento de pedido, devoluciones, pagos y atencion humana en usuarios que escriben en lenguas indias o hinglish.
- Filtrado previo en pipelines RAG: decidir si una consulta debe ir a un indice vectorial concreto, a una base de datos estructurada o a un LLM general, usando las descripciones de cada fuente como rutas.

## Benchmarks y rendimiento

Resultados reportados en la model card (dev sets de la evaluacion del modelo original: 15.730 mensajes, MASSIVE en 9 idiomas con 8 rutas candidatas, CLINC150 y otros):

| Metrica | Original (PyTorch) | Q8_0 | F16 |
|---|---|---|---|
| Misma ruta que el original | no aplica | 99,0 % (15.573 de 15.730) | 99,9 % (15.718 de 15.730) |
| MASSIVE, media de 8 idiomas no ingleses | 0,725 | 0,723 | 0,725 |
| CLINC150 | 0,950 | 0,950 | 0,951 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Precision media en 8 rutas (hindi, hinglish, bengali, kannada, malayalam, tamil, telugu, urdu) | 0,720 |
| Mejor otro modelo abierto de su tamano probado | 0,578 |
| CLINC150 | 0,900 |
| Latencia (Q8_0, 200 mensajes en hindi, mediana, incluye llamada HTTP y paso numpy, 4 hilos CPU Arm en NVIDIA GB10) | 6,9 ms por mensaje |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB con Q8_0 (164 MB de pesos) y alrededor de 0,5 GB con F16 (296 MB), incluyendo overhead de contexto y buffers de llama.cpp.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y tambien en CPU; la model card reporta 6,9 ms por mensaje en 4 hilos CPU Arm de un NVIDIA GB10 con Q8_0.
- Despliegue recomendado con `llama-server` (`llama.cpp`), usando `-hf altslate/indic-router-embed-small-GGUF:Q8_0 --embedding --pooling mean --port 8080`.
- La capa densa final debe aplicarse en cliente con `dense.npz` (1,6 MB, matriz 1024 x 384 float32 y sesgo de 1024). Es imprescindible usar el endpoint nativo `/embedding` con `"embd_normalize": -1`; el endpoint estilo OpenAI `/v1/embeddings` normaliza antes de aplicar la capa y produce resultados distintos.
- Throughput estimado: no disponible mas alla de la latencia mediana reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (8 rutas, media 8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-router-embed-small-GGUF (este) | 140M | 128 tokens | 0,720 (0,723 con Q8_0) | Apache 2.0 | GGUF en Hugging Face |
| indic-router-embed-small (original) | 140M | 128 tokens | 0,720 | Apache 2.0 | PyTorch en Hugging Face |
| indic-router-embed-GGUF | ~560M (4x) | no disponible | 0,747 | no disponible | GGUF en Hugging Face |
| Mejor otro modelo abierto de su tamano probado por el autor | no disponible | no disponible | 0,578 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado con entradas de hasta 128 tokens; mensajes mas largos pueden degradar la precision del enrutamiento.
- La capa densa final (`dense.npz`) debe aplicarse manualmente en cliente; omitirla produce rutas incorrectas.
- El endpoint `/v1/embeddings` de llama-server no es valido para este modelo porque normaliza antes de la capa densa; hay que usar `/embedding` con `embd_normalize: -1`.
- Q8_0 esta en el limite de tolerancia del autor (99,0 % de coincidencia con el original frente al 99 % exigido); para maxima fidelidad se recomienda F16.
- El umbral 0.375 se calibro en dev sets donde el 15 % de mensajes no tenia ruta correcta; en produccion conviene ajustarlo segun la tasa de rechazo deseada.
- Es un modelo de embeddings para enrutamiento, no un generador: no produce texto, no soporta tool calling nativo ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni comportamiento fuera de los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en el despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/indic-router-embed-small-GGUF
- Modelo original: https://huggingface.co/altslate/indic-router-embed-small
- Version GGUF del modelo 4x mayor: https://huggingface.co/altslate/indic-router-embed-GGUF
- Modelo 4x mayor: https://huggingface.co/altslate/indic-router-embed
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
