# marcuskeenton/shadow-model-rollout

## Resumen

`marcuskeenton/shadow-model-rollout` no es un modelo de lenguaje, sino un repositorio de notas y un script de comparación publicado en Hugging Face que documenta una metodología de despliegue: el shadow testing de una nueva versión de un modelo de inferencia sobre tráfico real. El autor describe cómo evaluó una versión v2 frente a la v1 en producción copiando cada petición entrante al endpoint y enviándola también al modelo candidato, sin devolver nunca su respuesta al usuario.

El problema que aborda es concreto: la evaluación offline indicaba mejoras de precisión y latencia, pero aproximadamente el 15 % del tráfico real presentaba entradas muy largas, idiomas mezclados o cadenas vacías procedentes de un cliente defectuoso, casos ausentes del conjunto de evaluación. El repositorio incluye el código de un gateway FastAPI con `httpx` y `asyncio` para replicar peticiones, la lista de métricas comparadas (acuerdo de etiquetas, desplazamiento de confianza, latencia p95/p99 y errores) y las correcciones aplicadas antes del paso a producción.

Es relevante para equipos de MLOps porque documenta un patrón de bajo riesgo para validar versiones de modelos con tráfico real, con advertencias explícitas sobre efectos secundarios, coste computacional duplicado y modelos con estado de sesión. No contiene pesos, arquitectura ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es documentación de despliegue) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define ni entrena ningún modelo. Su contenido técnico es un gateway HTTP en FastAPI que intercepta cada petición a `/predict`, calcula un `request_id` como hash SHA-1 truncado a 12 caracteres del payload serializado con claves ordenadas, lanza la llamada al modelo en sombra mediante `asyncio.create_task` (fire and forget, de modo que no bloquea la respuesta al usuario) y registra en un log separado el código de estado, el cuerpo de respuesta y la latencia de ambos modelos.

El autor menciona que el mismo patrón puede implementarse sin código mediante el campo `mirror` de un `VirtualService` de Istio sobre Kubernetes, que copia las peticiones a un segundo subconjunto de servicio. No se aportan datos de entrenamiento, composición de dataset ni técnicas de ajuste.

## Capacidades

- Replicación de tráfico en vivo hacia un modelo candidato sin afectar la experiencia del usuario.
- Registro estructurado de peticiones y respuestas con identificador común para unir los logs de modelo en vivo y modelo en sombra.
- Comparación por petición de acuerdo de etiqueta (top prediction), desplazamiento de confianza, latencia en p95 y p99, y tasa de errores.
- Detección de entradas anómalas no presentes en el conjunto de evaluación (cadenas vacías, entradas muy largas, idiomas mezclados).
- Integración con mallas de servicio (Istio) para espejado de tráfico declarativo.
- Guía para la transición de shadow mode a canary rollout (5 % de tráfico real y comparación de métricas aguas abajo).
- No incluye capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no tratarse de un modelo.

## Casos de uso

- Validación de una nueva versión de un modelo de clasificación o inferencia antes de exponerla a usuarios: el gateway duplica cada petición al candidato y compara la etiqueta predicha con la del modelo en producción, enviando las discrepancias a revisión manual.
- Detección de entradas fuera de distribución en producción: al registrar el payload real junto a la respuesta de ambos modelos se identifican casos como cadenas vacías o entradas de longitud extrema que la evaluación offline no cubrió.
- Análisis de latencia por tipo de entrada: la comparación de p95 y p99 entre v1 y v2 permite detectar regresiones localizadas, como el caso descrito de un cambio de tokenizador que ralentizaba las entradas largas pese a mejorar la media.
- Auditoría de calibración de confianza: el repositorio documenta que v2 era más confiada en las entradas que fallaba, un comportamiento invisible en la evaluación offline; el mismo esquema sirve para decidir si hace falta recalibrar antes del despliegue.
- Verificación de robustez ante errores de cliente: al ejecutar el modelo en sombra con el mismo tráfico se detectan excepciones (por ejemplo, con cadenas vacías) que en producción habrían roto a un cliente, sin impactar a los usuarios.
- Preparación de un canary rollout: tras corregir los defectos encontrados en sombra, el equipo amplía el espejado durante varios días y después pasa a servir un 5 % de tráfico real al candidato comparando métricas de negocio aguas abajo.
- Despliegue en Kubernetes con Istio: equipos que no quieren tocar el código de la aplicación pueden usar el campo `mirror` de un `VirtualService` para conseguir el mismo espejado de forma declarativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no evalúa un modelo concreto ni reporta métricas de MMLU, HumanEval, GSM8K u otras; únicamente describe las métricas de comparación empleadas en su propio despliegue (acuerdo de etiquetas, confianza, latencia p95/p99 y errores) sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no incluye pesos ni modelo desplegable.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el patrón es agnóstico al motor de inferencia; el ejemplo usa un endpoint HTTP servido tras un gateway FastAPI con `httpx` y `asyncio`. En Kubernetes, el espejado puede hacerse con el campo `mirror` de un `VirtualService` de Istio.
- Latencia y throughput: no se publican cifras; el autor indica que el espejado duplica el coste de inferencia y que, en su caso, replicó el 25 % del tráfico, cantidad suficiente para la comparación.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo, sino documentación de una técnica de despliegue. Como alternativas metodológicas del mismo ámbito se pueden citar el canary rollout (mencionado en el propio README como paso posterior) y el espejado de tráfico declarativo con Istio, ambos descritos en el documento sin datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, arquitectura, tokenizador ni pipeline; no puede usarse para inferencia.
- Efectos secundarios: si el servicio de inferencia escribe predicciones en base de datos o dispara procesos aguas abajo, el modelo en sombra no debe hacerlo; el autor recomienda un sumidero de log separado y sin permisos de escritura sobre almacenes de producción.
- Coste: el espejado duplica el cómputo de inferencia, lo que en GPU es significativo; el autor replicó solo el 25 % del tráfico.
- Modelos con estado: si el modelo usa historial de sesión, el modelo en sombra necesita el mismo historial o la comparación no es válida.
- El shadow mode no informa sobre la reacción de los usuarios a predicciones distintas; para eso hace falta un canary rollout con comparación de métricas aguas abajo.
- El código de ejemplo usa `asyncio.create_task` sin control de concurrencia ni límite de cola, y el cliente `httpx.AsyncClient` se define a nivel de módulo sin cierre explícito; en producción convendría añadir backpressure y gestión de ciclo de vida.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- No se dispone de información sobre sesgos, alucinación ni soporte de idiomas, por tratarse de documentación y no de un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcuskeenton/shadow-model-rollout
- Artículo sobre shadow deployment citado en la model card: https://keploy.io/blog/community/shadow-deployment
- Guía sobre canary testing citada en la model card: https://keploy.io/blog/community/canary-testing-a-comprehensive-guide-for-developers
