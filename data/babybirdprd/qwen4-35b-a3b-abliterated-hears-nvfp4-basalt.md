# babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt es un paquete de inferencia en un unico fichero (formato Basalt) que combina el modelo de lenguaje Qwen4-35B-A3B —en su variante "abliterated" y cuantizada en NVFP4— con un adaptador de audio ("oreja") que permite entrada de voz directa, sin pipeline de speech-to-text intermedio. Lo publica el usuario babybirdprd y se apoya en el modelo base Qwen/Qwen4-35B-A3B, en el encoder de audio de Qwen/Qwen3-Omni-30B-A3B-Instruct y en los drafters de RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo resuelve el problema de añadir comprension de audio en streaming a un LLM MoE de gran tamano sin necesidad de un sistema ASR separado: el audio entra por un encoder extraido de Qwen3-Omni (4,5 GB, expertos en FP8) y se proyecta mediante un adaptador de 235 MB entrenado especificamente para este modelo, insertado tras la cuarta capa. Incluye ademas un detector de pausas de 8 KB que estima la probabilidad de que el hablante haya terminado.

Su relevancia actual radica en que demuestra un despliegue practico de un MoE de ~35B con cuantizacion NVFP4 en una GPU consumer RTX 50-series de 16 GB, con latencias de primera palabra de ~222 ms y soporte de contexto de hasta 32.768 tokens (con KV cache en int8). La version 2 del adaptador de audio, de diciembre de 2026, incorpora ~40 horas adicionales de habla (reuniones, comandos de voz, acentos, ruido y eco) y reduce los errores de palabra a la mitad en reuniones y comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) + encoder de audio de Qwen3-Omni-30B-A3B-Instruct (primeras cinco capas thinker) + adaptador de audio |
| Parametros totales | 35B nominales en el nombre del modelo (A3B: ~3B activos); el fichero completo ocupa 39.151.739.088 bytes (~39,15 GB) |
| Parametros activos | ~3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 32.768 tokens con `--kv int8` (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; FP8 para los expertos del encoder de audio |
| Idiomas soportados | Ingles unicamente (entrenado y probado solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`), libreria `basalt` |

## Arquitectura y entrenamiento

El componente de lenguaje es un transformer MoE de Qwen4-35B-A3B (aproximadamente 35B parametros totales y ~3B activos) en version "abliterated", es decir, con el comportamiento de rechazo reducido respecto al modelo original. Se distribuye cuantizado en NVFP4 e incluye los drafters de decodificacion especulativa, la torre de vision y el tokenizador, copiados byte a byte del paquete `Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt`. El uso de drafters (procedentes de RadixArk/Qwen4-35B-A3B-Dflash2) indica decodificacion especulativa para acelerar la generacion.

La parte de audio combina un encoder (`audio/ear`, 4,5 GB) extraido del encoder de audio y las cinco primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct, con expertos en FP8, y un adaptador (`audio/adapter`, 235 MB) entrenado para este modelo que traduce la representacion acustica a algo que Qwen4 puede consumir, insertado tras la cuarta capa. Un detector de pausas (`audio/pause`, 8 KB) estima la probabilidad de fin de turno. La version 2 del adaptador y del detector, de 21 de diciembre de 2026, se entreno con ~40 horas adicionales de habla respecto a la version 1 (reuniones, comandos de voz, multiples acentos, ruido y eco). No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (heredadas de Qwen4-35B-A3B).
- Comprension de audio directa: entrada de voz sin pipeline ASR intermedio ("audio-text-to-text").
- Escucha en streaming: puede procesar audio mientras se habla, emitir transcripciones y estimar la probabilidad de que el hablante haya terminado.
- Entrada multimodal de texto, imagenes y video (segun la model card, "text, pictures and video work as before").
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no se detallan explicitamente; el modelo base Qwen4-35B-A3B es un LLM de proposito general.
- Capacidades multilingues: limitadas a ingles; no se entreno ni probo ningun otro idioma.
- Modo de pensamiento ("thinking"): el autor indica que las mediciones se hicieron con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento activable.
- Variante "abliterated": menor tasa de rechazo que el modelo original; existe una version con el comportamiento original de Qwen (`Qwen4-35B-A3B-Hears-NVFP4-Basalt`).

## Casos de uso

- Asistente de voz local en tiempo real: el modelo acepta audio WAV por la API compatible con OpenAI (`/v1/chat/completions` con `input_audio`) y responde en ~222 ms de mediana hasta la primera palabra, lo que lo hace adecuado para interfaces conversacionales en una RTX 50-series de 16 GB.
- Transcripcion de reuniones y comandos de voz: la version 2 del adaptador se entreno con ~40 horas adicionales de reuniones, comandos y acentos, y reduce a la mitad los errores de palabra en esas categorias; se puede usar para generar transcripciones y actuar sobre ellas.
- Automatizacion de escritorio por voz: el detector de pausas permite segmentar comandos hablados y disparar acciones; el autor recomienda pedir primero una transcripcion y actuar sobre ella para evitar errores con correcciones dentro de la frase.
- Atencion al cliente por voz en ingles: el modelo gestiona audio de hasta 5 minutos por entrada y mantiene contexto de hasta 32.768 tokens con KV en int8, suficiente para conversaciones multi-turno con historial largo.
- Analisis de audio junto con imagen y video: al conservar la torre de vision y las capacidades multimodales del modelo base, permite consultas que combinan una grabacion de voz con capturas o video.
- Asistente de accesibilidad: dictado y control por voz en local, sin depender de servicios ASR en la nube, con todo el procesamiento en una GPU consumer.
- Prototipado de agentes de voz con decodificacion especulativa: los drafters incluidos aceleran la generacion, util en entornos de desarrollo donde se itera sobre prompts y flujos de agente.

## Benchmarks y rendimiento

Resultados medidos por el autor con este fichero a traves de la API de Basalt, en una RTX 5060 Ti (16 GB), con thinking desactivado y cada grabacion enviada completa:

| Prueba | Version 1 | Version 2 |
|---|---|---|
| 40 preguntas habladas (voces sinteticas) | 39/40 correctas | 40/40 correctas |
| Errores de palabra al pedir transcripcion | 0 en 320 palabras | 0 en 320 palabras |
| Latencia peticion -> primera palabra | 225 ms (mediana) | 222 ms (mediana) |

En modo streaming, la version 1 tardo 142 ms desde el final del sonido hasta la primera palabra; la version 2 no se midio de esa forma. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA RTX 50-series obligatoria (por el uso de NVFP4); 16 GB de VRAM son suficientes.
- RAM del sistema: 32 GB o mas (el proceso usa ~20 GB).
- Almacenamiento: SSD con 40 GB libres.
- VRAM del encoder de audio: ~5 GB; en una tarjeta de 16 GB, las respuestas de texto son un 12-17% mas lentas mientras la oreja esta cargada. Se puede descargar con `POST /v1/audio/unload` (~1 segundo) y se recarga automaticamente con el siguiente audio.
- Software: build `v0.9.0-audio` de la rama `qwen4-lora-speech` del fork `stepupgaming/basalt` (Basalt 0.9.0), Python gestionado con `uv`, cuBLAS de CUDA 13 y drivers NVIDIA actualizados. Solo se ha ejecutado en Windows; la build de Linux arranca pero no se ha probado con el modelo.
- Despliegue: servidor Basalt con chat web en `http://127.0.0.1:8080` y API compatible con OpenAI en `/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~222 ms de mediana hasta la primera palabra (peticion completa); 142 ms en streaming medido en la version 1. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt | ~35B totales / ~3B activos (MoE) | 32.768 tokens (KV int8) | Si (encoder Qwen3-Omni + adaptador) | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-Abliterated-NVFP4-Basalt (Shockem) | ~35B totales / ~3B activos (MoE) | No disponible | No | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen3-Omni-30B-A3B-Instruct | ~30B totales / ~3B activos (MoE) | No disponible | Si (modelo Omni completo) | No disponible | Hugging Face |
| Qwen4-35B-A3B-Hears-NVFP4-Basalt | ~35B totales / ~3B activos (MoE) | 32.768 tokens (KV int8) | Si, con comportamiento original de Qwen | Apache 2.0 | Hugging Face, formato Basalt |

La diferencia clave frente a los otros paquetes Qwen4 es la integracion del audio en un unico fichero; frente a Qwen3-Omni, este modelo usa el encoder de Omni pero el LLM de Qwen4 (abliterated), no el Omni completo.

## Limitaciones y advertencias

- Solo ingles: no se entreno ni probo ningun otro idioma.
- Nombres propios debiles: nombres de apps, productos y personas suelen transcribirse como palabras de sonido similar.
- Correcciones dentro de una frase ("open Steam, no wait, Epic Games") se pierden a menudo si se pide una accion directamente; conviene pedir primero la transcripcion.
- El detector de pausas es solo una pista: toma un tercio o mas de las pausas internas de un comando como fin de turno, por lo que no debe disparar acciones irreversibles.
- Solo habla: musica, eventos sonoros, emocion e identificacion del hablante no se han probado.
- Audio limitado a WAV y a 5 minutos por sonido.
- La variante "abliterated" reduce los rechazos, lo que implica mayor riesgo de generar contenido que el modelo original rechazaria; debe evaluarse antes de uso en produccion.
- Requiere hardware muy especifico (RTX 50-series para NVFP4) y la rama `qwen4-lora-speech` del fork de Basalt; las builds estandar de Basalt 0.9.0 solo abren el fichero para texto.
- Riesgo de alucinacion en la transcripcion de nombres propios y en la interpretacion de comandos con ruido o eco; no se han publicado evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt
- Adaptador de audio independiente: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Drafters: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete fuente abliterated NVFP4: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Fork de Basalt (rama qwen4-lora-speech): https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Basalt original: https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/stepupgaming/basalt/releases
- Documentacion de audio de Basalt: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
- Guia de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
