# aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2

## Resumen

WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2 es un núcleo de ejecución (runtime core) empaquetado en el repositorio de Hugging Face `aliasocracy`, derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y de `jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202`. No es un entrenamiento desde cero: es un artefacto de despliegue orientado a dos NVIDIA DGX Spark (`gb10`, `sm_121`) con paralelismo tensorial `TP=2` sobre RoCEv2 directo de 200 GbE mediante ConnectX-7. El paquete pesa 439,7 GB en el repositorio y 380,0 GiB en el payload firmado.

El modelo base declara 543,6B de parámetros totales, una ventana de contexto de 1.048.576 tokens y un banco MoE cuantizado PAIR8K a 2,600 bpw (164,53 GiB) sobre 40 capas. Incorpora además un sidecar de steering de 33 capas (DUO v3) con escala por petición `core_parameters.steering_scale ∈ [0.0, 1.0]`, visión en 4 vías y decodificación especulativa DSpark-7/MTP-7 con cabeza borrador en MXFP8.

Su relevancia es de nicho pero concreta: demuestra un pipeline completo de cuantización agresiva, kernels CuTeDSL específicos para SM121 y verificación especulativa que permite servir un modelo de más de 500.000 millones de parámetros en dos equipos de escritorio con 48 SMs cada uno, con 12,85 millones de tokens de caché KV en VRAM pura y 16 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de DeepSeek-V4.1-Flash-1214, con MLA en bf16, banco MoE PAIR8K y spine no-MoE QAD v2.2; runtime Hyperflare con paralelismo tensorial TP=2 |
| Parametros totales | 543,6B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 8.192 tokens) |
| Tipos de cuantizacion | PAIR8K a 2,600 bpw para el banco MoE; QAD v2.2 en el spine no-MoE; MXFP8 en cabeza borrador MTP-7; MXFP4 sin pérdida en expertos borrador; FP8 en cabeza Markov |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (rama `gb10`, payloads firmados con Ed25519) |
| Version de nucleo | `gb10-tp2-202612300611` (v4.2, rama `gb10`) |
| Hardware objetivo | 2x NVIDIA DGX Spark (gb10, sm_121, 48 SMs), RoCEv2 directo one-shot sobre ConnectX-7 200GbE |
| Concurrencia maxima | 16 peticiones |
| Huella en disco | 439,7 GB de repositorio; 380,0 GiB de payload; 96,62 GiB/rank en dispositivo fijo |
| Cache KV en VRAM | 12.850.000 tokens (10,71 GiB, 3.041 slots de snapshot compartidos) |
| Tiempo de arranque | 29,0 s en caliente (20,1 s de carga de pesos a 4,74 GB/s) |

## Arquitectura y entrenamiento

La ficha no documenta ningún proceso de entrenamiento propio: el artefacto es un port y un empaquetado de inferencia sobre `DeepSeek-V4.1-Flash-1214`. La arquitectura combinada consta de un spine denso no-MoE de 543,6B de parámetros en formato QAD v2.2 (idéntico bit a bit al checkpoint de `jcartu`), un banco MoE PAIR8K a 2,600 bpw que ocupa 164,53 GiB repartido en 40 capas, y un Engram base 1214 de 188,8 GiB. Sobre esta base se acopla un sidecar de steering de 33 capas (capas 4 a 36) expuesto por petición mediante `core_parameters.steering_scale`, con steering in-place en la atención: el valor 0,0 reproduce el QAD v2.2 original y 1,0 aplica la configuración WARMIND-1214 de 33 capas sin recargar pesos.

El stack de ejecución es Hyperflare versión 0.8.0 o superior, con kernels CuTeDSL compilados para SM121: `route_topk` warp-por-token con `top_k=8` (flashinfer #539), embeddings BF16 anchos (#603), pipeline WsFc1/WsFc2 y `route_out_fp16` consciente de L2 (#788), precarga de programas CuTe (#848) y decodificación CSF dinámica inline más allá de L2 (#917). La verificación especulativa usa DSpark-7/MTP-7 con anchos adaptativos 1 a 8, `speculative_token_capacity = 64`, `graph_budget = 48` y verificación por bloques de aceptación cierta (recipes #839), con opción `--include-no-mtp` para 147 grafos por rank. El prefill emplea chunking de 8.192 tokens con `--packed-prefill`, `--row-shard-prefill`, `--row-shard-attention` y atención MLA en bf16.

## Capacidades

- Generación de texto multimodal: el paquete declara visión en 4 vías, con 4/4 aciertos de OCR en 1.370 ms según la model card.
- Razonamiento y decodificación especulativa: DSpark-7/MTP-7 con anchos adaptativos 1 a 8 reduce latencia en generación autoregresiva.
- Steering en vivo: la escala DUO v3 permite interpolar entre el comportamiento stock QAD v2.2 y el perfil WARMIND-1214 por petición, sin recargar el modelo.
- Contexto largo: ventana nominal de 1.048.576 tokens con 12,85 millones de tokens de caché KV en VRAM pura y 3.041 slots de snapshot compartidos.
- Concurrencia: hasta 16 peticiones simultáneas con `--max-concurrency 16` y `--kv-cache-limit memory`.
- Despliegue en red: comunicación entre los dos nodos mediante RoCEv2 directo one-shot sobre ConnectX-7 200GbE, con `--roce-ring` desactivado en v4.2.
- Tool calling / function calling y soporte multiagente: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de inferencia de contexto largo en laboratorio: el modelo puede mantener sesiones de hasta 1.048.576 tokens con una caché KV de 12,85 millones de tokens residente en VRAM, adecuado para análisis de repositorios completos o corpus documentales extensos en un entorno self-hosted.
- Análisis y extracción de documentos con OCR: las 4 vías de visión declaradas procesan imágenes en paralelo con 4/4 aciertos de OCR en 1.370 ms, útil para digitalización de formularios o facturas en batch.
- Ajuste de comportamiento por petición: el parámetro `core_parameters.steering_scale` permite servir dos perfiles de comportamiento (stock QAD v2.2 y WARMIND-1214) desde el mismo peso, lo que simplifica despliegues A/B de instrucciones sin duplicar 380 GiB de almacenamiento.
- Despliegue en dos DGX Spark: con 96,62 GiB por rank y 29,0 s de arranque en caliente, encaja en un escenario de dos equipos conectados por RoCEv2 para un servicio privado de 16 peticiones concurrentes.
- Evaluación de cuantización extrema: el banco MoE PAIR8K a 2,600 bpw sobre 40 capas sirve como banco de pruebas reproducible para estudiar degradación de calidad frente al checkpoint original.
- Plataforma de pruebas de kernels SM121: el paquete incorpora revisiones concretas de flashinfer, recipes y hfi, lo que lo convierte en un entorno de validación para desarrolladores que trabajan en kernels CuTeDSL para gb10.
- Generación de código y razonamiento: el uso de DeepSeek-V4.1-Flash-1214 como base implica capacidad de generación de texto y razonamiento general, aunque la model card no aporta evaluaciones específicas de código o matemáticas.

## Benchmarks y rendimiento

La model card solo publica métricas de rendimiento del runtime, no resultados de benchmarks académicos.

| Metrica | Valor |
|---|---|
| Decode en stream único, temp=1,0 (prosa) | 49,2 tok/s (+22,4% frente a v4.1) |
| Decode medio C=1, temp=1,0 | 80,4 tok/s |
| Throughput agregado C=16 | 270,5 tok/s (+13,0%) |
| Throughput post-TTFT C=16 | 278,9 tok/s (+16,5%) |
| Prefill en frío | 7.075 - 7.230 tok/s (+10,7%) |
| Latencia determinista `--mtp-draft-tokens 0` | +1,0% a +1,5% más rápida que v4.1 |
| OCR en visión | 4/4 aciertos en 1.370 ms |
| Arranque en caliente | 29,0 s (20,1 s de carga de pesos a 4,74 GB/s) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 96,62 GiB por rank en dos nodos, es decir, un total de 193,24 GiB de memoria de dispositivo fija, más 432,5 MiB de host mapeado. La caché KV adicional suma 10,71 GiB.
- GPU recomendadas: exclusivamente 2x NVIDIA DGX Spark (gb10, sm_121, 48 SMs por nodo). Los kernels CuTeDSL están compilados para SM121 y no hay indicios de soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no. Los 380,0 GiB de payload y la dependencia de SM121 impiden su ejecución en GPU de consumo.
- Despliegue: runtime Flare (`flare run`, `flare orbit run`) con Hyperflare 0.8.0 o superior, `--max-concurrency 16 --kv-cache-limit memory --embedding-table-storage disk` y `--include-no-mtp` para decodificación determinista.
- Red: dual-rail 200GbE ConnectX-7 con RoCEv2 directo one-shot; en v4.2 debe omitirse `--roce-ring`.
- Latencia y throughput: ver tabla de rendimiento; el diseño apunta a 16 slots concurrentes con 147 grafos por rank en modo sin MTP.
- Almacenamiento: 439,7 GB de repositorio, 380,0 GiB de payload firmado; conviene tener presente que la rama `main` solo contiene la model card, las tarjetas PNG y `publisher.json`, y que el payload vive en la rama `gb10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2 | 543,6B totales | 1.048.576 | 278,9 tok/s post-TTFT C=16; 49,2 tok/s decode stream único | MIT | Hugging Face, rama `gb10`, requiere 2x DGX Spark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base |
| jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202 | no disponible | no disponible | no disponible | no disponible | Referenciado como base de pesos; el spine QAD v2.2 es bit-exacto con este |
| Modelos MoE de la clase 500B | no disponible | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Artefacto dirigido a hardware concreto: los kernels están compilados para SM121 y el despliegue exige dos DGX Spark con ConnectX-7 200GbE. No hay rutas documentadas para GPU x86 como A100, H100 o RTX 4090.
- Sin datos de calidad: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingües, por lo que no es posible estimar la degradación introducida por la cuantización PAIR8K a 2,600 bpw o por el sidecar de steering.
- Idiomas no declarados: la model card no especifica idiomas soportados; la evaluación de sesgos públicos y de rendimiento fuera del inglés no está disponible.
- Riesgo de alucinación: no cuantificado en el material disponible. El steering en vivo modifica el comportamiento de atención entre dos extremos y puede alterar la calibración del modelo cuando `steering_scale` se sitúa fuera de los valores probados.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base DeepSeek y de los componentes de terceros incluidos (flashinfer, recipes, código de `jcartu` y de `voipmonitor`).
- Cambio incompatible en v4.2: el flag `--roce-ring` deja de usarse porque el transporte pasa a RoCEv2 directo one-shot; un cambio de versión mal gestionado puede romper el arranque.
- Layout del repositorio: el payload firmado está en la rama `gb10` (380,0 GiB) y no en `main`, lo que puede confundir a herramientas que solo clonen la rama por defecto.
- Madurez: 0 descargas y 1 me gusta en el momento de la ficha, un solo autor y un ciclo de versiones muy rápido (v4.1 a v4.2 en tres días) sugieren un proyecto experimental sin garantías de mantenimiento.
- Memoria host y disco: `--embedding-table-storage disk` y el mapeo de 432,5 MiB de host implican que el rendimiento depende de la latencia de disco configurada.

## Enlaces

- Hugging Face: https://huggingface.co/aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Base de pesos: https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Tarjetas de release y ganancias: `assets/warmind-1214-v42-bvt33-pair8k-duo-tp2-release-card.png` y `assets/warmind-1214-v42-bvt33-pair8k-duo-tp2-gains-card.png` dentro del repositorio
- Papers, demos o repositorios adicionales: no disponibles en la información proporcionada
