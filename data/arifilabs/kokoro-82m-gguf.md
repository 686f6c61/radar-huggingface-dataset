# ArifiLabs/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es una cuantizacion en formato GGUF del modelo de sintesis de voz hexgrad/Kokoro-82M, publicada por ArifiLabs. El modelo original es un TTS multilingue de 82 millones de parametros basado en la arquitectura StyleTTS2/ISTFTNet, pensado para generar voz de alta calidad con un coste computacional muy bajo. Esta version GGUF empaqueta en un unico archivo los pesos, las 54 voces predefinidas y el front-end fonetico (CMUdict para ingles US/GB y KG2P neuronal), eliminando la dependencia de Python, PyTorch y espeak-ng.

La relevancia de esta ficha radica en que permite ejecutar TTS de forma autonoma en C++20 mediante el runtime llama-voice.cpp, con un rendimiento declarado de 13,5 veces tiempo real sobre una iGPU AMD Radeon 780M. El repositorio ocupa 0,4 GB e incluye dos variantes (F16 y Q8_0), lo que facilita el despliegue en portatiles, hubs de domotica y entornos sin GPU dedicada. La licencia Apache-2.0 del modelo base hace que sea apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 / ISTFTNet (TTS neuronal) |
| Parametros totales | 97.325.144 (metadatos del Hub; el nombre comercial indica 82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh (la model card menciona 9 idiomas) |
| Licencia | Apache-2.0 (pesos); runtime MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base hexgrad/Kokoro-82M emplea una arquitectura StyleTTS2 con vocoder ISTFTNet, un diseno de TTS neuronal que combina un modelo de difusion estilistica con un generador de forma de onda basado en ISTFT. Esta disenado para producir voz natural a 24 kHz con un coste muy reducido, lo que explica su popularidad en entornos locales. La version GGUF conserva los pesos del modelo original y anade el front-end de fonemizacion (CMUdict para ingles y KG2P neuronal) dentro del propio archivo.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF/DPO en la informacion proporcionada. La model card de esta cuantizacion se centra en el empaquetado y el runtime, no en el proceso de entrenamiento del modelo original.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 9 idiomas: ingles, espanol, frances, hindi, italiano, japones, portugues y chino.
- 54 voces predefinidas incluidas en el propio GGUF (voces US/GB, espanol nativo, entre otras).
- Front-end fonetico integrado: CMUdict para ingles US/GB y KG2P neuronal, sin necesidad de espeak-ng.
- Generacion de audio a 24 kHz.
- Ejecucion autonoma en C++20 mediante llama-voice.cpp, sin Python ni PyTorch.
- Rendimiento declarado de 13,5 veces tiempo real sobre iGPU AMD Radeon 780M.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No incluye clonacion de voz zero-shot; para eso la model card remite a OmniVoice-GGUF o Breeze-TTS-2-GGUF.

## Casos de uso

- Narracion de contenido en portatiles y equipos sin GPU: el modelo Q8_0 de 162 MiB se ejecuta en CPU o iGPU con llama-voice-cli, generando voz a 24 kHz sin dependencias de Python, ideal para podcasts, audiolibros o videos generados localmente.
- Asistentes de voz en domotica: al caber en un hub de bajo consumo y no requerir espeak-ng, se puede integrar en dispositivos tipo Raspberry Pi para respuestas habladas en espanol, ingles u otros idiomas soportados.
- Accesibilidad y lectura de pantalla: sintesis de texto a voz en tiempo real para aplicaciones de lectura asistida, con 54 voces para adaptar el timbre al usuario.
- Generacion de locuciones para videojuegos y prototipos: las 54 voces predefinidas permiten asignar voces distintas a personajes sin entrenar modelos adicionales, con licencia Apache-2.0 apta para producto comercial.
- Avisos y anuncios en transporte publico o comercio: el rendimiento de 13,5 veces tiempo real permite generar mensajes pregrabados o dinamicos en el propio dispositivo, reduciendo la dependencia de servicios en la nube.
- Pruebas de integracion continua de pipelines de audio: al ser un unico archivo GGUF con checksums SHA-256 publicados, se puede versionar y verificar en CI para tests de sintesis reproducibles.
- Localizacion multilingue de contenido: un mismo runtime y un mismo archivo permiten generar la misma locucion en varios idiomas (es, en, fr, it, pt, ja, zh, hi) cambiando solo el identificador de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa aportada por la model card es el rendimiento de 13,5 veces tiempo real sobre una iGPU AMD Radeon 780M con la variante F16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo Q8_0 ocupa 162,2 MiB y el F16 216,0 MiB, por lo que el consumo de memoria es del orden de cientos de MiB.
- GPU recomendadas: no se especifican; la model card demuestra ejecucion en una iGPU AMD Radeon 780M.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU, dado el tamano inferior a 250 MiB.
- Opciones de despliegue: llama-voice.cpp (runtime C++20/ggml) mediante llama-voice-cli; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 13,5 veces tiempo real declarado sobre iGPU AMD Radeon 780M con kokoro-82m-f16.gguf.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (esta ficha) | 97.325.144 (metadatos) | No aplica (TTS) | 13,5x RT en iGPU 780M | Apache-2.0 (pesos) | GGUF en HF, runtime llama-voice.cpp |
| hexgrad/Kokoro-82M (original) | 82M | No aplica (TTS) | No disponible | Apache-2.0 | PyTorch, requiere espeak-ng |
| OmniVoice-GGUF | No disponible | No aplica (TTS) | No disponible | No disponible | GGUF en HF (citado por el autor) |
| Breeze-TTS-2-GGUF | No disponible | No aplica (TTS) | No disponible | No disponible | GGUF en HF (citado por el autor) |

La diferencia clave frente al Kokoro-82M original es el empaquetado autonomo en GGUF (sin Python ni espeak-ng) y el runtime C++20. Frente a OmniVoice-GGUF y Breeze-TTS-2-GGUF, la model card indica que estos ultimos estan orientados a clonacion de voz zero-shot, capacidad que Kokoro-82M-GGUF no ofrece.

## Limitaciones y advertencias

- No soporta clonacion de voz zero-shot; solo dispone de las 54 voces predefinidas.
- Es un modelo TTS, no un LLM: no tiene contexto conversacional, tool calling ni razonamiento.
- El numero de parametros en los metadatos del Hub (97.325.144) no coincide con el nombre comercial (82M); conviene verificar el dato antes de dimensionar recursos.
- La model card menciona 9 idiomas pero la lista de idiomas del Hub incluye 8 (en, es, fr, hi, it, ja, pt, zh); no se detalla cual es el noveno.
- La licencia de los pesos es Apache-2.0, pero el runtime, los conversores y la documentacion de ArifiLabs usan MITNC-1.0 (MIT con exclusion para Anthropic/Claude); los equipos con escaneres de cumplimiento deben revisar esta clausula.
- No se han publicado benchmarks objetivos de calidad (MOS, WER) en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido habitual de LLM, pero si puede haber errores de pronunciacion o prosodia en textos fuera del dominio de entrenamiento.
- El proyecto depende de un runtime propio (llama-voice.cpp) con menor adopcion que alternativas como ONNX Runtime o PyTorch.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Coleccion de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
- Muestras de audio: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/af_heart_spoken_prose.wav
- Muestras de audio: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/bm_george_studio.wav
- Muestras de audio: https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF/resolve/main/samples/ef_dora_spanish.wav
