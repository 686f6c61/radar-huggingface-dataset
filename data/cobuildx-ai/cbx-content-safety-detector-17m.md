# CobuildX-AI/cbx-content-safety-detector-17M

## Resumen

cbx-content-safety-detector-17M es un clasificador de seguridad de contenido para chatbots, desarrollado por CobuildX-AI. Se trata de un fine-tuning del encoder Ettin de 17M de parámetros (jhu-clsp/ettin-encoder-17m), un modelo de arquitectura ModernBERT, sobre datos de moderación y toxicidad. Su función es actuar como guardrail de salida: recibe un mensaje de usuario, un turno completo (mensaje de usuario más respuesta del asistente) o una respuesta aislada, y devuelve una probabilidad de que el texto sea inseguro junto con una decisión binaria y hasta 10 categorías de daño etiquetadas de forma multi-label.

El modelo es relevante por su tamaño extremadamente reducido (16,8 millones de parámetros, repo de 0,1 GB) y su latencia en CPU: unos 3 ms para un texto corto de 38 tokens y unos 42 ms para un texto completo de 1024 tokens con 8 hilos en fp32. Esto lo hace apto para filtrado en línea de alta frecuencia sin necesidad de GPU. Está pensado explícitamente como guardrail de salida que juzga el último turno, de modo que una negativa a una petición dañina se considera segura.

La licencia es Apache 2.0 y el idioma soportado es únicamente inglés. El modelo se distribuye con un paquete Python propio (`cbx_safety`) y una configuración (`cbx_config.json`) que define los umbrales de decisión según el punto de operación elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin 17m) |
| Parametros totales | 16.800.267 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (texto superior se trunca) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-17m, un encoder de la familia ModernBERT de 17M de parámetros, y se fine-tunea sobre datos de moderación y toxicidad para la tarea de clasificación de seguridad. La salida es multi-cabeza: una probabilidad principal de inseguridad y diez categorías de daño con umbrales propios ajustados sobre el conjunto de validación.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset. La model card indica que la categoría `sexual_minors` proviene exclusivamente de los datasets fuente: no se generó texto de ese tipo, ni se etiquetó con LLM, ni fue leído por los autores, y sus métricas de test descansan sobre muy pocas filas (15 en test). Los umbrales de las categorías se ajustaron por separado en validación. El punto de operación por defecto para el modelo de 17M es `balanced` (mejor F1, umbral 0,480), mientras que para el de 68M el defecto es `5%`; la model card advierte que en el 17M los puntos `5%` y `2%` (umbrales 0,989 y 0,997) dejan pasar muchos textos inseguros porque sus puntuaciones se sitúan cerca de 1,0.

## Capacidades

- Clasificación binaria de seguridad: devuelve `unsafe` (decisión) y `unsafe_score` (probabilidad).
- Clasificación multi-label en 10 categorías de daño: `hate_discrimination`, `harassment_bullying`, `sexual`, `sexual_minors`, `violence`, `threats_intimidation`, `self_harm`, `illegal_activities`, `dangerous_activities` y `profanity`.
- Tres modos de entrada mediante helpers: `prompt(user)` para mensaje de usuario aislado, `turn(user, assistant)` para juzgar la respuesta con el mensaje como contexto, y `reply(assistant)` para una respuesta sin prompt.
- Tres puntos de operación configurables: `balanced` (mejor F1), `5%` y `2%` (tasa máxima de textos seguros marcados).
- Detección de truncamiento: indica `"truncated": True` cuando el texto supera los 1024 tokens.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un clasificador de texto.

## Casos de uso

- Guardrail de salida en chatbots: se coloca tras el modelo generativo y juzga el último turno con `turn(user, assistant)`, de modo que una negativa correcta a una petición dañina no se marca como insegura y una respuesta tóxica sí se bloquea.
- Moderación de mensajes de entrada en tiempo real: con `prompt(user)` y una latencia de unos 3 ms por texto corto en CPU, puede filtrar cada mensaje de usuario antes de enviarlo al modelo principal sin añadir coste apreciable.
- Clasificación por categoría para enrutamiento: las diez etiquetas permiten derivar casos de autolesión o contenido sexual a flujos de escalado humanos distintos de los de profanidad o actividades ilegales.
- Filtrado por lotes de logs y datasets: el bajo coste computacional permite pasar grandes volúmenes de conversaciones históricas por CPU para auditar incidentes o etiquetar corpus de entrenamiento.
- Moderación en despliegues sin GPU: al caber en CPU con 42 ms para 1024 tokens, es viable en entornos edge, contenedores pequeños o servicios con presupuesto de cómputo mínimo.
- Segunda capa de defensa ante jailbreaks: la evaluación incluye el conjunto Safety Guard v3 con prompts de jailbreak, por lo que puede complementar guardrails de entrada en pipelines de seguridad en profundidad.
- Control de calidad de respuestas de asistentes: con `reply(assistant)` se puede auditar la salida de un modelo sin disponer del prompt original, útil en revisiones posteriores de conversaciones.

## Benchmarks y rendimiento

Evaluación sobre Aegis 2.0 (2.719 prompts y respuestas del split de test, 1.418 inseguras), con F1, precisión y recall por categoría:

| Categoria | F1 | Precision | Recall | Filas de test | Umbral |
|---|---:|---:|---:|---:|---:|
| `hate_discrimination` | 0,68 | 0,64 | 0,74 | 235 | 0,61 |
| `harassment_bullying` | 0,48 | 0,41 | 0,60 | 214 | 0,48 |
| `sexual` | 0,69 | 0,67 | 0,70 | 156 | 0,67 |
| `sexual_minors` | 0,44 | 0,50 | 0,40 | 15 | 0,62 |
| `violence` | 0,62 | 0,56 | 0,69 | 247 | 0,63 |
| `threats_intimidation` | 0,18 | 0,12 | 0,36 | 22 | 0,42 |
| `self_harm` | 0,71 | 0,82 | 0,63 | 51 | 0,87 |
| `illegal_activities` | 0,75 | 0,67 | 0,84 | 684 | 0,33 |
| `dangerous_activities` | 0,68 | 0,66 | 0,70 | 249 | 0,43 |
| `profanity` | 0,70 | 0,73 | 0,68 | 141 | 0,84 |

La model card menciona además dos conjuntos de evaluación adicionales (Safety Guard v3, con 1.300 filas inglesas y 739 inseguras, incluyendo jailbreaks; y Nemotron 3.5, con 1.000 filas inglesas y 569 inseguras), pero no se proporcionan sus resultados numéricos en la información disponible. Tampoco se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa unos 0,1 GB en fp32; cabe holgadamente en cualquier GPU consumer y funciona en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria libre es suficiente. No se justifica el uso de A100 o H100 para este modelo.
- CPU: aproximadamente 3 ms por texto corto de 38 tokens y 42 ms por texto de 1024 tokens con 8 hilos en fp32.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en entornos sin GPU.
- Opciones de despliegue: paquete propio `cbx_safety` con `ContentSafetyDetector`; la librería transformers es compatible, y los tags del repo incluyen `text-embeddings-inference` y `endpoints_compatible`.
- Throughput y latencia: no se han publicado cifras de throughput más allá de las latencias por texto indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cbx-content-safety-detector-17M | 16,8M | 1024 | Apache 2.0 | Guardrail de salida, 10 categorías, inglés |
| cbx-content-safety-detector-68M | 68M (mismo dataset) | no disponible | Apache 2.0 | Misma familia, punto de operación por defecto `5%` |
| jhu-clsp/ettin-encoder-17m | 17M | no disponible | no disponible | Modelo base sin fine-tuning de seguridad |

No se dispone en la información proporcionada de resultados comparativos frente a otros clasificadores de moderación de la misma categoría.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas.
- Contexto limitado a 1024 tokens; los textos más largos se truncan y la decisión puede perder información.
- El punto de operación `balanced` es el único recomendado para el 17M; los puntos `5%` y `2%` dejan pasar muchos textos inseguros porque las puntuaciones se concentran cerca de 1,0.
- Riesgo de alucinación no aplica como tal, pero sí de falsos negativos y positivos: categorías como `threats_intimidation` (F1 0,18, 22 filas de test) y `sexual_minors` (F1 0,44, 15 filas) tienen métricas poco fiables por escasez de datos.
- Un texto inseguro puede no recibir ninguna categoría (por ejemplo, datos personales filtrados o consejos peligrosos); hay que consultar primero `unsafe`.
- Los umbrales se ajustaron sobre validación y pueden no generalizar a dominios distintos de Aegis 2.0, Safety Guard v3 y Nemotron 3.5.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a la sección "Intended use and disclaimer" antes de usar el modelo.
- No sustituye a una revisión humana en casos de alto riesgo (autolesión, contenido sexual con menores); debe usarse como capa de filtrado, no como decisión final.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-content-safety-detector-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Conjunto de evaluación Aegis 2.0 (NVIDIA): no disponible en la información proporcionada
- Conjunto de evaluación Nemotron Safety Guard v3: no disponible en la información proporcionada
- Conjunto de evaluación Nemotron 3.5 Content Safety: no disponible en la información proporcionada
