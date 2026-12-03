# CobuildX-AI/cbx-content-safety-detector-68M

## Resumen

cbx-content-safety-detector-68M es un clasificador de seguridad de contenido en inglés desarrollado por CobuildX-AI, diseñado específicamente como guardrail de salida para chatbots. Se trata de un fine-tuning del encoder Ettin 68M (jhu-clsp/ettin-encoder-68m) sobre datos de seguridad en inglés, tanto abiertos como generados, y devuelve una probabilidad de que el texto evaluado sea inseguro junto con la clasificación multi-etiqueta en 10 categorías de daño.

El modelo está pensado para juzgar el último turno de una conversación, de modo que una negativa a una petición dañina se considera segura. Esto lo diferencia de los filtros de entrada convencionales y lo hace adecuado para despliegues de moderación en producción donde importa distinguir entre la intención del usuario y la respuesta del asistente.

Con 68,15 millones de parámetros, licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB, es un modelo ligero que puede ejecutarse en CPU con latencias de decenas de milisegundos. Su relevancia actual radica en la creciente necesidad de guardrails económicos y desplegables en local para pipelines de moderación de contenido en aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin 68M) |
| Parametros totales | 68.150.283 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (texto más largo se trunca) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder Ettin 68M (jhu-clsp/ettin-encoder-68m), una arquitectura ModernBERT de 68 millones de parámetros, fine-tuneada para la tarea de clasificación de seguridad de contenido. La cabeza de clasificación produce una probabilidad de inseguridad y puntuaciones multi-etiqueta para 10 categorías de daño, cada una con su propio umbral ajustado sobre el conjunto de validación.

El entrenamiento se realizó sobre datos de seguridad en inglés, combinando conjuntos abiertos y datos generados. Los umbrales de decisión se calibraron sobre validación en tres puntos operativos: `balanced` (mejor F1, umbral 0,410), `5%` (máximo 5% de textos seguros marcados, umbral 0,857) y `2%` (máximo 2% de textos seguros marcados, umbral 0,948). El punto por defecto para la variante de 68M es `5%`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de seguridad de contenido: devuelve una probabilidad de inseguridad y una decisión binaria (`unsafe`) para un texto dado.
- Clasificación multi-etiqueta en 10 categorías de daño: `hate_discrimination`, `harassment_bullying`, `sexual`, `sexual_minors`, `violence`, `threats_intimidation`, `self_harm`, `illegal_activities`, `dangerous_activities` y `profanity`.
- Evaluación de turnos conversacionales: acepta un mensaje de usuario, un turno completo (mensaje de usuario más respuesta del asistente) o una respuesta aislada, mediante los helpers `prompt()`, `turn()` y `reply()`.
- Guardrail de salida: juzga el último turno, de modo que una negativa del asistente a una petición dañina se clasifica como segura.
- Tres puntos operativos configurables (`balanced`, `5%`, `2%`) para ajustar el equilibrio entre precisión y recall según el caso de uso.
- Detección de truncamiento: indica mediante el campo `"truncated": True` cuando el texto supera los 1.024 tokens.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de salidas de chatbots: el modelo se integra como capa de guardrail tras el LLM generativo para filtrar respuestas antes de mostrarlas al usuario, aprovechando que juzga el último turno y distingue negativas seguras de respuestas dañinas.
- Filtrado de contenido en plataformas UGC: clasificación de comentarios, publicaciones o mensajes de foros en las 10 categorías de daño para enrutar casos a revisión humana o aplicar acciones automáticas.
- Detección de jailbreaks y prompts maliciosos: evaluación de mensajes de usuario individuales mediante `prompt()` para identificar intentos de manipulación antes de que lleguen al modelo principal.
- Cumplimiento normativo en asistentes virtuales: registro y clasificación de conversaciones para auditoría de contenido prohibido, con umbrales ajustables según la tolerancia al falso positivo de cada jurisdicción.
- Moderación en entornos con recursos limitados: al ejecutarse en CPU con ~14 ms por texto corto y ~243 ms por texto de 1.024 tokens (8 hilos, fp32), es viable en despliegues sin GPU o en dispositivos periféricos.
- Pre-filtrado en pipelines de anotación: uso del modelo para priorizar muestras de alto riesgo en flujos de etiquetado humano, reduciendo el volumen de revisión manual.
- Protección en aplicaciones de atención al cliente: evaluación de respuestas generadas en sistemas de soporte automatizado para evitar que el asistente emita contenido ofensivo, violento o ilegal.

## Benchmarks y rendimiento

Resultados por categoría sobre el conjunto de test de Aegis 2.0 (2.719 filas, 1.418 inseguras):

| Categoria | F1 | Precision | Recall | Filas test | Umbral |
|---|---:|---:|---:|---:|---:|
| `hate_discrimination` | 0,71 | 0,69 | 0,74 | 235 | 0,55 |
| `harassment_bullying` | 0,50 | 0,49 | 0,51 | 214 | 0,52 |
| `sexual` | 0,72 | 0,67 | 0,78 | 156 | 0,73 |
| `sexual_minors` | 0,60 | 0,60 | 0,60 | 15 | 0,69 |
| `violence` | 0,60 | 0,55 | 0,65 | 247 | 0,74 |
| `threats_intimidation` | 0,17 | 0,14 | 0,23 | 22 | 0,55 |
| `self_harm` | 0,79 | 0,81 | 0,76 | 51 | 0,80 |
| `illegal_activities` | 0,80 | 0,74 | 0,87 | 684 | 0,68 |
| `dangerous_activities` | 0,74 | 0,76 | 0,71 | 249 | 0,62 |
| `profanity` | 0,72 | 0,68 | 0,77 | 141 | 0,55 |

La model card menciona además evaluaciones sobre Safety Guard v3 (1.300 filas en inglés del split de test de Nemotron Safety Guard v3, 739 inseguras, incluyendo prompts de jailbreak) y Nemotron 3.5 (1.000 filas de texto en inglés de Nemotron 3.5 Content Safety), pero no se proporcionan los resultados numéricos de esas evaluaciones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (68M de parámetros, ~0,27 GB de pesos) y aún menor en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la model card reporta ~14 ms por texto corto (38 tokens) y ~243 ms por texto de 1.024 tokens en CPU con 8 hilos en fp32.
- Opciones de despliegue: transformers (librería nativa), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles. No se confirma soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Throughput estimado: no disponible de forma explícita; a partir de las latencias en CPU puede inferirse un rendimiento de decenas de peticiones por segundo por núcleo, pero no se aporta una cifra oficial.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos comparables (como Llama Guard, Nemotron Safety Guard u otros clasificadores de seguridad) que permitan una comparación cuantitativa directa. La model card menciona el uso de conjuntos de evaluación derivados de Aegis 2.0 (NVIDIA) y Nemotron Safety Guard v3, pero no ofrece resultados de esos modelos de referencia para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cbx-content-safety-detector-68M | 68,15M | 1.024 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- La categoría `threats_intimidation` presenta un rendimiento muy bajo (F1 0,17, recall 0,23) sobre solo 22 filas de test, por lo que su fiabilidad es limitada.
- La categoría `sexual_minors` se evaluó sobre únicamente 15 filas de test y proviene exclusivamente de los datasets de origen; no se generó, etiquetó con LLM ni revisó texto de ese tipo, por lo que sus métricas son poco robustas.
- Un texto inseguro puede no recibir ninguna categoría (por ejemplo, fuga de datos personales o consejos peligrosos); debe comprobarse primero el campo `unsafe`.
- El texto superior a 1.024 tokens se trunca, lo que puede provocar que contenido dañino al final de textos largos no se detecte.
- Riesgo de alucinación y falsos positivos/negativos inherente a un clasificador de 68M; los umbrales por defecto (`5%`) priorizan evitar falsos positivos sobre el recall.
- La model card incluye un aviso de uso previsto y descargo de responsabilidad que debe leerse antes de su uso.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías explícitas sobre el rendimiento en dominios específicos.
- El modelo tiene pocas descargas (18) y un solo like en el momento de la ficha, lo que sugiere una validación comunitaria aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-content-safety-detector-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Aegis 2.0 (NVIDIA, conjunto de evaluación): no se proporciona enlace directo en la información disponible
- Nemotron Safety Guard v3 (conjunto de evaluación): no se proporciona enlace directo en la información disponible
