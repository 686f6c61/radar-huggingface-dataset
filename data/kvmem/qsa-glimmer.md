# kvmem/qsa-glimmer

## Resumen

`kvmem/qsa-glimmer` es un modulo de atencion dispersa (sparse attention) denominado KVQSA (KV Query-Selective Attention) que se acopla al modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`, un transformer de 30.000 millones de parametros y 52 capas. El autor, kvmem, publica un conjunto de pesos destilados en FP32 (unos 212 MiB) mas un empaquetador en Python puro y un parche para el motor `llama.cpp` que inyecta cabezas de enrutamiento QSA de estilo Qwen4 con NoPE sobre las 13 capas globales del backbone, sin reentrenar ni un solo parametro del modelo original.

El problema que resuelve es el coste cuadratico de la atencion y el consumo de cache KV en contextos largos: con `top_k=2048` (menos del 2 % del presupuesto KV) en un contexto de 1M de tokens, el autor reporta una aceleracion de decodificacion de 5,18x en GPU-KV y de 48,89x en Host-KV respecto al baseline denso, con una retencion de precision del 99,3 % en razonamiento y codigo. Es relevante porque permite operar modelos de 30B a contextos de un millon de tokens en una unica A100-80GB con solo 24,43 GB de VRAM en modo KVQSA.

El repositorio es pequeno (0,2 GB), esta bajo licencia Apache 2.0, soporta ingles y chino, y se distribuye como pesos GGUF para `llama.cpp`. El modelo base es un fine-tune de Muse-Glimmer-1.5-30B cuantizado en `UD-IQ4_XS` (14,59 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 39 capas de sliding-window attention (ventana 2048, RoPE) y 13 capas globales NoPE (L3, L7, ..., L51), GQA 32Q/2KV (ratio 16:1), D=128; las cabezas KVQSA anaden 4 cabezas de query indexer y 1 cabeza de key compartida por capa global |
| Parametros totales | 30.000 millones (backbone) + 55,4 millones de cabezas KVQSA (0,18 % adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1M de tokens (1.048K) segun los benchmarks del autor; ventana de sliding attention de 2048 en 39 capas |
| Tipos de cuantizacion | El paquete KVQSA se inyecta sobre cualquier cuantizacion del base: IQ4_XS, Q4_K_M, Q8_0, BF16; cache KV soportada en FP16, Q8_0 y Q4_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (libreria `llama.cpp`); pesos destilados QSA en FP32 dentro de `module_qsa_glimmer/` |

## Arquitectura y entrenamiento

El backbone es un transformer de 52 capas con un diseno hibrido poco habitual: 39 capas usan sliding-window attention con ventana de 2048 tokens y RoPE, mientras que 13 capas (indices L3, L7, ..., L51) son capas globales sin RoPE (NoPE) con GQA de 32 cabezas de query y 2 de key. KVQSA actua exclusivamente sobre esas 13 capas globales, anadiendo cabezas de enrutamiento ligeras que seleccionan que bloques de KV atender en cada paso. Cada cabeza usa 4 cabezas de query indexer y 1 cabeza de key compartida con D=128, sin RoPE, y compresion por bloques con ratio R=4, lo que produce una cache de indices de 256 bytes en FP16 por cada bloque de 4 tokens (0,0625 KB/token).

El backbone permanece 100 % congelado. La destilacion de las cabezas KVQSA costo 20,2 segundos en 8x A100 con 3.000 pasos, `lr=1.5e-3`, 150 pasos de warmup y 300 pasos de annealing de `LeakyReLU(0.05)` a `ReLU`. En validacion held-out de 8K sobre las 13 capas globales se obtuvo un `mass512` medio del 89,01 %, con todas las capas por encima del 85 % y sin colapso de ReLU muertas. El empaquetado en GGUF anade 106 MiB en FP16 (un 0,7 % del tamano del archivo) y se realiza con un script Python puro sin dependencias en unos 15 segundos, preservando byte a byte los tensores base. El parche del motor incluye kernels CUDA fusionados para NoPE QSA, soporte de KV en FP16/Q8_0/Q4_0, pinning de KV en memoria host y una ventana de generacion activa fijada (`GLIMMER_QSA_PIN_RECENT`) para evitar amnesia de firmas de funciones en generacion de codigo larga.

## Capacidades

- Generacion de texto en ingles y chino con contexto extensible hasta 1M de tokens.
- Razonamiento profundo con modo de pensamiento nativo (`xhigh`) y fuerza de razonamiento configurable (512 en los benchmarks).
- Generacion y comprension de codigo, con evaluacion en LiveCodeBench y en comprension de repositorios de codigo de LongBench-v2.
- Matematicas y conocimiento general (MMLU de 57 asignaturas, GPQA Diamond).
- Atencion dispersa selectiva por bloques con presupuesto KV configurable (`top_k=2048` o `4096`).
- Pinning de ventana de generacion activa (`GLIMMER_QSA_PIN_RECENT=12288`) para mantener coherencia en cadenas de pensamiento y archivos de codigo largos.
- Modo de bajo consumo de VRAM con KV en memoria host (`STUDY_KV_LOCATION=host`, `STUDY_HOST_MAP=1`) manteniendo la cache de indices en GPU.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de repositorios de codigo completos: con 160K tokens de media en las pruebas de comprension de repositorios y una retencion del 48,0 % frente al 46,0 % del baseline denso, el modelo puede ingerir un repositorio entero y responder preguntas sobre su estructura sin truncar archivos.
- Generacion de codigo de archivo unico de gran longitud: activando `GLIMMER_QSA_PIN_RECENT=12288` se evita la perdida de firmas de funciones durante generaciones de 10K a 30K tokens, lo que resulta adecuado para refactorizaciones y ficheros extensos.
- Razonamiento en cadena largo con modo de pensamiento: el modo `xhigh` con fuerza 512 mantiene el 92,60 % en MMLU y el 87,88 % en GPQA Diamond con `top_k=4096`, util para tareas de analisis tecnico que requieren decenas de miles de tokens de deliberacion.
- Procesamiento de documentos legales o tecnicos de cientos de miles de tokens: en modo Host-KV con KVQSA se obtienen 18,06 t/s a 256K y 18,09 t/s a 512K frente a 0,76 y 0,37 t/s del baseline denso, lo que hace viable la inferencia sobre corpus muy largos en una sola GPU.
- Despliegue en una unica A100-80GB para cargas de contexto extremo: a 1M de tokens el modo KVQSA consume 24,43 GB de VRAM y decodifica a 47,71 t/s, frente a 9,21 t/s del baseline denso, lo que permite servir un modelo de 30B con contexto de un millon de tokens sin cluster.
- Evaluacion comparativa de tecnicas de atencion dispersa: el parche y el empaquetador permiten inyectar KVQSA sobre cualquier cuantizacion del base en unos 15 segundos, lo que facilita reproducir los benchmarks de LongBench-v2, InfiniteBench y RULER-128K en distintas configuraciones de KV.
- Investigacion sobre destilacion de cabezas de enrutamiento: el pipeline completo (20,2 segundos en 8x A100) y el codigo estan publicados, lo que permite replicar el metodo sobre otros backbones con capas globales NoPE.

## Benchmarks y rendimiento

Contexto largo (260 preguntas emparejadas, media de ~110K tokens, KV Q4_0, `swa_full=false`, `top_k=2048`, decodificacion greedy):

| Benchmark | Items | Tok. medios | Baseline denso | KVQSA (`top_k=2048`) | Delta |
|---|---:|---:|---:|---:|---:|
| LongBench-v2 (6 dominios) | 140 | 106K | 54,3 % (76/140) | 53,6 % (75/140) | -0,7 pp |
| ↳ Comprension de repositorios de codigo | 50 | 160K | 46,0 % (23/50) | 48,0 % (24/50) | +2,0 pp |
| InfiniteBench En.MC | 60 | 122K | 88,3 % (53/60) | 90,0 % (54/60) | +1,7 pp |
| NVIDIA RULER-128K | 60 | 108K | 100,0 % (60/60) | 98,3 % (59/60) | -1,7 pp |
| Total 260Q | 260 | ~110K | 72,7 % (189/260) | 72,3 % (188/260) | -0,4 pp (99,5 % retencion) |

Razonamiento y codigo competitivo (798 preguntas, modo `xhigh`, `seed=20260519`, KV Q4_0, `top_k=4096`, `pin=0`):

| Benchmark | Preguntas | Baseline denso | KVQSA (`top_k=4096`) | Delta |
|---|---:|---:|---:|---:|
| GPQA Diamond | 198 | 90,91 % (180/198) | 87,88 % (174/198) | -3,03 pp |
| MMLU (57 asignaturas) | 500 | 92,80 % (464/500) | 92,60 % (463/500) | -0,20 pp |
| LiveCodeBench (tests unitarios) | 100 | 81,00 % (81/100) | 83,00 % (83/100) | +2,00 pp |
| Media macro / total micro | 798 | 88,24 % / 90,85 % | 87,83 % / 90,23 % | 99,3 % retencion |

Escalado de velocidad y VRAM (8K a 1M, una A100-80GB, KV Q4_0):

| Contexto | Decode denso | Decode KVQSA | Aceleracion | Prefill denso | Prefill KVQSA | VRAM KVQSA |
|---:|---:|---:|---:|---:|---:|---:|
| 8K | 50,25 t/s | 49,85 t/s | 0,99x | 1.636 t/s | 1.355 t/s | 15,79 GB |
| 64K | 42,06 t/s | 49,49 t/s | 1,18x | 1.401 t/s | 1.150 t/s | 16,43 GB |
| 128K | 34,18 t/s | 49,43 t/s | 1,45x | 1.226 t/s | 1.111 t/s | 17,07 GB |
| 256K | 24,75 t/s | 49,22 t/s | 1,99x | 1.004 t/s | 1.089 t/s | 18,35 GB |
| 512K | 15,56 t/s | 48,72 t/s | 3,13x | 839 t/s | 1.073 t/s | 20,48 GB |
| 1M (1.048K) | 9,21 t/s | 47,71 t/s | 5,18x | 623 t/s | 1.014 t/s | 24,43 GB |

Modo Host-KV de baja VRAM (`STUDY_KV_LOCATION=host`, `STUDY_HOST_MAP=1`, KV principal en RAM de host, cache de indices en GPU):

| Contexto | Host-KV denso | Host-KV KVQSA | Aceleracion |
|---:|---:|---:|---:|
| 32K | 5,33 t/s | 20,06 t/s | 3,76x |
| 64K | 2,86 t/s | 18,79 t/s | 6,57x |
| 128K | 1,54 t/s | 18,09 t/s | 11,75x |
| 256K | 0,76 t/s | 18,06 t/s | 23,76x |
| 512K | 0,37 t/s | 18,09 t/s | 48,89x |

## Requisitos de hardware

- VRAM estimada: 15,79 GB a 8K, 17,07 GB a 128K, 20,48 GB a 512K y 24,43 GB a 1M de tokens en modo KVQSA con KV Q4_0 sobre el base en IQ4_XS (14,59 GiB de pesos).
- GPU recomendadas: A100-80GB para los resultados publicados; el modelo cabe en GPUs de 24 GB (RTX 4090, RTX 3090) solo hasta contextos medios (por debajo de 128K) y con cuantizacion IQ4_XS.
- No cabe en GPUs consumer de 8-16 GB con el backbone completo; en esos casos seria necesario el modo Host-KV, que descarga la cache KV a RAM del sistema.
- Opciones de despliegue: exclusivamente `llama.cpp` con el parche CUDA/CPU `qsa_glimmer_engine.patch` aplicado; no se documenta soporte en vLLM, TGI ni Ollama.
- Throughput estimado: 49,85 t/s de decodificacion a 8K y 47,71 t/s a 1M en A100-80GB; 1.014 t/s de prefill a 1M; en modo Host-KV, 18,06 t/s a 256K y 18,09 t/s a 512K.
- Latencia de prefill: 1.355 t/s a 8K y 1.014 t/s a 1M en modo KVQSA, ambos en A100-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kvmem/qsa-glimmer` (KVQSA sobre Muse-Glimmer-1.5-30B) | 30B + 55,4M | hasta 1M | Hibrida sliding-window + sparse attention selectiva por bloques | Apache 2.0 | GGUF en Hugging Face, motor `llama.cpp` parcheado |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` (base) | 30B | no disponible | Hibrida sliding-window + capas globales densas | no disponible en la informacion | GGUF en Hugging Face |
| Modelos de 30B con atencion densa estandar | ~30B | 128K-256K tipico | Transformer denso | variable | amplia |

La comparativa con alternativas concretas de la misma categoria (modelos de ~30B con tecnicas de atencion dispersa o contextos de 1M) no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el baseline denso del propio modelo base, frente al que KVQSA mantiene el 99,3 % de precision con aceleraciones de hasta 5,18x en GPU-KV y 48,89x en Host-KV.

## Limitaciones y advertencias

- El modelo solo esta evaluado en ingles y chino; no hay datos de rendimiento en castellano ni en otros idiomas.
- GPQA Diamond cae 3,03 puntos porcentuales respecto al baseline denso (de 90,91 % a 87,88 %), la mayor perdida observada en los benchmarks publicados.
- RULER-128K pierde 1,7 pp (de 100 % a 98,3 %) y LongBench-v2 pierde 0,7 pp; la retencion no es exactamente del 100 % en todas las tareas.
- Requiere aplicar un parche al motor `llama.cpp` y compilar con CUDA; no funciona con el `llama.cpp` estandar ni con otros motores de inferencia.
- Los resultados de velocidad y VRAM se han medido en una unica A100-80GB con KV Q4_0; no hay datos publicados para otras GPUs.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 21 de diciembre de 2026; se trata de una publicacion muy reciente sin validacion independiente de la comunidad.
- El modo Host-KV depende de la RAM del sistema y del ancho de banda de PCIe; el throughput de 18 t/s en Host-KV puede degradarse en maquinas con PCIe limitado.
- Aunque la licencia es Apache 2.0, el modelo base `Muse-Glimmer-1.5-30B` tiene una licencia no especificada en la informacion disponible, por lo que conviene verificar los terminos del backbone antes de un uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no se han publicado evaluaciones de sesgo ni de seguridad.
- El modo `GLIMMER_QSA_PIN_RECENT` consume presupuesto de atencion adicional al fijar la ventana reciente; su efecto sobre el rendimiento en tareas que no son de codigo no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kvmem/qsa-glimmer
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Codigo, pipeline de destilacion, parche del motor y paper: https://github.com/kvmem/kvqsa
- Informe tecnico (PDF): https://github.com/kvmem/kvqsa/blob/main/paper/kvqsa_arxiv.pdf
- Guia de diseno y flags de compilacion: https://github.com/kvmem/kvqsa/blob/main/docs/design_guide.md
