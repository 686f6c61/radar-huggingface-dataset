# fylume/yaob-next-n10k-c4b

## Resumen

Yaob Next N10K-C4B 0.2.0 es un repositorio de emparejamiento (pairing) publicado por fylume que no contiene pesos ni datos: únicamente registra qué red de nodos y qué núcleo cognitivo componen el sistema Yaob N10K-C4B y cómo se ejecutaron juntos. El identificador "N10K" designa la red (10.167 nodos, de los cuales 10.007 en uso y 160 canarios de diagnóstico inventados) y "C4B" el núcleo de 4.000 millones de parámetros. La red y el núcleo son independientes y cualquiera de los dos puede sustituirse sin tocar el otro.

El sistema combina una red de conocimiento en SQLite con 105.888 relaciones distribuidas en 19 MPN, un router entrenado por fylume de 3,14 millones de parámetros, el modelo Qwen3.5-4B de Alibaba Cloud cuantizado a Q8_0 como núcleo y el encoder Qwen3-Embedding-0.6B congelado. fylume no entrenó ningún modelo de lenguaje para este emparejamiento: el único componente aprendido propio es el router. El repositorio está marcado como superseded por una versión completa posterior (Yaob N10K-C4B) y se mantiene para que las referencias existentes sigan funcionando.

Su relevancia radica en el enfoque: un sistema de recuperación aumentada sobre grafo de conocimiento con citas explícitas de nodos, empaquetado en un único artefacto `.mpn` ejecutable con MPN Studio y expuesto mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido: red de conocimiento en grafo (SQLite, 19 MPN) + router de 3,14 M de parámetros + núcleo LLM Qwen3.5-4B + encoder Qwen3-Embedding-0.6B |
| Parametros totales | Núcleo de 4.000 millones (Qwen3.5-4B); router de 3.140.787 parámetros; este repositorio no contiene pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Núcleo en Q8_0 (GGUF); proyector multimodal en F16; encoder en F16 |
| Idiomas soportados | Solo inglés (según pruebas del autor; otros idiomas no probados) |
| Licencia | Compuesta: red CC BY-SA 4.0 (hechos de Wikidata CC0), núcleo y encoder Apache-2.0, pesos del router bajo Fylume Source-Available Terms 1.0, licencia global "composite-see-components" |
| Formato de pesos | Artefacto `.mpn` (6.635.995.615 bytes); componentes en GGUF y SQLite |

## Arquitectura y entrenamiento

El sistema no es un transformer monolítico, sino un ensamblaje de cuatro piezas. La red (`fylume/yaob-next-n10k` 0.2.0) es un grafo en SQLite de 110.870.528 bytes con 10.167 nodos y 105.888 relaciones en 19 MPN, revisión 40. El router, único componente entrenado por fylume, tiene 3.140.787 parámetros, se entrenó con el encoder Qwen3-Embedding-0.6B fijado y solo funciona con ese encoder. El núcleo es Qwen3.5-4B de Alibaba Cloud (commit `851bf6e8`), convertido y cuantizado a Q8_0 sin fine-tuning por parte de fylume, acompañado de un proyector multimodal F16 de 672.423.488 bytes. El encoder es Qwen3-Embedding-0.6B convertido y congelado.

El artefacto probado es `Yaob-Next-N10K-C4B-0.2.0.mpn`, cuyos miembros de núcleo, proyector y encoder son idénticos byte a byte a los ficheros fijados. Se construyó el 13 de noviembre de 2026 en una DGX Spark (arm64, NVIDIA GB10) con MPN Studio 0.2.0 mediante `mpn core import`, `mpn network import-yaob`, `mpn model create`, `mpn model build --device cuda`, `mpn model export` y `mpn verify`, que terminó con "All members match their checksums". No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que fylume no entrenó el modelo de lenguaje.

## Capacidades

- Generación de texto y respuesta a preguntas con citas explícitas de nodos de la red (formato `[1]`).
- Recuperación aumentada sobre grafo de conocimiento: el router selecciona nodos relevantes antes de que el núcleo genere la respuesta.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, id de modelo `yaob-next-n10k-c4b`).
- Capacidad multimodal heredada del proyector F16 de Qwen3.5-4B (no probada en la documentación disponible).
- Rechazo de preguntas sobre entidades inventadas (verificado en la prueba Semechka con un pueblo ficticio).
- Cálculos aritméticos dentro de conversaciones multi-turno (verificado en la prueba Semechka).
- Sustituibilidad del núcleo: se probó con Qwen3-4B-Instruct-2507 Q8_0 en un servidor llama.cpp separado manteniendo la misma red (`net_hash` idéntico).
- No hay soporte multilingüe verificado: solo se probó inglés.

## Casos de uso

- Asistente de preguntas factuales con trazabilidad: el sistema cita el nodo concreto de la red que respalda cada afirmación, lo que permite auditar la respuesta. Adecuado para dominios donde la procedencia de cada dato es requisito, como documentación técnica interna o bases de conocimiento corporativas.
- Atención al cliente con base de conocimiento controlada: la red actúa como fuente de verdad y el núcleo redacta la respuesta. El rechazo verificado ante entidades inexistentes reduce el riesgo de inventar información fuera del grafo.
- Integración en aplicaciones existentes mediante API compatible con OpenAI: basta apuntar el cliente al puerto 8861 con el id `yaob-next-n10k-c4b`, sin reescribir el código de integración.
- Despliegue en hardware de consumo: con 7.365 MiB de pico de memoria GPU en CUDA cabe en tarjetas de 8 GB, lo que permite ejecutar el sistema completo en un equipo de escritorio o en una DGX Spark.
- Prototipado de sistemas de agentes con conocimiento estructurado: la separación entre red y núcleo permite cambiar el modelo de lenguaje (se probó con Qwen3-4B-Instruct-2507) sin reconstruir el grafo, útil para comparar núcleos sobre el mismo conocimiento.
- Evaluación de arquitecturas de recuperación sobre grafo: el autor publica métricas comparativas entre núcleo solo (43 %), recuperación plana (84 %), Yaob 0.1.0 (89 %) y el emparejamiento completo (97 %) sobre 236 tareas, lo que sirve como referencia para investigar técnicas de RAG estructurado.
- Servicio de chat con memoria de conversación: la prueba Semechka verificó cinco turnos con citas, seguimiento, cálculo y reinicio del servicio.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Suite de 236 tareas retenidas (seed 20261111), Yaob N10K-C4B 0.2.0 | 228 correctas (97 %, intervalo Wilson 95 %: 94-98) | RTX 4060 Ti; backend Python propio y llama.cpp b12318 |
| Misma suite, release 0.2.1 | 228 de 236 | DGX Spark |
| Misma suite, núcleo solo | 102 (43 %) | Qwen3.5-4B sin red |
| Misma suite, recuperación plana | 198 (84 %) | — |
| Misma suite, Yaob 0.1.0 | 211 (89 %) | Versión anterior |
| Latencia CUDA (DGX Spark) | 10,6 s hasta listo; 14,4-14,8 tokens/s | Pico GPU 7.365 MiB; pico de proceso 3,1 GB |
| Latencia CPU (DGX Spark) | 8,1 s hasta listo; 2,4-2,5 tokens/s | — |

Advertencia del propio autor: la suite la escribió el mismo equipo, es pequeña y el bucle final se fijó tras leer los fallos de la primera ejecución, por lo que no es completamente ciega. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7.365 MiB de pico medidos en CUDA con el artefacto `.mpn` completo.
- GPU recomendadas: DGX Spark (NVIDIA GB10) para la build y las pruebas de ejecución; RTX 4060 Ti para la suite de calidad; cualquier GPU con al menos 8 GB de VRAM debería bastar según el pico medido.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (verificado en RTX 4060 Ti).
- Opciones de despliegue: MPN Studio (`mpn-studio mpn verify` y `mpn-studio mpn run --device auto|cuda|cpu --port 8861`); el backend de la release usa llama.cpp b12318. No se probaron Vulkan, CPU x86 mediante `mpn run`, ni Windows o macOS (no existen paquetes).
- Latencia y throughput: 14,4-14,8 tokens/s en CUDA y 2,4-2,5 tokens/s en CPU sobre DGX Spark; arranque en 10,6 s (CUDA) y 8,1 s (CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en suite propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaob N10K-C4B 0.2.0 | Núcleo 4B + router 3,14 M + red de 10.167 nodos | No disponible | 228/236 (97 %) | Compuesta (Apache-2.0, CC BY-SA 4.0, Source-Available) | Repositorio de emparejamiento; artefacto en GitHub release v0.2.0 |
| Yaob N10K-C4B con Qwen3-4B-Instruct-2507 | Núcleo 4B alternativo + misma red | No disponible | No disponible | Apache-2.0 (núcleo) | Probado con llama.cpp separado |
| Yaob 0.1.0 | No disponible | No disponible | 211/236 (89 %) | No disponible | Versión anterior |
| Qwen3.5-4B solo (sin red) | 4B | No disponible | 102/236 (43 %) | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema Yaob en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni datos: es solo un manifiesto de emparejamiento. Para uso real hay que acudir a la versión superseded `fylume/yaob-n10k-c4b`.
- Licencia compuesta con términos source-available para los pesos del router (Fylume Source-Available Terms 1.0): revisar antes de cualquier uso comercial.
- Solo se probó inglés; no hay verificación de otros idiomas.
- La suite de evaluación de 236 tareas fue escrita por el mismo equipo, es pequeña y no es completamente ciega, por lo que el 97 % debe tomarse con cautela.
- No probado: el `.mpn` descargado desde GitHub en una segunda máquina, Vulkan, CPU x86 mediante `mpn run`, ni Windows o macOS (no existen paquetes).
- Riesgo de alucinación del núcleo subyacente (Qwen3.5-4B) fuera del grafo; el sistema mitiga con citas y rechazo de entidades inexistentes, pero no elimina el riesgo.
- La red depende de hechos de Wikidata (CC0) y puede contener sesgos o lagunas de esa fuente.
- El router solo funciona con el encoder Qwen3-Embedding-0.6B fijado; cambiarlo exige reentrenar el router.
- Longitud de contexto no documentada: no se puede planificar para conversaciones largas sin medirla.
- El repositorio está marcado como superseded y no recibe mantenimiento activo más allá de conservar referencias.

## Enlaces

- Repositorio de emparejamiento: https://huggingface.co/fylume/yaob-next-n10k-c4b
- Versión completa superseded: https://huggingface.co/fylume/yaob-n10k-c4b
- Red: https://huggingface.co/fylume/yaob-next-n10k
- Núcleo cuantizado: https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Encoder: https://huggingface.co/fylume/qwen3-embedding-0.6b-f16-gguf
- Modelo original del núcleo: https://huggingface.co/Qwen/Qwen3.5-4B
- Release del artefacto `.mpn`: GitHub `sarja-technologies/yaob`, release `v0.2.0`
