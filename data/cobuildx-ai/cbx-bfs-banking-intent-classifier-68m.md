# CobuildX-AI/cbx-bfs-banking-intent-classifier-68M

## Resumen

cbx-bfs-banking-intent-classifier-68M es un modelo de clasificación de texto especializado en detectar la intención de mensajes de clientes bancarios. Lo desarrolla CobuildX-AI y se presenta como un clasificador cerrado sobre las 77 intenciones del conjunto BANKING77, con etiquetas como `card_arrival`, `pending_transfer`, `exchange_rate` o `lost_or_stolen_card`. Está afinado a partir del encoder Ettin 68M de JHU CLSP, un transformer encoder de 68,4 millones de parámetros.

El modelo resuelve un problema muy concreto en atención al cliente financiera: enrutar automáticamente cada mensaje entrante hacia el flujo o agente adecuado sin recurrir a un LLM generativo. Su propuesta de valor es la eficiencia: 93,7 % de accuracy sobre el conjunto de test de BANKING77 y unos 12 ms por mensaje en CPU, con licencia Apache-2.0 y ejecución local sin coste por token.

La relevancia actual está en el coste y la latencia: frente a enfoques zero-shot con LLMs de propósito general, un encoder pequeño afinado supera en precisión y reduce el coste por consulta a cero en hardware propio. La versión actual es v0.2 y existe una variante de 17M con menor latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 68M) |
| Parametros totales | 68.446.797 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | 77 intenciones BANKING77 |
| Dataset de entrenamiento | PolyAI/banking77 |
| Metrica declarada | accuracy, macro F1 |
| Tamano del repo | 0,3 GB |
| Version actual | v0.2 (fijable con `revision="v0.2"`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, heredado del checkpoint Ettin encoder 68M de JHU CLSP, sobre el que se añade una cabeza de clasificación para 77 clases. No es un modelo generativo ni un modelo de mezcla de expertos: procesa un único mensaje de cliente de hasta 128 tokens y emite una distribución sobre las 77 intenciones. Según la model card, todos los mensajes de BANKING77 caben en esa ventana.

El ajuste fino se realizó sobre el conjunto PolyAI/banking77, con las 77 etiquetas sin modificar y los mismos ids que el dataset original. La model card indica que se entrenó con label smoothing de 0,1, lo que explica que la confianza máxima rara vez supere 0,9. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de BANKING77 ni si hubo fases de RLHF o DPO; al tratarse de un clasificador, lo habitual es un entrenamiento supervisado con entropía cruzada, pero este dato no se confirma.

## Capacidades

- Clasificación de intención de mensajes de cliente bancario en una de las 77 etiquetas BANKING77, con ids idénticos al dataset original.
- Salida enriquecida: intención, descripción de una línea, confianza y top 3 de intenciones.
- Procesamiento de mensajes individuales de hasta 128 tokens.
- Inferencia local en CPU con latencia declarada de unos 12 ms por mensaje.
- Integración con `transformers` mediante `pipeline("text-classification")` y con el paquete propio `cbx_intent` (`IntentClassifier`).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de tickets en atención al cliente bancaria: cada mensaje entrante se clasifica en una de las 77 intenciones y se deriva al equipo o flujo correspondiente (tarjetas, transferencias, verificación de identidad), reduciendo el tiempo de primera respuesta.
- Triaje previo a un LLM generativo: el clasificador decide la intención y un modelo mayor redacta la respuesta solo en los casos que lo requieren, lo que rebaja el coste por consulta y la latencia global del sistema.
- Detección de urgencias: intenciones como `lost_or_stolen_card`, `compromised_card` o `pin_blocked` pueden activar protocolos de bloqueo inmediato con umbrales de confianza calibrados sobre las puntuaciones del propio modelo.
- Analítica de voz del cliente: agregar las intenciones de miles de mensajes para identificar los motivos de contacto más frecuentes y priorizar mejoras de producto o documentación.
- Moderación y control de calidad: marcar mensajes cuya confianza sea baja para revisión humana, aprovechando que el label smoothing mantiene las confianzas por debajo de 0,9 y hace detectable la incertidumbre.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en hardware propio y sin llamadas a API externas, es apto para datos financieros que no pueden salir del perímetro de la organización.
- Filtrado en pipelines de datos: clasificar grandes volúmenes de conversaciones históricas para construir datasets etiquetados o entrenar clasificadores posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de BANKING77 (3.080 mensajes, 40 por intención), con accuracy y macro F1 sobre las 77 intenciones:

| Modelo | Accuracy | Macro F1 | Latencia por mensaje | Precio por 1.000 mensajes |
|---|---|---|---|---|
| cbx-bfs-banking-intent-classifier-68M (este modelo) | 93,7 % | 0,937 | 12 ms (CPU, local) | ninguno (hardware propio) |
| cbx-bfs-banking-intent-classifier-17M | 92,3 % | 0,923 | 3 ms (CPU, local) | ninguno (hardware propio) |
| Jev (API de modelo de decisión) + 3 ejemplos recuperados | 91,9 % | 0,919 | 296 ms (API) | aprox. 0,10 USD |
| TF-IDF + regresión logística | 91,0 % | 0,911 | menos de 1 ms (CPU, local) | ninguno |
| Claude Opus 5, zero-shot (publicado por OpenRouter) | 84,4 % | 0,836 | 2.266 ms (API) | aprox. 2,40 USD |
| Jev (API de modelo de decisión), zero-shot | 81,5 % | 0,810 | 290 ms (API) | aprox. 0,09 USD |

Las ejecuciones de los modelos CBX, TF-IDF y Jev son propias de CobuildX (2026-11-13). El resultado de Claude Opus 5 procede de una publicación de OpenRouter y no fue reejecutado por el autor del modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 68,4M de parámetros; el repo ocupa 0,3 GB en safetensors.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una RTX 3060, y funciona en CPU sin GPU.
- GPU recomendadas para lotes grandes: A100, H100, L4 o T4 para throughput alto; en la práctica la CPU es suficiente para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`, el paquete `cbx_intent`, text-embeddings-inference y endpoints compatibles; no se documentan despliegues con vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia declarada: unos 12 ms por mensaje en CPU para el modelo de 68M y unos 3 ms para la variante de 17M. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-bfs-banking-intent-classifier-68M | 68,4M | 128 tokens | 93,7 % | Apache-2.0 | Hugging Face, local |
| cbx-bfs-banking-intent-classifier-17M | no disponible | 128 tokens | 92,3 % | Apache-2.0 (según repo del autor) | Hugging Face, local |
| TF-IDF + regresión logística | no aplica | no aplica | 91,0 % | según implementación | local |
| Claude Opus 5 (zero-shot) | no disponible | no disponible | 84,4 % | propietaria | API de pago |
| Jev (zero-shot) | no disponible | no disponible | 81,5 % | propietaria | API de pago |

Frente a los LLM de propósito general, este encoder ofrece mayor precisión en la tarea específica, latencia tres órdenes de magnitud menor y coste nulo por consulta, a cambio de estar limitado a 77 intenciones predefinidas y al inglés.

## Limitaciones y advertencias

- Solo clasifica entre las 77 intenciones BANKING77; cualquier mensaje fuera de ese catálogo se asignará a la clase más cercana sin señal explícita de "desconocido".
- Entrenado únicamente en inglés; el rendimiento en otros idiomas no está evaluado.
- Ventana de entrada de 128 tokens: mensajes más largos deben truncarse y pueden perder información relevante.
- El label smoothing de 0,1 hace que la confianza máxima rara vez supere 0,9; los umbrales de revisión o derivación deben calibrarse sobre las puntuaciones de este modelo, no sobre confianzas de otros sistemas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos o con varias intenciones mezcladas.
- Posibles sesgos heredados del dataset BANKING77 y del corpus de entrenamiento de Ettin; no se documentan análisis de sesgo en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Ettin y del dataset BANKING77 para producción.
- El modelo está en versión v0.2; la model card recomienda fijar la revisión con `revision="v0.2"` para evitar cambios inesperados.
- No se documentan resultados de benchmarks más allá de BANKING77 ni evaluaciones en dominios bancarios distintos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-banking-intent-classifier-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-bfs-banking-intent-classifier-17M
- Modelo base Ettin encoder 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de BANKING77 (arXiv:2003.04807): https://arxiv.org/abs/2003.04807
- Publicación de OpenRouter sobre Jev vs Claude Opus 5 en clasificación: https://openrouter.ai/blog/insights/jev-vs-claude-opus-5-classification/
