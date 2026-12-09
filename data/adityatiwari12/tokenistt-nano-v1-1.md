# adityatiwari12/tokenistt-nano-v1.1

## Resumen

Tokenistt Nano v1.1 es un perfil de modelo local publicado por el desarrollador adityatiwari12 bajo el identificador adityatiwari12/tokenistt-nano-v1.1. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor empaqueta byte a byte los pesos Q8_0 de IBM Granite 4.0 Hybrid 1B Instruct (ibm-granite/granite-4.0-h-1b-GGUF), junto con la plantilla de chat de Ollama del modelo original y un system prompt propio de Tokenistt. El resultado es un GGUF de aproximadamente 1,56 GB (1.461.538.368 parámetros) listo para ejecutarse con Ollama.

El modelo está orientado a un flujo de trabajo concreto: selección de contexto sobre repositorios de código y revisión de estándares de desarrollo. El workflow de Tokenistt restringe las evidencias a identificadores reales y revisa las líneas añadidas en un diff unificado contra los estándares del repositorio, con una segunda pasada del modelo que verifica cada hallazgo antes de devolver la ruta, línea y regla de origen. Es relevante para desarrolladores que quieran un asistente de revisión de código totalmente local, sin dependencia de APIs externas.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor. Muchos datos técnicos del modelo subyacente (composición del dataset, idiomas, detalles de entrenamiento) no están incluidos en la información proporcionada y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (heredada de IBM Granite 4.0 Hybrid 1B; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 1.461.538.368 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (perfil configurado para Tokenistt); evaluación realizada con ventana de 4.096 tokens |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con Ollama) |

## Arquitectura y entrenamiento

Tokenistt Nano v1.1 no incorpora entrenamiento adicional: el autor indica explícitamente que los pesos son los de IBM Granite 4.0 Hybrid 1B Instruct en cuantización Q8_0, empaquetados sin modificaciones. La arquitectura, por tanto, es la del modelo base de IBM, descrita como híbrida, aunque la información proporcionada no detalla la composición interna (proporción de capas de atención, capas SSM u otros componentes). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La aportación del autor se limita al empaquetado: incluye la plantilla de chat de Ollama del modelo upstream y un system prompt específico de Tokenistt. El valor añadido real reside en el workflow que acompaña al modelo, que consta de dos pasadas: una primera de selección de evidencias y revisión de líneas añadidas de un diff contra estándares, y una segunda de verificación de cada hallazgo propuesto antes de devolverlo con su ruta, línea y regla de origen. El repositorio incluye el script de evaluación y los casos de prueba para reproducir la comparación con la versión anterior.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de Ollama del modelo Granite subyacente.
- Selección de contexto sobre repositorios de código: identifica evidencias relevantes restringiéndose a identificadores reales del repositorio.
- Revisión de estándares sobre diffs unificados: analiza las líneas añadidas y las contrasta con las reglas de estilo o convenciones suministradas.
- Verificación en segunda pasada: comprueba cada hallazgo propuesto antes de devolverlo, lo que reduce falsos positivos en el flujo Tokenistt.
- Ejecución local sin conexión a APIs externas, mediante Ollama.
- Soporte de ventanas de contexto largas (hasta 131.072 tokens configurados), aunque con coste creciente en memoria y latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes autónomos, visión o audio: no disponibles en la información proporcionada para este perfil.

## Casos de uso

- Revisión de pull requests en local: el modelo analiza las líneas añadidas de un diff y las contrasta con las convenciones del repositorio, devolviendo ruta, línea y regla incumplida. Es adecuado porque el workflow limita los hallazgos a evidencias verificables y añade una pasada de comprobación.
- Selección de contexto para asistentes de código: dado un repositorio grande, el modelo elige los fragmentos relevantes para una consulta concreta, restringiéndose a identificadores reales, lo que evita referencias inventadas.
- Integración en pipelines de CI/CD: al ejecutarse con Ollama sobre un GGUF de 1,56 GB, puede desplegarse en runners con GPU modesta o incluso CPU para bloquear merges que incumplan estándares.
- Asistencia a equipos con requisitos de privacidad: al no enviar código a servicios externos, encaja en entornos donde el código fuente no puede salir de la infraestructura de la organización.
- Auditoría de estilo en bases de código heredadas: el modelo puede revisar diffs incrementales contra un conjunto de reglas documentadas, útil para introducir convenciones de forma gradual.
- Prototipado de agentes MCP: el perfil se integra con el sidecar MCP de Tokenistt mediante la variable TOKENISTT_NANO_MODEL, lo que permite experimentar con flujos de revisión asistida antes de adoptar modelos mayores.
- Formación y demostraciones: su tamaño reducido permite ejecutarlo en portátiles con GPU de gama de entrada (el autor cita una RTX 3050 Ti) para mostrar flujos de revisión automática de código.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 24 casos sintéticos de selección de contexto y 24 casos sintéticos de revisión de estándares, ejecutada en Ollama con ventana de 4.096 tokens. La coincidencia exacta exige el resultado completo esperado; en revisión, el hallazgo debe coincidir con la línea modificada y con la sustancia de la regla.

| Tarea | Nano v1 exact | Nano v1.1 exact | Nano v1 F1 | Nano v1.1 F1 |
|---|---:|---:|---:|---:|
| Selección de evidencias | 5/24 | 13/24 | 0,00 | 0,82 |
| Revisión de estándares | 0/24 | 20/24 | 0,00 | 0,80 |

En la máquina de prueba del autor (RTX 3050 Ti), la latencia mediana pasó de 128 ms a 237 ms en selección de evidencias y de 184 ms a 1.211 ms en revisión de estándares; esta última incluye la pasada de verificación. Los resultados miden las tareas sintéticas y el workflow combinado, no el modelo aislado, y no deben extrapolarse sin validación propia.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa aproximadamente 1,56 GB en disco; en inferencia se necesita ese espacio más el de la caché KV, que crece con la ventana de contexto. Con 4.096 tokens la huella es moderada; con 131.072 tokens la memoria y la latencia aumentan de forma significativa.
- GPU recomendadas: el autor valida el flujo en una RTX 3050 Ti (GPU de portátil de gama de entrada). Cualquier GPU consumer con 4 GB o más de VRAM debería poder ejecutarlo con ventanas moderadas; para ventanas muy largas se recomienda una GPU con 16 GB o más.
- Cabe en GPU consumer: sí, en tarjetas de gama de entrada y media con suficiente VRAM para la ventana elegida.
- Opciones de despliegue: Ollama (método documentado por el autor, mediante ollama create con el Modelfile incluido); al ser un GGUF estándar, también es compatible con llama.cpp y otras herramientas que lean GGUF, aunque no se documentan en la información proporcionada.
- Latencia y throughput: latencia mediana de 237 ms en selección de evidencias y 1.211 ms en revisión de estándares (incluida la verificación) en una RTX 3050 Ti con ventana de 4.096 tokens. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tokenistt Nano v1.1 | 1.461.538.368 | hasta 131.072 tokens configurados | Apache 2.0 | GGUF Q8_0 | Pesos de Granite 4.0 Hybrid 1B + system prompt y workflow Tokenistt |
| Tokenistt Nano v1 | no disponible | no disponible | Apache 2.0 | GGUF | Versión anterior de 366 MB, pensada para máquinas pequeñas; F1 de 0,00 en la evaluación del autor |
| IBM Granite 4.0 Hybrid 1B Instruct | 1B (aproximado) | no disponible en la información proporcionada | Apache 2.0 | safetensors, GGUF | Modelo base upstream; Tokenistt Nano v1.1 empaqueta sus pesos Q8_0 sin cambios |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado: los pesos son idénticos a los de IBM Granite 4.0 Hybrid 1B Instruct. Las mejoras de la v1.1 frente a la v1 provienen del system prompt y del workflow, no de los pesos.
- Los benchmarks publicados son sintéticos (24 + 24 casos) y miden el workflow combinado en Ollama, no el modelo de forma aislada; la generalización a repositorios reales no está demostrada.
- El autor advierte explícitamente de que los hallazgos de revisión deben confirmarse antes de actuar sobre ellos.
- Riesgo de alucinación: el workflow intenta mitigarlo restringiendo evidencias a identificadores reales y añadiendo una pasada de verificación, pero no lo elimina.
- Idiomas soportados: no disponibles en la información proporcionada; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Con ventanas de 131.072 tokens, la memoria y la latencia aumentan; el propio autor recomienda ajustar la ventana al caso real.
- Licencia Apache 2.0, que permite uso comercial; deben revisarse igualmente los términos del modelo base de IBM y los archivos LICENSE y SHA256SUMS del repositorio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima.
- La fecha de creación indicada (2026-12-09) es la que figura en los metadatos del repositorio y no se ha contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityatiwari12/tokenistt-nano-v1.1
- Versión anterior (Nano v1): https://huggingface.co/adityatiwari12/tokenistt-nano-v1
- Modelo base IBM Granite 4.0 Hybrid 1B: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Pesos GGUF del modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-GGUF
- Script y casos de evaluación: https://github.com/Complete-tokenistt/tokenistt/blob/feb7a8d54b305db0b96cbbc3133e4d702f25761d/models/tokenistt-nano-v1/evaluate.mts
