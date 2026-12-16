# findawebguy/3-2-1-compact-qwen3-embedding-0.6b

## Resumen

`3-2-1-compact-qwen3-embedding-0.6b` es una cabeza clasificadora de aproximadamente 3 millones de parametros (12 MB en disco) desarrollada por el usuario findawebguy sobre el modelo de embeddings Qwen/Qwen3-Embedding-0.6B. Su funcion es etiquetar cada turno de una sesion de agente a partir de su embedding, de modo que el codigo pueda compactar la sesion sin necesidad de ejecutar un modelo de lenguaje en tiempo de inferencia. Se distribuye como un unico fichero ONNX (`head.onnx`) mas un `head.json` con los metadatos necesarios para el paquete `compact321`.

La relevancia practica es concreta: si un agente ya utiliza Qwen3-Embedding-0.6B para memoria o busqueda, esta cabeza comparte ese modelo y solo anade 12 MB. La entrada de la cabeza es el embedding de 1024 dimensiones del turno mas 10 caracteristicas de codigo; la salida son 8 logits de etiqueta y un logit de "keep" (conservar). Se ejecuta en CPU con un solo hilo en unos pocos milisegundos por sesion. La licencia es Apache-2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza clasificadora sobre embeddings: MLP que consume embedding de 1024 dimensiones + 10 caracteristicas de codigo; salida de 8 logits de etiqueta y 1 logit de keep |
| Parametros totales | ~3 millones (cabeza); el modelo base Qwen3-Embedding-0.6B no se redistribuye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Depende del embedder base; los turnos se recortan a 6000 caracteres antes de embeber, y si exceden el contexto del modelo se recortan en pasos del 25% hasta que encajen |
| Tipos de cuantizacion | Cabeza entrenada con vectores F16; probada con Q8_0 del embedder (F16 y Q8_0 funcionan). Bits inferiores no probados y rechazados salvo que pasen la comprobacion de huella |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`head.onnx`) + `head.json`; el embedder base se usa via endpoint compatible con OpenAI (probado con llama.cpp `llama-server --embedding` y GGUF de Qwen3-Embedding-0.6B-GGUF) |

## Arquitectura y entrenamiento

La cabeza es un clasificador ligero (~3M parametros) que toma como entrada el embedding de 1024 dimensiones producido por Qwen3-Embedding-0.6B para cada turno de una sesion de agente, junto con 10 caracteristicas de codigo. Produce 8 logits de etiqueta (que clasifican el tipo de turno) y un logit de keep que decide si el turno se conserva al compactar. El paquete `compact321` usa estos logits para comprimir la sesion por codigo, sin LLM en runtime.

El entrenamiento usa los mismos datos, etiquetas y ajustes que la cabeza por defecto `embeddinggemma-2`; solo cambian los embeddings. El corpus son 3606 sesiones publicas de agentes: sesiones de programacion OpenHands de `nvidia/SWE-Hero-openhands-trajectories` (CC-BY-4.0), sesiones de agentes de programacion con subagentes de `GOAT-AI/gatcv6` (Apache-2.0) y sesiones de Codex con subagentes de `cogito233/subagent-study-data` (CC-BY-4.0). Las etiquetas por turno provienen de un profesor de pesos abiertos (Inkling-2-Mini, Apache-2.0) ejecutado offline. No se usan sesiones privadas ni de usuarios. Cada turno se embebe con Qwen3-Embedding-0.6B y la cabeza se entrena con vectores generados desde llama.cpp (GGUF F16). Se entrenaron tres semillas; este fichero es la semilla 1, elegida por puntuacion de validacion.

Una innovacion destacable es la comprobacion de huella: antes de usarse, 3-2-1 embebe una frase fija y compara el vector con el que se entreno la cabeza; si el coseno es inferior a 0.995, se rechaza el embedder. Asi se evita usar por error otro modelo o una copia muy cuantizada. Con Q8_0 (80 sesiones de test) el coseno por turno frente a los vectores de entrenamiento es al menos 0.9966, la huella 0.9993, el macro-F1 baja 0.003 y cambia el 1.24% de las etiquetas.

## Capacidades

- Clasificacion por turno de sesiones de agente a partir de embeddings: 8 etiquetas de tipo de turno mas decision binaria de conservar o descartar.
- Compactacion de contexto de sesiones de agente mediante codigo, sin modelo de lenguaje en tiempo de ejecucion.
- Integracion con endpoints de embeddings compatibles con OpenAI; probado con llama.cpp `llama-server --embedding` y GGUF de Qwen3-Embedding-0.6B.
- API Python (`compact321.Compactor`), servidor HTTP (`compact321-server`) y utilidad de diagnostico (`compact321-doctor`).
- Comparticion del embedder con flujos existentes de memoria o busqueda basados en Qwen3-Embedding-0.6B.
- Ejecucion en CPU con un hilo y latencia de pocos milisegundos por sesion.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente; es exclusivamente una cabeza de clasificacion.

## Casos de uso

- Compactacion de sesiones de agentes de programacion: la cabeza etiqueta cada turno y el codigo decide que conservar para reducir el historial antes de pasarlo al LLM, manteniendo los hechos relevantes (se midio 95.6% de hechos conservados con presupuesto del 20%).
- Gestion de memoria en asistentes de codigo que ya usan Qwen3-Embedding-0.6B: al compartir el embedder, solo se anade el fichero ONNX de 12 MB sin un segundo modelo.
- Filtrado de trazas de agentes con subagentes: entrenada sobre sesiones de OpenHands, Codex y otros harnesses con hand-offs, sirve para decidir que turnos de subagentes son prescindibles.
- Reduccion de coste de contexto en pipelines de CI/CD con agentes: al compactar por codigo en lugar de con un LLM, el coste por turno adicional es de milisegundos de CPU.
- Clasificacion offline de sesiones registradas: el pipeline `text-classification` y el formato ONNX permiten procesar lotes de sesiones en CPU para analisis o auditoria.
- Servicio HTTP de compactacion dentro de una infraestructura de agentes: `compact321-server` expone el compactador como endpoint y `compact321-doctor` verifica que el servidor en marcha pasa la comprobacion de huella.
- Validacion de entornos de embeddings: la comprobacion de huella (coseno >= 0.995) permite detectar si un endpoint sirve el modelo o la cuantizacion correctos.

## Benchmarks y rendimiento

Precision de la cabeza frente a las etiquetas del profesor en 80 sesiones reservadas (6453 turnos etiquetados; media de 3 semillas). Las cuatro cabezas se entrenaron igual:

| Cabeza | Macro-F1 | Precision de etiqueta | Precision de keep |
|---|---|---|---|
| embeddinggemma-2 (cabeza por defecto) | 0.742 | 75.5% | 77.5% |
| nomic-embed-text v1.5 | 0.740 | 75.5% | 77.6% |
| Qwen3-Embedding-0.6B | 0.743 | 75.3% | 77.4% |
| BGE-M3 | 0.743 | 75.1% | 78.0% |

Este fichero (semilla 1): macro-F1 0.746, precision de etiqueta 75.6%, precision de keep 77.5%.

Compactacion en el conjunto de ajuste KeepSake (43 sesiones publicas, separado de las de test; respuestas evaluadas por un lector y juez locales fijos), 3-2-1 con esta cabeza frente a la cabeza por defecto:

| | Respuestas @20% | Respuestas @10% | Hechos conservados @20% | Hechos conservados @10% |
|---|---|---|---|---|
| esta cabeza | 79.1 | 69.8 | 95.6 | 88.9 |
| cabeza embeddinggemma-2 | 78.3 | 66.7 | 95.9 | 90.4 |

Las diferencias estan dentro del ruido (comparacion pareada por sesion, intervalos de confianza al 95% incluyen cero).

## Requisitos de hardware

- VRAM para la cabeza: practicamente nula; se ejecuta en CPU con un hilo en unos pocos milisegundos por sesion. El fichero ONNX ocupa 12 MB.
- El requisito real de memoria lo marca el embedder Qwen3-Embedding-0.6B, que debe servirse como endpoint compatible con OpenAI; no se han publicado cifras de VRAM en la informacion disponible.
- GPU: no disponible para el embedder; la cabeza no necesita GPU.
- Opciones de despliegue: llama.cpp `llama-server --embedding` (probado, con GGUF de Qwen/Qwen3-Embedding-0.6B-GGUF), paquete Python `compact321`, servidor HTTP `compact321-server` y utilidad `compact321-doctor`. Ollama (`ollama pull qwen3-embedding:0.6b`, endpoint `http://127.0.0.1:11434`) no estaba probado a traves del paquete en el momento de redactar la model card; su endpoint trunca por si mismo los turnos demasiado largos en lugar de reportarlos, por lo que esos turnos se cortan de forma distinta al entrenamiento.
- Latencia y throughput: la cabeza tarda pocos milisegundos por sesion en CPU; no se han publicado cifras de latencia o throughput del embedder.

## Comparativa con modelos similares

La model card compara cabezas equivalentes entrenadas sobre distintos embedders, no modelos completos:

| Cabeza | Embedder base | Macro-F1 | Precision de etiqueta | Precision de keep | Licencia |
|---|---|---|---|---|---|
| 3-2-1 (esta) | Qwen3-Embedding-0.6B | 0.743 (0.746 en semilla 1) | 75.3% (75.6% semilla 1) | 77.4% (77.5% semilla 1) | Apache-2.0 |
| 3-2-1 (por defecto) | embeddinggemma-2 | 0.742 | 75.5% | 77.5% | Apache-2.0 |
| 3-2-1 | nomic-embed-text v1.5 | 0.740 | 75.5% | 77.6% | no disponible |
| 3-2-1 | BGE-M3 | 0.743 | 75.1% | 78.0% | no disponible |

Las cuatro cabezas se entrenaron con los mismos datos y ajustes; las diferencias de rendimiento son minimas. La eleccion depende del embedder que ya use el flujo del agente, ya que la cabeza solo funciona con el embedder con el que fue entrenada. No se dispone de comparativa frente a modelos de compactacion de contexto basados en LLM en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con Qwen3-Embedding-0.6B: lee vectores de ese modelo y no opera con ningun otro; un embedder por debajo de coseno 0.995 en la comprobacion de huella se rechaza.
- Dominio restringido a sesiones de agentes de programacion (OpenHands, Codex y otros harnesses con subagentes); el rendimiento fuera de ese dominio no esta documentado.
- Sesiones en curso: la cabeza es bidireccional y se entreno con sesiones completas, pero en ejecucion ve una sesion en progreso.
- Las etiquetas de "findings" (hallazgos) son la clase mas debil segun la model card.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero las etiquetas pueden ser erroneas (precision de etiqueta del 75.3-75.6%) y afectar a que contexto se descarta.
- Idiomas: solo ingles declarado; no hay datos de comportamiento en castellano.
- Cuantizaciones de bits inferiores a Q8_0 no probadas y rechazadas salvo que pasen la comprobacion de huella.
- Ollama no estaba probado a traves del paquete; su endpoint trunca turnos largos de forma distinta al entrenamiento.
- Licencia Apache-2.0 para la cabeza y sus ficheros; los datos de entrenamiento tienen licencias propias (CC-BY-4.0 y Apache-2.0) que conviene revisar si se redistribuye el modelo.
- El modelo base Qwen3-Embedding-0.6B se usa pero no se redistribuye; su licencia es Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/findawebguy/3-2-1-compact-qwen3-embedding-0.6b
- Repositorio raiz del proyecto 3-2-1-compact: https://huggingface.co/findawebguy/3-2-1-compact
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- GGUF del modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset GOAT-AI/gatcv6: https://huggingface.co/datasets/GOAT-AI/gatcv6
- Dataset cogito233/subagent-study-data: https://huggingface.co/datasets/cogito233/subagent-study-data
