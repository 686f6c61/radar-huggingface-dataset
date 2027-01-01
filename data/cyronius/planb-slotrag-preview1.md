# Cyronius/planb-slotrag-preview1

## Resumen

PlanB Slot-RAG (`planb-slotrag-preview1`) es un modelo de 596M parámetros publicado por Cyronius que combina en una sola pieza un reranker y un sintetizador de respuestas ancladas (*grounded QA*) orientado a inferencia en CPU. Se construye a partir de `Qwen/Qwen3-Reranker-0.6B`, congelando sus capas 0 a 19 como pre-encoder y entrenando un cabezal dual de 8 capas (20 a 27) que actúa a la vez como reranker paralelo y como generador de respuestas cortas.

La innovación principal es el orden invertido `[Documento, Query]`: cada fragmento se codifica una sola vez en tiempo de ingesta hasta el estado oculto de la capa 20 (un *SlotBlob* int8 de 75-110 KB), de modo que en tiempo de consulta el modelo solo procesa la pregunta una vez (~60 ms) y puntúa en paralelo 16-20 candidatos (64-219 ms). El autor reporta *time-to-first-token* de ~209 ms y respuestas ancladas en menos de un segundo sin GPU, además de decodificación especulativa *prompt-lookup* sin coste (1,55x-2,79x más rápida y con salida greedy idéntica bit a bit).

Es relevante ahora porque propone una alternativa práctica a la pila clásica «cross-encoder de 28 capas × 20 fragmentos + LLM generador», reduciendo a un único modelo pequeño el coste de la segunda etapa de un pipeline RAG en servidores sin acelerador. Su alcance es deliberadamente acotado: respuestas instantáneas de 1-3 frases, no RAG analítico profundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-Reranker-0.6B, dividido en pre-encoder congelado (capas 0-19, 314,6M) y cabezal entrenado (capas 20-27 + norm + token `[SCORE]` + `score_head`, 125,8M) |
| Parámetros totales | 595.778.561 (~596M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el chunk máximo usado en los benchmarks es de 512 tokens y la ventana de candidatos es de 16-20 fragmentos |
| Tipos de cuantización | bf16 para pesos (1,19 GB); SlotBlob int8 sin pérdida de 75-110 KB por fragmento; motor C++ con AVX-512 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); repo de 1,2 GB |

## Arquitectura y entrenamiento

Slot-RAG ensambla dos mitades de un mismo transformer en la capa 20. La mitad inferior son los pesos originales y congelados de `Qwen/Qwen3-Reranker-0.6B` (capas 0-19), que codifican cada fragmento una única vez en ingesta y la consulta una única vez en tiempo de ejecución. La mitad superior (capas 20-27 más normalización final, un token `[SCORE]` aprendido y una cabeza de puntuación) se entrena conjuntamente para dos roles: puntuar en paralelo cada fragmento candidato concatenando `[query_L20, SCORE]` a su `chunk_L20` (modo A) o a su caché KV precomputada de las 8 capas superiores (modo B), y generar la respuesta anclada a partir de los 5 mejores fragmentos concatenados en el espacio de la capa 20 con atención entre fragmentos y la consulta.

El entrenamiento se realizó sobre listas de 1 a 15 fragmentos y se evaluó con 16-20 slots, según la model card. La generación usa decodificación especulativa *prompt-lookup* con `spec_k=6`, que el autor describe como sin coste y con salida greedy 100% idéntica a la decodificación estándar. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La compatibilidad hacia delante está garantizada por el congelado de las capas 0-19: los *SlotBlob* precalculados no cambian entre versiones `preview2+`.

## Capacidades

- Reranking paralelo de 16-20 fragmentos candidatos con una sola pasada de la consulta por las capas 0-19.
- Puntuación comparada contra el reranker completo: 78,7% Top-1 frente a 75,8% de `Qwen3-Reranker-0.6B` de 28 capas, con 99,94% de retención de evidencia necesaria.
- Generación de respuestas ancladas cortas (1-3 frases) a partir de hasta 5 fragmentos supervivientes, con abstención explícita («Insufficient evidence.»).
- Decodificación especulativa *prompt-lookup* sin modelo borrador (1,55x-2,79x más rápida).
- Inferencia nativa en CPU con motor C++ AVX-512; no requiere GPU.
- Codificación de fragmentos offline reutilizable entre versiones del modelo.
- Soporte de *tool calling* y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Cajas de respuesta instantánea sobre resultados de búsqueda: el modelo puntúa en paralelo los 16-20 fragmentos devueltos por el recuperador vectorial y sintetiza una respuesta de 1-3 frases en menos de un segundo sobre CPU, encajando en un presupuesto de latencia de interfaz interactiva.
- Búsqueda en manuales y bases de conocimiento internas: con los *SlotBlob* de 75-110 KB precalculados en la ingesta, cada consulta de un help-desk solo ejecuta una pasada de la pregunta (~60 ms) más el scoring paralelo, sin reindexar los documentos.
- Preguntas fácticas o de dos saltos en servidores sin GPU: al residir el peso bf16 en 1,19 GB y no requerir acelerador, se puede desplegar en máquinas de oficina o contenedores con CPU AVX-512 y memoria moderada.
- Recuperación aumentada en aplicaciones embebidas dentro de proceso: el motor C++ AVX-512 y el formato `transformers` permiten integrar la etapa de reranking y respuesta en el mismo proceso de la aplicación, eliminando una llamada separada a un LLM generador.
- Filtrado de evidencia antes de un LLM mayor: como reranker que supera al cross-encoder completo de 28 capas con un 99,94% de retención de soporte requerido, puede colocarse delante de un modelo grande para descartar fragmentos irrelevantes y reducir su coste de contexto.
- Localización de datos restringida por privacidad: procesar consultas y documentos en local en CPU evita enviar contenido sensible a servicios externos, dentro del límite de inglés y de fragmentos de hasta 512 tokens.
- Abstención controlada en asistentes: la salida explícita «Insufficient evidence.» permite descartar respuestas cuando la recuperación no aporta soporte suficiente, útil en dominios con necesidad de evitar afirmaciones no respaldadas.

## Benchmarks y rendimiento

| Métrica | PlanB Slot-RAG (preview1) | Qwen3-Reranker-0.6B (28 capas) |
|---|---|---|
| Top-1 en ranking (conjunto de test reservado) | 78,7% | 75,8% |
| Retención de soporte requerido | 99,94% | No disponible |
| Reranking paralelo (16-20 fragmentos) | 64-219 ms | 10x-36x más lento según el autor |
| Codificación de la consulta (capas 0-19) | ~60 ms | No aplica de forma directa |
| Time-to-first-token | ~209 ms | No disponible |
| Aceleración de decodificación (prompt-lookup, spec_k=6) | 1,55x-2,79x | Línea base 1x |

El resto de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) no se han publicado en la información disponible. Las cifras anteriores proceden de la model card del autor y no se han contrastado por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo por defecto (CPU). En GPU, los pesos bf16 ocupan ~1,19 GB, por lo que cabrían en cualquier GPU con al menos 2-3 GB de memoria libre.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU con AVX-512 y no requiere acelerador.
- Cabe en GPU de consumo: sí, en cualquier modelo con más de ~3 GB de memoria; también cabe en CPU sin GPU dedicada.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` y endpoints compatibles según las etiquetas del repositorio; el autor ofrece además un motor C++ AVX-512 propio.
- Latencia y throughput: ~60 ms de codificación de consulta, 64-219 ms de reranking paralelo de 16-20 fragmentos, ~209 ms de TTFT y respuestas end-to-end por debajo del segundo en CPU; decodificación 1,55x-2,79x más rápida con *prompt-lookup*.
- Almacenamiento: 1,2 GB para el repositorio; ~75-110 KB int8 por fragmento precalculado.

## Comparativa con modelos similares

| Modelo | Parámetros | Rol | Contexto / fragmento | Rendimiento | Licencia |
|---|---|---|---|---|---|
| PlanB Slot-RAG (`preview1`) | ~596M | Reranker + sintetizador anclado | 16-20 fragmentos de hasta 512 tokens | 78,7% Top-1 en test reservado | Apache 2.0 |
| Qwen/Qwen3-Reranker-0.6B | ~0,6B | Reranker cross-encoder puro | No disponible | 75,8% Top-1 en el mismo test según el autor | Apache 2.0 (base) |
| Cyronius/planb-embed-20l-preview1 | ~485M | Embedder multilingüe (etapa 1 del stack PlanB) | No disponible | No disponible | No disponible |
| Cyronius/planb-embed-fast-preview1 | 3,0 GB en tablas | Embedder de búsqueda rápida (etapa 1 del stack PlanB) | No disponible | No disponible | No disponible |

La comparación con otros rerankers o sintetizadores anclados de la misma categoría no está disponible en la información proporcionada; los dos modelos PlanB listados son componentes complementarios de la misma pila, no alternativas directas.

## Limitaciones y advertencias

- Version `preview1`: el autor la presenta explícitamente como vista previa y pide leer las secciones de alcance y del error conocido de sobre-abstención («Over-Abstention & Bias Fix») antes de probarla; no se detalla en la información disponible el contenido de dicha corrección.
- Sesgos: no se declaran sesgos conocidos, pero el entrenamiento y la evaluación se limitan al inglés.
- Alucinación: el modelo está diseñado para responder solo con evidencia recuperada y emitir «Insufficient evidence.» cuando no la hay; el autor advierte de un problema conocido de sobre-abstención, es decir, rechazos excesivos que podrían reducir la cobertura de respuestas válidas.
- Contexto e idioma: no se recomienda para RAG analítico extenso, informes largos, resúmenes multi-documento ni razonamiento profundo sobre decenas de páginas; el límite práctico es de ~16-20 fragmentos de hasta 512 tokens cada uno y solo inglés.
- Especialización en tarea: es un reranker y sintetizador de respuestas cortas, no un generador de propósito general; las etiquetas incluyen `text-generation` por compatibilidad con TGI y `endpoints_compatible`, pero su entrenamiento está orientado a QA anclada.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de `Qwen/Qwen3-Reranker-0.6B` conviene conservar los avisos de atribución originales.
- Caveat de producción: las cifras de rendimiento provienen únicamente de la model card del autor; no hay resultados de terceros ni benchmarks estándar publicados. El número de descargas (111) y de likes (1) indica una adopción muy incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/planb-slotrag-preview1
- Colección PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- Embedder multilingüe de la pila: https://huggingface.co/Cyronius/planb-embed-20l-preview1
- Embedder rápido de la pila: https://huggingface.co/Cyronius/planb-embed-fast-preview1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
