# foudryx/Qwen4-35B-A3B-Pulse-12GB

## Resumen

Qwen4-35B-A3B-Pulse-12GB es un empaquetado cuantizado del modelo multimodal Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token, arquitectura MoE) publicado por el usuario foudryx bajo el runtime propio `pulse-runtime`, version v2.44.0. Su objetivo es comprimir el backbone en GPU hasta un sobre de memoria de 12 GB para tarjetas de consumo, con un peso empaquetado (`backbone.pulse_bin`) de 11,006 GiB frente a los 14,254 GiB de la variante "flagship 16 GB" del mismo autor.

El paquete es autocontenido (22,53 GiB en disco con vision, 24,20 GB de repositorio) e incluye tabla de embeddings externa de 9,835 GiB y un modulo de vision de 451 MiB con 0 MiB de VRAM persistente. Soporta contexto de hasta 128k y 1m segun configuracion, KV en int8 y decodificacion especulativa (`sam_mtp` K=3), ademas de entrada imagen-texto y video.

Es relevante ahora porque propone ejecutar un MoE multimodal de 35B en una GPU fisica de 12 GB sin offloading de capas a CPU y sin descargar los pesos originales de 70 GB. No obstante, el propio autor advierte de que las mediciones se hicieron en una RTX 4060 Ti de 16 GB y que el ajuste en una tarjeta fisica de 12 GB no esta garantizado con vision activada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + video + texto), empaquetado con el runtime `pulse-runtime` v2.44.0 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B (3.000 millones activos por token) |
| Longitud de contexto | 128k y 1m configurables (`max_context=128k`/`1m`) |
| Tipos de cuantizacion | Empaquetado propietario `pulse_bin` con manifiesto `alpha=0.25` y PLE (`--ple-io direct` o `ram`); KV cache en int8. No se detallan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `backbone.pulse_bin` (runtime `pulse-runtime`); formato Hugging Face estandar no disponible |
| Tamano del repositorio | 24,20 GB (22,53 GiB con vision, 22,09 GiB solo texto) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts de 35B parametros con 3B activos por token, al que este repositorio anade soporte multimodal (vision estatica y video) e implementa un formato de pesos empaquetado propio del runtime `pulse-runtime`. El empaquetado reduce los 2.222 tensores del tier de 16 GB a 1.838 tensores en el backbone, con un ahorro medido de 3,25 GiB de VRAM. El sistema separa una tabla de embeddings externa de 9,835 GiB y un modulo de vision de 451 MiB con 0 MiB de VRAM persistente tras el warmup. Emplea decodificacion especulativa con `sam_mtp` K=3 y cuantizacion int8 de la KV cache.

No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre si el modelo base recibio RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones de atencion o arquitecturas hibridas mas alla del MoE del modelo original y de las mejoras de empaquetado y memoria del runtime.

## Capacidades

- Generacion de texto conversacional multi-turno en modo `image-text-to-text`.
- Procesamiento de imagenes (RGB) y de video como entradas multimodales (`--enable-vision`).
- Contexto largo de hasta 128k y 1m tokens con KV int8.
- Razonamiento limpiamente evaluado en dominios de matematicas, prosa y codigo (cross-entropy por dominio en los benchmarks).
- Gestion de memoria de contexto larga: evaluacion `4M` lazy HMLM con consultas de 2 saltos (SM-317, SM-451) y control negativo `NOT FOUND`.
- Modo de decodificacion especulativa (`--draft-mode t1`) con repetibilidad 100% en 5 ejecuciones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente multimodal en GPU de consumo: interaccion conversacional con imagenes y video en una unica tarjeta (RTX 4060 Ti 16 GB o, con cautela, 12 GB), usando hasta 128k de contexto y vision activa si la VRAM del escritorio lo permite.
- Analisis de documentos y paginas escaneadas junto con texto: el pipeline `image-text-to-text` permite pasar capturas o fotogramas y obtener respuestas de texto largas sin cambiar de modelo.
- Busqueda y preguntas sobre corpus extensos: con contexto de 1m y evaluacion HMLM sobre 4,19 millones de tokens, encaja en tareas de recuperacion y QA sobre grandes volumenes de texto ingeridos.
- Prototipado de agentes con vision en investigacion: un unico modelo compacto en VRAM para pruebas de razonamiento multimodal sin clúster ni offloading.
- Generacion asistida de codigo con fragmentos de pantalla: la perdida cross-entropy de codigo (2,882) y la ventana extendida permiten tomar capturas y proponer parches en un flujo local.
- Servidor HTTP local con API compatible: `pulse-serve` expone un servidor con `/health` y sockets HTTP verificados (17/17 pruebas de humo) util para entornos de desarrollo en una sola maquina.
- Evaluacion de tecnicas de cuantizacion MoE: el repositorio incluye controles negativos (corrupted-sign, corrupted-exit, inverted-PLE) y perplejidad reproducible en WikiText-2 y WikiText-103, lo que lo convierte en banco de pruebas para comparar esquemas de compresion.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-Pulse-12GB | Hermano 16 GB (14,25 GiB) |
|---|---:|---:|
| GPU backbone empaquetado | 11,006 GiB (1.838 tensores) | 14,254 GiB (2.222 tensores) |
| Loader terminado (pre-servidor) | 11,024 GiB alloc / 11,041–11,043 GiB res | 14,38 GiB alloc |
| Servidor READY (post-captura + warmup) | 11,530 GiB alloc / 11,619–11,621 GiB res | 14,89 GiB alloc |
| Pico de arranque + chat rapido | 11,669 GiB alloc / 11,787–11,789 GiB res | 15,04 GiB alloc |
| Pico maximo incluyendo vision en vivo | 11,73–11,90 GiB alloc / 11,92–12,19 GiB res | 15,09 GiB alloc / 15,29 GiB res |
| Delta de VRAM persistente por vision | 0,000 MiB | — |
| WikiText-2 PPL (N=8.176 tok, alpha=0.0) | 10,4134 | 10,1816 |
| WikiText-103 PPL (N=4.088 tok, alpha=0.0) | 8,7775 | 8,6872 |
| Cross-entropy en 3 dominios (Math/Prose/Code) | 2,2397 (1,278 / 2,559 / 2,882) | 2,2199 (1,285 / 2,540 / 2,835) |
| Controles negativos WT2 | 17,73 (sign) / 100,38 (exit) | — |

Rendimiento observado (RTX 4060 Ti 16 GB): `--ple-io direct` sobre HDD = 7,36 tok/s; `--ple-io ram` = 42,52 tok/s. Latencia de arranque en frio citada en una ejecucion independiente: 508,96 s; el autor recomienda reservar 900–1.200 s en arranques con disco ocupado. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM del backbone: 11,006 GiB empaquetado; servidor listo 11,53 GiB alloc / 11,62 GiB res; pico de chat 11,67 GiB / 11,79 GiB res; pico maximo con vision 11,90 GiB alloc / 12,19 GiB res en configuracion de 1m con RGB en vivo.
- Tarjeta medida: NVIDIA RTX 4060 Ti 16 GB, con `max_context=128k`/`1m`, `kv_dtype=int8`, `--enable-vision`. En una tarjeta fisica de 12 GB el ajuste no esta garantizado; el autor recomienda arrancar sin `--enable-vision` y con `--max-context 64k`.
- RAM de sistema: ~2 GiB en modo `--ple-io direct` (NVMe SSD) y ~11 GiB en `--ple-io ram`.
- Almacenamiento: 22,53 GiB con vision, 22,09 GiB sin ella; no se requieren los 70 GB del modelo base original.
- Despliegue: exclusivamente `pulse-serve` (runtime propietario `pulse-runtime` v2.44.0), con servidor HTTP en el puerto indicado y endpoint `/health`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 42,52 tok/s con `--ple-io ram` y 7,36 tok/s con `--ple-io direct` sobre HDD, en RTX 4060 Ti 16 GB.
- Tiempos de arranque: >500 s en una observacion en frio; el autor sugiere 900–1.200 s en arranques con disco saturado y timeouts HTTP independientes por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pulse-12GB | 35B totales / 3B activos (MoE) | 128k–1m | Empaquetado 12 GB, multimodal | Apache 2.0 | HF foudryx/Qwen4-35B-A3B-Pulse-12GB |
| Hermano 16 GB (mismo autor, v2.40–v2.44) | 35B totales / 3B activos | 128k | Empaquetado 14,25 GiB, vision | Apache 2.0 | Repositorio del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Pesos sin cuantizar (~70 GB) | Apache 2.0 | Hugging Face (Qwen) |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El empaquetado de 12 GB no se ha probado en una GPU fisica de 12 GB; las mediciones son de una RTX 4060 Ti de 16 GB. En ejecuciones independientes con 1m y vision se alcanzaron 12,19 GiB reservados, por encima de los 12,00 GiB antes de contar con el sistema operativo.
- La VRAM disponible para el escritorio puede dejar sin margen la configuracion con vision; se recomienda omitir `--enable-vision` en tarjetas de 12 GB.
- Arranques extremadamente lentos en frio (508,96 s en una observacion, 900–1.200 s recomendados con disco ocupado) y riesgo de falso negativo en `/health` si el proceso esta compilando Triton.
- Tasas de generacion muy bajas con `--ple-io direct` sobre HDD (7,36 tok/s) frente a `--ple-io ram` (42,52 tok/s).
- Runtime propietario (`pulse-runtime`) sin equivalencia documentada con ecosistemas como vLLM o llama.cpp, lo que dificulta la portabilidad y el despliegue en produccion estandar.
- No hay informacion sobre sesgos, idiomas soportados, alucinacion, tool calling ni datos de entrenamiento; cualquier uso sensible debe verificarse con evaluaciones propias.
- Licencia Apache 2.0 permite uso comercial, pero el runtime y el formato `pulse_bin` imponen dependencia tecnica del autor.
- Perdida de calidad medible respecto al tier de 16 GB: PPL WT2 10,4134 frente a 10,1816 y cross-entropy 2,2397 frente a 2,2199.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/Qwen4-35B-A3B-Pulse-12GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: no disponible
- Paper, blog, demo: no disponibles en la informacion proporcionada
