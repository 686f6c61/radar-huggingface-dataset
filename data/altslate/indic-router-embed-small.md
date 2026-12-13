# altslate/indic-router-embed-small

## Resumen

indic-router-embed-small es un modelo de embeddings especializado en enrutamiento semantico (intent routing) para mensajes escritos en lenguas indias, hinglish e ingles. Lo desarrolla altslate y se presenta como la version pequena de indic-router-embed. Su funcion no es generar texto, sino decidir a que "ruta" (un flujo, un agente, una herramienta o un LLM) corresponde cada mensaje del usuario a partir de una lista de rutas descritas en lenguaje natural, devolviendo `other` cuando ninguna encaja.

Arquitectonicamente es un encoder tipo ModernBERT afinado desde altslate/indic-embed-small, con 140.493.696 parametros y una ventana de 128 tokens. La innovacion practica es que las descripciones de las rutas se embeben una sola vez y cada mensaje cuesta una pasada de un encoder pequeno mas un producto escalar, lo que permite ejecutarlo en CPU o en el navegador (via transformers.js) con una latencia de milisegundos y sin reentrenar cuando cambia la lista de rutas.

Es relevante para equipos que construyen asistentes de voz, chatbots o agentes sobre el mercado indio, donde los usuarios alternan entre ingles, hindi y hinglish. Frente a alternativas del mismo tamano, el autor reporta una precision media de 0.720 en ocho rutas candidatas, frente a 0.578 del mejor modelo abierto de su tamano probado, con licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), fine-tune de altslate/indic-embed-small |
| Parametros totales | 140.493.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length, truncado en entrenamiento y prueba) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; pesos safetensors en el repo; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or (ademas de hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 de 564 MB y model_fp16.onnx de 282 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 140M parametros afinado desde indic-embed-small, que a su vez es la base sobre la que se construye la familia indic-router-embed. Incluye una cabeza de proyeccion sobre el pooling de tokens; la model card advierte explicitamente de que no debe usarse el pipeline `feature-extraction`, porque haria mean-pooling de los estados de 384 dimensiones y se saltaria esa cabeza de proyeccion. La salida de `sentence_embedding` ya viene normalizada.

El entrenamiento se realizo sobre datos sinteticos generados por un modelo con licencia MIT, sin usar datos de test ni salidas de Arch-Router. El texto de cada ruta se formatea como `"<name>: <description>"`, exactamente igual en entrenamiento y en prueba, y el mensaje de entrada es unicamente el ultimo mensaje del usuario. El umbral de similitud recomendado, 0.375, se selecciono sobre los conjuntos de desarrollo, donde el 15% de los mensajes no tenia ruta correcta. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Enrutamiento semantico de intenciones: asigna cada mensaje a una de las rutas descritas por el usuario, o a `other` si ninguna supera el umbral.
- Rutas definidas en tiempo de inferencia: la lista de rutas puede cambiar de una peticion a otra sin reentrenar, basta con reembeber las descripciones.
- Multilinguee para lenguas indias: cubre hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, urdu, punyabi y oriya, ademas de ingles.
- Soporte de hinglish: maneja mensajes que mezclan hindi romanizado e ingles, con una precision reportada de 0.776.
- Clasificacion de intenciones fuera de alcance: detecta preguntas que no corresponden a ninguna ruta y las deriva a `other`.
- Ejecucion en CPU y en navegador: compatible con sentence-transformers, transformers.js y ONNX, ademas de text-embeddings-inference segun los tags.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision; su unica salida es un embedding.

## Casos de uso

- Enrutamiento en atencion al cliente: con una lista de rutas como recarga, pago de facturas, reclamaciones y hablar con un agente, el modelo clasifica cada mensaje entrante en milisegundos y lo deriva al flujo o al equipo adecuado, sin necesidad de reentrenar cuando cambian los flujos.
- Asistentes de voz para el mercado indio: al ejecutarse en CPU con 6,5 ms por mensaje en cuatro nucleos, encaja en pipelines de voz en tiempo real donde el usuario alterna hindi, ingles y hinglish, y permite decidir si la consulta va a un agente automatico o a un humano.
- Triaje previo a un LLM: actua como router barato que decide si una consulta debe enviarse a un modelo grande, a una herramienta o a un flujo determinista, reduciendo el coste de inferencia en produccion.
- Agentes multi-herramienta: con descripciones de herramientas como rutas, el modelo selecciona que tool invocar antes de que un agente de mayor tamano ejecute la accion, aportando una capa de decision rapida y determinista.
- Chatbots en el navegador: mediante transformers.js con el ONNX fp16 de 282 MB, el enrutamiento puede ejecutarse en el dispositivo del usuario sin enviar el mensaje a un servidor, util para privacidad o para aplicaciones web ligeras.
- Deteccion de consultas fuera de alcance: con el umbral configurable, el modelo descarta preguntas que no corresponden a ningun flujo (por ejemplo, preguntas generales) y evita respuestas erroneas de un bot especializado.
- Clasificacion de intenciones en ingles: con CLINC150 (150 intenciones mas preguntas fuera de alcance) reporta 0.900, lo que permite reutilizarlo en sistemas de intenciones en ingles sin cambiar de modelo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (tests held-out, 8 rutas candidatas):

| Benchmark | indic-router-embed-small | indic-router-embed (568M) | Horizon-Labs/multilingual-embedding-small | indic-embed-small | multilingual-e5-small | Qwen3-4B-Instruct-2507 (router) | Arch-Router-1.5B | Qwen3-1.7B |
|---|---|---|---|---|---|---|---|---|
| Precision media (8 rutas, 8 idiomas) | 0.720 | 0.747 | 0.578 | 0.577 | 0.475 | 0.766 | no disponible | no disponible |
| Hinglish | 0.776 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Ingles | 0.791 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| CLINC150 (150 intenciones + fuera de alcance) | 0.900 | 0.937 | no disponible | no disponible | no disponible | 0.965 | 0.953 | 0.934 |

Segun el autor, el modelo envia a `other` el 70% de las preguntas fuera de alcance de CLINC150, frente al 80% de la version grande. La latencia reportada es de 6,5 ms por mensaje en 4 nucleos de CPU con el archivo ONNX (60 ms con PyTorch) y 6 ms en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 564 MB en ONNX; en FP16, unos 282 MB. En GPU cabe en cualquier tarjeta con al menos 1 GB libre.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para despliegues de alto throughput, cualquier GPU moderna (RTX 4090, A100, H100) sirve, aunque el cuello de botella no sera el modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual, e incluso en CPU y en el navegador.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime, transformers.js (navegador o Node), y text-embeddings-inference segun los tags del repo.
- Latencia y throughput: 6,5 ms por mensaje en 4 nucleos de CPU con ONNX, 60 ms con PyTorch, 6 ms en GPU. Las rutas se embeben una sola vez, por lo que el coste por mensaje es una unica pasada del encoder mas un producto escalar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (8 rutas) | CLINC150 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| indic-router-embed-small | 140M | 128 tokens | 0.720 | 0.900 | Apache-2.0 | Hugging Face |
| indic-router-embed | 568M | no disponible | 0.747 | 0.937 | no disponible en la informacion | Hugging Face |
| Horizon-Labs/multilingual-embedding-small | no disponible | no disponible | 0.578 | no disponible | no disponible en la informacion | Hugging Face |
| multilingual-e5-small | no disponible | no disponible | 0.475 | no disponible | no disponible en la informacion | Hugging Face |
| Arch-Router-1.5B | 1.5B | no disponible | no disponible | 0.953 | no disponible en la informacion | Hugging Face |
| Qwen3-1.7B (como router) | 1.7B | no disponible | no disponible | 0.934 | no disponible en la informacion | Hugging Face |

La comparativa muestra el compromiso clasico: la version grande y los modelos LLM usados como router obtienen mejor precision, pero con 4 a 29 veces mas parametros y mayor coste por mensaje. indic-router-embed-small se situa como la opcion mas ligera con precision competitiva en lenguas indias e hinglish.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni ejecuta acciones, solo devuelve la ruta mas probable.
- Ventana de contexto muy corta (128 tokens): los mensajes mas largos se truncan, lo que puede perder informacion relevante en consultas extensas.
- Precision limitada frente a LLMs: con 0.720 de media y 0.900 en CLINC150, queda por debajo de la version grande y de modelos de 1,5B a 4B usados como router.
- Deteccion de fuera de alcance imperfecta: solo el 70% de las preguntas fuera de alcance de CLINC150 se envian a `other`, por lo que algunas consultas irrelevantes se asignaran a una ruta.
- Dependencia del umbral: el valor 0.375 se ajusto en los conjuntos de desarrollo del autor; en trafico real conviene recalibrarlo sobre una muestra propia.
- Sensibilidad al formato: el texto de la ruta debe ser exactamente `"<name>: <description>"` y el mensaje debe ser solo el ultimo turno del usuario; desviarse de ese formato puede degradar el rendimiento.
- Entrenamiento sobre datos sinteticos: no se detalla la composicion del dataset ni el numero de tokens, lo que limita la evaluacion independiente de sesgos.
- Riesgo de sesgo linguistico: aunque cubre once lenguas indias, la cobertura y calidad pueden variar entre idiomas; el autor solo reporta cifras agregadas y para hinglish e ingles.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones de los modelos base y de los datos sinteticos en despliegues regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-router-embed-small
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-router
- Version grande: https://huggingface.co/altslate/indic-router-embed
- Modelo base: https://huggingface.co/altslate/indic-embed-small
- Alternativa comparada: https://huggingface.co/Horizon-Labs/multilingual-embedding-small
