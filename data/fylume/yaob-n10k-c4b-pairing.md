# fylume/yaob-n10k-c4b-pairing

## Resumen

`fylume/yaob-n10k-c4b-pairing` es un repositorio de manifiesto, no un modelo con pesos. Registra el emparejamiento exacto entre la red de nodos Yaob N10K (10.167 nodos, 10.007 en uso y 160 canarios de diagnóstico) y un núcleo cognitivo C4B de 4.000 millones de parámetros, junto con el codificador y el router que los conectan. El autor, Fylume, no ha entrenado ningún modelo de lenguaje para este emparejamiento: el único componente aprendido propio es un router de 3.140.787 parámetros.

El núcleo es Qwen3.5-4B de Alibaba Cloud, convertido a GGUF y cuantizado en Q8_0 (4,61 GB) con un proyector multimodal F16 (0,67 GB); el codificador es Qwen3-Embedding-0.6B en F16 (1,20 GB). La red contiene 105.888 relaciones distribuidas en 19 MPN y se distribuye como base SQLite de 110.870.528 bytes. El identificador "N10K-C4B" es, por tanto, una etiqueta de pairing: la red y el núcleo son independientes y sustituibles por separado.

El repositorio está marcado como superseded: el modelo completo y listo para usar es `fylume/yaob-n10k-c4b`. Este espacio se conserva únicamente para que las referencias existentes sigan resolviendo. Es relevante como ejemplo de arquitectura de recuperación aumentada sobre grafo con enrutado aprendido, no como un LLM nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emparejamiento de red de nodos (grafo, 10.167 nodos) + núcleo LLM Qwen3.5-4B + codificador de embeddings Qwen3-Embedding-0.6B + router MLP de 3.140.787 parámetros |
| Parametros totales | Núcleo C4B: 4.000 millones (4B); router: 3.140.787; codificador: 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Núcleo en Q8_0 (GGUF); proyector multimodal en F16; codificador en F16 |
| Idiomas soportados | Inglés únicamente (el autor indica que no se ha probado nada más) |
| Licencia | Compuesta: red CC BY-SA 4.0 (hechos de Wikidata CC0); núcleo y codificador Apache-2.0; pesos del router bajo Fylume Source-Available Terms 1.0 |
| Formato de pesos | GGUF para núcleo, proyector y codificador; SQLite para la red; `.mpn` como artefacto empaquetado (6.635.995.615 bytes) |

## Arquitectura y entrenamiento

El sistema no es un transformer monolítico, sino un pipeline de tres piezas más un router. La red Yaob N10K es un grafo de 10.167 nodos (revisión 40) con 105.888 relaciones agrupadas en 19 MPN, almacenado en SQLite. El codificador Qwen3-Embedding-0.6B, congelado, transforma la consulta en un vector que el router de 3,1 millones de parámetros usa para seleccionar nodos relevantes; esos nodos se inyectan como contexto en el núcleo Qwen3.5-4B, que genera la respuesta y cita los nodos empleados con marcadores numéricos.

Fylume no entrenó el LLM: Qwen3.5-4B se tomó de `Qwen/Qwen3.5-4B` (commit `851bf6e8`), se convirtió y cuantizó. El router se entrenó específicamente para esta red y solo funciona con el codificador Qwen3-Embedding-0.6B fijado. El artefacto `.mpn` empaqueta núcleo, proyector, codificador, red y router con verificación de checksums por miembro. El proceso de construcción y ejecución se documenta con `mpn core import`, `mpn network import-yaob`, `mpn model create`, `mpn model build --device cuda`, `mpn model export` y `mpn verify`.

## Capacidades

- Generación de texto en inglés con citas de nodos de la red (`[1]`, etc.) en las respuestas.
- Recuperación aumentada sobre grafo: respuesta a preguntas factuales apoyada en los 10.167 nodos y 105.888 relaciones.
- Capacidad multimodal heredada del proyector F16 de Qwen3.5-4B (no verificada en las pruebas publicadas).
- Cálculo aritmético básico y seguimiento de conversaciones multi-turno (comprobado en una prueba de cinco turnos).
- Rechazo de premisas falsas: en la prueba Semechka declinó responder sobre un municipio inventado.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, id de modelo `yaob-next-n10k-c4b`).
- Sustituibilidad del núcleo: se probó con Qwen3-4B-Instruct-2507 Q8_0 en un servidor llama.cpp independiente manteniendo la misma red (`net_hash 84afc1852c9d7ae3`).
- No se documenta soporte de tool calling, agentes multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- Preguntas factuales con trazabilidad: el modelo cita los nodos de la red que sustentan cada afirmación, lo que permite auditar la fuente de una respuesta en dominios donde la atribución es obligatoria.
- Asistentes de dominio cerrado sobre grafos de conocimiento propios: sustituyendo la red SQLite por un grafo interno se obtiene un asistente que responde solo con el conocimiento cargado y cita las entidades consultadas.
- Verificación de hechos en pipelines editoriales: el rechazo comprobado de premisas falsas (municipio inventado) lo hace apto como primera pasada de comprobación antes de revisión humana.
- Despliegue en hardware de gama media: con 7.365 MiB de VRAM pico en CUDA y 3,1 GB de memoria de proceso, cabe en una RTX 4060 Ti o similar para prototipos y entornos de desarrollo.
- Chat multi-turno con memoria de conversación: la prueba de cinco turnos con seguimiento, cálculo y reinicio valida su uso en interfaces conversacionales sencillas.
- Sustitución de núcleo sin reindexar: al mantener la red y cambiar el LLM (verificado con Qwen3-4B-Instruct-2507), sirve para comparar núcleos sobre el mismo grafo en tareas de evaluación interna.
- Evaluación de arquitecturas de enrutado: el router de 3,1 millones de parámetros sobre embeddings de 0,6B es un caso de estudio reproducible para investigar selección de contexto basada en grafo.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Suite de 236 tareas retenidas (seed 20261111), paquete de release | 228 correctas (97 %, intervalo Wilson 95 %: 94–98) | RTX 4060 Ti; backend Python propio + llama.cpp b12318 |
| Misma suite, release 0.2.1 | 228 de 236 | DGX Spark |
| Núcleo solo (sin red) | 102 de 236 (43 %) | Línea base |
| Recuperación simple (plain retrieval) | 198 de 236 (84 %) | Línea base |
| Yaob 0.1.0 | 211 de 236 (89 %) | Versión anterior |
| Latencia CUDA (DGX Spark, GB10) | 10,6 s hasta listo; 14,4–14,8 tokens/s | `mpn run`, pico 7.365 MiB GPU |
| Latencia CPU (DGX Spark) | 8,1 s hasta listo; 2,4–2,5 tokens/s | `mpn run --device cpu` |

Advertencia del propio autor: la suite es pequeña, fue escrita por el mismo equipo y el bucle final se fijó tras leer los fallos de la primera ejecución, por lo que no es completamente ciega.

## Requisitos de hardware

- VRAM estimada: 7.365 MiB pico en GPU con el artefacto `.mpn` completo (núcleo Q8_0 de 4,61 GB, proyector F16 de 0,67 GB y codificador F16 de 1,20 GB).
- Memoria de proceso: 3,1 GB pico en la ejecución CUDA medida.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) para la medición publicada; RTX 4060 Ti para la suite de calidad. Cualquier GPU con al menos 8 GB de VRAM debería poder ejecutar el núcleo Q8_0, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, con el núcleo en Q8_0; no hay datos de cuantizaciones más agresivas (Q4, Q5) para este emparejamiento.
- Despliegue: MPN Studio (`mpn-studio mpn run ... --device auto|cuda|cpu --port 8861`) con endpoint compatible OpenAI; el núcleo puede servirse por separado con llama.cpp (probado con b12318).
- Throughput: 14,4–14,8 tokens/s en CUDA sobre GB10; 2,4–2,5 tokens/s en CPU.
- No probado: Vulkan, CPU x86 mediante `mpn run`, Windows y macOS (no existen paquetes).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaob N10K-C4B 0.2.0 (este pairing) | 4B (núcleo) + router 3,1M | No disponible | LLM + grafo de 10.167 nodos con enrutado | Compuesta (CC BY-SA 4.0 + Apache-2.0 + términos propios del router) | Repositorio de manifiesto; artefacto `.mpn` en GitHub release v0.2.0 |
| Qwen3.5-4B (núcleo base) | 4B | No disponible | Transformer multimodal | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |
| Qwen3-Embedding-0.6B (codificador) | 0,6B | No disponible | Modelo de embeddings | Apache-2.0 | Hugging Face (`Qwen/Qwen3-Embedding-0.6B`) |
| Qwen3-4B-Instruct-2507 Q8_0 (núcleo alternativo probado) | 4B | No disponible | Transformer instruct | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros sistemas de RAG sobre grafo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni datos: es solo un manifiesto de emparejamiento. El artefacto ejecutable está en la release de GitHub de `sarja-technologies/yaob`.
- Estado superseded: el modelo completo y recomendado es `fylume/yaob-n10k-c4b`; este espacio se mantiene por compatibilidad de referencias.
- Solo inglés: el autor declara explícitamente que no se ha probado ningún otro idioma.
- Licencia compuesta con tres regímenes distintos (CC BY-SA 4.0 para la red, Apache-2.0 para núcleo y codificador, Fylume Source-Available Terms 1.0 para los pesos del router): el uso comercial requiere revisar los términos del router, que no son de código abierto.
- El router solo funciona con el codificador Qwen3-Embedding-0.6B fijado; cambiarlo invalida el enrutado.
- La evaluación de calidad (97 %) procede de una suite de 236 tareas escrita por el mismo equipo y no completamente ciega; no debe extrapolarse a dominios externos.
- Riesgo de alucinación en preguntas fuera de la cobertura de la red: la red contiene 160 canarios de diagnóstico, pero no hay medición publicada de tasa de alucinación en dominios abiertos.
- No se ha probado el `.mpn` descargado desde GitHub en una segunda máquina (solo verificado por hash y `mpn verify`).
- No hay paquetes para Windows ni macOS, ni pruebas en Vulkan o CPU x86 mediante `mpn run`.
- El contexto máximo del núcleo no está documentado en la información disponible.

## Enlaces

- Repositorio del pairing: https://huggingface.co/fylume/yaob-n10k-c4b-pairing
- Modelo completo recomendado: https://huggingface.co/fylume/yaob-n10k-c4b
- Red N10K: https://huggingface.co/fylume/yaob-next-n10k
- Núcleo Qwen3.5-4B Q8_0 GGUF: https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Codificador Qwen3-Embedding-0.6B F16 GGUF: https://huggingface.co/fylume/qwen3-embedding-0.6b-f16-gguf
- Núcleo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Release del artefacto `.mpn`: https://github.com/sarja-technologies/yaob (release v0.2.0)
