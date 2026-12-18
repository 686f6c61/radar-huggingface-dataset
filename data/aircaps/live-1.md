# AirCaps/live-1

## Resumen

AirCaps AI Live-1 es un modelo de reconocimiento automático del habla (ASR) en streaming disenado especificamente para agentes de voz, con deteccion de turno de palabra (end-of-turn) integrada. Lo desarrolla AirCaps AI, una empresa centrada en modelos de speech-to-text, diarizacion e identificacion de hablantes. El modelo no se distribuye como pesos abiertos: es un servicio solo de API que se consume mediante WebSocket, el servicio de Pipecat o el plugin de LiveKit Agents.

Su relevancia radica en que combina transcripcion en tiempo real con deteccion de fin de turno en un unico modelo, lo que elimina la necesidad de encadenar un VAD y un clasificador de turno externos en pipelines de voz. Soporta nueve idiomas, incluidos hablantes que cambian de idioma a mitad de frase, y publica todos sus resultados con benchmarks abiertos. El precio es de 0,20 dolares por hora de audio, facturado por milisegundo, con cinco horas gratuitas por cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario, solo API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | en, es, fr, de, pt, hi, ja, ko, zh (incluye cambio de idioma a mitad de frase) |
| Licencia | aircaps-ai-api-terms (licencia propietaria de terminos de API) |
| Formato de pesos | no disponible (sin publicacion de pesos; acceso solo por API) |
| Entrada de audio | PCM mono de 16 bits a 16 kHz, en streaming |
| Model ID | `aircaps-live-1` |
| Precio | 0,20 USD por hora de audio, facturacion por milisegundo; 5 horas gratuitas por cuenta |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo, el numero de parametros, los datos de entrenamiento ni las tecnicas de ajuste (RLHF, DPO u otras). La model card unicamente indica que es un modelo propietario que se ejecuta en la nube de AirCaps AI y que integra transcripcion en streaming y deteccion de turno de palabra en un mismo sistema.

La innovacion destacable es precisamente esa integracion: el modelo detecta el final de turno sin depender de un VAD o clasificador separado, lo que reduce la latencia y los errores de corte prematuro. AirCaps publica un benchmark abierto en GitHub (`github.com/aircaps/aircaps-live-1-benchmark`) para respaldar sus cifras.

## Capacidades

- Transcripcion de voz en streaming en tiempo real con finalizacion de transcripcion en milisegundos.
- Deteccion de turno de palabra (end-of-turn) integrada, orientada a agentes de voz.
- Soporte multilingue en nueve idiomas: ingles, espanol, frances, aleman, portugues, hindi, japones, coreano y chino.
- Manejo de hablantes que cambian de idioma a mitad de frase.
- Integracion con Pipecat (`pipecat-aircaps`) y LiveKit Agents (`livekit-plugins-aircaps`).
- Acceso mediante WebSocket con protocolo documentado para configuracion de idioma y ajustes de deteccion de turno.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso, al tratarse de un modelo exclusivamente de ASR.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con transcripcion en streaming y deteccion de fin de turno integrada, lo que permite que el agente de voz responda sin esperas artificiales ni cortes prematuros.
- Agentes de voz en tiempo real: al finalizar la transcripcion en una mediana de 9 ms, es adecuado para pipelines conversacionales donde la latencia percibida es critica.
- Call centers multilingues: soporta nueve idiomas y cambio de idioma a mitad de frase, util en entornos con clientes que alternan idiomas.
- Integracion en pipelines de Pipecat o LiveKit: se instala como servicio de STT dentro de frameworks de agentes de voz ya existentes, sustituyendo la combinacion VAD mas ASR.
- Transcripcion de reuniones y llamadas en streaming: la deteccion de turno permite segmentar intervenciones sin post-procesado adicional.
- Prototipado rapido de asistentes de voz: las cinco horas gratuitas y la facturacion por milisegundo permiten validar casos de uso sin compromiso de infraestructura.
- Sistemas de accesibilidad en tiempo real: transcripcion de voz a texto con baja latencia para subtitulado o asistencia conversacional.

## Benchmarks y rendimiento

| Metrica | AirCaps AI Live-1 | Mejor comparador mostrado |
|---|---|---|
| WER en 9.205 clips de agentes de voz (154.661 palabras) | 3,41 % | ElevenLabs Scribe v3 Live: 4,10 % |
| Transcripcion final tras finalizacion del cliente (mediana / p95 / p99) | 9 ms / 26 ms / 41 ms | no disponible |
| Turnos incompletos cerrados demasiado pronto (Smart Turn v3.2, ingles, 600 ms) | 2,2 % | Deepgram Flux: 28,8 %; AssemblyAI Universal-3.6 Pro: 21,3 % |

Resultados en leaderboards independientes, segun lo publicado el 8 de diciembre de 2026:

- Bluejay Labs MISTT (streaming): puesto 1 de 54, 3,37 % de WER en ingles, 9 ms de mediana hasta el texto final.
- Cekura Speech-to-Text Benchmark: puesto 1 de 29, Elo 1051, 8 ms de mediana.
- Coval STT leaderboard: el mas rapido en p95 (15 ms), 1,5 % de WER.

## Requisitos de hardware

- No aplica para inferencia local: el modelo es solo API y se ejecuta en la nube de AirCaps AI.
- No se requiere VRAM ni GPU en el cliente; unicamente conectividad de red para el WebSocket o el servicio de Pipecat/LiveKit.
- No hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no se publican pesos.
- La latencia depende de la red y del servicio: la model card reporta 9 ms de mediana hasta la transcripcion final tras la finalizacion del cliente, y 15 ms en p95 segun el leaderboard de Coval.
- No se publican datos de throughput ni de capacidad de concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Idiomas | WER (benchmark AirCaps) | Deteccion de turno | Licencia |
|---|---|---|---|---|---|
| AirCaps AI Live-1 | Solo API | 9 | 3,41 % | Integrada | aircaps-ai-api-terms |
| ElevenLabs Scribe v3 Live | API | no disponible | 4,10 % | no disponible | no disponible |
| Deepgram Flux | API | no disponible | no disponible | Si (28,8 % de turnos cerrados pronto) | no disponible |
| AssemblyAI Universal-3.6 Pro | API | no disponible | no disponible | Si (21,3 % de turnos cerrados pronto) | no disponible |

Los datos de comparacion proceden de la propia model card de AirCaps; no se dispone de informacion independiente sobre parametros, contexto ni licencias de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo propietario: no se publican pesos, arquitectura ni datos de entrenamiento, lo que impide auditoria tecnica y despliegue local.
- Dependencia total de la nube de AirCaps AI: sin conexion al servicio no hay inferencia.
- La licencia `aircaps-ai-api-terms` impone condiciones de uso comercial sujetas a los terminos de AirCaps; es necesario revisarlos antes de integrar en produccion.
- El plugin actual de LiveKit abre sesiones solo en ingles, segun la model card; el soporte multilingue completo requiere Pipecat o el WebSocket directo.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas para ASR.
- No se especifican limites de concurrencia, cuotas ni disponibilidad del servicio.
- El precio de 0,20 USD por hora de audio puede resultar elevado en volumenes altos frente a soluciones autoalojadas.
- La informacion de benchmarks proviene en parte de mediciones del propio fabricante; conviene contrastarla con evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AirCaps/live-1
- Documentacion de Live-1: https://aircaps.ai/docs/guides/live-1
- Pagina del modelo: https://aircaps.ai/models/live-1
- Terminos de licencia: https://aircaps.ai/terms
- Integracion con Pipecat: https://aircaps.ai/integrations/pipecat
- Integracion con LiveKit: https://aircaps.ai/integrations/livekit
- Benchmark abierto: https://github.com/aircaps/aircaps-live-1-benchmark
- Leaderboard de speech-to-text: https://aircaps.ai/speech-to-text-leaderboard
- Bluejay Labs MISTT: https://research.getbluejay.ai/benchmarks/mistt/leaderboard?streaming
- Cekura Speech-to-Text Benchmark: https://benchmarks.cekura.ai/stt
- Coval STT leaderboard: https://benchmarks.coval.ai/stt
- Web de AirCaps AI: https://aircaps.ai
- Datasets en Hugging Face: https://huggingface.co/AirCaps
