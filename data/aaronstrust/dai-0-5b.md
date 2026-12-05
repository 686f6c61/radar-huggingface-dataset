# AaronsTrust/DAI-0.5B

## Resumen

DAI-0.5B es un modelo de generación de texto de 0,5 mil millones de parámetros desarrollado por AaronsTrust bajo la marca DAMNIT AI, orientado a entornos empresariales donde priman la determinismo, la latencia baja y el coste predecible por token. Su propuesta central no es la calidad conversacional generalista, sino un "contrato zero-bloat": eliminar el texto de relleno en las respuestas (preámbulos, reformulaciones de la pregunta, envoltorios Markdown) y comprimir el contexto antes de enviarlo, de modo que cada turno cueste solo el estado compilado y no el historial completo más el esquema de herramientas.

El modelo se ejecuta sobre un runtime nativo en C++20 con kernels AVX2, un arena de memoria acotada y alineada a líneas de caché, y una ruta escalar de referencia que debe producir el mismo checksum que la ruta vectorizada. Esta arquitectura está pensada para despliegues en CPU con un presupuesto de memoria duro de 1,33 GB por worker, sin asignación dinámica en el camino caliente y con reinicio automático del worker ante cualquier fallo de invariante.

Es relevante ahora porque buena parte del coste en stacks de agentes proviene de reenviar contexto redundante y de generar andamiaje textual que el llamante descarta; DAI-0.5B ataca ese problema con un motor de síntesis determinista y modos de salida "terse" y "think" tratados como contratos. Conviene señalar que este repositorio no contiene pesos: es una tarjeta de evaluación pública de un producto comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de síntesis determinista sobre runtime nativo C++20 con kernels AVX2; transformer de 0,5B según el autor (detalle no disponible) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32K tokens, acotada (bounded) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | damnit-ai-commercial (licencia propietaria, enlace a https://damnit-ai.com) |
| Formato de pesos | no disponible; el repositorio no contiene archivos de pesos |

## Arquitectura y entrenamiento

El autor describe un motor de síntesis determinista en el que la generación se ensambla a partir de un plan compilado en lugar de muestrearse libremente, lo que habilita la reproducción byte a byte de una misma entrada. La ejecución se apoya en un arena de memoria acotada con alineación `_Alignas(64)`, reservada una sola vez al arrancar, de forma que el camino caliente no realiza asignaciones de heap y la latencia no se degrada bajo carga sostenida. El presupuesto de memoria residente es un límite duro de 1,33 GB por worker. La ruta AVX2 convive con una implementación escalar de referencia y ambas deben producir el mismo checksum sobre el mismo buffer para que una ejecución se considere válida; un watchdog reinicializa cualquier worker cuyo arena o checksum falle, informando del evento en lugar de servir una completion corrupta.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se especifica la arquitectura interna del transformer subyacente (número de capas, dimensión oculta, cabezas de atención) ni la técnica de compresión de contexto más allá de la descripción funcional: el historial redundante se colapsa al estado que realmente cambia la respuesta. La salida está protegida por una compuerta de checksum: toda respuesta lleva un valor de gate y una discrepancia implica una respuesta rechazada, nunca silenciosa.

## Capacidades

- Generación de texto con contrato de esquema: salida estructurada validada por parser, no solo "parece JSON"; una respuesta que falla el esquema cuenta como cero.
- Modo terse: devuelve únicamente el payload, sin preámbulo, sin reformular la pregunta y sin envoltorio Markdown.
- Modo think: devuelve el registro de razonamiento por separado, de modo que la deliberación se paga una vez y no se relee en el turno siguiente.
- Compresión de contexto previa al envío: el historial redundante se reduce al estado que afecta a la respuesta.
- Longitud de salida acotada y determinista: la misma entrada produce los mismos bytes, lo que hace que un reintento cueste un reintento.
- Cumplimiento estricto de esquemas de salida estructurada, orientado a integraciones con herramientas y pipelines.
- Capacidades multilingües: limitadas al inglés según la tarjeta.
- No se declaran capacidades de visión, audio, tool calling nativo ni razonamiento multi-paso más allá del modo think descrito.

## Casos de uso

- Cumplimiento de esquemas en producción: el modelo está diseñado para devolver payloads que pasan validación de esquema en el primer intento, lo que lo hace adecuado para extracción de datos estructurados desde texto libre donde un fallo de parseo rompe el pipeline.
- Reducción de coste en stacks de agentes: al eliminar el reenvío de preámbulos y esquemas de herramientas y comprimir el historial, el coste por petición cae frente a un pipeline transformer estándar (el autor cifra 1.740 tokens facturados frente a 6.000 en su carga de referencia).
- Fixtures de CI y smoke tests: gracias a la reproducibilidad byte a byte y al checksum por respuesta, sirve como dependencia determinista en pruebas de integración que necesitan salidas estables entre ejecuciones.
- Despliegue en CPU con memoria acotada: el presupuesto duro de 1,33 GB por worker y la ausencia de asignaciones en el camino caliente permiten ejecutarlo en contenedores con límites estrictos de memoria sin degradación por fragmentación.
- Evaluación previa a compra: la capa pública gratuita permite medir el contrato zero-bloat sobre los propios prompts del evaluador antes de contratar una suscripción comercial.
- Servicios de baja latencia con reintentos predecibles: la longitud de salida acotada y el determinismo evitan las colas largas de facturación por respuestas inesperadamente extensas, útil en APIs de alta frecuencia.
- Generación de registros de razonamiento auditables: el modo think separa la deliberación del payload, lo que facilita almacenar trazas de decisión sin contaminar la respuesta que consume el sistema llamante.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la tarjeta, medidos sobre las 75 suites de producción certificadas por QA del propio autor. Las métricas figuran como no verificadas (`verified: false`).

| Benchmark | Métrica | DAI-0.5B |
|---|---|---|
| Structured Output Schema Compliance | Schema compliance (%) | 100 |
| Zero-Bloat Terse Mode Quality Retention | Retención de calidad frente a prosa completa (%) | 92,5 |
| Zero-Bloat Think Mode Quality Retention | Retención de calidad frente a prosa completa (%) | 92,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden exclusivamente del autor y no han sido contrastadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta descrita; el autor especifica una ruta CPU-only con AVX2 y un presupuesto de memoria residente duro de 1,33 GB por worker.
- GPU recomendadas: no disponibles; la tarjeta no menciona ruta GPU.
- Cabe en GPU consumer: no disponible; el despliegue declarado es en CPU con AVX2.
- CPU: se requiere soporte AVX2 para la ruta vectorizada; existe una ruta escalar de referencia que debe producir el mismo checksum.
- Opciones de despliegue: runtime propietario entregado con la licencia comercial (on-prem); no se anuncian integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos publicados en el repositorio.
- Latencia y throughput: no disponibles; el autor afirma que la latencia no se degrada bajo carga sostenida gracias a la ausencia de asignaciones en el camino caliente, pero no publica cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (0,5B orientados a salida estructurada determinista con runtime propio), y las métricas publicadas son propias del autor y no directamente equiparables a benchmarks estándar de la comunidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una tarjeta de evaluación pública; el uso real requiere suscripción o despliegue on-prem licenciado.
- Licencia propietaria `damnit-ai-commercial`: el uso comercial está sujeto a suscripción por asientos (de 1 a 500+) y a los términos de https://damnit-ai.com; no es software de código abierto pese a estar alojado en Hugging Face.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto acotado a 32K tokens con gestión de memoria de presupuesto fijo; no se detalla el comportamiento en el límite ni la política de descarte.
- Las métricas de benchmarks son autodeclaradas y no verificadas de forma independiente; la retención de calidad del 92,5 % y 92,9 % se mide contra las suites del propio autor.
- No se publican detalles de entrenamiento, datos, sesgos ni evaluación de alucinación; no es posible estimar el riesgo de alucinación a partir de la información disponible.
- El determinismo byte a byte implica que la misma entrada produce la misma salida; esto puede ser una limitación para casos que requieran diversidad de respuestas.
- La compuerta de checksum convierte una discrepancia en un rechazo de respuesta; en producción esto debe gestionarse como un error recuperable, no como una completion válida.
- No se declaran capacidades de visión, audio ni tool calling nativo; verificar antes de asumir integración con frameworks de agentes estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaronsTrust/DAI-0.5B
- Sitio del producto y licencia: https://damnit-ai.com
- Space de benchmark Zero-Bloat: https://huggingface.co/spaces/AaronsTrust/zero-bloat-benchmark
- Contacto comercial: aaron@damnit-ai.com, damnit-ai@outlook.com
