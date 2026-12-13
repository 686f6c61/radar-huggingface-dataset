# altslate/indic-router-embed

## Resumen

indic-router-embed es un modelo de embeddings especializado en enrutamiento semantico de intenciones (intent routing) para asistentes conversacionales, agentes y sistemas de atencion al cliente que reciben mensajes en lenguas indicas, hinglish o ingles. Lo desarrolla altslate y se distribuye bajo licencia MIT. Su funcion es decidir a que flujo, herramienta, agente o LLM debe enviarse cada mensaje del usuario, eligiendo entre una lista de rutas descritas en lenguaje natural que puede cambiar en cada peticion sin reentrenar el modelo.

Tecnicamente es un encoder XLM-RoBERTa de 567 millones de parametros afinado a partir de BAAI/bge-m3. El coste por mensaje es una sola pasada del encoder mas un producto escalar contra los embeddings de las rutas, precalculados una vez. Esto lo hace mucho mas rapido que usar un LLM generativo como router: 6 ms por mensaje en GPU fp16 y 10 ms en 4 nucleos de CPU con la version int8 ONNX, frente a los 90-430 ms de los routers basados en LLM que el autor compara.

Es relevante porque cubre un nicho poco atendido: el enrutamiento multilingue para el mercado indio (hindi, bengali, tamil, telugu, kannada, malayo, marati, gujarati, urdu, punyabi y oriya, ademas de hinglish e ingles) con un modelo pequeno, desplegable en CPU y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tune de BAAI/bge-m3 |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length, truncado en entrenamiento y prueba) |
| Tipos de cuantizacion | fp32 (PyTorch), fp16 ONNX, int8 ONNX (cuantizacion dinamica per-channel), GGUF Q8_0 y F16 |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or; incluye hinglish |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8), GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa de 568M parametros afinado desde BAAI/bge-m3. El embedding de cada texto se obtiene tomando el estado oculto del primer token (CLS) y normalizandolo L2. El enrutamiento se resuelve por similitud coseno entre el embedding del mensaje y los embeddings de las descripciones de rutas, con un umbral (0.36 por defecto, configurable en `router_config.json`) por debajo del cual la respuesta es `other`.

El fine-tune se realizo sobre datos sinteticos generados por un modelo con licencia MIT, segun indica el autor. No se usaron datos de test ni salidas de Arch-Router para el entrenamiento. El formato de texto de las rutas es `"<name>: <description>"`, identico en entrenamiento, prueba y produccion, y el mensaje de entrada es unicamente el ultimo turno del usuario. El modelo esta pensado para ser usado con sentence-transformers, pero tambien admite uso directo con transformers tomando el CLS y normalizando.

## Capacidades

- Enrutamiento semantico de intenciones entre un conjunto arbitrario de rutas descritas en lenguaje natural, sin reentrenamiento al cambiar la lista.
- Clasificacion con rechazo: devuelve `other` cuando ningun candidato supera el umbral de similitud.
- Soporte multilingue para 12 idiomas, con enfasis en lenguas indicas y en texto mezclado hindi-ingles (hinglish).
- Generacion de embeddings de frases para similitud semantica general, heredada del modelo base bge-m3.
- Integracion con sentence-transformers, ONNX Runtime, llama.cpp (modo embedding con pooling CLS) y text-embeddings-inference.
- No soporta tool calling, agentes multi-paso, vision ni audio: es exclusivamente un encoder de enrutamiento.

## Casos de uso

- Atencion al cliente en telefonia y servicios: enrutar mensajes como "bhai mera 599 ka plan change karke 349 wala karna hai" al flujo de recarga o cambio de plan, con latencia de milisegundos por mensaje.
- Voice agents y bots de IVR: al ser un encoder pequeno con version int8 de 571 MB que corre a 10 ms en 4 nucleos de CPU, encaja en pipelines de voz donde el presupuesto de latencia por turno es ajustado.
- Enrutamiento previo a un LLM: usar el modelo como primera etapa barata que decide si el mensaje va a un flujo determinista, a una herramienta o a un LLM generativo, reduciendo el coste de inferencia en produccion.
- Clasificacion de tickets de soporte: mapear quejas, facturacion, problemas tecnicos o peticiones de agente humano a colas o equipos distintos, con umbral ajustable para derivar casos ambiguos a revision.
- Chatbots bancarios y de pagos en India: distinguir entre consultas de saldo, pagos de facturas y reclamaciones por transacciones fallidas en hindi, bengali, tamil o telugu sin mantener un clasificador por idioma.
- Despliegue en el borde o en navegador: la version pequena (indic-router-embed-small, 140M, Apache-2.0) y las exportaciones ONNX/GGUF permiten ejecutar el enrutamiento en servidores sin GPU o en cliente.

## Benchmarks y rendimiento

Precision (accuracy) en tests retenidos con 8 rutas candidatas, segun la model card:

| Modelo | Media 8 idiomas | Ingles | CLINC150 |
|---|---|---|---|
| indic-router-embed | 0.747 | 0.793 | 0.937 |
| bge-reranker-v2-m3 (cross-encoder) | 0.680 | no disponible | no disponible |
| bge-m3 (modelo base) | 0.608 | no disponible | no disponible |
| Qwen3-4B-Instruct-2507 como router | 0.766 | no disponible | 0.965 |
| katanemo/Arch-Router-1.5B | no disponible | no disponible | 0.953 |
| indic-router-embed-small (140M) | 0.720 | no disponible | no disponible |

Rendimiento por variante:

| Variante | Tamano | Coincidencia con PyTorch (dev) | Media 8 idiomas / CLINC150 | Latencia |
|---|---|---|---|---|
| PyTorch (fp16, GPU) | no disponible | referencia | 0.747 / 0.937 | 6 ms |
| PyTorch (CPU, 4 nucleos) | no disponible | referencia | no disponible | 127 ms |
| ONNX fp32 | 2.3 GB | 99.96% | no ejecutado | 34 ms |
| ONNX fp16 | 1.1 GB | 99.6% | no ejecutado | no disponible (GPU) |
| ONNX int8 | 571 MB | 95.8% | 0.740 / 0.942 | 10 ms |
| GGUF Q8_0 | 635 MB | 99.1% | no disponible | no disponible |

Con las 58 rutas en una sola lista, la precision cae a 0.61. En hinglish, la version pequena (0.776) supera a este modelo (0.763).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en fp16 para pesos y activaciones; el ONNX fp16 ocupa 1,1 GB y el int8 571 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor midio la latencia fp16 en una NVIDIA GB10. Funciona en RTX 4090, A100, H100 y GPUs consumer modestas.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, e incluso en CPU pura con la version int8.
- Opciones de despliegue: sentence-transformers (PyTorch y backend ONNX), ONNX Runtime, llama.cpp con `llama-server --embedding --pooling cls`, text-embeddings-inference y transformers directamente.
- Latencia y throughput: 6 ms por mensaje en GPU fp16, 10 ms en 4 nucleos de CPU con int8 ONNX, 34 ms con ONNX fp32 en CPU y 127 ms con PyTorch en CPU. Los embeddings de rutas se calculan una sola vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media 8 idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| indic-router-embed | 568M | 128 tokens | 0.747 | MIT | CPU/GPU, ONNX, GGUF |
| bge-m3 (base) | no disponible | no disponible | 0.608 | MIT | CPU/GPU |
| bge-reranker-v2-m3 | no disponible | no disponible | 0.680 | no disponible | CPU/GPU |
| Qwen3-4B-Instruct-2507 (router) | 4B | no disponible | 0.766 | no disponible | GPU preferente |
| katanemo/Arch-Router-1.5B | 1.5B | no disponible | no disponible (CLINC150 0.953) | no disponible | GPU |

Frente a los routers basados en LLM, indic-router-embed pierde entre 2 y 3 puntos de precision en la media de 8 idiomas, pero es aproximadamente 70 veces mas rapido y 7 veces mas pequeno que Qwen3-4B.

## Limitaciones y advertencias

- Precision limitada con muchas rutas: con 58 rutas en una lista, la accuracy baja a 0.61; conviene mantener listas cortas o particionar el enrutamiento en etapas.
- Ventana de contexto muy corta (128 tokens): mensajes largos se truncan y pueden perder la intencion.
- Solo procesa el ultimo mensaje del usuario, sin historial de conversacion.
- El umbral 0.36 se eligio sobre los dev sets del autor; debe recalibrarse con trafico propio para controlar la tasa de respuestas `other`.
- La version int8 ONNX coincide con PyTorch en el 95.8% de los mensajes de desarrollo, lo que introduce cierta variabilidad respecto al modelo completo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea cuando el mensaje es ambiguo o esta fuera de las rutas descritas.
- No se han publicado analisis de sesgos en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base y los datos sinteticos de entrenamiento conviene verificarlos en sus respectivas fichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-router-embed
- Version pequena: https://huggingface.co/altslate/indic-router-embed-small
- Version GGUF: https://huggingface.co/altslate/indic-router-embed-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Router comparado (Arch-Router): https://huggingface.co/katanemo/Arch-Router-1.5B
