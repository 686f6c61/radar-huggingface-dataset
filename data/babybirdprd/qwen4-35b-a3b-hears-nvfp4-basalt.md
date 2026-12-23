# babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Hears-NVFP4-Basalt es un paquete de un solo archivo (formato Basalt, 39,15 GB) que combina el modelo de lenguaje Qwen4-35B-A3B en cuantización NVFP4 con un adaptador de audio ("ear") entrenado para dotarlo de entrada de voz directa. Lo publica el usuario babybirdprd sobre el modelo base Qwen/Qwen4-35B-A3B, reutilizando el codificador de audio y las cinco primeras capas del thinker de Qwen3-Omni-30B-A3B-Instruct (expertos en FP8) más un adaptador de 235 MB insertado tras la cuarta capa.

El objetivo es eliminar el paso intermedio de reconocimiento de voz: el usuario habla y el modelo responde al sonido directamente, manteniendo intactas las capacidades previas de texto, imagen y vídeo. Es relevante porque demuestra que un MoE de 35B en NVFP4 puede ejecutarse en una GPU consumer RTX 50 con 16 GB de VRAM añadiendo audio en streaming con una penalización moderada de rendimiento. La versión 2 del adaptador (21 de diciembre de 2026) añade unas 40 horas de voz (reuniones, comandos de voz, acentos, ruido y eco) y reduce errores de palabra en todos los tipos de habla probados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) + codificador de audio Qwen3-Omni (5 primeras capas del thinker, expertos FP8) + adaptador de audio + detector de pausas |
| Parametros totales | 35B (nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | 3B (según la nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (`--max-context 32768`) |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; FP8 para los expertos del codificador de audio; KV cache int8 (`--kv int8`) |
| Idiomas soportados | Inglés únicamente (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete es una composición de tres piezas. El núcleo es Qwen4-35B-A3B en NVFP4, copiado byte a byte de `jesdga/Qwen4-35B-A3B-Basalt`, con sus drafters de decodificación especulativa (DFlash 2 de RadixArk), torre de visión y tokenizador. A ello se suma un módulo `audio/ear` de 4,5 GB que contiene el codificador de audio y las cinco primeras capas del thinker de Qwen3-Omni-30B-A3B-Instruct con expertos en FP8, y un adaptador `audio/adapter` de 235 MB entrenado específicamente para traducir la salida del codificador a representaciones que Qwen4 pueda consumir, insertado después de la cuarta capa. El detector de pausas (`audio/pause`, 8 KB) es un componente auxiliar que estima la probabilidad de que el hablante haya terminado.

El adaptador corresponde a la versión 2, publicada el 21 de diciembre de 2026, entrenada sobre aproximadamente 40 horas adicionales de voz respecto a la versión 1 (reuniones, comandos de voz, múltiples acentos, ruido y eco). Según el autor, reduce a la mitad los errores de palabra en reuniones y comandos hablados, y en un cuarto en audiolibros con voz limpia. No se detallan el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo pensamiento configurable (desactivado en las mediciones publicadas).
- Comprensión de imagen y vídeo heredada del paquete base (torre de visión incluida).
- Entrada de audio directa (`input_audio`, WAV) sin paso previo de ASR: el modelo responde al sonido.
- Escucha en streaming con lectura de probabilidad de fin de turno y transcripción.
- Decodificación especulativa mediante drafters DFlash 2 incluidos en el archivo.
- Ventana de contexto de hasta 32.768 tokens en la configuración de referencia.
- API compatible con OpenAI en `/v1/chat/completions` y página de chat en `http://127.0.0.1:8080`.
- Posibilidad de descargar el módulo de audio en caliente (`POST /v1/audio/unload`) y recarga automática con el siguiente sonido.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo escucha y responde en una sola pasada, con 222 ms de mediana entre la petición y la primera palabra en una RTX 5060 Ti, lo que permite conversaciones naturales sin transcripción intermedia.
- Dictado y transcripción de reuniones: el adaptador versión 2 se entrenó específicamente con reuniones y reduce a la mitad los errores de palabra frente a la versión 1; admite audios de hasta 5 minutos en WAV.
- Comandos de voz en aplicaciones de escritorio: la API local en `127.0.0.1:8080` permite integrar el modelo en herramientas de escritorio que reciben audio y devuelven acciones, siempre que las acciones sean reversibles por la fiabilidad limitada del detector de pausas.
- Automatización de atención al cliente por voz: con contexto de 32.768 tokens y soporte de audio directo, puede gestionar conversaciones multi-turno donde el cliente habla y el modelo consulta el historial.
- Accesibilidad: transcripción y respuesta hablada para usuarios con dificultades de escritura, con la ventaja de que el modelo entiende el audio sin depender de un ASR externo.
- Análisis de contenido audiovisual combinado: al conservar la torre de visión y el soporte de vídeo del paquete base, permite consultas sobre clips que incluyen pista de audio y fotogramas.
- Prototipado de agentes multimodales en local: un único archivo de 39 GB y un servidor Basalt ofrecen texto, visión y audio en una máquina con GPU RTX 50 de 16 GB.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con el paquete abliterado (mismo módulo de audio), a través de la API de Basalt, en una RTX 5060 Ti de 16 GB, con pensamiento desactivado y cada grabación enviada completa:

| Prueba | Versión 1 | Versión 2 |
|---|---|---|
| 40 preguntas habladas (voces sintéticas) | 39/40 correctas | 40/40 correctas |
| Errores de palabra en transcripción | 0 en 320 palabras | 0 en 320 palabras |
| Latencia petición a primera palabra | 225 ms (mediana) | 222 ms (mediana) |

En streaming, la versión 1 tardó 142 ms desde el final del sonido hasta la primera palabra; la versión 2 no se midió de esa forma. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA RTX 50-series obligatoria para NVFP4; 16 GB de VRAM son suficientes según el autor.
- RAM del sistema: 32 GB o más (el modelo usa unos 20 GB).
- Almacenamiento: SSD con 40 GB libres (el archivo pesa 39,15 GB).
- El módulo de audio consume unos 5 GB de VRAM adicionales; en una tarjeta de 16 GB, las respuestas de texto son entre un 12 % y un 17 % más lentas mientras está cargado.
- Descarga en caliente del módulo de audio con `POST /v1/audio/unload` (aproximadamente un segundo) y recarga automática con el siguiente audio.
- Despliegue mediante el servidor Basalt (`bin/basalt serve --model ... --kv int8 --max-context 32768`), con builds `v0.9.0-audio` para Windows y Linux; el build de Linux arranca pero solo se ha probado en Windows.
- Requiere la rama `qwen4-lora-speech` del fork `stepupgaming/basalt` (Basalt 0.9.0); otras builds de Basalt 0.9.0 abren el archivo solo para texto.
- No se dispone de datos de throughput ni de opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Audio | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hears-NVFP4-Basalt | 35B (3B activos) | 32.768 | Sí (directo, inglés) | Apache 2.0 | Basalt |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | No | Apache 2.0 | no disponible |
| Qwen3-Omni-30B-A3B-Instruct | 30B (3B activos) | no disponible | Sí | Apache 2.0 | no disponible |
| Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt | 35B (3B activos) | 32.768 | Sí (directo, inglés) | Apache 2.0 | Basalt |

La comparativa se limita a los modelos citados en la información disponible; no se han publicado datos de rendimiento comparativos frente a alternativas fuera de la familia Qwen.

## Limitaciones y advertencias

- Solo inglés: no se entrenó ni probó ningún otro idioma.
- Los nombres propios (aplicaciones, productos, personas) son el punto débil y suelen transcribirse como palabras de sonido parecido.
- Las correcciones dentro de una frase ("abre Steam, no, espera, Epic Games") a menudo se pierden si se pide una acción directamente; conviene pedir primero la transcripción y actuar sobre ella.
- El detector de pausas es solo una indicación: toma un tercio o más de las pausas internas de un comando como fin de turno, por lo que no debe disparar acciones irreversibles.
- Solo voz: música, eventos sonoros, emoción e identificación del hablante no se han probado.
- Cada audio puede durar como máximo 5 minutos y solo se admite WAV.
- El módulo de audio añade unos 5 GB de VRAM y ralentiza las respuestas de texto entre un 12 % y un 17 % en tarjetas de 16 GB.
- Requiere hardware RTX 50-series y la rama específica del fork de Basalt; otras builds solo funcionan para texto.
- No se han publicado datos sobre sesgos, tasas de alucinación en producción ni evaluación con hablantes reales fuera de las pruebas descritas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del adaptador en dominios no probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt
- Módulo de audio independiente: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Paquete base NVFP4: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fork de Basalt con soporte de audio: https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Basalt original: https://github.com/jesdga95/basalt
- Documentación de audio: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
- Releases de Basalt: https://github.com/stepupgaming/basalt/releases
- Guía de instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
