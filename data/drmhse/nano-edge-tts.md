# drmhse/nano-edge-tts

## Resumen

nano-edge-tts es un decodificador de síntesis de voz de 1,75 millones de parámetros que sustituye el decodificador de forma de onda de Kokoro-82M (53,3 millones de parámetros) manteniendo intacta toda la parte textual del modelo original: pronunciación, temporización, tono y voces. Lo desarrolla el usuario drmhse y se publica bajo licencia Apache 2.0. El modelo completo resultante (texto más decodificador) suma 30,2 millones de parámetros frente a los 81,8 millones de Kokoro-82M.

La innovación central es que ninguna red neuronal se ejecuta a la frecuencia de muestreo de audio. En su lugar, dos redes pequeñas operan a 80 y 160 fotogramas por segundo y fijan ganancias por frecuencia sobre un tren de pulsos y sobre ruido blanco; dos STFT inversas convierten el resultado en audio a 24 kHz. Esto reduce el coste computacional del decodificador en un factor de 33 en una sola hebra de CPU (factor de tiempo real de 0,0042 frente a 0,1378) y rebaja el peso en disco del decodificador de 213 MB a 7,0 MB.

El modelo es relevante para despliegues en el borde (edge computing), dispositivos embebidos y entornos con CPU limitada, donde el coste de un vocoder neuronal a frecuencia de audio es prohibitivo. La calidad medida se mantiene cerca de Kokoro: 238 errores de palabra en Whisper small.en frente a 235 de Kokoro sobre 240 frases, y UTMOS de 4,327 frente a 4,383.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador harmonic-plus-noise con mapper ConvNeXt (80 fps) y renderer ConvNeXt (160 fps), sobre la parte textual de Kokoro-82M |
| Parametros totales | 30,2M (modelo completo); 1,75M en el decodificador (1.749.643) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (variantes americana y britanica segun Kokoro: lang_code 'a' y 'b') |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nano-edge-tts.safetensors) mas config.json; codigo en nano_edge_tts.py (solo PyTorch) |

## Arquitectura y entrenamiento

El decodificador se compone de tres piezas. El mapper tiene 0,96M de parámetros y opera a 80 fotogramas por segundo: seis bloques ConvNeXt transforman las entradas del decodificador de Kokoro en una descripción de 512 canales del sonido. El renderer tiene 0,79M de parámetros y opera a 160 fotogramas por segundo: cuatro bloques ConvNeXt producen, por fotograma, una ganancia y una rotación de fase para cada una de las 301 bandas de frecuencia de un tren de pulsos, y una ganancia para cada una de las 61 bandas de ruido blanco en cinco subpasos. El sintetizador no tiene parámetros: un tren de pulsos a la altura predicha porta todos los armónicos y el ruido porta respiración y consonantes; los pulsos usan ventana de 25 ms (separa armónicos) y el ruido ventana de 5 ms (mantiene nítidos los ataques de consonante).

El entrenamiento destila el decodificador de Kokoro mediante pérdidas espectrales contra el audio de Kokoro y discriminadores de forma de onda. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento. El autor documenta en el paper resultados negativos: dos intentos de eliminar por entrenamiento un defecto audible (sonidos sonoros entre 1 y 4 kHz demasiado puros, percibidos como un tenue tono mecánico) que no funcionaron.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés americano y británico a 24 kHz.
- Reutiliza íntegramente la parte textual de Kokoro-82M: pronunciación, temporización, tono y todas las voces del modelo original.
- Compatible con la API de Kokoro: `load()` devuelve un `KModel` con el decodificador sustituido y funciona donde lo haga el original.
- `load_decoder()` expone el decodificador aislado con la misma firma que el de Kokoro: `decoder(asr, F0, N, style) -> waveform`.
- Inferencia rápida en CPU: factor de tiempo real de 0,0042 en el decodificador y 0,0127 de fonemas a audio, en una sola hebra.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es un modelo de voz, no un modelo de lenguaje.

## Casos de uso

- Síntesis de voz en dispositivos embebidos y de borde: el decodificador de 7 MB en disco y 1,75M de parámetros permite generar audio en tiempo real en CPU de bajo consumo, sin GPU, algo inviable con vocoders neuronales a frecuencia de audio.
- Lectura por voz en aplicaciones móviles y de escritorio: al integrarse como `KModel` de Kokoro, se puede sustituir el decodificador original sin cambiar el código de la aplicación y reducir el uso de CPU y memoria.
- Asistentes de voz locales y offline: el pipeline completo requiere 0,75 GB de memoria pico y funciona en CPU, lo que encaja en asistentes que no pueden depender de la nube.
- Generación de audiolibros y contenido largo: el factor de tiempo real de 0,0127 de fonemas a audio permite procesar grandes volúmenes de texto en CPU en tiempos muy inferiores a la reproducción.
- Sistemas de accesibilidad (lectores de pantalla): la baja latencia y el reducido consumo de memoria permiten síntesis continua en equipos modestos.
- Prototipado e investigación en TTS: el decodificador aislado con la misma interfaz que Kokoro sirve como banco de pruebas para experimentos de destilación y decodificación harmonic-plus-noise.
- Servicios de voz en servidores sin GPU: al ejecutarse en CPU con una sola hebra, permite escalar por núcleos en lugar de por aceleradores.

## Benchmarks y rendimiento

| Metrica | Kokoro-82M | nano-edge-tts |
|---|---:|---:|
| Parametros del decodificador | 53,3M | 1,75M |
| Parametros del modelo completo | 81,8M | 30,2M |
| Peso del decodificador en disco | 213 MB | 7,0 MB |
| Velocidad del decodificador, una hebra de CPU (factor de tiempo real) | 0,1378 | 0,0042 (33× mas rapido) |
| Fonemas a audio, una hebra de CPU (factor de tiempo real) | 0,1411 | 0,0127 (11× mas rapido) |
| Memoria pico del pipeline completo | 1,4 a 1,7 GB | 0,75 GB |
| Errores de palabra con Whisper small.en, 240 frases | 235 (4,63%) | 238 (4,69%) |
| UTMOS, 28 clips de validacion | 4,383 | 4,327 |

Las mediciones de velocidad se realizaron en PyTorch sobre un Apple M4, con 240 frases de validación para el decodificador y seis frases (55 s de audio) para el pipeline completo. Los números en bruto están en el directorio `results/` del repositorio.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline completo usa 0,75 GB de memoria pico en CPU.
- GPU recomendadas: no necesarias; el modelo está diseñado para CPU. No se han publicado requisitos de GPU.
- Cabe en cualquier CPU de consumo; el autor mide sobre un Apple M4 con una sola hebra.
- Despliegue: PyTorch con la librería `kokoro==0.9.4`, `safetensors` y `soundfile`; el decodificador necesita solo PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,0042 en el decodificador y 0,0127 de fonemas a audio en una hebra de CPU, es decir, entre 79 y 238 veces más rápido que tiempo real según la métrica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nano-edge-tts | 30,2M totales (1,75M decodificador) | No aplica | UTMOS 4,327; 4,69% WER Whisper; RTF 0,0127 en CPU | Apache 2.0 | Hugging Face |
| Kokoro-82M | 81,8M totales (53,3M decodificador) | No aplica | UTMOS 4,383; 4,63% WER Whisper; RTF 0,1411 en CPU | Apache 2.0 | Hugging Face |
| Otros TTS ligeros | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es con Kokoro-82M, su modelo base: nano-edge-tts reduce parámetros del decodificador en un 96,7%, peso en disco en un 96,7% y tiempo de decodificación en un factor de 33, con una pérdida de calidad pequeña (UTMOS 0,056 inferior y 3 errores de palabra más sobre 240 frases).

## Limitaciones y advertencias

- Solo inglés (americano y británico); no soporta otros idiomas.
- Defecto audible documentado: en algunas frases, los sonidos sonoros entre 1 y 4 kHz suenan demasiado puros, percibidos como un tenue tono mecánico; dos intentos de corregirlo por entrenamiento fallaron.
- No es idéntico a Kokoro: en pruebas A/B ciegas de un solo oyente (el autor), un checkpoint anterior se percibió igual que Kokoro en 9 de 12 pares; el modelo publicado es cercano pero no idéntico.
- La evaluación subjetiva procede de un único oyente (el autor), sin estudio perceptual amplio.
- Depende de los pesos y voces de Kokoro-82M, que se descargan de su repositorio en el primer uso; la disponibilidad del modelo completo depende de ambos repositorios.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de Kokoro-82M al redistribuir el conjunto.
- No dispone de cuantizaciones publicadas ni de soporte documentado para frameworks de serving de alto rendimiento.
- Al ser un modelo TTS, no ofrece tool calling, agentes ni razonamiento; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/nano-edge-tts
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Paper (PDF en el repositorio): https://huggingface.co/drmhse/nano-edge-tts/blob/main/paper.pdf
- Codigo del decodificador: https://huggingface.co/drmhse/nano-edge-tts/blob/main/nano_edge_tts.py
- Resultados de evaluacion: https://huggingface.co/drmhse/nano-edge-tts/tree/main/results
- Muestras de audio: https://huggingface.co/drmhse/nano-edge-tts/tree/main/samples
