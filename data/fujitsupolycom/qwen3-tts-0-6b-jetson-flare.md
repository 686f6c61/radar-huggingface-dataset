# FujitsuPolycom/Qwen3-TTS-0.6B-Jetson-Flare

## Resumen

Qwen3-TTS-0.6B-Jetson-Flare es una version cuantizada y optimizada del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base de Qwen, preparada por FujitsuPolycom para ejecutarse en NVIDIA Jetson Orin Nano de 8 GB (arquitectura SM87 / ga10b). El modelo implementa sintesis de voz en streaming y clonacion de voz zero-shot con un footprint fijo de 764 MiB de VRAM en GPU y 593,5 MiB de la tabla de embeddings descargada a disco NVMe.

La relevancia de esta variante radica en que demuestra la viabilidad de ejecutar un sistema TTS completo con clonacion de voz en hardware edge de bajo consumo (14,5-14,9 W medidos en VDD_IN), con un tiempo hasta el primer audio de 182 ms y una velocidad de 1,2x tiempo real. El modelo puede ejecutarse en modo solo o como sidecar coexistente con un LLM en la misma placa, lo que habilita asistentes de voz locales completamente offline.

La arquitectura combina un Talker de 28 capas y un CodePredictor de 5 capas y 15 cabezas, cuantizados en W4A16 con grupos de 32, junto con un vocoder causal de 12 Hz en precision mixta BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (28 capas) + CodePredictor (5 capas, 15 cabezas) + vocoder causal 12 Hz; transformer con GQA |
| Parametros totales | 0.6B (modelo base Qwen3-TTS-12Hz-0.6B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (ventana maxima de audio: 40,96 s, chunk=256) |
| Tipos de cuantizacion | W4A16 group-32 (Talker y CodePredictor); BF16 precision mixta en vocoder; FP32 en SnakeBeta, normas y tanh final |
| Idiomas soportados | 10: chinese, english, german, italian, portuguese, spanish, japanese, korean, french, russian |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (formato propietario de flare / Hyperflare) |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada del Qwen3-TTS-12Hz-0.6B-Base (commit `5d83992436ea`). La arquitectura consta de tres componentes: un Talker de 28 capas con atencion de grupo de consultas (GQA, `enable_gqa=True` en SDPA), un CodePredictor de 5 capas con 15 cabezas, y un vocoder causal de 12 Hz en precision mixta BF16 con `vocoder_window=4`. Los pesos del Talker y del CodePredictor se cuantizan en W4A16 con grupos de 32, usando kernels GEMV/dequant especificos para SM87 (`libgemma4_sm87`) sin spill de registros.

La tabla de embeddings de texto (`text_embedding`, 764 MiB en origen) se descarga a disco NVMe mediante el mecanismo de offload Engram de Helios en BF16 con identidad, reduciendo la VRAM fija a 764 MiB. El modelo no ha sido reentrenado por FujitsuPolycom: se trata de una preparacion de inferencia (quantizacion + offload + kernels) del modelo base de Qwen. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en streaming con salida en 24 kHz WAV, PCM o FLAC.
- Clonacion de voz zero-shot a partir de 3-10 s de audio de referencia limpio (auto-resampleado a 24 kHz mono).
- Soporte de 10 idiomas: chinese, english, german, italian, portuguese, spanish, japanese, korean, french y russian.
- Modo streaming con tiempo hasta el primer audio de 181,8-183,4 ms.
- Sintesis no streaming mediante el parametro `stream: false`.
- API HTTP compatible con endpoints `/v1/audio/voices` (registro de voces) y `/v1/audio/speech` (sintesis).
- Ejecucion en modo solo o como sidecar coexistente con un LLM en la misma placa Jetson.
- No se menciona soporte de tool calling, agentes ni capacidades de vision o audio de entrada mas alla de la voz de referencia para clonacion.

## Casos de uso

- Asistentes de voz locales offline: el modelo puede ejecutarse como sidecar TTS junto a un LLM en una Jetson Orin Nano 8 GB, ocupando 1,67 GiB dentro de un limite de 2 GiB y dejando ~5,6 GiB para el LLM. Adecuado para dispositivos sin conectividad a la nube.
- Clonacion de voz personalizada en dispositivos edge: registrando una voz de referencia de 3-10 s via `/v1/audio/voices`, el modelo sintetiza cualquier texto con esa voz, util para interfaces de accesibilidad o avatares locales.
- Generacion de audio para lectura de notificaciones o textos largos: con una ventana de 512 tokens (40,96 s de audio) y streaming a 1,2x tiempo real, puede leer parrafos completos de forma fluida en un dispositivo embebido.
- Integracion en robots o kioscos interactivos: el bajo consumo (14,5-14,9 W en VDD_IN) y la latencia de 182 ms permiten respuestas de voz casi instantaneas en interaccion en tiempo real.
- Doblaje o generacion multilingue en edge: el soporte de 10 idiomas permite sintetizar el mismo contenido en distintos idiomas sin salir del dispositivo, util para senalizacion o contenidos turisticos.
- Prototipado de pipelines de voz en Jetson: la API HTTP y el soporte de streaming facilitan la integracion con frameworks de agentes de voz (ASR + LLM + TTS) en un unico nodo edge.

## Benchmarks y rendimiento

| Metrica | Valor medido (rama `ga10b`) |
|---|---|
| Asignacion fija de GPU | 764,0 MiB (0,75 GiB) |
| Recursos cargados (plan cache) | 1,67 GiB (5,61 GiB de MemAvailable libre; 0,33 GiB de margen en 2G) |
| Tiempo de arranque en frio | 3,1 s |
| Tiempo hasta el primer audio (streaming) | 181,8-183,4 ms |
| RTFx extremo a extremo (WAV 24 kHz) | 1,19x-1,23x tiempo real (corto 3,92 s, medio 8,40 s, largo 18,32 s) |
| Contexto / ventana maxima de audio | 512 tokens (40,96 s de audio, chunk=256) |
| Potencia de placa (VDD_IN) y swap | 14,5-14,9 W (delta oc3 = 0, VmSwap = 0 kB) |
| Concurrencia | C=1 |

Las mediciones se realizaron en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, flare `651d2b764989` con `text_embedding` descargado a disco). Las pruebas de verificacion ASR con Parakeet-TDT-0.6B reportan transcripcion casi literal en clips de 8, 20 y 45 palabras, con `speech_to_high_ratio = 11,2x` en clonacion zero-shot, y cero NaN o clipping en las formas de onda.

## Requisitos de hardware

- VRAM fija de GPU: 764 MiB (0,75 GiB) con `text_embedding` descargado a disco NVMe (593,5 MiB en disco).
- Recursos cargados totales: 1,67 GiB en modo sidecar dentro de un limite de 2 GiB.
- Hardware objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b), recomendado Orin Nano Super modo 25 W con `jetson-orin-slim` (MemTotal de 7.940 MiB). Tambien funciona en AGX Orin de 32 GB o 64 GB con JetPack estandar.
- Almacenamiento: SSD NVMe local obligatorio para el offload de `text_embedding` (descarga de ~1,24 GiB / 1,3 GB).
- Runtime: CLI `flare` estandar v0.5.1+ (`651d2b764989` o posterior) con `--embedding-table-storage disk --embedding-table-cache-size 0` y `--memory-limit -200M` (solo) o `2G` (sidecar).
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con vLLM, llama.cpp, Ollama o TGI; el despliegue documentado es exclusivamente con `flare` / Hyperflare.
- Latencia y throughput: 182 ms hasta el primer audio y 1,2x tiempo real segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-0.6B-Jetson-Flare (este) | 0.6B | 512 tokens (40,96 s audio) | 182 ms TTFA, 1,2x RTFx en Jetson Orin Nano | apache-2.0 | Hugging Face (repo 1,3 GB) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0.6B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Concurrencia limitada a C=1: no soporta peticiones concurrentes en la rama `ga10b`.
- Ventana de audio maxima de 40,96 s (512 tokens): textos mas largos requieren troceado en chunks.
- Requiere hardware especifico (Jetson Orin SM87 / ga10b) y el runtime `flare` de Hyperflare; no hay soporte documentado para GPU de consumo ni para otros servidores de inferencia.
- El offload de `text_embedding` a disco NVMe exige un SSD local; sin NVMe el modelo no puede cargarse con el footprint documentado.
- Es necesario pasar `@ga10b` explicitamente hasta que la autodeteccion NVML de Tegra llegue a `flare` estandar.
- Riesgo de alucinacion no evaluado en la informacion disponible; la verificacion ASR reportada es sobre transcripcion de audio sintetizado, no sobre fidelidad semantica del texto.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero el modelo base de Qwen debe verificarse por separado.
- El modelo no ha sido reentrenado por el autor de la ficha; las mejoras son de inferencia (cuantizacion, kernels, offload), por lo que la calidad de sintesis depende del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/Qwen3-TTS-0.6B-Jetson-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Repositorio jetson-orin-slim: https://github.com/local-inference-lab/jetson-orin-slim
