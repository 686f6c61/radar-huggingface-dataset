# moconnor/inkling2-mini-qb2-regen

## Resumen

`moconnor/inkling2-mini-qb2-regen` es un paquete de inferencia y despliegue para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `moconnor` bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un artefacto de ingenieria que adapta un modelo MoE multimodal (vision y texto) para ejecutarse en hardware de Tenstorrent: concretamente en una QuietBox 2 con cuatro ASIC Blackhole (dos tarjetas p300c), 128 GiB de GDDR6 y un motor de inferencia en C++20 sin dependencias de Python en tiempo de ejecucion.

El repositorio incluye pesos cuantizados en formato `.ttq` (un unico fichero de 21,7 GiB), un stack de servicio compatible con la API de OpenAI (Chat, Completions y Responses), decodificacion especulativa con dos drafters oficiales co-residentes (un MTP/DSpark de 3 capas por defecto y un DFlash2 de 5 capas opcional), una cache de prefijos con copy-on-write y un pool de KV cache paginado de hasta 1M de tokens. Su relevancia radica en demostrar inferencia de un MoE multimodal de gran contexto sobre aceleradores no-GPU con rendimiento competitivo y verificacion de paridad numerica frente al modelo de referencia.

El modelo base, `Inkling-2-Mini`, pertenece a Thinking Machines y no dispone de ficha tecnica detallada en la informacion proporcionada; los datos de arquitectura que aparecen en esta ficha provienen de la model card del propio paquete de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas en bucle; 48 visitas de MoE repartidas en capas L0..L23, con el nucleo en bucle L6..L19 (38/48 visitas, 79,2%) y capas de entrada L0..L5 y salida L20..L23 no en bucle; vision encoder ViT de 23 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (pool de KV cache paginado de 44.800 paginas globales, equivalentes a 2,87M tokens) |
| Tipos de cuantizacion | BFP4 + LoFi para el nucleo en bucle; BFP8 + HiFi2 para capas de entrada y salida; KV cache en BFP8 con redondeo hardware RNE; modo alternativo All-BFP8 mediante `--accuracy-mode` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ttq` (formato propietario de Tenstorrent, fichero unico de 21,7 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion global y capas recurrentes en bucle: las capas L6..L19 se ejecutan repetidamente, de modo que el modelo realiza 48 visitas de MoE sobre 24 capas fisicas. La cuantizacion se aplica de forma diferenciada: las capas de entrada (L0..L5, que reciben embeddings de vision sin normalizar) y las capas de salida (L20..L23, nativamente MXFP8) se promueven a BFP8 con acumulacion HiFi2, mientras que el nucleo en bucle se ejecuta en BFP4 con acumulacion LoFi. Segun la model card, esta configuracion reproduce la precision de referencia con una desviacion de hasta 0,6 sigma en AIME 2025, GPQA Diamond y MMMU-Pro Vision, y una divergencia KL de 0,000000 frente al modelo nativo en 10 tokens.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica principal del paquete es el motor de inferencia en C++20 para cuatro Blackhole con paralelismo tensor (TP=4), que incorpora decodificacion especulativa con verificacion residual Leviathan sobre un vocabulario de 200.058 tokens, un drafter MTP/DSpark de 3 capas con atencion global en capa 1 (5.600 paginas KV de 512 tokens, 2,87M tokens) y un drafter DFlash2 de 5 capas con ventana deslizante W=2048. Ademas, el sistema incluye un pool de KV cache paginado con cache de prefijos copy-on-write, planificacion SRPF (Shortest-Remaining-Prefill-First) y prefill por chunks.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort="high"`).
- Capacidades multimodales de vision: procesamiento de imagenes mediante un ViT de 23 capas en un worker asincrono no bloqueante, con embeddings de vision inyectados en las capas de entrada del MoE.
- Generacion de codigo y resolucion de problemas matematicos, evidenciada por resultados en AIME 2025 y GPQA Diamond.
- Tool calling y function calling: soporte de hasta 1.024 herramientas en la API compatible con OpenAI.
- Salidas estructuradas: JSON Schema Draft-2020-12 ejecutado en dispositivo mediante `ShardedStripMask`.
- Decodificacion especulativa integrada con dos drafters co-residentes (MTP/DSpark por defecto, DFlash2 opcional).
- Soporte de conversaciones multi-turno con cache de prefijos y retencion de sesiones inactivas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de hasta 156K tokens con cache de prefijos que evita re-prefills en frio (0 re-prefills en 498 peticiones concurrentes segun la model card), lo que reduce la latencia en sesiones largas.
- Generacion de codigo en produccion: la API compatible con OpenAI y el soporte de hasta 1.024 herramientas permiten integrarlo en pipelines de CI/CD y agentes de codigo que invocan herramientas externas.
- Analisis de documentos largos con vision: la ventana de 1M tokens y el worker de vision asincrono permiten procesar informes, facturas o articulos cientificos con imagenes y texto en una sola peticion.
- Razonamiento matematico y cientifico: los resultados de 27/30 en AIME 2025 y 77,8% en GPQA Diamond lo hacen adecuado para tutoria o verificacion de problemas con presupuesto de razonamiento alto.
- Agentes multi-paso: el modo de razonamiento, el tool calling y la planificacion SRPF facilitan flujos agenticos con varias llamadas a herramientas y contexto creciente.
- Despliegue en entornos sin GPU: al ejecutarse sobre QuietBox 2 con cuatro Blackhole y sin dependencias de Python en tiempo de ejecucion, es una alternativa para entornos con requisitos de soberania o suministro de hardware no-NVIDIA.
- Evaluacion de modelos con salidas estructuradas: el JSON Schema en dispositivo permite generar respuestas validas para extraccion de datos sin post-procesado.

## Benchmarks y rendimiento

Rendimiento de servicio en QuietBox 2 con SPEED-Bench `low_entropy` (T=1.0, top_p=1.0, top_k=0, reasoning_effort="high", max_tokens=1024):

| Batch | MTP/DSpark Agg (t/s) | MTP/DSpark E2E (t/s/u) | TTFT p50 | Perf/$ (t/s/$1K) | Potencia (W) | DFlash2 Agg (t/s) |
|---:|---:|---:|---:|---:|---:|---:|
| B=1 | 258,7 | 264,0 | 0,99 s | 25,9 | 700 | 214,6 |
| B=2 | 305,1 | 163,1 | 1,18 s | 30,5 | 696 | 274,1 |
| B=4 | 326,0 | 86,9 | 1,55 s | 32,6 | 690 | 284,8 |
| B=8 | 373,8 | 50,1 | 2,30 s | 37,4 | 703 | 331,6 |

Escalado de contexto con batch 1:

| Contexto | MTP/DSpark Dec (t/s/u) | TTFT p50 | DFlash2 Dec (t/s/u) | DFlash2 TTFT p50 |
|---|---:|---:|---:|---:|
| 1K | 333,3 | 0,21 s | 466,9 | 0,23 s |
| 2K | 353,8 | 0,31 s | 375,7 | 0,36 s |
| 8K | 334,4 | 0,99 s | 280,5 | 1,03 s |
| 16K | 369,6 | 2,12 s | 289,6 | 2,15 s |
| 32K | 403,8 | 4,41 s | 318,9 | 4,43 s |
| 64K* (~85K tok) | 366,5 | 9,87 s | 289,4 | 9,86 s |
| 128K* (~173K tok) | 261,5 | 24,32 s | 245,1 | 24,25 s |

Calidad y evaluaciones agenticas (Core38 BFP4/8 + BFP8 KV + MTP):

| Benchmark | QuietBox 2 | Referencia | Delta |
|---|---:|---:|---:|
| AIME 2025 (30, 32K) | 27/30 (90,0%) | 86,7% (26/30) | +3,3 pp (+0,58 sigma) |
| GPQA Diamond (198, 32K) | 154/198 (77,8%) | 77,8% (154/198) | 0,0 pp (0,00 sigma) |
| MMMU-Pro Vision (100) | no disponible | no disponible | no disponible |

Throughput de prefill: 12.530 tok/s a 2K, 12.060 tok/s a 8K y 10.982 tok/s a 32K.

## Requisitos de hardware

- VRAM/GDDR6 estimada: 128 GiB de GDDR6 en QuietBox 2 (2x p300c, 4 ASIC Blackhole); el fichero de pesos `.ttq` ocupa 21,7 GiB.
- GPU recomendadas: no aplica; el paquete esta disenado para Tenstorrent Blackhole (p300c). No se indica compatibilidad con GPUs NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; el despliegue documentado requiere hardware Tenstorrent QuietBox 2.
- Opciones de despliegue: binario nativo C++20 con servidor compatible con OpenAI, gestionado mediante `tt-model-manager`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 0,99 s a 8K con batch 1; 258,7-373,8 tok/s agregados a 8K con batch 1-8; 264,0 tok/s/usuario E2E a batch 1.
- Potencia: 690-703 W medidos en placa completa; limites de reloj de 1.100 MHz en prefill y 1.325 MHz en decode para tarjetas p300, con certificacion de 1.000 Hz de hot-soak y T_asic <= 63,5 grados C.
- Precio de referencia del sistema completo: 9.999 USD segun la model card.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El paquete es especifico de hardware Tenstorrent y no se ofrecen comparativas con otras implementaciones del mismo modelo base ni con modelos de tamano equivalente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| moconnor/inkling2-mini-qb2-regen | no disponible | 1M | Apache 2.0 | Hugging Face (repo de 0,0 GB) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repo o que el artefacto es un puntero a recursos externos; conviene verificar la disponibilidad real antes de usarlo.
- El despliegue esta ligado a hardware Tenstorrent Blackhole y a la herramienta `tt-model-manager`; no es portable a GPUs convencionales sin un trabajo de adaptacion no documentado.
- La cuantizacion BFP4 en el nucleo en bucle implica una perdida de precision controlada; la model card reporta paridad dentro de 0,6 sigma, pero no se detallan casos fuera de los benchmarks evaluados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- La licencia Apache 2.0 del paquete no necesariamente cubre los pesos del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no aparece en la informacion proporcionada; es necesario verificar los terminos del modelo base antes de un uso comercial.
- El rendimiento reportado corresponde a condiciones de laboratorio (SPEED-Bench low_entropy, sin cache de prefijos, sampling del model card); el rendimiento en produccion con cargas reales puede diferir.
- La ficha del modelo base no esta incluida en la informacion, por lo que no se pueden confirmar parametros totales, activos ni composicion del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moconnor/inkling2-mini-qb2-regen
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Benchmark citado: nvidia/SPEED-Bench (no se proporciona URL directa en la informacion)
- Paper, blog, repositorio de codigo o demo: no disponible
