# altslate/indic-router-embed-GGUF

## Resumen

indic-router-embed-GGUF es la version cuantizada en formato GGUF del modelo de embeddings altslate/indic-router-embed, desarrollado por altslate. No es un modelo generativo, sino un encoder de frases (feature-extraction, pipeline sentence-similarity) disenado para enrutamiento semantico de intenciones: recibe el ultimo mensaje del usuario y lo asigna a una de las rutas (flujos, agentes, herramientas o LLMs) que el operador describe en lenguaje natural, devolviendo `other` cuando ninguna encaja. Su nicho es el multilingue indio: cubre ingles, hindi, bengali, tamil, telugu, kannada, malayo, marati, gujarati, urdu, punyabi y oriya, ademas de Hinglish.

El modelo parte de BAAI/bge-m3 (licencia MIT) y se ha afinado para la tarea de routing, con 566.703.104 parametros totales y un repo de 1,8 GB que incluye las dos cuantizaciones publicadas. La relevancia practica esta en el coste: el fichero Q8_0 ocupa 635 MB y responde en 19 ms medianos en 4 nucleos de CPU, lo que permite clasificar intenciones en produccion sin GPU y con latencia inferior a la de cualquier llamada a un LLM.

Esta ficha cubre la version GGUF, pensada para llama.cpp y las herramientas construidas sobre el (llama-server, Ollama y derivados). La model card remite al repositorio principal para resultados de test, datos de entrenamiento y limitaciones detalladas, que no se reproducen aqui por no estar incluidos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base BAAI/bge-m3), pooling CLS sobre el primer token |
| Parametros totales | 566.703.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (635 MB), F16 (1,16 GB); el repo principal ofrece tambien ONNX int8 |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or; incluye Hinglish |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de BAAI/bge-m3, afinado para una tarea de similitud semantica entre el mensaje del usuario y la descripcion textual de cada ruta. El uso correcto exige pooling CLS: se toma el vector del primer token, tal como se hizo en entrenamiento, y por eso llama-server debe arrancarse con `--pooling cls`. Las rutas se representan como el texto `"<name>: <description>"`, exactamente con ese formato, y la asignacion se hace por producto escalar entre embeddings normalizados con un umbral (0,36 en los ejemplos de la model card, elegido sobre los conjuntos de desarrollo).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card remite al repositorio principal para esos datos. La innovacion destacable no esta en la arquitectura sino en el enfoque: sustituir un clasificador de intenciones cerrado por un router semantico cuyas clases se definen en texto plano, sin reentrenamiento cuando cambian las rutas, y con un umbral calibrado para derivar a `other` los mensajes fuera de catalogo. Los ficheros GGUF se convirtieron con `convert_hf_to_gguf.py` (commit `0bc838c`) desde los pesos del commit `bab8195` del repo principal.

## Capacidades

- Generacion de embeddings de frase para similitud semantica (feature-extraction, sentence-similarity).
- Enrutamiento de intenciones contra un catalogo de rutas descrito en lenguaje natural, sin reentrenamiento.
- Deteccion de mensajes fuera de catalogo mediante umbral y salida `other`.
- Cobertura multilingue de 12 idiomas, con enfasis en lenguas indias y en Hinglish (mezcla hindi-ingles).
- Procesamiento del ultimo mensaje del usuario como unidad de clasificacion.
- Inferencia en CPU sin GPU, con latencia de decenas de milisegundos.
- No soporta generacion de texto, tool calling nativo, agentes ni vision: es exclusivamente un encoder.

## Casos de uso

- Atencion al cliente en telefonia india: clasificar mensajes como recarga, pago de factura, reclamacion o peticion de agente humano antes de derivar al flujo o al LLM correspondiente, cubriendo hindi, tamil, bengali y Hinglish con un solo modelo.
- Enrutamiento previo a un LLM en pipelines RAG: usar el router como primera etapa para decidir que agente o herramienta atiende la consulta y reservar el modelo generativo solo para los casos que lo requieren, reduciendo coste por token.
- Clasificacion de tickets de soporte: mapear el texto libre de un ticket a categorias operativas definidas por el equipo, con capacidad de devolver `other` para colas de triaje manual.
- Moderacion y derivacion en chatbots de banca o fintech: separar consultas de saldo, transferencias, bloqueo de tarjeta y fraude con descripciones de ruta editables sin reentrenar el modelo.
- Despliegue en el borde o en servidores modestos: al caber en 635 MB y responder en 19 ms en 4 nucleos de CPU, es viable en instancias sin GPU o en dispositivos con llama.cpp.
- Experimentacion rapida de nuevas rutas: al definirse las clases como texto, un equipo de producto puede anadir o reescribir rutas y recalcular solo los embeddings de las descripciones, sin ciclo de entrenamiento.
- Normalizacion de lenguaje mixto: manejar mensajes Hinglish que los clasificadores entrenados solo en ingles o solo en hindi fallan con frecuencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de fidelidad frente al modelo PyTorch y de latencia, medidos sobre los conjuntos de desarrollo (15.730 mensajes):

| Metrica | Q8_0 | F16 |
|---|---|---|
| Misma respuesta que el modelo PyTorch (dev) | 99,1% (15.592 de 15.730) | 99,8% (15.705 de 15.730) |
| Latencia mediana, 4 nucleos CPU | 19 ms | 100 ms |
| Tamano del fichero | 635 MB | 1,16 GB |

La latencia se midio con llama-server sobre 4 nucleos Arm de un NVIDIA GB10, un mensaje cada vez e incluyendo la llamada HTTP, mediana de 200 ejecuciones. En CPU, el fichero ONNX int8 del repo principal es mas rapido (10 ms). No se han publicado resultados de benchmarks de clasificacion (precision, recall, F1 por idioma) en la informacion disponible; la model card remite al repositorio principal para los test results.

## Requisitos de hardware

- VRAM: no requiere GPU; en GPU la huella es minima (menos de 1 GB para Q8_0 y alrededor de 1,2 GB para F16 en memoria).
- GPU recomendadas: cualquiera con suficiente memoria para el fichero elegido; no hay requisitos especificos publicados.
- CPU: funciona en 4 nucleos con 19 ms de latencia mediana (Q8_0), lo que lo hace apto para instancias pequenas y despliegues en el borde.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Despliegue: llama.cpp mediante `llama-server -hf altslate/indic-router-embed-GGUF:Q8_0 --embedding --pooling cls --port 8080`; tambien valido el fichero ONNX int8 del repo principal para CPU.
- Throughput: no disponible; solo se publica latencia de una peticion secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| indic-router-embed-GGUF | 566,7 M | no disponible | 12 (indias + en, Hinglish) | MIT | GGUF |
| BAAI/bge-m3 (modelo base) | no disponible en la informacion | no disponible | multilingue amplio | MIT | safetensors |
| Router basado en LLM generativo (p. ej. un modelo de 7-8 B) | miles de millones | largo | amplio | variable | safetensors/GGUF |

Frente a bge-m3, este modelo esta afinado especificamente para routing y anade el formato de ruta `"<name>: <description>"` y el umbral calibrado; frente a usar un LLM generativo como router, ofrece latencia de 19 ms en CPU y un tamano de 635 MB, a costa de no poder razonar sobre instrucciones complejas ni generar explicaciones. No se dispone de datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo procesa el ultimo mensaje del usuario; no mantiene contexto conversacional ni historial.
- El umbral 0,36 se eligio sobre los conjuntos de desarrollo y debe validarse con trafico propio antes de produccion.
- El formato del texto de ruta es estricto (`"<name>: <description>"`); desviarse de el degrada la calidad de la clasificacion.
- Requiere pooling CLS; usar otro pooling en llama.cpp produce resultados incorrectos.
- No es un modelo generativo: no responde preguntas, no ejecuta herramientas y no razona en varios pasos.
- La cobertura linguistica se limita a los 12 idiomas declarados; el rendimiento fuera de ellos no esta documentado.
- Riesgo de confusion entre rutas con descripciones solapadas o ambiguas; conviene disenar descripciones discriminativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos cuando un mensaje fuera de catalogo supera el umbral.
- La licencia MIT permite uso comercial; el modelo base bge-m3 tambien es MIT, segun la model card.
- Los resultados de test publicados corresponden al modelo PyTorch, no a los ficheros GGUF, que solo se validaron contra el modelo PyTorch en los conjuntos de desarrollo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/indic-router-embed-GGUF
- Modelo base: https://huggingface.co/altslate/indic-router-embed
- Modelo del que deriva el base: https://huggingface.co/BAAI/bge-m3
