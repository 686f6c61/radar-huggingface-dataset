# arthurhdr/lite-embed-core-v1

## Resumen
`arthurhdr/lite-embed-core-v1` es una version cuantizada en ONNX del modelo de embeddings `google/embeddinggemma-300m`, publicada por el usuario arthurhdr el 24 de diciembre de 2026. Se distribuye como pipeline completo (Transformer, masked mean pooling, dos capas densas y normalizacion L2) con cuantizacion externa mapeada en memoria, pensada para ejecutarse en entornos con RAM muy limitada.

El modelo resuelve el problema de desplegar un encoder de embeddings de calidad razonable en contenedores pequenos sin GPU y sin acceso a red. La variante INT4 ocupa 240,4 MiB en disco y 356,3 MiB de RAM maxima, con una retencion de calidad compuesta del 98,59% respecto al modelo base en FP32, segun las mediciones del autor. Es relevante para quienes necesitan busqueda semantica o similitud de frases en entornos Rust offline con un limite de 512 MB sin swap.

El modelo base tiene aproximadamente 300 millones de parametros (el dato exacto de parametros del derivado no se detalla en la informacion disponible), soporta los idiomas portugues y ingles, y utiliza dimensiones de embedding reducibles mediante truncamiento Matryoshka hasta 256 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con masked mean pooling, dos capas densas y normalizacion L2 (derivado de google/embeddinggemma-300m) |
| Parametros totales | No disponible (modelo base de aproximadamente 300 millones; el derivado cuantizado no informa el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 e INT8 (datos externos con mmap) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | ONNX con datos externos cuantizados; pipeline completo en ONNX |
| Dimension de embedding | Reducible a 256 dimensiones mediante Matryoshka (base de 768 dimensiones) |
| Tamano del repositorio | 0,6 GB |
| Biblioteca | onnx |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo nuevo: es un derivado cuantizado en ONNX de `google/embeddinggemma-300m`. El pipeline incluye la totalidad de las operaciones necesarias para generar embeddings en un unico grafo ONNX: el Transformer, el masked mean pooling, dos capas densas sucesivas y la normalizacion L2 final. La cuantizacion se realiza con datos externos (`mmap`) en formatos INT4 e INT8, lo que permite cargar solo las porciones necesarias y mantener una huella de memoria baja.

La model card no detalla datos de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponderian al modelo base `google/embeddinggemma-300m` y no se reproducen aqui. Como innovaciones destacadas, el autor reporta una retencion del 98,59% (compuesta) y del 99,62% (Mean Recall@5) en la variante INT4, asi como paridad numerica casi exacta entre la ejecucion en Python con ONNX Runtime y el runtime Rust `core-rs`: coseno medio de 1,00000000, coseno minimo de 0,99999995, diferencia maxima absoluta de 0 en INT8 y 0 diferencias de bits en 25.600 comparaciones. El soporte de truncamiento Matryoshka permite reducir la dimension del embedding a 256 valores, lo que rebaja de 3.072 a 256 bytes por vector en INT8.

## Capacidades
- Generacion de embeddings de frases y documentos para tareas de similitud semantica.
- Recuperacion de informacion y busqueda vectorial en portugues e ingles.
- Similitud entre idiomas (cross-lingual PT a EN), con una media reportada de 92,97 en el conjunto MTEB v2.
- Truncamiento Matryoshka: el embedding puede recortarse a 256 dimensiones sin reentrenar.
- Ejecucion offline en Rust o mediante ONNX Runtime en Python.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un encoder de embeddings.
- No se informa de modo de pensamiento (thinking) ni de capacidades de agente.

## Casos de uso
- Busqueda semantica en dispositivos sin GPU: el modelo se ejecuta en contenedores de 512 MB sin swap, por lo que encaja en entornos de borde o embebidos donde no hay acelerador disponible.
- Recuperacion de documentos en Rust offline: el runtime `core-rs` del autor permite integrar la generacion de embeddings en aplicaciones nativas sin dependencias de red ni de Python.
- Deduplicacion y agrupacion de textos breves: con embeddings de 256 dimensiones y 256 bytes por vector en INT8, se pueden almacenar y comparar millones de frases con bajo consumo de memoria.
- Sistemas de recomendacion basados en contenido: la similitud entre descripciones de productos o articulos en portugues e ingles se puede calcular en tiempo real con latencias de decenas de milisegundos por consulta.
- RAG con indice local: sirve como encoder para indexar una base documental pequena en un contenedor con recursos limitados, aunque no cubre la parte generativa.
- Filtrado de contenido y clasificacion por similitud: comparar cada entrada con un conjunto de ejemplos etiquetados para asignar categorias o descartar contenido fuera de dominio.
- Deteccion de similitud multiidioma PT-EN: util en soportes de atencion al cliente o catalogos que mezclan portugues e ingles, con una retencion reportada del 97,98% en MTEB v2 respecto al modelo base FP32.

## Benchmarks y rendimiento
Los datos provienen de las mediciones publicadas por el autor en la model card y en `BENCHMARK.md`.

| Variante | Disco | RAM maxima (Rust) | Latencia p50 en caliente (1 hilo) | Bytes por vector (256d INT8) | Retencion compuesta | Mean R@5 |
|---|---|---|---|---|---|---|
| BASE-00 (PyTorch FP32, 768d) | 1.210,8 MiB | 1.639,5 MiB (Python) | 128,3 ms | 3.072 B | 100,0% | 100,0% |
| T1-RS-I4-256 (INT4, 256d) | 240,4 MiB | 356,3 MiB | 90,9 ms | 256 B | 98,59% | 99,62% |
| T1-RS-I8-256 (INT8, 256d) | 335,2 MiB | 356,1 MiB | 59,6 ms | 256 B | 98,50% | 99,83% |

En MTEB v2 (12 tareas oficiales, 14 subconjuntos) el modelo obtiene 77,27 global, frente a 78,86 del `embeddinggemma-300m` en FP32. Desglose reportado: promedio PT de 77,25, cross-lingual PT-EN de 92,97, BEIR en ingles de 58,29 y Short-7 de 82,01. El autor afirma que estas cifras superan en 8,49 a `multilingual-e5-small` con la mitad de espacio en disco y en 10,01 a `granite-107m-multilingual`.

Paridad entre Python ORT y Rust `core-rs` en INT4: coseno medio de 1,00000000, coseno minimo de 0,99999995, 0 discrepancias binarias en 25.600 comparaciones.

## Requisitos de hardware
- RAM: 356,3 MiB maximos en Rust con la variante INT4 o INT8; 1.639,5 MiB con el modelo base en PyTorch FP32.
- Disco: 240,4 MiB (INT4) o 335,2 MiB (INT8); repositorio completo de 0,6 GB.
- GPU: no requiere GPU; las mediciones se realizaron en CPU con 1 hilo.
- Consumo en GPU de consumo: no aplica como requisito, aunque podria ejecutarse en CPU de un equipo de escritorio.
- Despliegue: runtime Rust `lite-embed` / `core-rs` del autor, o Python con ONNX Runtime.
- Latencia y throughput: p50 en caliente de 90,9 ms (INT4) y 59,6 ms (INT8) con lote de 1 y 1 hilo, segun el autor.
- Contenedor recomendado: 512 MB sin swap para la variante Tier 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MTEB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lite-embed-core-v1 (este modelo) | ~300M base (derivado cuantizado) | No disponible | 77,27 global (14 tareas v2) | Gemma Terms of Use | ONNX, Rust, Python |
| google/embeddinggemma-300m | ~300M | No disponible | 78,86 global (14 tareas v2) | Gemma Terms of Use | PyTorch |
| multilingual-e5-small | No disponible | No disponible | Segun el autor, 8,49 puntos por debajo en Short-7 | MIT (segun el autor del modelo base, no confirmado en la informacion proporcionada) | Amplia |
| granite-107m-multilingual | ~107M | No disponible | Segun el autor, 10,01 puntos por debajo en Short-7 | No disponible | Amplia |

## Limitaciones y advertencias
- Es un derivado cuantizado: la retencion compuesta es del 98,59%, no del 100%, por lo que puede perder precisión en tareas muy sensibles.
- Solo soporta portugues e ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Los resultados de MTEB v2 corresponden a 12 tareas y 14 subconjuntos, una muestra reducida respecto al conjunto completo.
- La longitud de contexto no se especifica, lo que impide dimensionar el truncado de documentos largos.
- Licencia Gemma Terms of Use: restringe usos y exige cumplir la Gemma Prohibited Use Policy; revisar `NOTICE` y `MODEL_LICENSE_NOTICE.md` antes de uso comercial.
- Al ser un encoder, no genera texto ni razona: no puede emplearse para tareas generativas.
- El autor reporta 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente.
- Las latencias publicadas se midieron con 1 hilo y lote de 1; el rendimiento con paralelismo o lotes mayores no se informa.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero la similitud semantica puede dar falsos positivos en textos muy cortos o ambiguos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arthurhdr/lite-embed-core-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Repositorio del suite: https://github.com/arthurhdr/lite-embedding-agent
- Benchmarks: https://github.com/arthurhdr/lite-embedding-agent/blob/main/BENCHMARK.md
- Tier 2 (edge): https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
