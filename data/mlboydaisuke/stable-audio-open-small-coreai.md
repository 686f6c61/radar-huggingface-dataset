# mlboydaisuke/Stable-Audio-Open-Small-CoreAI

## Resumen

Stable Audio Open Small Core AI es un port comunitario del modelo de generacion de audio por texto `stabilityai/stable-audio-open-small` (desarrollado originalmente por Stability AI junto con Arm) al runtime Core AI de Apple, la evolucion de Core ML en iOS 27 y macOS 27. El modelo genera clips de audio de aproximadamente 11,9 segundos a 44,1 kHz en estereo a partir de un prompt textual, ejecutandose integramente en dispositivo sobre Apple Silicon (GPU o Neural Engine).

Tecnicamente es un modelo de difusion latente con arquitectura DiT (diffusion transformer) condicionada por un encoder de texto T5-base y un VAE Oobleck para decodificar el latente a forma de onda. Esta destilado mediante ARC (adversarial relative consistency) para generacion en pocos pasos: solo 8 pasos de rectified flow, sin CFG ni KV cache, lo que permite generar ~11,9 s de audio en ~0,4 s en una GPU M4 Max (unas 30 veces mas rapido que tiempo real).

Su relevancia radica en ser el primer modelo de generacion musical/audio del catalogo Core AI, empaquetado en bundles `.aimodel` de fp16 (~1,0 GB) que se ejecutan localmente sin conexion, orientado a aplicaciones iOS/macOS que necesitan sintesis de audio privada y de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente: DiT (diffusion transformer) + encoder T5-base + VAE Oobleck |
| Parametros totales | ~861M (DiT 651M + conditioner 210M; VAE no desglosado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (condicionamiento T5 de 64 tokens) |
| Tipos de cuantizacion | fp16 (bundles `sa_cond_fp16b`, `sa_dit_fp16`, `sa_vae_fp16`) |
| Idiomas soportados | No disponible (prompts en ingles segun el ejemplo de la model card) |
| Licencia | stability-ai-community (licencia "other") |
| Formato de pesos | `.aimodel` (bundles Core AI); repo de 2,1 GB |

## Arquitectura y entrenamiento

El pipeline tiene tres componentes encadenados. Primero, un encoder T5-base con un "number conditioner" que recibe `input_ids`, `attention_mask` y un parametro `seconds_norm`, y produce el condicionamiento cruzado (`cross_attn_cond` de forma [1,65,768]), un embedding global y una mascara. Segundo, un DiT que parte de ruido gaussiano y ejecuta 8 pasos de rectified flow con un schedule fijo `[1.0, 0.9944, 0.9845, 0.9579, 0.8909, 0.7455, 0.5125, 0.2739] → 0`, aplicando la actualizacion euler `x = x + (t_next − t)·v`. Tercero, un VAE Oobleck que decodifica el latente [1,64,256] a audio estereo de forma [1,2,524288] a 44,1 kHz.

El modelo esta destilado con ARC para generacion en pocos pasos, por lo que funciona con `cfg_scale 1.0` (sin classifier-free guidance) y sin KV cache. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF/DPO; el port es una cuantizacion/exportacion del checkpoint base de Stability AI, no un reentrenamiento.

## Capacidades

- Generacion de audio a partir de texto (text-to-audio) de hasta ~11,9 segundos por clip.
- Salida estereo a 44,1 kHz en formato WAV.
- Generacion musical: loops de bateria, generacion por BPM y genero (el ejemplo de la model card es "128 BPM tech house drum loop").
- Generacion de efectos de sonido y ambientes a partir de descripcion textual.
- Control de duracion mediante el parametro `seconds` (hasta la ventana de ~11 s).
- Inferencia completamente en dispositivo (on-device) en GPU o Neural Engine de Apple Silicon.
- Generacion en pocos pasos (8 pasos de rectified flow), sin CFG.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente; es un modelo puramente generativo de audio.

## Casos de uso

- Generacion de loops musicales en apps de produccion: un DAW para iOS/macOS puede sintetizar loops de bateria o bases a partir de un prompt ("128 BPM tech house drum loop") en ~0,4 s, permitiendo iteracion casi instantanea sin salir del dispositivo.
- Aplicaciones de musica generativa offline: apps de creatividad musical que funcionan sin conexion y sin enviar prompts a la nube, gracias a que los bundles `.aimodel` se ejecutan localmente (~1,0 GB en Mac).
- Diseno de efectos de sonido para videojuegos y prototipado: generacion rapida de SFX y ambientes de ~11 s que se pueden encadenar o recortar en el pipeline de audio del juego.
- Prototipado de bandas sonoras y maquetas: compositores que necesitan bocetos rapidos de ideas musicales a partir de descripciones textuales, con privacidad total al no requerir servidor.
- Funciones de accesibilidad y personalizacion: generacion de tonos, alarmas o ambientes personalizados por prompt dentro de una app, con latencia inferior al segundo en M4 Max.
- Demos y pruebas de concepto de audio generativo en Apple Silicon: el runner `music-cli` de CoreAIKit permite generar WAV desde linea de comandos, util para evaluar el modelo en pipelines de investigacion o CI sin GPU dedicada.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (M4 Max, GPU):

| Metrica | Valor |
|---|---|
| DiT (8 pasos) | ~200 ms (25 ms/paso) |
| Decodificacion VAE | ~185 ms |
| Total | ~0,4 s para ~11,9 s de audio (~30x tiempo real) |
| Tamano en fp16 | ~1,0 GB (DiT 651M + conditioner 210M) |
| Demo en iPhone 17 Pro | 12 s de audio en ~1 s |

No se han publicado resultados de benchmarks de calidad (FAD, CLAP score, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: ~1,0 GB en fp16 para los bundles (repo completo de 2,1 GB); primera ejecucion descarga ~1.060 MB en Mac.
- GPU recomendadas: Apple Silicon con GPU o Neural Engine (M4 Max medido en la model card; iPhone 17 Pro para la demo movil). No hay soporte documentado para GPUs NVIDIA/AMD.
- Cabe en hardware consumer Apple Silicon (Mac con chip M-series, iPhone reciente); no aplica a GPUs de escritorio convencionales.
- Opciones de despliegue: runtime Core AI (iOS 27 / macOS 27), exportacion con `coreai-torch` / `coreai.llm.export`, y el kit CoreAIKit 0.8.0 (SPM) con ejemplo `Examples/Music` (GUI + CLI `music-cli`).
- Latencia y throughput: ~0,4 s por clip de ~11,9 s en M4 Max GPU (~30x tiempo real); ~1 s por 12 s de audio en iPhone 17 Pro. Medir en Release: Debug es ~3x mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio Open Small Core AI (este) | ~861M (DiT 651M + cond 210M) | ~11,9 s por clip, 44,1 kHz estereo | ~0,4 s/clip en M4 Max (~30x RT) | stability-ai-community | Hugging Face, runtime Core AI |
| stabilityai/stable-audio-open-small (base) | No disponible en la informacion | ~11 s, 44,1 kHz | No disponible | stability-ai-community | Hugging Face (PyTorch) |
| Stable Audio Open (version grande) | No disponible en la informacion | No disponible | No disponible | stability-ai-community | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros proveedores (por ejemplo, modelos de audio de Meta o Google); se indica como no disponible.

## Limitaciones y advertencias

- Ventana de generacion limitada a ~11,9 segundos por clip; no genera piezas largas de forma nativa.
- El condicionamiento textual usa T5 con 64 tokens, lo que limita la complejidad de los prompts.
- No hay datos publicados de sesgos, calidad musical objetiva ni evaluacion de alucinacion en prompts; el riesgo de resultados pobres o no fieles al prompt existe y debe validarse por caso de uso.
- Licencia `stability-ai-community` (categoria "other"): es necesario revisar sus terminos antes de uso comercial; no es una licencia permisiva tipo Apache/MIT.
- Depende del runtime Core AI de Apple (iOS 27 / macOS 27) y de Xcode 27 (build 27A266a recomendado); no es portable a otros ecosistemas sin reexportar.
- Requiere medir en Release: en Debug el rendimiento cae ~3x.
- Al ser un port comunitario (autor `mlboydaisuke`), no cuenta con el soporte oficial de Stability AI para esta variante concreta.
- No soporta tool calling, agentes, vision ni otras modalidades; su unico proposito es text-to-audio.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Stable-Audio-Open-Small-CoreAI
- Modelo base: https://huggingface.co/stabilityai/stable-audio-open-small
- Licencia: https://huggingface.co/stabilityai/stable-audio-open-small/blob/main/LICENSE
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- CoreAIKit 0.8.0 (tag): https://github.com/john-rocky/coreai-kit/tree/0.8.0
- Ejemplo Music (GUI + CLI): https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/Music
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/Music/Sources/QuickStart.swift
- Cookbook: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark: https://devicemark.github.io/
- Demo GIF: https://huggingface.co/mlboydaisuke/Stable-Audio-Open-Small-CoreAI/resolve/main/demo.gif
