# FujitsuPolycom/Inkling-2-Mini-Jetson-Flare

## Resumen

Inkling-2-Mini-Jetson-Flare es una distribucion cuantizada y optimizada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por FujitsuPolycom y orientada especificamente a la inferencia en NVIDIA Jetson Orin (arquitectura SM87 / ga10b). No es un modelo nuevo: comparte pesos bit a bit identicos con el modelo base y se apoya en el runtime Flare de Hyperflare (Rust nativo mas CUDA Driver API, sin Python, PyTorch ni GGUF), desarrollado por Local Inference Lab y NVIDIA.

El modelo base es un transformer con mezcla de expertos (MoE) y arquitectura looped-transformer, con capacidad de vision (pipeline image-text-to-text). La variante Flare aplica destilacion con conciencia de cuantizacion (QAD) a ternario para el backbone de texto y Q4_0 para el modulo de vision, junto con decodificacion especulativa DSpark y Auto-TailSkip para reducir el coste de prefill.

Su relevancia radica en que permite ejecutar un modelo multimodal MoE con decodificacion especulativa en un Jetson Orin Nano Super de 8 GB, con ventanas de KV de entre 42K y 72K tokens segun la variante, y velocidades de decodificacion de entre 45 y 62 tokens por segundo en hardware embebido. El repositorio ocupa 7,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped-transformer (modelo base); runtime Flare nativo Rust + CUDA Driver API |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin cifra publicada) |
| Longitud de contexto | Hasta 57,7K tokens de KV en ga10b y 72,1K en text-only (Jetson Orin Nano 8 GB, `--memory-limit 0.95`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Ternario QAD (backbone de texto) + Q4_0 (vision) + DSpark (decodificacion especulativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Flare (no GGUF, no safetensors estandar) |
| Variantes publicadas | `ga10b` (vision + texto, por defecto), `text-only`, `c2` (concurrencia C=2) |
| Capacidad de vision | Hasta 4.096 parches nativos 20x20 (1.024 tokens de vision) por imagen; hasta 4 imagenes / 2.048 tokens de vision por peticion |
| Hardware objetivo | Jetson Orin Nano Super 8 GB, Jetson AGX Orin 32/64 GB (SM87 / ga10b) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con looped-transformer: capas compartidas que se ejecutan en bucle, lo que reduce el numero de parametros unicos frente a un transformer apilado convencional. Sobre ese base, esta variante aplica destilacion con conciencia de cuantizacion (QAD) para llevar el backbone de texto a pesos ternarios, manteniendo el modulo de vision en Q4_0. El resultado son pesos bit a bit identicos a los de la variante local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare.

La inferencia se realiza mediante Flare, un runtime en Rust con CUDA Driver API que prescinde de Python, PyTorch, GGUF y vLLM. Incluye decodificacion especulativa DSpark con anchos de ventana configurables (W=1,2,4,6 y profundidad D=3 o D=5), prefill sin perdida en SM87, Auto-TailSkip con `min_survival=0.28` y `min_l=2`, y gestion de KV con offload de la tabla de embeddings a disco. La variante `c2` anade dos slots concurrentes con cero fugas entre peticiones. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado mediante `reasoning_effort` y el formato TMLv0.
- Tool calling mediante `TML_JSON`.
- Comprension de imagen (PNG, JPEG, WebP por data URI o URL) en las variantes `ga10b` y `c2`.
- OCR: 4/4 de acierto en las pruebas reportadas por el autor.
- Razonamiento multi-paso y agentes: soportado a traves del modo de razonamiento estructurado y tool calling.
- Contexto largo: NIAH PASS a 38,3K tokens en `ga10b` y a 58,2K en `text-only`.
- Decodificacion especulativa integrada con DSpark.
- API compatible con OpenAI (`/v1/chat/completions`, nombre de modelo `Inkling-2-Mini`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal en robotica embebida: el modelo procesa imagenes de camara (hasta 4 por peticion) y texto en un Jetson Orin de 8 GB, con OCR funcional, para tareas de inspeccion visual o lectura de etiquetas en el borde.
- Atencion al cliente en dispositivo: la variante `text-only` ofrece hasta 72,1K tokens de KV, suficiente para conversaciones multi-turno largas con historial extenso sin salir del hardware.
- Procesamiento de documentos con OCR: 4/4 en las pruebas reportadas, con hasta 1.024 tokens de vision por imagen, adecuado para extraer texto de capturas o formularios.
- Servicio concurrente de baja latencia: la variante `c2` con dos slots entrega 62,3 tok/s agregados de media (rango 57,5-67,4 tok/s) con cero fugas entre peticiones, apta para servir a dos usuarios simultaneos en un solo dispositivo.
- Agentes con tool calling en el borde: `TML_JSON` permite integrar el modelo en pipelines de automatizacion que invocan APIs externas desde el dispositivo.
- Razonamiento de contexto largo en analisis de logs o codigo: NIAH PASS a 58,2K tokens en `text-only` permite resumir o consultar documentos extensos en local.
- Despliegue en flotas de Jetson AGX Orin 32/64 GB: en esas configuraciones no hace falta ajustar `--memory-limit` y se obtiene mayor margen de KV con el mismo runtime.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones de inferencia en Jetson Orin Nano Super 8 GB (SM87, 8 SM, NVMe, imagen `jetson-orin-slim`, `cached_tokens=0`, 0 swap stalls):

| Variante | KV vivo (`-200M` / `0.95`) | Prefill (2K / 10K / 20K) | Decode corto (T=1.0, media 14 prompts) | Contexto largo y calidad |
|---|---|---|---|---|
| `ga10b` (por defecto) | 42,2-43,5K / 57,7K | 615 / 622 / 595 tok/s | 45,2 tok/s (D=3) · 46,6 tok/s (D=5, pico 69,9) | 38,9 tok/s a 24,3K · 31,0 tok/s a 39,5K · 4/4 OCR · NIAH PASS a 38,3K |
| `text-only` | 63,2K / 72,1K | 631 / 648 / 618 tok/s | 47,2 tok/s (D=3) · 47,0 tok/s (D=5, pico 75,4) | 30,2 tok/s a 42,7K · NIAH PASS a 58,2K (prefill 513,5 tok/s) |
| `c2` (C=2) | 24,1K (2 slots) | no disponible | Agregado C=2: 62,3 tok/s de media (57,5-67,4) | 4/4 OCR (948 ms) · 0 fugas entre peticiones |

Con `flare` upstream previo al PR #1272 el KV disponible era de 33,7-40,6K en `ga10b`, 56,6K en `text-only` y 19,6K en `c2`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio pesa 7,3 GB; en Jetson Orin Nano Super 8 GB se recomienda la imagen `jetson-orin-slim` (MemTotal 7.940 MiB) y lanzar con `--memory-limit -200M`, `--embedding-table-storage disk` y `--embedding-table-cache-size 0` para evitar swap.
- GPU objetivo: NVIDIA Jetson Orin (SM87 / ga10b): Orin Nano Super 8 GB, AGX Orin 32 GB y 64 GB. No es compatible con GPUs de escritorio x86 sin adaptacion del runtime.
- En consumer GPU (RTX 4090, etc.): no disponible; el runtime Flare esta compilado para arm64 Linux (JetPack 7.2.2 / Ubuntu 24.04).
- Despliegue: exclusivamente mediante `flare` (v0.5.1 o superior) desde NVIDIA/hyperflare-inference; no soporta GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45-47 tok/s en decodificacion corta por variante y 62,3 tok/s agregados en `c2`; OCR en 948 ms en `c2`; prefill de 595-648 tok/s en el rango 2K-20K.
- En AGX Orin 32/64 GB, `--memory-limit` es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-Jetson-Flare | no disponible (MoE ternario) | hasta 72,1K KV en 8 GB | Flare (Rust + CUDA) | Apache 2.0 | Jetson Orin SM87 |
| local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare | mismos pesos | similar | Flare | Apache 2.0 | Jetson Orin Nano |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | safetensors / runtime estandar | Apache 2.0 | GPU generica |

No se dispone de datos de benchmarks comparativos frente a modelos de tamano equivalente (por ejemplo, variantes cuantizadas de MoE de 7-14B) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni con pesos GGUF o safetensors estandar.
- Solo funciona en hardware NVIDIA Jetson Orin (SM87 / ga10b) con JetPack 7.2.2 y Ubuntu 24.04 arm64; no hay soporte para x86 ni para GPUs de escritorio.
- En Jetson Orin Nano 8 GB es obligatorio gestionar `--memory-limit`, offload de embeddings a disco y `drop_caches` para evitar swap y latencias impredecibles.
- La cuantizacion ternaria del backbone puede degradar tareas de precision numerica o razonamiento fino; no hay benchmarks academicos publicados que lo cuantifiquen.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones (Hyperflare de NVIDIA/Local Inference Lab).
- El repositorio `main` es solo metadatos; los pesos estan en las ramas `ga10b`, `text-only` y `c2`, y en la primera ejecucion Flare solicita aceptar la identidad del publicador `FujitsuPolycom`.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Inkling-2-Mini-Jetson-Flare
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de origen: https://huggingface.co/local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Releases de Flare: https://github.com/NVIDIA/hyperflare-inference/releases
- PR de gestion de memoria: https://github.com/NVIDIA/hyperflare-inference/pull/1272
- Imagen para Orin Nano 8 GB: https://github.com/local-inference-lab/jetson-orin-slim
