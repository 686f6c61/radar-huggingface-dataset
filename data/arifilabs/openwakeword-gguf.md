# ArifiLabs/openWakeWord-GGUF

## Resumen

openWakeWord-GGUF es un paquete GGUF de 4,71 MiB publicado por ArifiLabs que empaqueta en un unico fichero las tres etapas del pipeline original de openWakeWord (melspectrograma, embeddings de voz de Google y cinco clasificadores de wake word) junto con las cinco palabras de activacion integradas: `hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`. El modelo original es dscripka/openWakeWord, un sistema open source de deteccion de palabras de activacion que normalmente se ejecuta en Python con ONNX Runtime; esta version lo reempaqueta para el runtime nativo en C++20 `llama-voice.cpp` de ArifiLabs.

El problema que resuelve es la deteccion continua 24/7 de wake words en asistentes de voz locales (por ejemplo, Home Assistant mediante el protocolo Wyoming) con un consumo minimo de recursos: aproximadamente entre el 3 y el 5 por ciento de un nucleo de CPU y 0 MiB de VRAM en GPU. No es un modelo generativo de lenguaje: es un clasificador de audio especializado en keyword spotting, con 1.234.214 parametros de pesos completos segun los metadatos del Hub.

Su relevancia actual radica en que permite montar un servidor de voz completamente local (wake word + VAD + ASR) sin dependencias de Python ni de ONNX Runtime, con un unico fichero GGUF de menos de 5 MiB y verificacion fonetica opcional de etapa 2 junto con `VAD-SPOTTER` para reducir falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificacion de audio: melspectrograma + embeddings de voz de Google + 5 clasificadores de wake word, empaquetado en GGUF |
| Parametros totales | 1.234.214 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el fichero publicado es un unico GGUF de 4,71 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`openwakeword.gguf`, 4,71 MiB) |

## Arquitectura y entrenamiento

El modelo replica el pipeline de openWakeWord original en tres etapas: extraccion de melspectrograma del audio de entrada, generacion de embeddings de voz mediante el modelo de Google y clasificacion final con cinco clasificadores de wake word independientes, uno por cada palabra de activacion. Todo el pipeline se ha convertido a un unico fichero GGUF mediante `tools/convert_openwakeword_to_gguf.py` y se ejecuta con `src/models/wakeword.cpp` del runtime `llama-voice.cpp` en C++20.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, ya que el modelo es un reempaquetado del proyecto upstream dscripka/openWakeWord y la model card no detalla esos datos. Como innovacion tecnica destacable, el paquete anade verificacion fonetica de etapa 2 (`--wake-verify`) y soporte de `VAD-SPOTTER`, pensados para reducir falsos positivos en entornos ruidosos o con television y podcasts de fondo.

## Capacidades

- Deteccion de cinco palabras de activacion integradas: `hey_jarvis`, `alexa`, `hey_mycroft`, `hey_rhasspy` y `timer`.
- Clasificacion de audio en tiempo real con consumo de aproximadamente 3-5 por ciento de un nucleo de CPU y 0 MiB de VRAM.
- Ejecucion 24/7 en C++20 puro sin dependencias de Python ni ONNX Runtime.
- Integracion con el protocolo Wyoming para servidores de voz de Home Assistant mediante `llama-voice-server`.
- Verificacion fonetica opcional de etapa 2 (`--wake-verify`) para filtrar activaciones espurias.
- Compatibilidad con deteccion de actividad de voz mediante `VAD-SPOTTER` y modelos Silero VAD en GGUF.
- Soporte unicamente de ingles; no se declaran capacidades multilingues.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un clasificador de audio.

## Casos de uso

- Asistente de voz local para Home Assistant: el modelo se carga con `llama-voice-server --wake models/openwakeword.gguf` y actua como detector de wake word en un servidor Wyoming, encadenado a un modelo VAD y a un modelo ASR en GGUF para construir un pipeline de voz completamente local sin Python.
- Deteccion continua 24/7 en dispositivos de baja potencia: al consumir solo entre el 3 y el 5 por ciento de un nucleo de CPU y 0 MiB de VRAM, es adecuado para Raspberry Pi, mini-PC o servidores domésticos que deben permanecer escuchando de forma indefinida.
- Automatizacion del hogar por comandos de voz: las cinco wake words integradas cubren escenarios habituales (`alexa`, `hey_jarvis`, `hey_mycroft`, `hey_rhasspy` y `timer`), permitiendo activar rutinas de domotica sin entrenar un modelo propio.
- Reduccion de falsos positivos en entornos ruidosos: combinando `--wake-verify` con `WeSpeaker` y `DPDFNet`, el modelo puede desplegarse en salones con television o podcasts de fondo para minimizar activaciones accidentales.
- Prototipado rapido de asistentes de voz embebidos: al ser un unico GGUF de 4,71 MiB con runtime C++20, se integra en firmware o aplicaciones nativas sin arrastrar el stack de Python y ONNX Runtime.
- Servidor de voz para aplicaciones de dictado o transcripcion: el wake word actua como disparador de un modelo ASR (por ejemplo, `cohere-transcribe-2.0-nano-q5_0.gguf`) en el mismo servidor `llama-voice-server`, ofreciendo un flujo completo de activacion y transcripcion.
- Evaluacion y comparacion de pipelines de keyword spotting: al estar empaquetado en GGUF con checksum SHA-256 publicado, facilita la reproducibilidad en pruebas de deteccion de wake words frente al pipeline original en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de consumo de recursos: aproximadamente 3-5 por ciento de un nucleo de CPU y 0 MiB de VRAM para el pipeline completo de cinco wake words.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB; el modelo se ejecuta integramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU moderna: el consumo reportado es de aproximadamente 3-5 por ciento de un nucleo, por lo que es viable en Raspberry Pi, mini-PC y servidores domésticos.
- Opciones de despliegue: runtime nativo `llama-voice.cpp` mediante `llama-voice-cli` (descarga) y `llama-voice-server` (servidor Wyoming con wake word, VAD y STT). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un clasificador de audio y no de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de latencia por deteccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openWakeWord-GGUF (ArifiLabs) | 1.234.214 | No disponible | 3-5 % de 1 nucleo CPU, 0 MiB VRAM | Apache-2.0 | GGUF en Hugging Face |
| dscripka/openWakeWord (original) | No disponible | No disponible | Requiere Python + ONNX Runtime | Apache-2.0 | Repositorio GitHub |
| Otros clasificadores de wake word | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al proyecto upstream dscripka/openWakeWord, del que este GGUF es un reempaquetado: la diferencia clave es el runtime (C++20 nativo frente a Python con ONNX Runtime) y el empaquetado en un unico fichero de 4,71 MiB con las cinco wake words integradas. No se dispone de datos de benchmarks para comparar la precision de deteccion frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Es un clasificador de audio especializado en keyword spotting: no genera texto, no razona y no soporta tool calling ni agentes.
- La model card advierte de falsos positivos en entornos ruidosos (television, podcasts) si no se combina con `--wake-verify`, `WeSpeaker` y `DPDFNet`.
- No se publican datos de entrenamiento, composicion del dataset ni metricas de precision o recall, lo que dificulta evaluar su robustez frente a acentos o ruido.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la atribucion al proyecto upstream dscripka/openWakeWord.
- El repositorio tiene un tamano reportado de 0.0 GB en los metadatos del Hub, aunque el fichero GGUF pesa 4,71 MiB; conviene verificar la descarga con el checksum SHA-256 publicado.
- Depende del runtime `llama-voice.cpp` de ArifiLabs; no se declara compatibilidad con otros motores de inferencia GGUF como llama.cpp u Ollama.
- Solo se ofrecen cinco wake words predefinidas; no se documenta un procedimiento para anadir palabras de activacion personalizadas en esta version GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Proyecto upstream (dscripka/openWakeWord): https://github.com/dscripka/openWakeWord
- Runtime nativo (ArifiLabs/llama-voice.cpp): https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de modelos de voz GGUF de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
