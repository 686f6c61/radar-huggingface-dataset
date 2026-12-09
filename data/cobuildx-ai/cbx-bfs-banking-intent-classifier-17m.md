# CobuildX-AI/cbx-bfs-banking-intent-classifier-17M

## Resumen

El cbx-bfs-banking-intent-classifier-17M es un modelo de clasificación de texto desarrollado por CobuildX-AI, especializado en detectar la intención de mensajes de clientes bancarios. Clasifica cada mensaje en una de las 77 categorías del conjunto de datos BANKING77, como `card_arrival`, `pending_transfer`, `exchange_rate` o `lost_or_stolen_card`. Está afinado a partir de Ettin encoder 17M, un transformer encoder de tipo ModernBERT con 16,9 millones de parámetros.

El modelo resuelve un problema muy concreto del sector financiero: encaminar automáticamente las consultas de atención al cliente hacia el flujo o departamento correcto sin recurrir a APIs externas de modelos generativos. Con un tamaño de repositorio de 0,1 GB y una latencia de aproximadamente 3 ms por mensaje en CPU, está pensado para despliegues locales de bajo coste y alto volumen.

Es relevante ahora porque ofrece un 92,3 % de accuracy en el conjunto de test de BANKING77 superando, según los datos publicados por el autor, a modelos de API de propósito general como Claude Opus 5 en modo zero-shot (84,4 %), con una fracción del coste y de la latencia. La versión actual es v0.2 y existe una variante de 68M con mayor precisión (93,7 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 17M) |
| Parametros totales | 16.883.021 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificacion de intenciones, 77 clases) |
| Modelo base | jhu-clsp/ettin-encoder-17m |
| Dataset de entrenamiento | PolyAI/banking77 |
| Version actual | v0.2 (fijable con `revision="v0.2"`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, heredado de Ettin encoder 17M, con 16,9 millones de parámetros. Sobre esa base se ha realizado un fine-tuning de clasificación supervisada con 77 etiquetas correspondientes a los intents de BANKING77, manteniendo los identificadores originales del dataset de PolyAI. La entrada se trunca a 128 tokens, suficiente para todos los mensajes de BANKING77.

El entrenamiento utilizó el conjunto de datos BANKING77 y aplicó label smoothing de 0,1, un detalle que afecta directamente a la calibración de las probabilidades: la confianza máxima rara vez supera 0,9, por lo que cualquier umbral de revisión o derivación manual debe calibrarse sobre las puntuaciones propias de este modelo y no sobre una escala genérica. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de BANKING77 ni sobre el uso de RLHF o DPO, que en un modelo de clasificación de este tipo no resultan aplicables.

## Capacidades

- Clasificación de intención de mensajes de clientes bancarios en 77 categorías predefinidas de BANKING77.
- Salida estructurada con la intención predicha, una descripción de una línea, la confianza y el top 3 de intenciones.
- Procesamiento de un único mensaje de cliente por inferencia, con un máximo de 128 tokens.
- Inferencia en CPU con latencia de aproximadamente 3 ms por mensaje.
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, según los tags del repositorio.
- Paquete Python propio (`cbx_intent`) que exporta la clase `IntentClassifier` con carga por defecto del checkpoint desde el directorio del módulo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Enrutamiento automático de tickets de soporte bancario: cada mensaje entrante se clasifica en una de las 77 intenciones y se dirige al equipo o flujo correspondiente (por ejemplo, `lost_or_stolen_card` a bloqueo de tarjeta), con 3 ms de latencia en CPU que permite procesar colas de miles de mensajes por minuto en un solo servidor.
- Triaje previo a un agente conversacional: el clasificador actúa como primera etapa que decide si la consulta puede resolverse con una respuesta automática o requiere escalado humano, usando el top 3 de intenciones y la confianza para decidir la derivación.
- Análisis de volumen de consultas: agregar las intenciones predichas sobre el histórico de mensajes permite cuantificar qué problemas generan más contactos (por ejemplo, `pending_transfer` o `card_arrival`) y priorizar mejoras de producto.
- Moderación y detección de casos sensibles: intenciones como `compromised_card` o `lost_or_stolen_card` pueden disparar protocolos de seguridad inmediatos al detectarse con alta confianza.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en CPU y con pesos de 0,1 GB, permite clasificar datos financieros sin enviarlos a APIs externas, lo que facilita el cumplimiento de normativas de protección de datos.
- Clasificación por lotes en pipelines de datos: integrable en procesos ETL o de análisis offline para etiquetar grandes volúmenes de transcripciones o mensajes con coste nulo por inferencia, frente al coste por token de las APIs de modelos generativos.
- Prototipado rápido y evaluación de sistemas: su tamaño reducido y su instalación vía `pip` permiten incorporarlo como línea base en experimentos de procesamiento de lenguaje natural financiero.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de BANKING77 (3.080 mensajes, 40 por intención), con accuracy y F1 macro sobre las 77 intenciones:

| Modelo | Accuracy | F1 macro | Latencia por mensaje | Precio por 1.000 mensajes |
|---|---|---|---|---|
| cbx-bfs-banking-intent-classifier-68M | 93,7 % | 0,937 | 12 ms (CPU, local) | ninguno (hardware propio) |
| cbx-bfs-banking-intent-classifier-17M (este modelo) | 92,3 % | 0,923 | 3 ms (CPU, local) | ninguno (hardware propio) |
| Jev (API) + 3 ejemplos recuperados | 91,9 % | 0,919 | 296 ms (API) | aprox. 0,10 USD |
| TF-IDF + regresión logística | 91,0 % | 0,911 | menos de 1 ms (CPU, local) | ninguno |
| Claude Opus 5, zero-shot (publicado por OpenRouter) | 84,4 % | 0,836 | 2.266 ms (API) | aprox. 2,40 USD |
| Jev (API), zero-shot | 81,5 % | 0,810 | 290 ms (API) | aprox. 0,09 USD |

Las ejecuciones de los modelos CBX, TF-IDF y Jev fueron realizadas por CobuildX el 2026-11-13; el resultado de Claude Opus 5 procede de una publicación de OpenRouter y no fue reejecutado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (16,9 millones de parámetros), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, tarjetas como RTX 4090, A100 o H100 pueden aumentar el throughput, pero no son necesarias.
- Cabe en cualquier GPU consumer, incluidas las de gama baja, y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (según los tags), endpoints compatibles y el paquete propio `cbx_intent`.
- Latencia estimada: aproximadamente 3 ms por mensaje en CPU para este modelo de 17M (frente a 12 ms del de 68M).
- Throughput: no disponible de forma explícita; la latencia por mensaje sugiere cientos de mensajes por segundo por núcleo en CPU, aunque el autor no publica una cifra agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-bfs-banking-intent-classifier-17M | 16,9M | 128 tokens | 92,3 % | Apache-2.0 | Hugging Face, local |
| cbx-bfs-banking-intent-classifier-68M | 68M (no confirmado) | no disponible | 93,7 % | Apache-2.0 (presumible, misma familia) | Hugging Face, local |
| TF-IDF + regresión logística | no aplica | no aplica | 91,0 % | no aplica | implementación propia |
| Claude Opus 5 (zero-shot) | no disponible | no disponible | 84,4 % | propietaria | API de pago |
| Jev (API, zero-shot) | no disponible | no disponible | 81,5 % | propietaria | API de pago |

La comparación con modelos generativos de API se refiere a su uso zero-shot para esta tarea concreta de clasificación, no a capacidades generales. El modelo de 17M ofrece el mejor equilibrio entre precisión, latencia y coste de la tabla para despliegue local.

## Limitaciones y advertencias

- Solo admite inglés; los mensajes en otros idiomas no están soportados y producirán clasificaciones poco fiables.
- La entrada se limita a 128 tokens; mensajes más largos se truncan y pueden perder información relevante para la intención.
- El label smoothing de 0,1 hace que la confianza máxima rara vez supere 0,9; los umbrales de revisión o derivación deben calibrarse sobre las puntuaciones de este modelo y no sobre una escala genérica.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea: mensajes ambiguos o fuera de las 77 categorías se asignarán forzosamente a una de ellas, sin opción de "desconocido".
- Sesgos potenciales derivados del dataset BANKING77 (mensajes de un proveedor bancario concreto, dominio y estilo limitados), no documentados explícitamente por el autor.
- El modelo está especializado en banca y no debe usarse fuera de ese dominio sin reevaluación.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Ettin encoder 17M y del dataset BANKING77.
- No se han publicado datos sobre cuantización, por lo que las opciones de despliegue en formatos comprimidos no están documentadas.
- El resultado de Claude Opus 5 en la comparativa procede de una fuente externa (OpenRouter) y no fue reejecutado por el autor, por lo que la comparación no es estrictamente homogénea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-banking-intent-classifier-17M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-bfs-banking-intent-classifier-68M
- Modelo base Ettin encoder 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de BANKING77 (arXiv:2003.04807): https://arxiv.org/abs/2003.04807
- Publicación de OpenRouter sobre Jev vs Claude Opus 5 en clasificación: https://openrouter.ai/blog/insights/jev-vs-claude-opus-5-classification/
