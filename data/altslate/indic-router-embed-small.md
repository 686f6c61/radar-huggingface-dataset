# altslate/indic-router-embed-small

## Resumen

indic-router-embed-small es un modelo de embeddings de 140 millones de parámetros desarrollado por altslate, concebido específicamente como enrutador semántico (semantic router) para dirigir mensajes de usuario hacia la ruta adecuada dentro de un sistema conversacional. A diferencia de un LLM generativo, no produce texto: convierte cada mensaje en un vector y lo compara mediante producto escalar con las descripciones de rutas definidas por el desarrollador en inglés sencillo, devolviendo la ruta más afín o la etiqueta `other` si ninguna supera un umbral. Está afinado a partir de indic-embed-small (Apache-2.0) y cubre inglés, hindi, bengalí, tamil, telugu, kannada, malayalam, marathi, guyaratí, urdu, punyabí y oriya, además de Hinglish.

Su relevancia radica en que resuelve el problema del enrutamiento de intenciones en aplicaciones multilingües de la India sin necesidad de reentrenar el modelo cuando cambia la lista de rutas: basta con reembeber las descripciones. Con 140M de parámetros y una latencia de 6,5 ms por mensaje en 4 núcleos de CPU con el fichero ONNX, es viable ejecutarlo en el navegador vía transformers.js o en el servidor junto a un LLM mayor que solo se invoca cuando la ruta lo requiere.

La arquitectura subyacente es ModernBERT (encoder transformer), con una longitud máxima de secuencia de 128 tokens y una dimensión de embedding de 384. La licencia Apache-2.0 permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de proyección |
| Parámetros totales | 140.493.696 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length) |
| Tipos de cuantización | ONNX fp32 (564 MB), ONNX fp16 (282 MB); safetensors en fp32 |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or; además Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT de 140M de parámetros, con pooling y una cabeza de proyección que produce embeddings normalizados de 384 dimensiones. Se entrenó mediante fine-tuning de indic-embed-small (Apache-2.0) sobre datos sintéticos generados por un modelo con licencia MIT. Según la model card, no se utilizaron datos de test ni salidas de Arch-Router durante el entrenamiento. La tarea de entrenamiento es de similitud semántica orientada a enrutamiento: cada par (mensaje, ruta) se representa como `"<name>: <description>"` y el modelo aprende a acercar mensajes a la descripción de su ruta correcta.

La innovación principal no está en la arquitectura sino en el planteamiento: el enrutamiento se reduce a un producto escalar entre el embedding del mensaje y los embeddings de las descripciones de rutas, calculados una sola vez. Esto permite cambiar la lista de rutas en cada petición sin reentrenar y mantiene el coste por mensaje en una sola pasada de un encoder pequeño. El umbral recomendado de 0,375 se eligió sobre los conjuntos de desarrollo, donde el 15% de los mensajes no tenía ruta correcta.

## Capacidades

- Enrutamiento semántico de intenciones hacia un conjunto de rutas descritas en lenguaje natural.
- Clasificación de intención multilingüe en 12 idiomas de la India más inglés y Hinglish.
- Detección de mensajes fuera de alcance (out-of-scope) mediante la etiqueta `other` y un umbral configurable.
- Embeddings de frase normalizados de 384 dimensiones aptos para similitud coseno.
- Ejecución en navegador y Node mediante transformers.js con el fichero ONNX fp16.
- Integración con sentence-transformers, Text Embeddings Inference y endpoints compatibles.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un encoder de enrutamiento.

## Casos de uso

- Atención al cliente en centros de contacto indios: el modelo clasifica cada mensaje entrante en rutas como recarga, pago de factura, queja o hablar con agente, con latencia de milisegundos en CPU, lo que permite enrutar antes de invocar un LLM mayor.
- Voice agents y asistentes telefónicos: al procesar solo el último mensaje del usuario y caber en 128 tokens, encaja en pipelines de ASR a enrutamiento a TTS con presupuesto de latencia ajustado.
- Enrutamiento a herramientas o agentes en un orquestador multiagente: cada herramienta se describe en inglés y el modelo decide cuál invocar, sin reentrenar cuando se añaden nuevas herramientas.
- Aplicaciones de chat en el navegador: con transformers.js y el ONNX fp16 de 282 MB, el enrutamiento se ejecuta en el dispositivo del usuario sin enviar el mensaje a un servidor.
- Filtrado de consultas fuera de dominio: el umbral configurable permite derivar a `other` las preguntas ajenas al negocio (por ejemplo, resultados deportivos) y evitar respuestas irrelevantes.
- Clasificación de intenciones en asistentes de banca o telecomunicaciones multilingües: cubre hindi, bengalí, tamil, telugu, kannada, malayalam, marathi, guyaratí, urdu, punyabí y oriya con un único modelo.
- Preprocesado de pipelines RAG: decidir si una consulta debe ir a búsqueda documental, a una herramienta o a un agente humano antes de gastar tokens en un LLM grande.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión en tests held-out con 8 rutas candidatas):

| Benchmark | indic-router-embed-small | indic-embed-small (base) | multilingual-e5-small | indic-router-embed (568M) | Qwen3-4B-Instruct-2507 como router |
|---|---|---|---|---|---|
| Media 8 idiomas (hi, Hinglish, bn, kn, ml, ta, te, ur) | 0,720 | 0,577 | 0,475 | 0,747 | 0,766 |
| Hinglish | 0,776 | no disponible | no disponible | no disponible | no disponible |
| Inglés | 0,791 | no disponible | no disponible | no disponible | no disponible |
| CLINC150 (150 intenciones + out-of-scope) | 0,900 | no disponible | no disponible | 0,937 | 0,965 |

En CLINC150, Arch-Router-1.5B alcanza 0,953 y Qwen3-1.7B 0,934, ambos por encima de este modelo. La versión pequeña envía a `other` el 70% de las preguntas fuera de alcance de CLINC150, frente al 80% de la versión grande.

Rendimiento medido: 6,5 ms por mensaje en 4 núcleos de CPU con ONNX, 60 ms con PyTorch, 6 ms en GPU. El ONNX fp32 coincide al 100% con el modelo PyTorch en los mensajes de desarrollo (15.730 de 15.730).

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp16 (282 MB de pesos ONNX) y aproximadamente 0,6 GB en fp32 (564 MB).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 4090 o superior no aporta ventaja significativa frente a CPU por el tamaño del modelo. En servidor, A100 o H100 solo tienen sentido si se comparte con otros modelos.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; también en CPU y en navegador.
- Despliegue: sentence-transformers, Text Embeddings Inference, ONNX Runtime, transformers.js (navegador y Node), llama.cpp no aplica (no es un modelo generativo).
- Latencia: 6,5 ms por mensaje en 4 núcleos de CPU con ONNX, 60 ms con PyTorch, 6 ms en GPU. El throughput escala linealmente con el número de núcleos o de instancias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media 8 idiomas | CLINC150 | Licencia |
|---|---|---|---|---|---|
| indic-router-embed-small | 140M | 128 tokens | 0,720 | 0,900 | Apache-2.0 |
| indic-router-embed | 568M | no disponible | 0,747 | 0,937 | no disponible |
| indic-embed-small | 140M | 128 tokens | 0,577 | no disponible | Apache-2.0 |
| multilingual-e5-small | no disponible | no disponible | 0,475 | no disponible | no disponible |
| Arch-Router-1.5B | 1.500M | no disponible | no disponible | 0,953 | no disponible |
| Qwen3-1.7B | 1.700M | no disponible | no disponible | 0,934 | no disponible |

La ventaja de indic-router-embed-small frente a los routers basados en LLM es el coste: 140M de parámetros y 6,5 ms en CPU frente a miles de millones de parámetros y latencias de decodificación generativa. La desventaja es la precisión en out-of-scope y en intenciones muy finas, donde los LLM mayores y la versión de 568M rinden mejor.

## Limitaciones y advertencias

- Solo procesa el último mensaje del usuario; no mantiene estado conversacional ni contexto multi-turno.
- Ventana de 128 tokens: mensajes largos se truncan, lo que puede degradar el enrutamiento en consultas extensas.
- No es un modelo generativo: no responde, no razona y no ejecuta herramientas; solo clasifica.
- El umbral de 0,375 está calibrado sobre los conjuntos de desarrollo del autor; conviene validarlo sobre tráfico propio antes de producción.
- Envía a `other` el 70% de las preguntas fuera de alcance de CLINC150, por debajo del 80% de la versión grande: puede colar consultas ajenas en rutas válidas.
- El rendimiento en idiomas no incluidos en el entrenamiento (por ejemplo, idiomas europeos distintos del inglés) no está documentado.
- Riesgo de sesgo por los datos sintéticos de entrenamiento: la distribución de rutas y mensajes sintéticos puede no reflejar la de dominios reales.
- No se han publicado evaluaciones de robustez frente a errores ortográficos, transliteraciones informales o ruido de ASR.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base indic-embed-small y del modelo MIT que generó los datos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-router-embed-small
- Modelo base: https://huggingface.co/altslate/indic-embed-small
- Versión grande: https://huggingface.co/altslate/indic-router-embed
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-router
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Documentación de sentence-transformers: https://sbert.net
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
