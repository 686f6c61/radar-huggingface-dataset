# goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX es una version cuantizada a 3 bits del modelo GigaChat4-37B-A4B (arquitectura MoE con 37B parametros totales y 4B activos, segun el identificador) publicada por el usuario goodmai en Hugging Face. La cuantizacion se ha realizado con el metodo PV-MACaQ, que combina rotacion de Walsh-Hadamard por bloques de 64, normalizacion de `pre_scale`, barrido de clipping por MSE y refinado por minimos cuadrados, e incluye una cabeza de borrador especulativo DFlash2 integrada.

El resultado es un checkpoint de 18,2 GB distribuido en 24 shards, pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime Basalt con streaming desde SSD. La model card reporta un SQNR medio de 19,85 dB frente a 18,68 dB de una cuantizacion affine RTN ingenua, y tasas de decodificacion de hasta 26,33 tok/s en un Apple M4 Pro de 24 GB con aceptacion de borrador del 70,2%.

Su relevancia radica en demostrar que un modelo MoE de 37B puede servirse en un equipo de 24 GB de memoria unificada mediante cuantizacion agresiva combinada con decodificacion especulativa y cache por capas en SSD, un escenario hasta ahora reservado a modelos mucho menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (GigaChat4-37B-A4B) con cabeza de borrador especulativo DFlash2; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 37B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 4B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit PV-MACaQ (4,21 bpw medio): 4-bit PV-MACaQ (g64, WHT-64) en capas densas, GDN y expertos compartidos; 6-bit affine (g64) en embeddings y LM head |
| Idiomas soportados | no disponible |
| Licencia | Noncommercial License 1.0 (heredada de `ai-sage/GigaChat4-37B-A4B-bf16`, segun `LICENSE.txt`) |
| Formato de pesos | safetensors (MLX), 24 shards, 18,2 GB totales, `intact: true` |

## Arquitectura y entrenamiento

El modelo base es GigaChat4-37B-A4B, un modelo de mezcla de expertos con 37B parametros totales y 4B activos, desarrollado por ai-sage (Sber). La model card no detalla la arquitectura interna del transformer, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO; todos esos datos figuran como no disponibles.

La innovacion destacable de esta publicacion es el pipeline de cuantizacion PV-MACaQ: rotacion de Walsh-Hadamard en bloques de 64, `pre_scale = std^0.5` normalizado a media 1, barrido de clipping por error cuadratico medio, pulido V-step de +-1 y reajuste de `pre_scale` por minimos cuadrados. Las capas densas, GDN y expertos compartidos se cuantizan a 4 bits, mientras que embeddings y LM head se mantienen a 6 bits affine para preservar calidad. Ademas, se incluye una cabeza de borrador especulativo DFlash2 (`dflash_draft`) con `shift_label: true` y ordenacion `attention_conv`/`mlp_conv`, que permite decodificacion especulativa en el runtime Basalt.

## Capacidades

- Generacion de texto autoregresiva en el runtime MLX/Basalt.
- Razonamiento multi-paso mediante decodificacion especulativa con la cabeza DFlash2 integrada (aceptacion medida del 70,2%).
- Soporte de tool calling: la model card verifica una llamada forzada `read_file("Package.swift")` con respuesta HTTP 200.
- Ejecucion en Apple Silicon con cache de expertos en GPU y streaming desde SSD.
- Cache de prefijos verificada (`cached_tokens: 34`).
- Coincidencia exacta en modo greedy verificada frente a la version de 6 GB (245/245 tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el checkpoint de 18,2 GB cabe en un Apple M4 Pro de 24 GB usando 6 GB de cache GPU y streaming desde SSD, lo que permite ejecutar un MoE de 37B en un portatil sin GPU dedicada.
- Asistentes de codigo en local: el soporte verificado de tool calling y la coincidencia exacta en modo greedy lo hacen adecuado para tareas de edicion de ficheros y ejecucion de comandos dentro de un flujo de desarrollo en macOS.
- Prototipado de agentes con decodificacion especulativa: la cabeza DFlash2 integrada eleva la tasa de decodificacion de 17,23 a 26,33 tok/s en SLO y de 19,66 a 35,76 tok/s en la ultima peticion, lo que reduce la latencia percibida en bucles de razonamiento multi-paso.
- Servicio de chat con cache de prefijos: la cache de prefijos verificada (`cached_tokens: 34`) permite reutilizar el contexto de sistema en conversaciones multi-turno sin recalcular el prefill.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar PV-MACaQ frente a affine RTN (19,85 dB frente a 18,68 dB de SQNR medio) en un modelo MoE real.
- Investigacion sobre streaming de expertos: las metricas de `bytesRead` (57,4 GB con `--mtp` frente a 140,8 GB en base) y de fallos de cache (74.207 frente a 107.971) permiten estudiar politicas de cache SIEVE, RoutePrior y PSR en hardware con memoria limitada.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos medidos son de rendimiento de inferencia en Apple M4 Pro de 24 GB con Basalt `764d80a`, cache GPU de 6 GB y streaming desde SSD:

| Modo | Decode SLO (tok/s) | Ultima peticion (tok/s) | Prefill (tok/s) | Aceptacion de borrador | Lectura SSD | Fallos de cache | Pico GPU | Salud del estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Base (`--expert-cache-gb 6`) | 17,23 | 19,66 | 117,9 | — | 140,8 GB | 107.971 | 9,70 GB | 0 NaN, 0 sat, 24/24 |
| SIEVE + RoutePrior + PSR + RAM 2G | 19,23 | 15,97 | 119,6 | — | 75,1 GB | 50.353 | 9,84 GB | 0 NaN, 0 sat, 24/24 |
| SIEVE + RoutePrior + PSR + RAM 2G + `--mtp` | 26,33 | 35,76 | 124,2 | 309/440 (70,2%) | 57,4 GB | 74.207 | 11,08 GB | 0 NaN, 0 sat, 24/24 |

Verificaciones adicionales reportadas: `exact_greedy_match: true` (245/245 tokens entre la version de 6 GB y la de 3 GB), acierto de cache de prefijos (`cached_tokens: 34`), llamada forzada a herramienta `read_file("Package.swift")` con HTTP 200, y ordenacion `attention_conv`/`mlp_conv` de DFlash2 verificada en vivo.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 18,2 GB en disco; en ejecucion se midio un pico de GPU de 9,70 GB en modo base y 11,08 GB con `--mtp`, gracias al streaming de expertos desde SSD.
- Hardware de referencia: Apple M4 Pro con 24 GB de memoria unificada, cache GPU de 6 GB y streaming desde SSD.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: runtime Basalt sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 26,33 tok/s en SLO de decodificacion y 124,2 tok/s de prefill con `--mtp` en la configuracion de referencia.
- Consumo de disco: 57,4 GB de lectura SSD con `--mtp` frente a 140,8 GB en modo base, lo que reduce la presion de E/S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX | 37B totales / 4B activos (no verificado) | no disponible | 26,33 tok/s decode en M4 Pro 24 GB; SQNR 19,85 dB | Noncommercial License 1.0 | Hugging Face (35 descargas) |
| GigaChat4-37B-A4B-bf16 (modelo original) | 37B totales / 4B activos | no disponible | no disponible | Noncommercial License 1.0 | Hugging Face (`ai-sage`) |
| Cuantizacion affine RTN de referencia (mencionada en la model card) | no disponible | no disponible | SQNR 18,68 dB | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: el modelo hereda la Noncommercial License 1.0 de `ai-sage/GigaChat4-37B-A4B-bf16`, por lo que no puede usarse en productos comerciales sin autorizacion.
- Recuento de parametros no verificado: el tamano de 37B/4B proviene del identificador y no ha sido confirmado en la model card; no debe inferirse VRAM a partir de el.
- Cuantizacion agresiva a 3 bits: aunque el SQNR medio es superior al de affine RTN, la perdida de calidad frente al modelo bf16 no se cuantifica con benchmarks academicos.
- Dependencia de hardware concreto: las metricas de rendimiento solo estan medidas en Apple M4 Pro de 24 GB con Basalt; no hay datos para otros equipos.
- Requiere streaming desde SSD: el checkpoint de 18,2 GB excede la cache GPU disponible en el equipo de referencia, lo que introduce variabilidad segun la velocidad del almacenamiento.
- Idiomas y contexto no disponibles: no se puede confirmar el soporte multilingue ni la ventana de contexto maxima.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad o tasas de alucinacion para esta cuantizacion.
- Estado de desarrollo: la publicacion tiene 35 descargas y 0 likes, y la fecha de creacion es posterior a la fecha de actualizacion en la informacion proporcionada, por lo que conviene verificar la integridad de los shards (`intact: true` segun la model card).

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: `ai-sage/GigaChat4-37B-A4B-bf16` (referenciado en la model card)
- Runtime Basalt (referenciado, commit `764d80a`): no disponible como enlace en la informacion proporcionada
- Paper o blog de PV-MACaQ: no disponible
- Repositorio o demo adicionales: no disponibles
