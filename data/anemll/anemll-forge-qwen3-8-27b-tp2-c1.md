# anemll/anemll-forge-qwen3.8-27B-TP2-C1

## Resumen

ANEMLL Forge Qwen3.8-27B Forge C1 es una compilación de investigación del modelo Qwen3.8-27B (27.000 millones de parámetros) adaptada para inferencia distribuida en dos Macs con chip Apple M6 mediante paralelismo tensorial (TP2). La desarrolla el equipo de ANEMLL sobre el modelo base de Qwen y un adaptador de la organización harness-hub, y su propósito no es tanto publicar un modelo nuevo como demostrar una pila de inferencia completa sobre silicio Apple: reparto de capas entre GPU y Neural Engine dentro de cada máquina, comunicación RDMA sobre Thunderbolt 4 entre ambas y decodificación especulativa con verificación en árbol.

El paquete incluye los pesos cuantizados divididos en dos rangos (`rank0/` y `rank1/`), un modelo borrador para decodificación especulativa (`drafter_tp2/`) y utilidades de host. Cada una de las 64 capas del transformer se parte por la mitad entre las dos máquinas; dentro de cada Mac, la GPU ejecuta atención, capas DeltaNet, el feed-forward de decodificación y medio borrador, mientras que el Neural Engine se encarga del feed-forward de prefill y de la mitad de la puntuación de un vocabulario de 248.000 filas.

El interés actual es doble: por un lado, demuestra que es viable servir un modelo de 27B con contexto de 96.000 tokens sobre hardware de consumo Apple, con velocidades de prefill de 807-1.166 tok/s y decodificación de 59-92 tok/s según la longitud de contexto; por otro, publica de forma abierta el código, el artículo técnico con cada optimización medida y los comandos exactos de lanzamiento. Se trata explícitamente de un research preview, no de un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y capas DeltaNet (lineales), según la descripción de las 64 capas del paquete; arquitectura base Qwen3.8-27B |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 96.000 tokens (ladder de 8K/16K/24K/32K/48K/64K/80K/96K por slot en batching continuo) |
| Tipos de cuantizacion | Pesos cuantizados (tag `quantized`); KV cache en INT8; kernel de borrador en INT8; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario de ANEMLL Forge (`rank0/`, `rank1/`, `drafter_tp2/`, `host/`); no requiere exportación a Core AI `.aimodel` |
| Tamano del repositorio | 22,3 GB |
| Paralelismo | Tensor parallel TP2 (2 nodos), 64 capas divididas al 50 % |
| Interconexión | RDMA sobre Thunderbolt 4 (fork `Anemll/tb4-rdma-enabler`) |
| Batching | Continuo, `max_batch=4` agentes concurrentes |
| Pool KV | 229.376 tokens INT8 compartido y dinámico |

## Arquitectura y entrenamiento

El modelo es una compilación de inferencia, no un entrenamiento nuevo: parte de los pesos de Qwen3.8-27B y del adaptador `harness-hub/Qwen3.8-27B-super-adapter`, fusionados (`base_model_relation: merge`). La arquitectura subyacente es un transformer de 64 capas que combina capas de atención con capas DeltaNet (atención lineal con estado recurrente), lo que explica que el paquete se refiera por separado a "attention and DeltaNet layers". No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen3.8-27B, no a este paquete.

La innovación técnica está en la pila de ejecución. Cada capa se divide en dos mitades que se intercambian dos veces por capa a través de RDMA; durante decodificación cada intercambio mueve 80 KiB en cada dirección con una latencia de 19-23 µs. La GPU asume atención, DeltaNet, el feed-forward de decodificación y medio borrador especulativo, mientras que el Neural Engine ejecuta el feed-forward de prefill y la mitad del scoring del vocabulario de 248.000 filas. La decodificación especulativa usa verificación en árbol (`tree-verification`, `dflash2`) con un borrador partido de forma equilibrada 8.704/8.704 entre las dos máquinas. Un proceso auxiliar en cada Mac gestiona toda la red. El paquete incluye además un pool KV INT8 dinámico de 229.376 tokens para batching continuo de hasta cuatro agentes.

## Capacidades

- Generación de texto y razonamiento de un modelo de 27B, con modo de razonamiento activable y desactivable (`thinking on` / `thinking off`), medido por separado en los benchmarks del autor.
- Generación de código: las pruebas de referencia incluyen HumanEval 1 y sesiones reales de agente de programación (tareas de escritura de ficheros, escenas de vóxeles).
- Contexto largo de hasta 96.000 tokens, con prefill medido a 8K, 32K, 64K y 96K.
- Decodificación especulativa con verificación en árbol y modelo borrador dedicado.
- Batching continuo de hasta 4 agentes concurrentes compartiendo un pool KV INT8 de 229.376 tokens.
- Soporte de agentes multi-paso mediante las herramientas Pi bajo `examples/pi/` y el adaptador de harness (`harness-adapter`).
- Ejecución distribuida en dos nodos con paralelismo tensorial y comunicación RDMA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.

## Casos de uso

- Servir un modelo de 27B en un despacho o laboratorio con dos Macs M6: el paquete permite levantar un endpoint de generación de texto con contexto de 96K sin GPU dedicada, usando Thunderbolt 4 como interconexión y el Neural Engine para el prefill.
- Agente de programación interactivo: las sesiones Pi medidas (53,2 tok/s en tarea de escena de vóxeles, 86,0 tok/s en escritura de ficheros, prefill de 5,9K a ~1.064 tok/s) lo hacen adecuado para asistentes de código que editan ficheros y razonan sobre repositorios medianos.
- Análisis de documentos largos: con 96K de contexto y prefill de 807 tok/s en dos Macs, se pueden procesar contratos, informes o expedientes completos en una sola pasada sin trocear.
- Evaluación de investigación en inferencia sobre Apple Silicon: el paquete y el artículo permiten reproducir cada optimización (split de capas, kernel INT8 del borrador, reparto 8.704/8.704) con checksums y comandos exactos.
- Prototipado de sistemas multiagente: el batching continuo `C=1..4` con pool KV compartido permite ejecutar hasta cuatro agentes concurrentes sobre el mismo modelo, útil para orquestadores y pipelines de herramientas.
- Docencia y formación técnica: el stack completo (RDMA sobre Thunderbolt, paralelismo tensorial, decodificación especulativa) sirve como caso de estudio reproducible de optimización de inferencia en hardware no convencional.
- Generación de código en pipelines internos con verificación: la combinación de HumanEval 1 a 117,6 tok/s en 8K y la verificación en árbol permite integrar el modelo en flujos de generación y validación de parches.

## Benchmarks y rendimiento

Datos publicados por el autor (referencia del 27 de noviembre de 2026, comparando un M6 frente a dos M6 con el mismo borrador y prompts):

| Prueba | Un M6 | Dos Macs | Aceleración |
|---|---:|---:|---:|
| Prefill 8K (7.562 tokens) | 575 tok/s | 1.166 tok/s | 2,03x |
| Prefill 32K (32.138 tokens) | 513 tok/s | 1.027 tok/s | 2,00x |
| Prefill 64K (64.906 tokens) | 429 tok/s | 880 tok/s | 2,05x |
| Prefill 96K (97.674 tokens) | 354 tok/s | 807 tok/s | 2,28x |
| Decode 2K, thinking off (9 tareas) | 42,44 tok/s | 76,75 tok/s | 1,81x |
| Decode 8K, thinking off | 45,06 tok/s | 81,91 tok/s | 1,82x |
| Decode 32K, thinking off | 43,83 tok/s | 79,59 tok/s | 1,82x |
| Decode 64K, thinking off | 34,85 tok/s | 76,93 tok/s | 2,21x |
| Decode 96K, thinking off | 35,18 tok/s | 59,36 tok/s | 1,69x |
| Decode 2K, thinking on (3 tareas) | 41,10 tok/s | 75,01 tok/s | 1,83x |
| Decode 8K, thinking on | 36,37 tok/s | 65,16 tok/s | 1,79x |
| Decode 32K, thinking on | 31,38 tok/s | 69,07 tok/s | 2,20x |

Notas del autor: una tarea de 96K se detuvo tras 30 tokens en un Mac, lo que sesga la media ponderada; por tarea, las dos Macs ganan entre 1,72x y 2,13x (media geométrica 1,96x). En A/B sobre esta misma compilación, el paso del borrador bajó de 8,2 a 7,8 ms y la decodificación ponderada subió de 90,66 a 91,58 tok/s con salidas idénticas (checksum `825f064856827aba`). En sesiones Pi en vivo: 53,2 tok/s en decodificación de escena de vóxeles, 86,0 tok/s en escritura de ficheros, ~1.064 tok/s de prefill en un prompt de sistema frío de 5,9K y ~40 tok/s en razonamiento muestreado. La tarea más rápida registrada es HumanEval 1 en 8K: 117,6 tok/s en dos Macs frente a 55,8 en uno. No se publican resultados de MMLU, GSM8K ni otros benchmarks de calidad del modelo.

## Requisitos de hardware

- Dos Apple Mac con chip M6 (probado en un par con 32 GB en el host y 24 GB en la segunda máquina), macOS 27.3 (build 26C5047e).
- Un cable Thunderbolt 4 entre ambas máquinas; RDMA sobre Thunderbolt solo está soportado oficialmente por Apple en Macs con Thunderbolt 5, por lo que aquí se usa el fork `tb4-rdma-enabler`, que instala extensiones de kernel y debilita la seguridad del sistema.
- Repositorio de 22,3 GB, repartido entre `rank0/`, `rank1/`, `drafter_tp2/` y `host/`.
- Decodificación especulativa con borrador INT8: el kernel del borrador requiere GPU Apple; el prefill usa el Neural Engine.
- Pool KV INT8 de 229.376 tokens para batching continuo, con ladder de 8K a 96K por slot.
- Despliegue mediante el stack ANEMLL Forge (ramas `RDMA-tp2` y `continous-batching`), con `start_tp2_batch.sh` para el modo batch; no requiere exportación a Core AI `.aimodel`.
- No cabe en una sola GPU de consumo tipo RTX 4090: está diseñado para el par de Macs descrito. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks; el intercambio RDMA por capa cuesta 19-23 µs y 80 KiB por dirección durante decodificación. La actividad de escritorio en el host cuesta aproximadamente un 5 % de rendimiento en A/B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANEMLL Forge Qwen3.8-27B C1 (este) | 27B | 96K | Apache 2.0 | Pesos en HF, código en GitHub | Compilación TP2 para dos Mac M6; research preview |
| Qwen3.8-27B (base) | 27B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo original de Qwen; sirve de referencia de calidad |
| Build single-node GPU+ANE del mismo C1 | 27B | 96K | Apache 2.0 | Misma pila ANEMLL Forge | Base de comparación del autor: 575 tok/s prefill en 8K y 42,44 tok/s decode en 2K |
| Alternativas de 27B en GPU dedicada | ~27B | variable | variable | vLLM/llama.cpp/TGI | No disponibles en la información proporcionada; no se aportan datos comparables |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un research preview explícito: el autor lo etiqueta como "research work, not a release", sin garantías de estabilidad ni soporte.
- Hardware muy restringido: solo se ha probado en el par exacto de Macs que lo produjo (32 GB + 24 GB, M6, macOS 27.3). No hay validación en otras configuraciones.
- El RDMA sobre Thunderbolt 4 requiere un fork que instala extensiones de kernel y debilita la seguridad del sistema; Apple solo soporta oficialmente RDMA sobre Thunderbolt 5.
- El razonamiento muestreado ronda los 40 tok/s porque el borrador acepta solo ~3 tokens por verificación; es la principal brecha pendiente según el autor.
- Una tarea de 96K se truncó a 30 tokens en una de las máquinas, lo que indica posibles inestabilidades en contextos muy largos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; deben evaluarse empíricamente antes de cualquier uso en producción.
- No se documenta soporte explícito de tool calling ni function calling, aunque el paquete incluye un adaptador de harness y herramientas de agente.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B y del adaptador harness-hub deben verificarse por separado.
- El rendimiento se degrada con actividad de escritorio en el host (~5 %) y depende de la temperatura y del modo de razonamiento.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el despliegue está atado a la pila ANEMLL Forge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-TP2-C1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Repositorio ANEMLL Forge (rama RDMA-tp2): https://github.com/Anemll/anemll-forge/tree/RDMA-tp2
- Repositorio ANEMLL Forge (rama continous-batching): https://github.com/Anemll/anemll-forge/tree/continous-batching
- Script de lanzamiento batch: https://github.com/Anemll/anemll-forge/blob/continous-batching/research/v8_prefill/pipe/tp2/start_tp2_batch.sh
- Herramientas Pi multiagente: https://github.com/Anemll/anemll-forge/tree/continous-batching/examples/pi
- Artículo técnico Two-Mac TP2: https://github.com/Anemll/anemll-forge/blob/RDMA-tp2/docs/papers/tp2-two-mac/paper.md
- Fork RDMA sobre Thunderbolt 4: https://github.com/Anemll/tb4-rdma-enabler
- Proyecto original tb4-rdma-enabler: https://github.com/zhaofengli/tb4-rdma-enabler
