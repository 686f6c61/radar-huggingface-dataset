# Issei-s2k/Inkling-2-Mini-KLRouter-4GB

## Resumen

Inkling-2-Mini-KLRouter-4GB es una derivación cuantizada en GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con 26.070.390.272 parámetros totales (26,4B según la model card), publicado por el usuario Issei-s2k bajo licencia Apache-2.0. El autor aplica una técnica propia de concentración de routers MoE mediante autodestilación KL (denominada KLRouter), que modifica únicamente el 0,027% de los parámetros (los 24 routers MoE) manteniendo bit-exactos los 3.072 expertos y los pesos densos, con un sobrecoste de tamaño de +0,0 MB.

El objetivo declarado es ejecutar el modelo en equipos con 4 GB de VRAM (por ejemplo, portátiles con RTX 500 Ada de 4 GB) manteniendo una ventana de contexto de 64K y un consumo de RAM física de aproximadamente 9,75 GB. Para ello combina el GGUF principal `UD-Q2_K_XL` (9,14 GB) con un drafter especulativo de bloques de 3 capas llamado DSpark, cuantizado quirúrgicamente a Q4_0 (271,3 MB), que reduce el uso de VRAM en 130,9 MB respecto a la versión Q8_0.

La relevancia actual radica en que demuestra una vía práctica de inferencia local de un MoE de 26B en hardware de gama baja mediante tres palancas combinadas: cuantización agresiva (Q2_K_XL), optimización de la distribución de activaciones en los routers y decodificación especulativa con un drafter reducido. No obstante, la información disponible proviene casi exclusivamente de la model card del autor, sin resultados independientes verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con routers por capa (looped MoE según tags; 24 capas MoE y 3.072 expertos según la model card) |
| Parametros totales | 26.070.390.272 (26,4B según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (65.536 tokens, configurado en los benchmarks del autor) |
| Tipos de cuantizacion | GGUF `UD-Q2_K_XL` (principal); drafter DSpark en `Q4_0` con cabeza Markov en `BF16` y capas de fusión/norm en `F32`; KV cache en `fp8` con política híbrida y re-cuantización de atención `q5_k` |
| Idiomas soportados | Japonés e inglés (según la model card y los benchmarks); no se detalla la cobertura completa |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con 24 capas MoE y 3.072 expertos, etiquetado como "looped MoE" en los tags del repositorio. Sobre ese base, esta derivación no reentrena el modelo completo: aplica una autodestilación KL centrada en los routers MoE (denominada KLRouter) que concentra la selección de expertos en función de la caché, con una pérdida de concentración de caché. Según el autor, solo se modifican los 24 routers (0,027% de los parámetros) y el resto de pesos queda bit-exacto. El parche universal en FP32 (`phase55a_kl_balanced_delta.npz`, 25,46 MB) puede aplicarse a GGUF oficiales o derivados compatibles mediante un script del repositorio de GitHub.

El segundo componente técnico es la decodificación especulativa con DSpark, un drafter de bloques de 3 capas. La versión v1.1 cuantiza quirúrgicamente 27 proyecciones de `Q8_0` a `Q4_0` (−130,9 MB de VRAM) preservando la cabeza Markov en `BF16` y las capas de fusión y normalización en `F32`. El autor reporta tasas de aceptación del drafter entre el 70,7% y el 95,1% según la carga de trabajo. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; la model card solo menciona que la autodestilación se realizó sobre el corpus público `llm-jp/llm-jp-4.1-thinking-sft-data`.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con modo de razonamiento (etiquetas think) según los benchmarks del autor.
- Razonamiento de varios pasos y respuestas con traza de pensamiento (los benchmarks distinguen tok/s de "think" y de "ans").
- Soporte de tool calling y function calling: la model card reporta 5/5 en la prueba "Hard Tool" de su quality gate de 25 tareas.
- Recuperación aumentada (RAG): 5/5 en "Hard RAG", con integración documentada con un servidor de memoria en NPU Intel.
- Generación de código: 4/5 en "Hard Coding" en el quality gate del autor.
- Procesamiento de contexto largo: pruebas needle-in-a-haystack a 19,5K y 39,3K tokens con 80,5% y 82,6% de acierto respectivamente (según el autor).
- Compresión de contexto (Hermes): 80,0% de acierto en preservación de hechos con 97% de retención global.
- Decodificación especulativa integrada mediante el drafter DSpark (`--draft-model`).
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente conversacional local en japonés e inglés: el modelo mantiene conversaciones multi-turno con 64K de contexto en un portátil de 4 GB de VRAM, con 27,8 tok/s en modo sin pérdida y hasta 48,7 tok/s en modo turbo según los benchmarks del autor.
- Atención al cliente con RAG sobre documentación interna: el servidor de memoria en NPU Intel reporta 24,2 tok/s en extremo a extremo con 70,7% de aceptación del drafter, adecuado para consultas sobre bases de conocimiento pequeñas en equipos sin GPU dedicada de gama alta.
- Generación de código asistida en IDE: el modelo pasa la prueba de coding 1,5K a 22,0 tok/s (modo sin pérdida) y 27,2 tok/s (turbo), con soporte de tool calling para integrarse en pipelines de edición de código.
- Análisis de documentos largos (hasta 39,3K tokens): útil para resumir o extraer información de contratos, informes o artículos sin salir del equipo local, con 82,6% de acierto en needle a 19,5K y 17,8 tok/s a 39,3K.
- Compresión de historiales de conversación: la prueba Hermes de compresión de contexto reporta 97% de preservación de hechos, aplicable a sistemas que necesitan resumir diálogos largos antes de reenviarlos a otro modelo.
- Agentes multi-paso con herramientas: el 5/5 en Hard Tool y el 0% de fugas de `<|end_message|>` lo hacen apto para flujos de agente con llamadas a funciones encadenadas en entornos con recursos limitados.
- Prototipado e investigación en local: útil para desarrolladores que quieren evaluar técnicas de concentración de routers MoE y decodificación especulativa sin acceso a GPUs de datacenter, gracias al parche de routers reutilizable en otros GGUF derivados.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card, medidos en un portátil con RTX 500 Ada de 4 GB de VRAM, 32 GB de RAM en un solo canal y 64K de contexto, con el runtime `4gbVramStrata v0.2.0` y `llama-server`. No hay resultados independientes ni comparaciones con modelos externos.

| Carga de trabajo | Base `UD-Q2_K_XL` | KLRouter solo (sin pérdida) | KLRouter + DSpark-Q4_0 (sin pérdida, w=3) | KLRouter + DSpark-Q4_0 (turbo, w=4, ts=4) |
|---|---|---|---|---|
| Chat japonés (en caliente) | 23,1 tok/s | 25,7 tok/s | 27,8 tok/s (86,6% aceptación) | 32,1 / 48,7 tok/s (95,1% aceptación) |
| Coding 1.5K | 19,8 tok/s | 21,2 tok/s | 22,0 tok/s | 27,2 tok/s |
| RAG E2E con NPU Intel | 17,4 tok/s | 21,1 tok/s | 24,2 tok/s (70,7% aceptación) | 27,9 tok/s |
| Needle 19,5K | 16,2 tok/s | 19,5 tok/s | 25,3 tok/s (80,5% aceptación) | 29,5 tok/s (+82%, 82,6% aceptación) |
| Needle 39,3K | 14,2 tok/s | 17,8 tok/s (+25,4%) | no disponible | no disponible |
| Compresión Hermes | 18,5 tok/s | 22,8 tok/s | 24,2 tok/s (80,0% aceptación) | 31,1 tok/s (+68%, 76,3% aceptación) |

Quality gate de 25 tareas (llama-server): Hard Tool 5/5, Hard RAG 5/5, Hard Coding 4/5, Hard JP 4/5, preservación de hechos en compresión 97%, ejecuciones desbocadas 0, respuestas vacías 0, fugas de `<|end_message|>` 0.

## Requisitos de hardware

- VRAM: el autor documenta ejecución en 4 GB de VRAM con el GGUF `UD-Q2_K_XL` (9,14 GB) y el drafter `DSpark-Q4_0` (271,3 MB); el drafter Q8_0 original ocupaba 402,3 MB y la versión Q4_0 ahorra 130,9 MB.
- RAM física: aproximadamente 9,75 GB en total (stack completo con Strata y servidor NPU) según las mediciones del autor, con expertos bloqueados en RAM mediante `--lock-experts`.
- GPU recomendadas: el benchmark se realizó en una RTX 500 Ada de 4 GB; no se publican mediciones en A100, H100 ni RTX 4090, aunque por tamaño de pesos y cuantización Q2_K_XL el modelo debería caber en GPUs consumer de 8 GB o más (no verificado en la información disponible).
- Opciones de despliegue: `llama-server` (usado en los benchmarks), runtime `4gbVramStrata v0.2.0`, TUI `inkling-tui.bat` del repositorio de GitHub, y servidor de memoria en NPU Intel para RAG. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: entre 17,4 y 48,7 tok/s según carga y modo (sin pérdida o turbo), en el hardware de referencia del autor.
- Variables de entorno: en Windows con WDDM el autor recomienda fijar `STRATA_FOURGBVRAM_BELL=0`.

## Comparativa con modelos similares

La información disponible no proporciona comparaciones con modelos externos ni benchmarks contra alternativas. Se indica la comparación interna entre variantes del propio modelo, que es lo único documentado:

| Variante | Tamaño | Contexto | Throughput (JP chat) | Licencia |
|---|---|---|---|---|
| `UD-Q2_K_XL` base | 9,14 GB | 64K | 23,1 tok/s | Apache-2.0 (heredada) |
| KLRouter solo | 9,14 GB (+0,0 MB) | 64K | 25,7 tok/s | Apache-2.0 |
| KLRouter + DSpark-Q4_0 (sin pérdida) | 9,14 GB + 271,3 MB | 64K | 27,8 tok/s | Apache-2.0 |
| KLRouter + DSpark-Q4_0 (turbo) | 9,14 GB + 271,3 MB | 64K | 32,1 / 48,7 tok/s | Apache-2.0 |

Comparativa con modelos de la misma categoría (otros MoE de ~26B o GGUF de contexto largo): no disponible.

## Limitaciones y advertencias

- Todos los benchmarks y afirmaciones de calidad provienen del autor del repositorio; no hay evaluación independiente ni replicación publicada.
- El modelo base es de origen japonés y los datos de idioma de la ficha del Hub están vacíos; la cobertura multilingüe fuera de japonés e inglés no está documentada.
- La cuantización Q2_K_XL es agresiva y puede degradar el rendimiento en tareas sensibles a precisión; el autor no publica comparaciones frente a cuantizaciones superiores (Q4, Q8) en el mismo hardware.
- El modo turbo (`ts=4`) reduce la tasa de aceptación del drafter (por ejemplo, de 80,0% a 76,3% en compresión Hermes), lo que implica un compromiso calidad/velocidad no cuantificado en métricas de precisión de la tarea final.
- La licencia Apache-2.0 se hereda del modelo base; el autor indica que la autodestilación se hizo sobre `llm-jp/llm-jp-4.1-thinking-sft-data`, pero no se detallan las condiciones de uso comercial de ese corpus más allá de la licencia del modelo.
- El despliegue está documentado principalmente para Windows con WDDM y el runtime propietario `4gbVramStrata`; la portabilidad a Linux, vLLM u otros motores no está verificada.
- El repositorio tiene 262 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La fecha de creación del repositorio (2026-12-15) y la del modelo base no se detallan; no hay información sobre posibles actualizaciones futuras.
- Riesgo de alucinación: no se han publicado tasas de alucinación medidas; el 97% de preservación de hechos en compresión es la única métrica relacionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Issei-s2k/Inkling-2-Mini-KLRouter-4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF oficial del modelo base (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio de GitHub del autor (código, TUI, builder de DSpark-Q4_0, servidor NPU Intel y benchmarks): https://github.com/IsseiMatsuzoe/inkling2-4gb-kl-router
- Script de aplicación del parche de routers: https://github.com/IsseiMatsuzoe/inkling2-4gb-kl-router/blob/main/src/apply_surgical_patch.py
- Corpus de autodestilación citado: `llm-jp/llm-jp-4.1-thinking-sft-data` (no se proporciona URL directa en la información disponible)
