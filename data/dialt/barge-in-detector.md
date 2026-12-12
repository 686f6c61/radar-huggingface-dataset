# Dialt/barge-in-detector

## Resumen

Trelis Barge-In Detector es un componente de software para agentes de voz conversacionales que detecta interrupciones del usuario (barge-in) durante la reproduccion del asistente y las distingue de retroalimentaciones verbales (backchannels) que no deben cortar la respuesta. Lo desarrolla Trelis y se distribuye bajo licencia Apache 2.0. El repositorio incluye el detector de actividad de voz (VAD) Silero, la logica de armado de reproduccion, el reflejo de respuesta temprana de un segundo, un clasificador aprendido y un aislador de voz FT8 con su runtime nativo.

El problema que resuelve es concreto: en un agente de voz, cualquier sonido del usuario no equivale a una interrupccion. Un "si", "vale" o "mm" (backchannel) debe permitir que el asistente siga hablando, mientras que una frase nueva debe detener la reproduccion y procesar la entrada. El modelo empaqueta esa decision como una libreria Python con una API de streaming basada en eventos (`speech_onset`, `barge`, `speech_over`) sobre PCM16 mono a 16 kHz.

La relevancia actual viene de la proliferacion de agentes de voz en tiempo real, donde la latencia y la falsa interrupcion son los dos fallos mas visibles para el usuario. El detector no es un modelo generativo: es un pipeline de senal mas clasificador, pensado para ejecutarse en CPU y para integrarse en el bucle de audio de una aplicacion existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de audio: VAD Silero + clasificador aprendido sobre base Moonshine Tiny + aislador de voz FT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de analisis de hasta 2 s de contexto de microfono para el clasificador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (base Moonshine Tiny bajo MIT) |
| Formato de pesos | repositorio con runtime nativo y manifiesto de hashes; no se especifica safetensors/GGUF |

## Arquitectura y entrenamiento

El sistema es una cascada de procesamiento de audio en tiempo real. Primero, un aislador de voz FT8 (epoch-20) suprime habla de fondo y ruido antes del VAD y del clasificador. Despues, un guard basado en Silero VAD exige cinco tramas consecutivas de 32 ms con probabilidad igual o superior a 0.8 para confirmar habla. Durante los primeros 1000 ms de una respuesta nueva, esa confirmacion dispara un evento `barge` con razon `early_vad` sin pasar por el clasificador (reflejo de respuesta temprana, configurable con `reflex_window_ms`). Pasada esa ventana, las confirmaciones puntuan hasta dos segundos de contexto de microfono y un score igual o superior a 0.5 dispara la razon `classifier`. No existe fallback basado solo en duracion.

El clasificador se apoya en una base Moonshine Tiny (MIT) que el cargador descarga por separado. El repositorio incluye el runtime nativo del aislador FT8, que verifica hashes SHA-256 del modelo y de la libreria nativa antes de cargar codigo; el SHA-256 del modelo es `d4b2cdb7e9425120dc59ce50fb5413dda0f327e36895e44da9cd54500f2b6a71`. El runtime nativo requiere Linux x86-64 con glibc. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de interrupcion (barge-in) durante la reproduccion del asistente, con cierre de episodio cuando la senal cae 550 ms por debajo del umbral suavizado del VAD.
- Clasificacion de backchannels frente a interrupciones reales mediante puntuacion del clasificador (umbral 0.5).
- Reflejo de respuesta temprana de 1000 ms para cortar respuestas largas con baja latencia.
- Aislamiento de voz integrado (FT8) para suprimir habla de fondo y ruido antes de la deteccion.
- API de streaming basada en eventos (`speech_onset`, `barge`, `speech_over`) con marcas de tiempo en milisegundos desde `playback_started()`.
- Control de armado de reproduccion: `playback_started()`, `playback_stopped()` y `playback_started(new_reply=False)` para contextos nuevos sin reabrir el reflejo.
- Integracion con audio PCM16 little-endian, mono, 16 kHz, en trozos de muestra completa.
- Soporte de ejecucion en CPU con Python 3.12 y `uv`; pruebas de contrato incluidas (`test_barge_detector`, `test_voice_isolation`).
- No soporta vision, audio generativo, tool calling ni razonamiento multi-paso: es un componente de deteccion, no un LLM.

## Casos de uso

- Agentes de voz en atencion al cliente: el detector permite que el usuario interrumpa al asistente a mitad de frase y que la aplicacion detenga la reproduccion y procese la nueva peticion, mientras los "si" o "vale" no cortan la respuesta.
- Asistentes telefonicos con TTS largo: el reflejo de 1000 ms evita que el usuario espere a que termine una locucion extensa antes de poder corregir un dato.
- Sistemas de reservas y verificacion de identidad por voz: el clasificador reduce falsos cortes cuando el usuario asiente o confirma con retroalimentacion breve mientras el agente enumera opciones.
- Integracion en pipelines de agentes en tiempo real: la API de eventos encaja en un worker dedicado, separado del callback de audio o del bucle asincrono, con armado solo durante audio audible comprometido.
- Entornos con ruido de fondo (call centers, oficinas): el aislador FT8 suprime habla ajena antes del VAD, reduciendo activaciones espurias por conversaciones cercanas.
- Evaluacion y monitorizacion de calidad de agentes de voz: los eventos con marcas de tiempo permiten medir tasas de interrupcion, latencia de corte y falsos positivos en grabaciones de sesiones.
- Prototipado en CPU: al ejecutarse sin GPU, sirve para validar la logica de barge-in antes de invertir en infraestructura de inferencia.

## Benchmarks y rendimiento

La model card menciona una evaluacion historica de replay de TurnBench (SesameAI Labs) con fecha 26 de octubre de 2026, pero el texto proporcionado se interrumpe en "all 38" y no incluye cifras completas. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el setup documentado esta probado en Linux con Python 3.12, PyTorch 2.11.0 y torchaudio 2.11.0 (ruedas CPU).
- El runtime nativo del aislador FT8 requiere x86-64 Linux con glibc; no se documenta soporte para macOS, Windows nativo ni ARM.
- No se especifica VRAM ni uso de GPU: el componente esta disenado para ejecutarse sin acelerador.
- Despliegue como libreria Python (`barge_detector`, `voice_isolation`) dentro de la aplicacion de audio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de componente.
- Latencia y throughput: no disponibles. La ventana de analisis del clasificador es de hasta 2 s de contexto y el reflejo temprano actua en los primeros 1000 ms de la respuesta.

## Comparativa con modelos similares

| Componente | Tipo | Licencia | Idiomas | Enfoque |
|---|---|---|---|---|
| Trelis Barge-In Detector | VAD + clasificador + aislador | Apache 2.0 | en | Deteccion de interrupcion y backchannel en agentes de voz |
| Silero VAD | VAD neuronal | MIT (segun proyecto original) | multiidioma | Deteccion de actividad de voz, sin clasificacion de interrupcion |
| Trelis Voice Isolator | Aislador de voz | no disponible en la informacion | no disponible | Aislamiento de voz para escucha/ASR, versionado por separado |
| TurnBench (SesameAI Labs) | Benchmark | no disponible | en | Evaluacion de turnos conversacionales, no es un modelo |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el comportamiento con otros idiomas no esta documentado.
- El aislador FT8 es agresivo y puede eliminar palabras del interlocutor dichas en voz baja; la propia model card recomienda mantener el ASR en un flujo separado, crudo o con un aislador menos agresivo evaluado de forma independiente.
- El aislador FT8 esta pensado para deteccion de interrupcion, no para escucha; el repositorio Trelis Voice Isolator es la version separada para ese uso y su actualizacion no cambia los bytes de FT8 empaquetados.
- Los tiempos de evento no compensan el retardo del modelo nativo.
- El runtime nativo exige Linux x86-64 con glibc; no hay soporte documentado para otras plataformas.
- Las llamadas deben serializarse en un hilo de trabajo, fuera del callback de audio en tiempo real o del bucle asincrono.
- El armado debe hacerse solo mientras hay audio audible comprometido, no durante la generacion de TTS ni con respuestas especulativas pendientes.
- No hay fallback basado solo en duracion: si el clasificador no supera 0.5 y no se activa el reflejo, no se dispara `barge`.
- Riesgo de falsos positivos y negativos en entornos ruidosos o con habla solapada; no se documentan tasas de error en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la base Moonshine Tiny se distribuye bajo MIT y el cargador la descarga por separado; conviene revisar los avisos de terceros (`THIRD_PARTY_NOTICES.md`).
- El repositorio muestra 0.0 GB de tamano, lo que sugiere que los pesos y el runtime se descargan o referencian aparte; para instalaciones reproducibles se recomienda descargar a un hash de commit completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dialt/barge-in-detector
- Base Moonshine Tiny: https://huggingface.co/UsefulSensors/moonshine-tiny
- Trelis Voice Isolator: https://huggingface.co/Trelis/voice-isolator
- TurnBench (SesameAI Labs): https://github.com/SesameAILabs/turnbench
