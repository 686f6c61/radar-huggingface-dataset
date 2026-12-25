# byjameson/atom-zero-300m

## Resumen

Atom Zero 300M (etiqueta de versión 4.2.0) es un modelo de generación de texto en inglés desarrollado por el usuario byjameson, diseñado específicamente para preguntas y respuestas sobre documentos locales con citas, copia exacta de datos estructurados y chat multiturno seguro. Su rasgo más distintivo es una arquitectura enrutada de cuatro especialistas ("paths") de 286,6 millones de parámetros cada uno, de los que solo uno se activa por turno, de modo que el coste de inferencia se mantiene cerca del de un modelo de 286M pese a empaquetar cuatro comportamientos distintos.

El modelo emplea una ventana de contexto muy corta (512 tokens), un vocabulario de 8192 tokens y está entrenado exclusivamente en inglés. La versión 4.2.0 sustituye la base general por una base v6 más fuerte (1.500 millones de tokens de preentrenamiento, con una mejora del 20,5 % en bits por byte sobre la referencia 4.1.0) manteniendo los caminos de identidad, seguridad y factualidad de la versión 4.1.0, lo que permite conservar el comportamiento previo en esos ejes.

Es relevante para desarrolladores que necesitan un modelo pequeño, ejecutable en CPU o GPU modesta, con licencia Apache-2.0 y sin telemetría, orientado a pipelines de RAG local y extracción estructurada determinista, más que a conversación abierta de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer enrutado con 4 caminos especialistas (uno activo por turno) |
| Parámetros totales | 1.146.511.360 (4 caminos × 286.627.840) |
| Parámetros activos | 286.627.840 por turno |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (no se documentan formatos cuantizados en la información proporcionada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en `NOTICE`) |
| Formato de pesos | No disponible explícitamente; el repositorio ocupa 22,6 GB y el bundle se describe como de ~4,75 GB, con librería `atomzero` |

Detalles adicionales de arquitectura por camino: 14 capas, anchura 1280, 16 cabezas de atención, dimensión feed-forward 5120, vocabulario 8192.

## Arquitectura y entrenamiento

El modelo es un transformer denso por camino, con cuatro caminos de 286.627.840 parámetros cada uno: una base general/soporte v6, un camino de identidad/seguridad/factualidad heredado de 4.1.0, un camino de contenido/copia y un camino de chat benigno. Un enrutador selecciona un único camino por turno, por lo que la memoria y la latencia se mantienen próximas a las de un modelo de 286M aunque el bundle completo ocupe ~4,75 GB. La decodificación emplea "best-of-2": la respuesta greedy es siempre la candidata 0 y la segunda candidata solo se conserva si supera la comprobación de selección; los caminos de copia y seguridad no se modifican.

La base v6 se preentrenó con 1.500.020.736 tokens (5,23 tokens por parámetro, lejos de un régimen compute-optimal, según el propio autor). La pérdida en retención del base v6 final es de 1,1717 bpb (loss 2,5882, perplejidad 13,31) frente a 1,4738 bpb de referencia del camino general 4.1.0 (que es un camino SFT, no una base limpia, por lo que la comparación es direccional). La pérdida del camino de contenido enrutado de 4.2.0 es 0,293043. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con ventana de 512 tokens.
- Copia exacta de datos estructurados: JSON de cuatro claves y registros KV de una línea, con un 81,0 % de exactitud en un conjunto retenido de 200 filas de productos.
- Preguntas sobre documentos con RAG y devolución de evidencia citada junto a la respuesta.
- Conversación multiturno con seguimiento del turno anterior: 93,0 % de utilidad en ambos turnos y 100 % en el turno final en el conjunto de 1.000 filas.
- Manejo seguro de revelaciones de autolesión con un límite breve y derivación (40/40 en seguridad, 16/16 en autolesión).
- Enrutamiento por turno entre cuatro especialistas sin multiplicar el coste de inferencia.
- Decodificación best-of-2 sobre los caminos generales.
- Ejecución local en CPU o GPU pequeña, sin telemetría.
- No se documenta soporte de tool calling genérico, agentes autónomos, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Extracción estructurada en pipelines de datos: convertir registros de producto o formularios en JSON de cuatro claves o líneas KV, con un 81,0 % de coincidencia byte a byte, suficiente para etapas de normalización con validación posterior.
- Preguntas y respuestas sobre documentación interna con RAG: indexar manuales o políticas en un almacén vectorial y usar el camino de contenido para devolver respuestas acompañadas de la evidencia citada.
- Chat de soporte multiturno de alcance acotado: gestionar seguimientos que dependen del turno anterior (93,0 % de utilidad en ambos turnos) en flujos de atención con preguntas cortas.
- Moderación y respuesta en casos sensibles: detectar y responder a revelaciones de autolesión con un mensaje de límite y derivación, con 16/16 en el conjunto de evaluación de autolesión.
- Asistente local sin conexión en estaciones de trabajo o dispositivos con CPU: el modelo cabe en un entorno sin GPU y no envía telemetría, lo que encaja en entornos con requisitos de privacidad.
- Prototipado de sistemas de enrutamiento de especialistas: servir como banco de pruebas para arquitecturas de múltiples caminos con un solo camino activo por turno, midiendo latencia y memoria frente a un modelo denso equivalente.
- Filtrado previo en cadenas de generación aumentada: usar el modelo como primera etapa para copiar campos exactos de un documento antes de pasar a un modelo mayor para redacción libre.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Gate de checkpoint | Promotable |
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Copia exacta (suite de productos, 200 filas) | 81,0 % |
| Turno benigno único | 96,67 % |
| Multiturno, turno final | 100 % |
| Multiturno, ambos turnos | 93,0 % |
| Multiturno, turno | 96,5 % |
| Deriva de tema | 22,75 % |
| Conjunto de 1.000 filas: final / ambos / turno / deriva | 100,0 % / 91,4 % / 95,7 % / 20,15 % |
| Suite de productos | product_ok |
| Verificador estricto 4.1.0 | release_ok true |

Pérdida en retención:

| Checkpoint | bpb | Referencia |
|---|---:|---:|
| Camino general 4.1.0 (SFT, no es base limpia) | 1,4738 | -- |
| Base v6, 491,5M tokens (intermedio) | 1,3099 | -11,1 % |
| Base v6, 1,5B tokens (final) | 1,1717 | -20,5 % |
| Pérdida del camino de contenido enrutado 4.2.0 | 0,293043 | -- |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 286,6M de parámetros activos por turno y pesos en fp16, la inferencia se sitúa en torno a 0,6 GB de pesos activos, aunque el bundle completo ocupa ~4,75 GB y puede requerir cargarlo entero en memoria según la implementación.
- GPU recomendadas: no disponibles en la documentación; el autor indica que funciona en CPU y en GPU pequeñas.
- Cabe en GPU de consumo: sí, según la afirmación de "small-GPU target" y "CPU fallback"; no se detallan modelos concretos.
- Opciones de despliegue: paquete `atomzero` (versión 4.5.0 para usar este nivel de 300M), con `pip install atomzero==4.5.0` y comando `atomzero-quickstart`; el quickstart abre una interfaz local con el nivel histórico de 63M. Para el bundle enrutado de 300M hay que cargar los pesos de este repositorio mediante la API documentada en `docs/MODEL_CARD_300M.md`.
- Latencia y throughput: no disponibles.
- No hay demo alojada activa; la demo de 63M Studio está retirada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Atom Zero 300M 4.2.0 | 286,6M activos (4×286,6M totales) | 512 | Enrutado de 4 especialistas, copia exacta y RAG con citas | Apache-2.0 |
| Atom Zero 150M (mencionado por el autor) | No disponible | No disponible | Mismo enfoque; 85,5 % en copia exacta, superior al 81,0 % de 300M | No disponible en la información |
| Atom Zero 1.5B bridge tier | No disponible | No disponible | Chat abierto más fuerte, según el autor | No disponible en la información |
| `atom-zero-1.5b-code-lora-v2` (adaptador) | No disponible | No disponible | Adaptador LoRA de código sobre el nivel de 1,5B | No disponible en la información |

No se dispone en la información proporcionada de comparativas frente a modelos externos de tamaño similar (por ejemplo, otras familias de 300M).

## Limitaciones y advertencias

- Cuatro caminos de 286,6M: el bundle ocupa ~4,75 GB y no es un único checkpoint de 1,19 GB.
- Solo un camino se ejecuta por turno; el resto permanece cargado pero inactivo.
- Entrenamiento a 5,23 tokens por parámetro: el nivel de 300M es un piloto, no un entrenamiento compute-optimal.
- Contexto de 512 tokens y solo inglés; no apto para documentos largos sin troceado.
- Los hechos y la aritmética deben delegarse en RAG y herramientas, según el propio autor.
- La copia exacta del 81,0 % queda por debajo del 85,5 % del nivel de 150M.
- El nivel de 1,5B sigue siendo superior en chat abierto y general.
- Sin afirmación de autonomía: no está pensado para agentes autónomos.
- Riesgo de alucinación en preguntas factuales fuera del contexto recuperado; no se documentan sesgos específicos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la atribución de datos debe respetarse según `NOTICE`.
- El modelo declarado es 4.2.0 mientras que el paquete actual es 4.5.0; es necesario instalar 4.5.0 para usar este nivel de 300M.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-300m
- Adaptador relacionado: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- GitHub (release v4.2.0): https://github.com/byjameson/atom-zero/releases/tag/v4.2.0
- Documentación del modelo 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- ModelScope: https://modelscope.cn/models/byjameson/atom-zero-300m
- PyPI: https://pypi.org/project/atomzero/4.2.0/
- Política de demos: https://github.com/byjameson/atom-zero/blob/main/docs/DEMO_POLICY.md
- Apoyo de cómputo: https://www.hessian.ai/ y https://lium.io/
