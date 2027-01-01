# 7silikon/kuhu-tts-v2.5

## Resumen

Kuhu TTS v2.5 es la ultima version de un motor de sintesis de voz (text-to-speech) en streaming desarrollado por 7 Silikon, orientado a llamadas de voz con IA en tiempo real en el mercado indio (+91). Cubre 14 idiomas indios (hindi, ingles, marathi, gujarati, bengali, tamil, telugu, kannada, malayalam, punjabi, odia, assames, urdu) y esta optimizado para latencia ultrabaja mediante MLX sobre Apple Silicon (Metal).

La version 2.5 no introduce un nuevo checkpoint de pesos: los pesos neuronales entrenados de la v2 y la cobertura de los 14 idiomas se mantienen, mientras que las mejoras se centran en el runtime, el planificador de batching, la higiene de voces y la concurrencia. El modelo se publica como una tarjeta de evaluacion propietaria cerrada; los pesos y los estados `.pt` de clonacion de voz no son publicos y el acceso es via API.

Es relevante ahora porque publica datos de benchmark verificables y reproducibles (dataset de 174 WAV frios, CSV y JSON) medidos en un unico portatil Apple M1 Pro sin GPU dedicada, mostrando una latencia de primer frame de GPU de 6,96 ms en P50 (28 % inferior a v2.0) y un factor de tiempo real de 13,4x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor neural propietario, runtime MLX sobre Apple Silicon Metal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (texto de entrada a sintetizar; la ventana no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 14: hi, en, mr, gu, bn, ta, te, kn, ml, pa, or, as, ur (con soporte de hinglish) |
| Licencia | proprietary-all-rights-reserved (licencia "other", terminos en 7silikon.com/terms) |
| Formato de pesos | no disponible (pesos privados; libreria MLX; no se distribuyen ficheros de pesos publicos) |

## Arquitectura y entrenamiento

No se ha publicado el detalle de arquitectura interna ni la composicion del dataset de entrenamiento. Lo que si documenta la model card es que la v2.5 no cambia el checkpoint neuronal entrenado respecto a la v2.0 ("the underlying v2 trained neural voice weights and 14-language Indian coverage did not change"), de modo que las mejoras son de ingenieria de runtime: reduccion del coste de la primera trama en GPU, planificador de concurrencia y limpieza de fuentes de voz.

El sistema se ejecuta sobre MLX, el framework de computo de Apple para Apple Silicon, con sintesis en Metal. Las innovaciones tecnicas destacadas son: pre-roll consonant-safe de 10 ms con fade-in de 2 ms para evitar clics, una gracia de inactividad de 2,5 ms para permitir batching, y un umbral auditivo estricto de -40 dBFS para medir latencia audible real. La model card no mentiona RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Sintesis de voz en streaming con latencia ultrabaja (primer frame de GPU en 6,96 ms P50).
- Cobertura de 14 idiomas indios, con soporte especifico de hinglish (mezcla hindi-ingles).
- Seis voces de estudio (6/6 limpias, segun el informe) con la opcion de estados `.pt` para clonacion de voz (privados).
- Batching concurrente verificado hasta C=48 peticiones HTTP sin cache (con degradacion abrupta desde 49).
- Factor de tiempo real de 13,4x (genera audio ~13,4 veces mas rapido que la reproduccion en tiempo real).
- Serializacion de salida PCM streaming sobre HTTP.
- No se documenta tool calling, function calling, agentes ni capacidades multimodales (el modelo es exclusivamente TTS).

## Casos de uso

- Agentes de voz para llamadas en India (+91): el motor sintetiza respuestas en hindi, ingles, tamil, telugu, etc. con ~22 ms hasta audio audible, lo que evita silencios perceptibles y hace viable la conversacion natural en tiempo real.
- Atencion al cliente telefonica automatizada: con batching hasta 48 conexiones concurrentes y streaming HTTP, un solo portatil Apple Silicon puede atender llamadas simultaneas en varios idiomas indios sin infraestructura de GPU dedicada.
- Generacion de avisos y mensajes personalizados en idiomas regionales: la cobertura de 14 idiomas permite producir locuciones automaticas para notificaciones bancarias, sanitarias o de logistica en el idioma del usuario.
- IVR interactivo y enrutamiento telefónico: los tiempos de primer byte (11,72 ms P50) permiten que la respuesta sintetizada empiece antes de que el usuario perciba latencia, reduciendo abandonos en menus de voz.
- Prototipado y produccion local en Apple Silicon: al ejecutarse sobre MLX, desarrolladores pueden probar sintesis de voz para mercados indios en un MacBook sin depender de servicios cloud ni WAN (latencia cero de red externa).
- Integracion en pipelines de contenido hablado: resumenes, audiolibros cortos o podcast autogenerado en hindi o hinglish, aprovechando el RTF de 13,4x para generar audio mucho mas rapido que la duracion real.
- Evaluacion comparativa de motores TTS: el dataset publico de 174 WAV frios, 4 CSV y JSON permite reproducir y auditar latencias frente a alternativas como Sarvam Bulbul, ElevenLabs o Murf.

## Benchmarks y rendimiento

Medido en un Apple M1 Pro (MacBookPro18,1, GPU Metal de 16 nucleos, 32 GB de memoria unificada, alimentacion por red, `cache=0/144`):

| Metrica | P50 | P90 | P95 | Min | Max |
|---|---:|---:|---:|---:|---:|
| GPU 1st Frame | 6,96 ms | 7,52 ms | 7,89 ms | 6,52 ms | 9,80 ms |
| 1st PCM TTFB (HTTP) | 11,72 ms | 12,40 ms | 13,11 ms | 11,29 ms | 17,37 ms |
| Starting Silence | 10,0 ms | 10,0 ms | 10,0 ms | 10,0 ms | 20,0 ms |
| 1st Audible (-40 dBFS) | 21,72 ms | 22,52 ms | 23,57 ms | 21,29 ms | 31,95 ms |
| Real-Time Speed (RTF) | 0,0749 (13,4x) | 0,0778 | — | — | 0,0894 |
| Outliers (aud > 80 ms) | 0 / 144 | — | — | — | — |

Evolucion de versiones:

| Metrica | Kuhu v1 | Kuhu v2.0 | Kuhu v2.5 | Delta v2.0 -> v2.5 |
|---|---:|---:|---:|---:|
| GPU 1st Frame P50 (B=1) | 11,7 ms | 9,67 ms | 6,96 ms | -28 % |
| Amit FP32 1st Frame P50 | N/A | 16,3 ms | 6,96 ms | -57 % (2,34x) |
| Throughput tiempo real | ~10x | 11,4x | 13,4x | +17,5 % |
| B=30 Mixed GPU P90 (sin cache) | N/A | 123,8 ms | 71,7 ms | -42 % (1,73x) |
| B=30 Mixed Audible P90 | 207,2 ms | 202,7 ms | 120,94 ms | -40 % |
| Concurrencia HTTP max segura | B=30 | B=30 mixed | C=48 | nuevo techo |

Comparativa frente a motores competidores (Nov 2026, incluida latencia de red desde Delhi):

| Motor | First Byte / Frame P50 | First Sound P50 | First Sound P90 |
|---|---:|---:|---:|
| Kuhu v2.5 (GPU, local) | 6,96 ms | 16,96 ms | 17,52 ms |
| Kuhu v2.5 (HTTP, local) | 11,72 ms | 21,72 ms | 22,52 ms |
| Twenty2 (Shiprocket) | 43 ms | 216 ms | N/A |
| Cartesia Sonic 3.6 | 76 ms | 209 ms | N/A |
| Murf Falcon 2.1 | 94 ms | 129 ms | N/A |
| Smallest.ai Lightning v3.1 | 155 ms | 221 ms | N/A |
| ElevenLabs Flash v2.5 | 182 ms | 204 ms | N/A |
| Sarvam Bulbul v3 | 188 ms | 330 ms | N/A |
| Sarvam Bulbul v4 Flash | 190 ms | 310 ms | N/A |
| Gnani Timbre v3.0 | 213 ms | 278 ms | N/A |
| ElevenLabs v4 Turbo | 220 ms | 260 ms | N/A |
| Fish Audio Drama 3 | 357 ms | 396 ms | N/A |
| OpenAI gpt-4o-mini-tts | 757 ms | 1.053 ms | N/A |

No se han publicado metricas de calidad subjetiva (MOS) ni de inteligibilidad (WER) en la informacion disponible. La comparativa de Kuhu mide sin cache y en local, mientras que los competidores incluyen red WAN, por lo que la comparacion no es completamente homogenea.

## Requisitos de hardware

- Hardware de referencia del benchmark: Apple M1 Pro (16 nucleos GPU Metal, 32 GB de memoria unificada).
- VRAM estimada de inferencia: no disponible; el informe indica un pico de memoria de 2,51 GB para B=30.
- GPU recomendadas: Apple Silicon (M1 Pro como minimo recomendado por el propio benchmark); no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en consumer hardware: si, en portatiles Apple Silicon con memoria unificada; no hay datos para GPU NVIDIA consumer.
- Opciones de despliegue: runtime MLX de Apple con servidor HTTP local y streaming PCM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,96 ms GPU 1st Frame P50, 11,72 ms TTFB HTTP P50, RTF 0,0749 (13,4x), concurrencia HTTP verificada C=48 sin cache.

## Comparativa con modelos similares

| Modelo | Idiomas indios | Latencia 1st Sound P50 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kuhu TTS v2.5 | 14 | 21,72 ms (HTTP local) | propietaria, todos los derechos reservados | solo API |
| Sarvam Bulbul v4 Flash | foco en idiomas indios (no detallado) | 310 ms (WAN) | no disponible | API cloud |
| ElevenLabs Flash v2.5 | multilingue global | 204 ms (WAN) | propietaria | API cloud |
| Smallest.ai Lightning v3.1 | idiomas indios (no detallado) | 221 ms (WAN) | no disponible | API cloud |

Advertencia: las cifras de los competidores incluyen latencia de red desde Delhi y las de Kuhu son locales (sin WAN), por lo que no son directamente comparables. No hay datos de parametros ni de arquitectura de ninguno de los cuatro en la informacion disponible.

## Limitaciones y advertencias

- Licencia propietaria con todos los derechos reservados: no se concede permisologia alguna para reutilizacion, redistribucion ni entrenamiento. El uso comercial requiere contrato con 7 Silikon via API.
- Los pesos y los estados de clonacion de voz `.pt` son privados; el modelo no puede ejecutarse localmente a partir del repositorio de Hugging Face.
- La model card es una tarjeta de evaluacion, no un modelo descargable; cualquier integracion depende del servicio de pago (desde 0,50 INR/min en agentes de voz).
- Sin datos publicados de sesgo, alucinacion acustica, MOS ni tasas de error de pronunciacion.
- El benchmark se ha medido en un unico Apple M1 Pro y con 144 muestras; la generalizacion a otros equipos o cargas no esta verificada.
- La concurrencia tiene un techo abrupto: funciona hasta C=48 y degrada desde C=49.
- La comparativa publicada frente a competidores mixa latencias locales con latencias WAN, por lo que puede sobrestimar la ventaja real en despliegue cloud.
- No se documenta soporte para hardware NVIDIA ni para aceleradores cloud, lo que limita su uso fuera de Apple Silicon.

## Enlaces

- Hugging Face (tarjeta del modelo): https://huggingface.co/7silikon/kuhu-tts-v2.5
- Blog de benchmark (v1 vs v2.0 vs v2.5 vs 11 motores): https://7silikon.com/blogs/kuhu-tts-v2-5-latency-concurrency-benchmark-report
- Informe tecnico en Zenodo (DOI): https://doi.org/10.5281/zenodo.25733367
- Repositorio GitHub de benchmark: https://github.com/semanticsumit/kuhu-tts-v2.5-benchmark
- Dataset publico de verificacion: https://huggingface.co/datasets/7silikon/kuhu-tts-v2.5-benchmark
- JSON de benchmark legible por maquina: https://7silikon.com/api/public-media/benchmarks/kuhu-tts-v2.5-benchmark.json
- Pagina de modelos y API: https://7silikon.com/models/tts
- Terminos de licencia: https://7silikon.com/terms
- Agentes de voz (servicio): https://7silikon.com/ai-voice-agents
