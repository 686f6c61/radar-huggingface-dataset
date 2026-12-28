# aliasocracy/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-Cobalt-DUO-Flare-GB10-TP2

## Resumen

Muse-Glimmer 1.5 30B NVFP4-MXFP8 QAD Cobalt DUO Flare GB10 TP2 es un núcleo de ejecución ("runtime core") publicado por el usuario aliasocracy en Hugging Face para el modelo multimodal Muse-Glimmer 1.5 30B en su variante cuantizada con QAD (quantization-aware distillation) y afinada para dos nodos NVIDIA DGX Spark con GPU GB10 (`sm_121`). No es un modelo nuevo entrenado desde cero: es un paquete de pesos y grafos optimizados derivados del checkpoint `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` (step-00008353, 211,06 M de tokens, revisión dd33d906), que a su vez procede de `meta-models/Muse-Glimmer-1.5-30B` mediante destilación con conciencia de cuantización con `local-inference-lab/quatrain`.

El objetivo del paquete es exprimir al máximo el hardware GB10 en configuración tensor-parallel 2 (TP=2), combinando MLPs en W4A4 NVFP4, atención y torre de visión en MXFP8, caché KV en FP8 calibrada por capa y decodificación especulativa DFlash-2 de 15 tokens. Además incorpora un sidecar de steering semántico (Cobalt Schema-v2 DUO) que permite ajustar la conducta del modelo en caliente con `core_parameters.steering_scale` entre 0,0 y 1,0 sin recargar pesos.

Su relevancia es fundamentalmente de infraestructura: según la model card, frente al checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (W4A16 en atención) sobre el mismo arnés de dos GB10, este núcleo reporta entre un 33,1 % y un 38,8 % más de velocidad de prefill en frío (2.829–3.353 tok/s), 517,7 tok/s de post-TTFT con C=32 y 4K de contexto, 600,2 tok/s con C=32 y 0K, 57,4 tok/s en C=1 para prosa y 23,3 tok/s en decodificación base sin MTP (el 92,3 % del pico teórico de la LPDDR5x del GB10). La calidad atribuida a la destilación QAD de `el8` es de un -47,3 % de KLD sobre el vocabulario completo y +12,0 puntos en MMMU-Pro (78,0 % frente a 66,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador con atención y torre de visión); 52 capas con MLP NVFP4 y atención MXFP8, más torre de visión de 50 capas MXFP8 |
| Parametros totales | 30B (según el nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), con chunk de prefill de 4.096 tokens; ventana deslizante de 2.048 tokens en 39 capas y 13 capas globales NoPE paginadas |
| Tipos de cuantizacion | W4A4 NVFP4 (MLP), MXFP8 (atención y visión), FP8 e4m3 en KV con `k_scale`/`v_scale` calibrados por capa, embeddings BF16, `lm_head` repesado a MXFP8 en línea (`--online-mxfp8`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (payload en la rama `gb10`, 25,05 GiB; repo completo 26,9 GB) |
| Concurrencia maxima | 32 peticiones (`--max-concurrency 32` en Flare v0.7.10+) |
| Decodificacion especulativa | DFlash-2 de 15 tokens (asistente `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, anchos 1 y 16, `speculative_token_capacity = 64`) |
| Hardware objetivo | 2x NVIDIA DGX Spark (GB10, `sm_121`, 48 SM por nodo), doble raíl ConnectX-7 200GbE con RoCEv2 directo |
| Libreria / runtime | Flare v0.7.10+, Hyperflare |
| Version del nucleo | `gb10-tp2-202612280030` (101 grafos por rango, 3.423 kernels con DFlash-15 y 1.597 sin MTP) |
| Huella y arranque | 25,05 GiB almacenados (12,5 GiB de pesos por rango, 14,4 GiB de GPU fija, 748,2 MiB mapeados en host por rango); arranque en 22,6 s (22,0 s sin MTP) |
| Pool KV en VRAM | 30.179.328 tokens (30,18 M), 94,5 GiB por rango, 3.192 ranuras de snapshot compartidas con DFlash-15 |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer multimodal de 30B con decodificador de 52 capas y torre de visión de 50 capas. La mezcla de precisión es heterogénea: los MLP operan en W4A4 NVFP4, la atención con compuerta y la torre de visión en MXFP8, los embeddings en BF16 y la caché KV en FP8 e4m3 con escalas de clave y valor calibradas por capa mediante ModelOpt. La atención usa un esquema mixto de 39 capas con ventana deslizante de 2.048 tokens y 13 capas globales sin codificación posicional (NoPE) paginadas, lo que permite soportar 1M de contexto sin que el coste de KV crezca linealmente en todas las capas.

El lado de entrenamiento no se describe como un entrenamiento desde cero, sino como una destilación con conciencia de cuantización (QAD) realizada por `original-el8` desde `meta-models/Muse-Glimmer-1.5-30B` con la herramienta `local-inference-lab/quatrain`, alcanzando el paso 83.535 (211,06 M de tokens) y la revisión dd33d906. Encima de ese checkpoint, este repositorio aporta optimizaciones de ejecución: los parches de `local-inference-lab/flashinfer#823` para SM121 (single-M-tile con `evict_first`, `tc_gemv` MXFP8 con `mma_warps=24` y `split_k=4` para vocabulario ancho, prefill BF16 de M medio) y `recipes#785` y `#788` (doble RMSNorm fusionado, `PreparedMLP`, `PreparedIndexedRMSNorm`, verificación dispersa compacta, convolución DFlash-2 particionada en TP2 y aliasado de `VisionScratch`). El sidecar de steering `JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE` (fichero `cobalt-muse-glimmer-lda-v2.safetensors`, sha256 `7c825c077f3b2868`) aplica un `read_basis` oblicuo de Shrinkage-LDA de rango 2 en las capas 14–42 sobre `post_o_proj`, con la propiedad de ser bit-exacto en escala 0,0. El repositorio está firmado con Ed25519 y el payload reside en la rama `gb10`.

## Capacidades

- Generación de texto multimodal: el modelo procesa texto e imágenes gracias a su torre de visión MXFP8 de 50 capas, con concurrencia de imagen configurada a 4 y OCR con TTFT de 222 ms según la model card.
- Razonamiento y generación de código y matemáticas: heredados del modelo base Muse-Glimmer 1.5 30B (no se aportan métricas por tarea más allá de MMMU-Pro).
- Llamada a herramientas y función: la model card menciona "2/2 parallel tools", es decir, dos herramientas en paralelo con dos de dos correctas en la prueba reportada.
- Flujos agénticos y razonamiento multi-paso: la combinación de 1M de contexto, verificación dispersa compacta y decodificación especulativa DFlash-2 está orientada a agentes con muchas iteraciones.
- Multilingüismo: no documentado; no se indica la lista de idiomas soportados.
- Control de conducta en tiempo de ejecución mediante steering (`core_parameters.steering_scale` en el intervalo [0,0, 1,0]) sin recargar el modelo.
- Modo de contexto largo nativo de 1.048.576 tokens con prefill troceado en bloques de 4.096.

## Casos de uso

- Atención al cliente automatizada de alta concurrencia: con 32 peticiones simultáneas y 30,18 M de tokens de caché KV en VRAM por rango, el núcleo puede mantener decenas de conversaciones multi-turno largas en paralelo sin evacuar la caché a memoria de sistema.
- Análisis documental con imágenes y OCR: la torre de visión de 50 capas en MXFP8 con 222 ms de TTFT permite capturar, indexar y responder sobre documentos escaneados o capturas dentro de un mismo flujo de preguntas y respuestas.
- Agentes de código con contexto de repositorio completo: el contexto nativo de 1M de tokens evita trocear grandes bases de código, y la decodificación especulativa DFlash-2 reduce la latencia percibida en las fases de generación de parches.
- Pipeline de CI/CD con verificación de herramientas: el soporte de tool calling y la especulación con verificación dispersa compacta encajan en bucles de agente que invocan compiladores, linters o suites de pruebas y esperan respuestas cortas y frecuentes.
- Servicio de investigación con imágenes médicas, científicas o técnicas: MMMU-Pro al 78,0 % (frente al 66,0 % del baseline de Meta según la model card) da margen para tareas de razonamiento visual, siempre con validación humana.
- Asistentes con personalidad o estilo ajustable: el sidecar Cobalt DUO permite modificar la conducta del modelo entre 0,0 y 1,0 sin reentrenar ni recargar pesos, útil para adaptar tono o políticas por cliente en un mismo despliegue.
- Evaluación comparativa de cuantización: el paquete sirve como referencia de reproducción para medir KLD y rendimiento entre W4A16 y W4A4/MXFP8 sobre GB10 en condiciones controladas (mismo arnés de dos nodos y RoCEv2 directo).

## Benchmarks y rendimiento

Los datos publicados en la model card comparan este núcleo con `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (atención W4A16) sobre el mismo arnés de 2× GB10:

| Metrica | Este nucleo | Baseline Meta NVFP4 | Variacion |
|---|---|---|---|
| Prefill en frio (tok/s) | 2.829–3.353 | no disponible | +33,1 % a +38,8 % |
| Post-TTFT C=32 @ 4K (tok/s) | 517,7 (170,1 agregado por agregado de pared) | 412,3 | +25,6 % |
| Post-TTFT C=32 @ 0K (tok/s) | 600,2 | no disponible | no disponible |
| C=1 prosa (tok/s) | 57,4 (124,7 media, 6,18 tok/paso) | no disponible | no disponible |
| Decodificacion base sin MTP (tok/s) | 23,3 (92,3 % del pico teórico de LPDDR5x del GB10) | no disponible | no disponible |
| KLD sobre vocabulario completo | 0,04693 (eval-400) | no disponible | -47,3 % |
| MMMU-Pro | 78,0 % | 66,0 % | +12,0 pp |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento o código para este paquete.

## Requisitos de hardware

- GPU: obligatoriamente 2× NVIDIA DGX Spark (GB10, `sm_121`, 48 SM por nodo); el paquete es específico de esta arquitectura y no está pensado para otras GPU.
- Interconexión: doble raíl ConnectX-7 200GbE con RoCEv2 directo de un solo disparo; la model card indica explícitamente dejar `--roce-ring` desactivado.
- Memoria: huella almacenada de 25,05 GiB (12,5 GiB de pesos por rango), 14,4 GiB de GPU fija por rango y 748,2 MiB mapeados en host por rango; el pool KV ocupa 94,5 GiB por rango para los 30,18 M de tokens.
- Compatibilidad con GPU de consumo: no. El repositorio está ligado a GB10 y `sm_121`; no se ofrecen pesos GGUF ni cuantizaciones para RTX 4090 u otras tarjetas de consumo.
- Despliegue: runtime Flare v0.7.10+ (librería `flare`, Hyperflare), con `--max-concurrency 32` para desbloquear los 32 huecos (el valor por defecto de 8 limita la concurrencia en memoria unificada). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: arranque de 22,6 s (22,0 s sin MTP); verificación de que el payload está firmado con Ed25519; throughput según la tabla de benchmarks anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B NVFP4-MXFP8 QAD Cobalt DUO Flare GB10 TP2 (este) | 30B | 1M | W4A4 NVFP4 + MXFP8 + KV FP8 | Apache 2.0 | Solo canal `gb10` en este repositorio |
| `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` | 30B | no disponible | NVFP4 + MXFP8 con QAD | no disponible | Modelo base del paquete |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | no disponible | BF16/base | no disponible | Checkpoint original |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | no disponible | W4A16 en atención | no disponible | Baseline de comparación |
| `JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE` | 30B | no disponible | dependiente del base | no disponible | Sidecar de steering |

El rendimiento comparado se limita a la comparación directa con el baseline NVFP4 de Meta en la misma máquina: +25,6 % en post-TTFT a 4K con concurrencia 32 y +12,0 pp en MMMU-Pro. No hay modelos de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho y altamente ligado al hardware: solo funciona en 2× NVIDIA DGX Spark (GB10, `sm_121`) con el runtime Flare; la inclusión de kernels específicos, grafos `101` por rango y partición TP2 lo invalida para otras plataformas.
- Riesgo de alucinación no evaluado: la model card no publica resultados de verdad factual ni de tasas de alucinación, solo KLD y MMMU-Pro.
- Idiomas no documentados: no se especifica la cobertura multilingüe; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Sesgos no documentados: no se aporta información sobre sesgos demográficos ni de contenido.
- Licencia Apache 2.0 en este repositorio, pero los componentes base (`meta-models`, `original-el8`, `JMNI-Labs`) y las dependencias del runtime (Flare, parches de flashinfer y recipes) pueden tener condiciones propias no detalladas aquí; conviene revisarlas antes de uso comercial.
- Sin garantía de reproducibilidad fuera del entorno: las ganancias publicadas (prefill, post-TTFT, KLD) dependen de la configuración exacta del arnés (doble raíl RoCEv2 directo, `--roce-ring` desactivado, `--max-concurrency 32`, `--include-no-mtp`), de modo que cualquier desviación en la configuración invalida las comparaciones.
- Concurrencia por defecto limitada: sin pasar `--max-concurrency 32`, Flare aplica un tope de 8 huecos y se pierde la ventaja de los 32 slots adversariales anunciados.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no existe todavía evidencia comunitaria independiente de la calidad del empaquetado.
- Payload en la rama `gb10`: la rama `main` solo contiene tarjetas y `publisher.json`, por lo que una descarga ingenua de `main` no obtiene los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-Cobalt-DUO-Flare-GB10-TP2
- Modelo base QAD: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Sidecar de steering Cobalt FLARE: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE
- Referencias citadas en la model card (sin URL verificada en la búsqueda): `local-inference-lab/quatrain`, `local-inference-lab/flashinfer#823`, `recipes#785` y `recipes#788`.
