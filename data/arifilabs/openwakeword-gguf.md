# ArifiLabs/openWakeWord-GGUF

## Resumen

`ArifiLabs/openWakeWord-GGUF` es una conversion a formato GGUF del pipeline de deteccion de palabra de activacion (wake word) `dscripka/openWakeWord`, un proyecto open source Apache-2.0 de David Scripka. El pipeline original consta de tres etapas (espectrograma mel, embeddings de voz de Google y cinco clasificadores de wake word) que normalmente se ejecutan en Python con ONNX Runtime; ArifiLabs empaqueta las tres etapas y los cinco wake words integrados (`hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy`, `timer`) en un unico fichero GGUF de 4,71 MiB.

El modelo resuelve el problema de la deteccion continua 24/7 de palabras de activacion en dispositivos locales, con un consumo declarado de entre el 3 % y el 5 % de un nucleo de CPU y 0 MiB de VRAM. Es relevante porque elimina la dependencia de Python y de ONNX Runtime en el bucle de inferencia, permitiendo integrarlo en un runtime nativo en C++20 (`llama-voice.cpp` v0.7.3) junto con VAD y ASR para asistentes de voz locales, como Home Assistant mediante el protocolo Wyoming.

No es un modelo de lenguaje generativo: es un clasificador de audio binario por wake word, con 1.234.214 parametros de pesos completos segun los metadatos del Hub y soporte de un unico idioma (ingles) en los wake words incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificacion de audio en tres etapas (espectrograma mel + embeddings de voz + 5 clasificadores de wake word), empaquetado en un unico GGUF |
| Parametros totales | 1.234.214 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador por ventana de audio; sin contexto autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (fichero unico `openwakeword.gguf`, 4,71 MiB) |

## Arquitectura y entrenamiento

El modelo reproduce la arquitectura del pipeline upstream de `dscripka/openWakeWord`: una etapa de extraccion de espectrograma mel sobre el audio de entrada, seguida de una etapa de embeddings de voz derivada del modelo de Google y una etapa final de clasificacion compuesta por cinco cabezas independientes, una por wake word (`hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy`, `timer`). ArifiLabs integra estas tres etapas en un unico grafo GGUF de 4,71 MiB, con lo que la inferencia se ejecuta sin Python ni ONNX Runtime, en C++20 puro.

El repositorio tambien soporta cabezas personalizadas de 616 KiB adicionales por wake word, lo que permite anadir palabras de activacion sobre el bundle base. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens o horas de audio empleados, y tampoco indica si hubo etapas de ajuste fino o calibracion especificas. La verificacion publicada se realizo sobre `llama-voice.cpp v0.7.3` (48/48 tests) y los checksums SHA-256 se distribuyen en `SHA256SUMS.txt`.

## Capacidades

- Deteccion de palabra de activacion (keyword spotting) en audio continuo 24/7 para cinco wake words integrados.
- Clasificacion binaria por wake word con back-end de verificacion fonetica de etapa 2 y `VAD-SPOTTER` en el runtime asociado.
- Empaquetado en un unico fichero GGUF que agrupa las tres etapas del pipeline original en C++20, sin dependencias de Python.
- Soporte de cabezas personalizadas de 616 KiB para anadir wake words adicionales sobre el bundle base.
- Integracion con servidores Wyoming para Home Assistant mediante `llama-voice-server`, encadenando wake word, VAD y STT.
- Compatibilidad declarada con el binario `llama-voice-cli` para descarga y despliegue en dos comandos.

## Casos de uso

- Asistentes de voz locales 24/7: el bundle se ejecuta en segundo plano consumiendo el 3-5 % de un nucleo de CPU y 0 MiB de VRAM, lo que permite mantener la escucha continua en dispositivos sin GPU dedicada.
- Integracion con Home Assistant: mediante el servidor Wyoming de `llama-voice.cpp`, el modelo detecta la palabra de activacion y encadena VAD (por ejemplo, `silero-vad-v5.gguf`) y STT (`cohere-transcribe-2.0-nano-q5_0.gguf`) en una sola instancia de servidor.
- Automatizacion domotica multi-wake word: el bundle soporta simultaneamente `hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`, lo que permite distinguir comandos segun la palabra activada sin cargar cinco modelos separados.
- Wake words personalizados: con cabezas de 616 KiB adicionales es posible anadir palabras propias manteniendo el bundle base de 4,71 MiB, lo que resulta util para rebranding o marcas de fabricante.
- Sistemas embebidos y dispositivos IoT: al no depender de Python ni de ONNX Runtime y no usar VRAM, el modelo puede integrarse en firmware con C++20 y un unico fichero GGUF verificable por SHA-256.
- Deteccion de palabras en entornos ruidosos: la model card recomienda emparejarlo con `--wake-verify`, `WeSpeaker` y `DPDFNet` para reducir falsos positivos provocados por television o podcasts.
- Validacion comparativa previa a produccion: el autor publica un comparador de audio en vivo frente a 25 modelos, util para elegir variante antes de desplegar.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados verificados sobre `llama-voice.cpp v0.7.3` (no se dispone de MMLU, HumanEval, GSM8K ni otro benchmark estandar porque no es un modelo de lenguaje):

| Metrica | Valor | Condiciones |
|---|---|---|
| Factor de tiempo real (RT) | 42,5x RT | CPU, runtime `llama-voice.cpp v0.7.3` |
| Tasa de falsos positivos | 0/10 FP | Prueba reportada por el autor en la comparativa de benchmarks |
| Recall | 100 % | Prueba reportada por el autor en la comparativa de benchmarks |
| Tamano base del bundle | 4,71 MiB | `openwakeword.gguf`, 5 wake words |
| Tamano por cabeza personalizada | 616 KiB | Cabezas adicionales |
| Consumo de CPU | ~3-5 % de 1 nucleo | Escucha continua 24/7 |
| VRAM | 0 MiB | Inferencia solo en CPU |

## Requisitos de hardware

- VRAM: 0 MiB; toda la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; no se declara soporte ni necesidad de GPU (A100, H100, RTX 4090, etc.).
- Consumer GPU: no aplica; cabe en cualquier CPU sin aceleracion grafica.
- Consumo de CPU estimado: 3-5 % de un nucleo en escucha continua 24/7 segun la model card.
- Opciones de despliegue: `llama-voice-cli --download openwakeword --models-dir models` para descarga y `llama-voice-server --wake models/openwakeword.gguf --vad models/silero-vad-v5.gguf --stt models/cohere-transcribe-2.0-nano-q5_0.gguf` para el servidor Wyoming. El autor escribe el runtime en C++20 con 48/48 tests en v0.7.3.
- Latencia y throughput: 42,5x RT en CPU de la prueba del autor; no se publica latencia absoluta en milisegundos.
- Almacenamiento: 4,71 MiB para el bundle base mas 616 KiB por cabeza personalizada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| `ArifiLabs/openWakeWord-GGUF` | Clasificador de wake word (5 cabezas) | 1.234.214 (metadatos del Hub) | no aplica | Apache-2.0 | GGUF, C++20 (`llama-voice.cpp`) | 4,71 MiB, 0 MiB VRAM, 42,5x RT en CPU |
| `dscripka/openWakeWord` (upstream) | Clasificador de wake word | no disponible en la informacion proporcionada | no aplica | Apache-2.0 | Python + ONNX Runtime | Requiere Python y ONNX Runtime; mismo pipeline de tres etapas |
| Otros modelos de la coleccion de Arifi Labs (VAD, embeddings, ASR GGUF) | Componentes del mismo stack de voz | no disponible | no disponible | MITNC-1.0 (runtime) | GGUF | Se usan como complementos: `silero-vad-v5.gguf`, `WeSpeaker`, `DPDFNet`, `cohere-transcribe-2.0-nano-q5_0.gguf` |
| Alternativas de keyword spotting de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo detecta ingles en los wake words integrados (`en`); no se declara soporte multilingue.
- No es un modelo generativo: no se le pueden pedir tareas de texto, razonamiento ni codigo; la ficha describe un clasificador de audio.
- En la model card se advierte de falsos positivos en entornos ruidosos (television, podcasts) y se recomienda emparejarlo con verificacion fonetica (`--wake-verify`), `WeSpeaker` y `DPDFNet`.
- No se publican detalles de cuantizacion en la informacion disponible; `openwakeword.gguf` es un unico fichero de 4,71 MiB.
- Las licencias deben respetarse de forma separada: los pesos derivan de `dscripka/openWakeWord` bajo Apache-2.0, mientras que el runtime y los scripts de Arifi Labs usan MITNC-1.0; conviene revisar los terminos de MITNC-1.0 antes de uso comercial en producto.
- La model card incluye un checksum SHA-256 de `openwakeword.gguf`; conviene verificarlo tras la descarga para garantizar integridad.
- Los datos de benchmarks (42,5x RT, 0/10 FP, 100 % recall) proceden de una comparativa publicada por el propio autor sobre `llama-voice.cpp v0.7.3` en CPU; no se especifica el conjunto de pruebas ni el hardware.
- El repositorio aparece con tamano de 0.0 GB y solo 238 descargas y 1 like en el Hub, lo que indica una adopcion temprana.
- No se detalla la composicion del dataset de entrenamiento del pipeline original; puede haber sesgos derivados de los datos de `openWakeWord` y del modelo de embeddings de Google.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Modelo original: https://github.com/dscripka/openWakeWord
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion completa de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
- Checksum: `SHA256SUMS.txt` en el repositorio (`ac2f278aa251f44c2285776a91662cc57cdc9f0e07aeeda0accc307a3798ddca  openwakeword.gguf`)
