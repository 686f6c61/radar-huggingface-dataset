# cambash23/Inkling-2-Small-DSpark-PHOTON-C8-FITQ-4.00bpw-hv101k

## Resumen

Inkling-2-Small-DSpark-PHOTON-C8-FITQ-4.00bpw-hv101k es un artefacto de decodificación especulativa (drafter) cuantizado para el modelo base Inkling-2-Small de Thinking Machines Lab. Lo publica el usuario cambash23 en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo autónomo: es un borrador DSpark que propone tokens que luego se verifican contra el modelo objetivo sin modificar, de modo que la salida final del objetivo permanece íntegra y sin pérdida (100% lossless) mientras se acelera la decodificación.

La innovación principal es la compresión PHOTON anclada al objetivo con factor C = 8 aplicada a la única capa de atención global del drafter (capa 2). Mediante un pool de KV grueso a tasa 1/8, un conversor de contexto causal y proyecciones KV dedicadas en INT8, el artefacto reduce la caché KV por flujo del drafter de 528 MiB a 49 MiB a 131K de contexto (10,8×) y de 1.040 MiB a 81 MiB a 262K (12,8×). Esto permite duplicar los flujos concurrentes en el rank que aloja el drafter sin degradar la tasa de aceptación.

El peso se almacena en formato FITQ 1.0 (trellis quantization) a 4,00 bits por peso, con un vocabulario caliente filtrado por frecuencia de 103.552 tokens. El repositorio ocupa 1,2 GB y contiene un único fichero `drafter.fitq` de 1.214.440.448 bytes. Está pensado para emparejarse con checkpoints FITQ de Inkling-2-Small (por ejemplo, la variante de 3,75 bpw) y ejecutarse en el motor TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark block-speculative drafter (5 capas; capa 2 global, resto SWA-1024) con compresion PHOTON C=8 |
| Parametros totales | No disponible para el drafter completo; el adaptador PHOTON anade 14,2 M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K en el objetivo (probado con needle-in-a-haystack a 216K); tail local exacto de 128 tokens |
| Tipos de cuantizacion | FITQ 1.0 trellis a 4,00 bpw; KV grueso en INT8 simetrico por cabeza con escala FP16; tail local y adaptador en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (`drafter.fitq`, 1.214.440.448 bytes) |

## Arquitectura y entrenamiento

El drafter DSpark consta de 5 capas: las capas 0, 1, 3 y 4 usan atención de ventana deslizante de 1024 tokens y solo la capa 2 es global. Sobre esa capa 2 se aplica PHOTON con C = 8: cada ocho vectores `fused[2]` verificados y alineados pasan por un `ChunkPooler` (pooling softmax adaptativo al contenido inicializado a media uniforme 1/8, más un cuello de botella residual SwiGLU de rango 512), un `ContextConverter` (convolución depthwise causal de radio R = 4 entre chunks adyacentes, con 32 tokens de contexto cruzado) y proyecciones KV gruesas dedicadas con RoPE en el punto medio del chunk (8c + 4), cuantizadas a INT8 por cabeza. Las ponderaciones logarítmicas gruesas por cabeza de consulta se inicializan a ln(8) y se fusionan con el tail local BF16 exacto mediante un merge online-softmax LSE.

El entrenamiento se hizo por destilación con QAT INT8 straight-through sobre 598.016 tokens reales de Inkling-2-Small (64 secuencias multidominio de 8K–24K en trazas de código y agentes, chat multiturno y texto fuera de dominio) contra el profesor DSpark con KV en BF16 completo, con pérdida KL más MSE de atención de la capa 2 más MSE del hidden final. En 288 bloques de validación de 12K–24K retenidos, la KL contra el profesor bajó de 0,3379 a 0,2086 (−38,3%), la coincidencia top-1 con el profesor subió de 88,8% a 92,4% y la aceptación simulada a 7 pasos alcanzó 3,59/3,89 (92,2%). Los tensores originales de las capas 0, 1, 3 y 4, la ruta local de la capa 2, `markov_head`, `draft_unembed` y `hot_vocab` se copian literalmente sin recuantizar.

## Capacidades

- Decodificación especulativa de bloques: propone borradores de 7 tokens que el modelo objetivo verifica, acelerando la generación sin alterar la salida del objetivo.
- Aceleración de decodificación medida: +39,8% en decode agregado C8 (353,6 tok/s frente a 253,0 tok/s) y +18,4% en flujo único a 119,5K (136,3 tok/s frente a 115,2 tok/s).
- Contexto largo con memoria reducida: mantiene recall en needle-in-a-haystack a 115K y 216K con caché KV del drafter muy comprimida.
- Vocabulario caliente filtrado por frecuencia de 103.552 tokens para reducir el coste de la cabeza de borrador.
- Compatibilidad con checkpoints FITQ de Inkling-2-Small de distintos bit-widths (por ejemplo, 3,75 bpw).
- No es un modelo de chat ni generativo por sí mismo: hereda las capacidades del modelo objetivo, no las amplía.

## Casos de uso

- Servicio de inferencia de alto rendimiento con Inkling-2-Small: emparejar el drafter con el objetivo FITQ para elevar el throughput agregado en despliegues TP=4, aprovechando el +39,8% medido en decode C8.
- Atención al cliente con conversaciones largas: el objetivo mantiene contexto de hasta 262K con recall verificado a 216K, y el drafter comprimido evita que la caché del borrador consuma la mayor parte del presupuesto del rank.
- Procesamiento de documentos extensos: resúmenes y extracción sobre entradas de decenas o cientos de miles de tokens con latencia de decodificación reducida gracias a la verificación especulativa.
- Pipelines de código y agentes: las trazas de código y agentes formaron parte del corpus de destilación, por lo que la tasa de aceptación está calibrada para ese dominio.
- Despliegue en hardware con memoria limitada: la reducción de 528 MiB a 49 MiB por flujo a 131K permite duplicar los flujos concurrentes por rank (de 4 a 8) en GPUs de 80 GiB.
- Investigación sobre decodificación especulativa: sirve como referencia reproducible de compresión KV jerárquica anclada al objetivo con QAT INT8 y métricas de aceptación publicadas.
- Escalado a contexto de 262K: el modo PHOTON C=8 a 262K mantiene 4 flujos concurrentes por rank con 81 MiB por flujo, útil para cargas de trabajo de contexto muy largo.

## Benchmarks y rendimiento

Medido en 4× NVIDIA CMP 170HX de 80 GiB, TP=4, con `--kv-cache int8` y el objetivo `Inkling-2-Small-FITQ-V2-3.75bpw`:

| Metrica | Stock BF16 DSpark (131K) | INT8 Global KV (131K) | PHOTON C=8 (131K) | PHOTON C=8 (262K) |
|---|---:|---:|---:|---:|
| KV del DSpark por flujo | 528 MiB | 276 MiB | 49 MiB (10,8×) | 81 MiB (12,8×) |
| Partiales de atencion por flujo | 416 MiB estatico | 24 MiB | 3 MiB | 6 MiB |
| Total Rank 0 por flujo | 1,18 GiB | 0,96 GiB | 0,72 GiB | 1,26 GiB |
| Flujos concurrentes (Rank 0) | 4 | 6 (+50%) | 8 (2,0×) | 4 (2× contexto) |
| Draft `block_ms` (7 tokens) | 2,22 ms | 2,24 ms | 2,22 ms | 2,25 ms |
| Decode agregado C8 | 253,0 tok/s | 271,6 tok/s | 353,6 tok/s (+39,8%) | No disponible |
| Decode flujo unico a 119,5K | 115,2 tok/s | 117,4 tok/s | 136,3 tok/s (+18,4%) | No disponible |
| Recall needle-in-a-haystack | No disponible | No disponible | PASS a 115K (152,9 tok/s) | PASS a 216K (120,7 tok/s) |

## Requisitos de hardware

- El artefacto pesa 1,2 GB en disco (1,131 GiB de pesos en GPU) y se ejecuta junto al objetivo FITQ, que en la configuración medida ocupa 68,86 GiB por tarjeta con 2,0 GiB de reserva.
- Configuración de referencia: 4× NVIDIA CMP 170HX de 80 GiB con TP=4; el drafter se ejecuta sin sharding en el Rank 0.
- VRAM del drafter por flujo: 49 MiB de KV a 131K y 81 MiB a 262K con PHOTON C=8, frente a 528 MiB y 1.040 MiB en BF16.
- No se ha validado en GPUs de consumo; el requisito de memoria del objetivo (decenas de GiB) hace inviable un despliegue en RTX 4090 de 24 GiB con esta configuración.
- Motor de inferencia: TensorFold, rama `inkling2-small-tp`, con autodetección de los registros `layers.2.photon.*` (desactivable con `TF_INKLING2_DSPARK_PHOTON=0`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia del borrador estable en torno a 2,22–2,25 ms por bloque de 7 tokens en todos los modos medidos.
- Throughput de referencia: 353,6 tok/s agregados con 8 flujos a 131K y 136,3 tok/s en flujo único a 119,5K.

## Comparativa con modelos similares

| Artefacto | Parametros | Contexto | KV por flujo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (PHOTON C=8, 4,00 bpw) | 14,2 M en adaptador PHOTON; drafter completo no disponible | 262K | 49 MiB a 131K / 81 MiB a 262K | Apache-2.0 | Hugging Face |
| Inkling-2-Small-DSpark-FITQ-4.00bpw-hv101k (sin PHOTON) | No disponible | 131K en la medicion | 528 MiB a 131K | Apache-2.0 | Hugging Face |
| DSpark con KV global INT8 | No disponible | 131K | 276 MiB a 131K | Apache-2.0 | Configuracion de ejecucion, no artefacto separado |

La comparación con otros drafters especulativos de la misma categoría (EAGLE, Medusa u otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Inkling-2-Small en formato FITQ y el motor TensorFold; no funciona con runtimes estándar de transformers.
- La ganancia de memoria se limita al drafter; el objetivo sigue ocupando 68,86 GiB por tarjeta en la configuración medida, por lo que el ahorro total por flujo es parcial.
- El tail local exacto cubre solo 128 tokens; contextos de hasta 128 tokens son idénticos al stock, pero más allá la capa 2 depende del pool grueso comprimido, con una coincidencia top-1 del 92,4% frente al profesor, no del 100%.
- La destilación se hizo sobre 598.016 tokens en dominios de código, agentes, chat y texto fuera de dominio; el comportamiento en otros dominios o idiomas no está documentado (idiomas soportados: no disponible).
- El rendimiento se midió únicamente en CMP 170HX con TP=4; no hay datos de latencia o throughput en otras GPUs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del formato FITQ por separado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un drafter, la calidad final la determina el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/cambash23/Inkling-2-Small-DSpark-PHOTON-C8-FITQ-4.00bpw-hv101k
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Motor de inferencia TensorFold (rama inkling2-small-tp): https://github.com/shanedertrain/TensorFold/tree/inkling2-small-tp
- TensorFold (Ash Hart): https://github.com/ashhart/TensorFold
- Formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Paper PHOTON: https://arxiv.org/abs/2512.20687
- Referencia arXiv:2612.03907 (citada en los tags)
- Referencia arXiv:2211.17192 (citada en los tags)
