# eyed-labs/cogent-large

## Resumen

Cogent-Large es un modelo de decisión tipada desarrollado por eyed-labs, el mayor de una familia de cuatro (Nano, Small, Base y Large). No es un modelo generativo: recibe un estado (texto libre o JSON) y una lista de preguntas tipadas (`choice`, `score`, `noul`) y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. El estado se codifica una sola vez y se comparte entre todas las preguntas de la petición.

El modelo parte del encoder reranker público `cross-encoder/ettin-reranker-400m-v1` y consta de 395,8 M de parámetros (394,8 M en el backbone y menos de 1 M en la cabeza lectora). Su diseño está orientado a ejecución en CPU y a la independencia entre opciones por construcción: ninguna opción lee otra opción ni otra pregunta, de modo que el resultado de una pregunta no cambia según el resto de preguntas con las que se agrupe.

Es relevante en flujos de agentes y sistemas de decisión donde se necesita calibración probabilística y trazabilidad, no generación de texto. El repositorio incluye tres copias entrenadas con semillas distintas (bf16 y fp32), pensadas para formar un ensemble. La licencia es GPL-3.0 y el modelo no funciona con `transformers` por sí solo: requiere el paquete `cogent`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo ModernBERT (28 capas, 1024 de dimensión oculta, 16 cabezas de atención) con máscara de atención en árbol y cabeza lectora |
| Parametros totales | 395,8 M (backbone 394,8 M; cabeza lectora < 1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (incluyendo `[CLS]` y `[SEP]`); pregunta: 512 tokens; opción: 128 tokens; peticiones de más de 1.024 tokens se dividen en varias secuencias que replican el estado completo |
| Tipos de cuantizacion | bf16 por defecto, con copia fp32; no se indican formatos cuantizados adicionales |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (tres semillas, cada una en bf16 y fp32; 7,1 GB de repositorio) |

## Arquitectura y entrenamiento

Cogent-Large es un encoder de 28 capas y 1024 de dimensión oculta organizado mediante una máscara de atención en árbol. Una petición se serializa como una única secuencia: primero el estado, y después cada pregunta seguida de sus opciones. El estado solo se atiende a sí mismo, por lo que se codifica una vez y se reutiliza para todas las preguntas. Cada pregunta atiende al estado y a sí misma, y cada opción atiende al estado, a su propia pregunta y a sí misma, nunca a otras opciones ni a otras preguntas. La cabeza lectora agrupa los tokens de cada opción en un vector, aplica dos capas de cross-attention sobre el estado agrupado y emite un logit por opción, normalizado con softmax dentro de cada pregunta.

El backbone procede del encoder público `cross-encoder/ettin-reranker-400m-v1` y el método de entrenamiento se describe en el preprint de noviembre de 2026 "Cogent: CPU-First Typed Decision Models with Option Independence by Construction". El repositorio contiene tres copias entrenadas independientemente (seed 0, `seed1/`, `seed2/`), cada una en bf16 y fp32. El 3-seed ensemble promedia las probabilidades opción por opción y consume el triple de tiempo y memoria que un solo modelo.

## Capacidades

- Clasificación y decisión tipada sobre texto o JSON, con tres tipos de pregunta: `choice` (elegir entre opciones arbitrarias), `score` (escala ordenada) y `noul` (enunciado verdadero/falso con opciones `["false", "true"]`).
- Codificación compartida del estado entre todas las preguntas de una petición, lo que reduce el coste cuando se lanzan muchas preguntas sobre el mismo contexto.
- Independencia entre opciones por construcción: una pregunta aislada devuelve la misma respuesta que dentro de un lote con otras preguntas, en cualquier orden.
- Salida probabilística calibrada (probabilidades que suman 1 por pregunta), útil para umbrales y revisiones humanas.
- Sin límite en el número de preguntas ni de opciones por petición (los límites aplican a los tokens de estado, pregunta y opción).
- No es un modelo generativo: no produce texto libre, código ni razonamiento en varios pasos por sí mismo; se integra como componente de decisión dentro de un sistema mayor.
- Ejecución orientada a CPU; no se declaran capacidades de visión, audio ni tool calling nativas.

## Casos de uso

- Enrutamiento de trazas de agentes: dado el estado de una tarea (por ejemplo, una última acción de reembolso de 850 EUR), decidir entre `continue`, `human_review` o `stop` con probabilidades calibradas y una pregunta adicional `noul` sobre si requiere revisión humana.
- Puerta de seguridad antes de ejecutar una acción en un pipeline: el sistema de orquestación consulta una pregunta `noul` o `choice` y solo continúa si la probabilidad de la opción permitida supera un umbral, escalando a revisión humana en el resto.
- Evaluación de calidad de trazas y conversaciones: aplicar preguntas `score` sobre rúbricas ordenadas y agregar los resultados para monitorizar en producción; el bajo coste en CPU permite auditar volúmenes altos.
- Clasificación multietiqueta con preguntas independientes: evaluar el mismo estado con varias preguntas `noul` en una sola petición, aprovechando que el estado se codifica una vez y que las preguntas no se interfieren entre sí.
- Triaje documental y de tickets JSON: serializar el expediente como estado y formular preguntas de categorización con descripciones de opciones, sin necesidad de GPU.
- Sistemas de moderación y conformidad con trazabilidad probabilística: registrar las distribuciones de salida por opción como evidencia de la decisión, algo que un generador no proporciona de forma directa.
- Ensemble para decisiones críticas: usar las tres semillas promediadas cuando interesa minimizar Brier y KL más que latencia, aceptando el triple de coste.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Exactitud en el conjunto de prueba typed-decisions | 0,8000 | 3-seed ensemble en bf16; iguala a seed 0 en bf16 |
| Exactitud en el conjunto de prueba typed-decisions | 0,8005 | Archivo fp32 de seed 0; una decisión por encima del ensemble |
| Brier | Mejor de las configuraciones medidas | 3-seed ensemble |
| KL | Mejor de las configuraciones medidas | 3-seed ensemble |

El autor indica explícitamente que el ensemble tiene el menor Brier y KL de las configuraciones medidas, pero no la mayor exactitud. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU por diseño; arquitectura de encoder de 395,8 M de parámetros.
- Tamaño del modelo por defecto: 0,8 GB en bf16 (requiere `avx512_bf16` en la CPU); mantener `fp32/` si el procesador no soporta dicha instrucción.
- El repositorio completo con las tres semillas en bf16 y fp32 ocupa 6,7 GB descargados (7,1 GB en el repo de Hugging Face).
- El 3-seed ensemble consume tres veces el tiempo y la memoria de un solo modelo.
- No se publican cifras de latencia ni throughput en la información disponible.
- Entorno de ejecución: Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`, más el paquete `cogent` (https://github.com/eyed-labs/cogent-infer). El modelo no se ejecuta con `transformers` por sí solo.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; el único camino documentado es el paquete `cogent`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Large | 395,8 M | Estado 2.048 tokens; pregunta 512; opción 128 | Decisión tipada multi-pregunta | GPL-3.0 | Hugging Face, repo con 3 semillas |
| Cogent-Base | No disponible en el material | No disponible | Decisión tipada multi-pregunta | GPL-3.0 | `eyed-labs/cogent-base` |
| Cogent-Small | No disponible en el material | No disponible | Decisión tipada multi-pregunta | GPL-3.0 | `eyed-labs/cogent-small` |
| Cogent-Nano | No disponible en el material | No disponible | Decisión tipada multi-pregunta | GPL-3.0 | `eyed-labs/cogent-nano` |
| `cross-encoder/ettin-reranker-400m-v1` | ~400 M | No disponible | Reranking | Apache-2.0 | Hugging Face (modelo base de Cogent) |

No hay datos de comparación con modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; el backbone deriva de un encoder Apache-2.0 pero la licencia del modelo publicado es GPL-3.0.
- Solo inglés: no se declaran capacidades multilingües; el estado, las instrucciones y las opciones se leen en inglés.
- Límites de tokens con truncamiento por la derecha: estado 2.048, pregunta 512 y opción 128; las peticiones de más de 1.024 tokens se dividen en varias secuencias que repiten el estado completo, lo que multiplica el coste.
- No es un modelo generativo: no produce explicaciones ni texto libre; toda la decisión debe formularse como preguntas tipadas con opciones y, opcionalmente, descripciones, que son lo único que el modelo lee de cada opción.
- Dependencia del paquete externo `cogent` y de `transformers>=5.22`: no se carga con un pipeline estándar de `transformers`.
- Exactitud medida de alrededor de 0,80 en el conjunto de prueba propio del autor; no hay benchmarks independientes publicados, por lo que la generalización fuera de ese dominio no está verificada.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente: las probabilidades deben validarse con datos propios antes de usarlas en umbrales de producción.
- El 3-seed ensemble mejora Brier y KL pero no necesariamente la exactitud, y triplica coste de memoria y cómputo; el bf16 exige `avx512_bf16` en CPU.
- Escaso respaldo de la comunidad: 32 descargas y 2 likes en el momento de la consulta, con creación en noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyed-labs/cogent-large
- Código de inferencia: https://github.com/eyed-labs/cogent-infer
- Paper (preprint, noviembre de 2026): https://doi.org/10.17613/vq50q-4kz38
- Variantes: https://huggingface.co/eyed-labs/cogent-nano, https://huggingface.co/eyed-labs/cogent-small, https://huggingface.co/eyed-labs/cogent-base
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
