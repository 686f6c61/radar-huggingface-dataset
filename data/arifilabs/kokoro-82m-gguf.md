# ArifiLabs/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la cuantizacion en formato GGUF del modelo de sintesis de voz hexgrad/Kokoro-82M, realizada por ArifiLabs para su runtime nativo en C++20 `llama-voice.cpp`. El modelo original es un TTS multilingue de arquitectura StyleTTS2 con vocoder ISTFTNet y aproximadamente 82 millones de parametros (97.325.144 pesos completos segun los metadatos del Hub), que normalmente requiere Python, PyTorch, `espeak-ng` y ficheros de voz `.pt` separados.

La aportacion de esta version es empaquetar en un unico GGUF autocontenido los pesos, las 54 voces predefinidas y el front-end fonetico (CMUdict para ingles US/GB y un conversor grafema-a-fonema neuronal KG2P), eliminando dependencias de Python y de `espeak-ng`. El resultado son dos ficheros de 216 MiB (F16) y 162,2 MiB (Q8_0) que, segun el autor, sintetizan a 13,5 veces tiempo real sobre una iGPU de consumo AMD Radeon 780M.

Su relevancia practica es que permite desplegar TTS multilingue de calidad en portatiles, hubs de domotica y dispositivos sin GPU dedicada, con licencia Apache-2.0 compatible con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con vocoder ISTFTNet (TTS no autorregresivo, sin transformer de decodificacion) |
| Parametros totales | 97.325.144 (82M nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; sintetiza texto a audio por fragmentos) |
| Tipos de cuantizacion | F16 y Q8_0 (dos ficheros GGUF) |
| Idiomas soportados | Ingles (US/GB), espanol, frances, hindi, italiano, japones, portugues y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico fichero autocontenido con pesos, 54 voces y front-end fonetico) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces incluidas | 54 voces predefinidas |
| Runtime previsto | llama-voice.cpp (C++20, `llama-voice-cli`) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M emplea una arquitectura StyleTTS2, un sistema de sintesis de voz no autorregresivo que combina un generador de estilo y un discriminador adversarial para producir representaciones acusticas, seguidas de un vocoder ISTFTNet que convierte el espectrograma en forma de onda a 24 kHz. Con unos 82 millones de parametros, es un modelo muy compacto para TTS, lo que explica su velocidad de inferencia.

Esta version GGUF no reentrena el modelo: es una cuantizacion del modelo original de hexgrad. La innovacion tecnica de ArifiLabs esta en el empaquetado y el runtime, no en el modelo en si. El GGUF integra los pesos cuantizados, las 54 voces y el front-end de fonemizacion (CMUdict para ingles estadounidense y britanico, mas KG2P neuronal para el resto de idiomas), de modo que el pipeline completo se ejecuta en C++ sin Python ni `espeak-ng`. El autor reporta 13,5 veces tiempo real en una Radeon 780M con el fichero F16. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens de audio, ni si hubo etapas de RLHF o ajuste fino en la model card proporcionada; estos datos corresponden al modelo upstream y no se detallan aqui.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 9 idiomas: ingles US/GB, espanol, frances, hindi, italiano, japones, portugues y chino.
- 54 voces predefinidas incluidas en el propio fichero GGUF, sin necesidad de descargar paquetes de voz externos.
- Front-end fonetico integrado: CMUdict para ingles y conversor grafema-a-fonema neuronal (KG2P) para el resto de idiomas.
- Salida de audio a 24 kHz en formato WAV mediante `llama-voice-cli`.
- Ejecucion sin Python ni `espeak-ng`, en un runtime C++20 nativo.
- Inferencia rapida (13,5x tiempo real reportado en hardware de consumo).
- No dispone de tool calling, razonamiento, vision, agentes ni modo de pensamiento: es exclusivamente un modelo de sintesis de voz.
- No soporta clonacion de voz zero-shot; el autor remite a OmniVoice-GGUF o Breeze-TTS-2-GGUF para ese caso de uso.

## Casos de uso

- Lectura de notificaciones y avisos en hubs de domotica: al caber en 162 MiB y ejecutarse en CPU o iGPU sin Python, el modelo puede integrarse en un dispositivo empotrado para leer en voz alta alertas, estados de sensores o recordatorios en varios idiomas.
- Accesibilidad en aplicaciones de escritorio: conversion de texto a voz para lectores de pantalla o asistencia a personas con discapacidad visual, aprovechando que el runtime es C++ nativo y no requiere un entorno Python pesado.
- Generacion de audiolibros y contenido narrado: sintesis por lotes de articulos o guiones con voces consistentes (por ejemplo `af_heart` o `bm_george`), a 13,5x tiempo real, lo que reduce el coste de produccion de audio largo.
- Asistentes de voz locales y privados: integracion en asistentes offline donde la privacidad impide enviar texto a servicios en la nube, con soporte de espanol mediante voces como `ef_dora`.
- Prototipado rapido de interfaces conversacionales: generacion de respuestas habladas en demos de chatbots o agentes de voz, con la ventaja de no necesitar GPU dedicada ni dependencias externas.
- Sistemas de megafonia y anuncios dinamicos en comercios o transporte: sintesis en tiempo real de mensajes variables (numeros de turno, avisos de anden) con latencia baja gracias a la velocidad de inferencia reportada.
- Videojuegos y experiencias interactivas: dialogo procedural para NPC con 54 voces y varios idiomas, ejecutandose en el propio equipo del usuario sin servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada por el autor es una velocidad de sintesis de 13,5 veces tiempo real sobre una iGPU AMD Radeon 780M con el fichero `kokoro-82m-f16.gguf`. No se proporcionan valores de MOS, WER fonetico ni comparativas numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros (162 MiB en Q8_0 y 216 MiB en F16), el modelo cabe holgadamente en cualquier GPU o iGPU con unos cientos de MiB libres.
- GPU recomendadas: el autor demuestra ejecucion en una iGPU de consumo AMD Radeon 780M; no se especifican requisitos minimos de GPU dedicada, y el modelo esta pensado para funcionar en CPU o iGPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU o iGPU moderna, dado el reducido tamano de los pesos cuantizados.
- Opciones de despliegue: `llama-voice.cpp` mediante `llama-voice-cli`, con descarga integrada (`llama-voice-cli --download kokoro-82m`) y sintesis directa a WAV. No se mencionan otros runtimes (Ollama, vLLM, llama.cpp estandar) compatibles con este GGUF especifico.
- Latencia y throughput estimados: 13,5x tiempo real en Radeon 780M con F16; no se reportan cifras para Q8_0 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas / voces | Clonacion de voz | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (este) | 82M (97,3M pesos) | 9 idiomas, 54 voces | No | Apache-2.0 | GGUF autocontenido para llama-voice.cpp, 13,5x RT en iGPU |
| hexgrad/Kokoro-82M (upstream) | 82M | 9 idiomas, 54 voces | No | Apache-2.0 | Requiere Python, PyTorch, espeak-ng y paquetes `.pt` |
| OmniVoice-GGUF | No disponible | No disponible | Si (zero-shot) | No disponible | Citado por el autor como alternativa para clonacion |
| Breeze-TTS-2-GGUF | No disponible | No disponible | Si (zero-shot) | No disponible | Citado por el autor como alternativa para clonacion |

## Limitaciones y advertencias

- No soporta clonacion de voz zero-shot: solo ofrece las 54 voces predefinidas incluidas en el GGUF.
- Al ser una cuantizacion (F16 y Q8_0) del modelo original, puede haber diferencias menores de calidad respecto al Kokoro-82M en PyTorch.
- El modelo esta disenado para el runtime `llama-voice.cpp`; no se garantiza compatibilidad con otros motores GGUF como llama.cpp u Ollama.
- La calidad de la fonemizacion fuera del ingles depende del conversor KG2P neuronal incluido; no se publican metricas de precision por idioma.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones subjetivas (MOS) en la informacion disponible.
- El modelo es solo de sintesis de voz: no procesa razonamiento, codigo ni vision, y no debe usarse para tareas distintas del TTS.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de las voces y del modelo upstream antes de distribuirlo en producto.
- El repositorio tiene pocas descargas (526) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de voces GGUF de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
- Muestras de audio: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/af_heart_spoken_prose.wav, https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/bm_george_studio.wav, https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/ef_dora_spanish.wav
