# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de modelos de síntesis de voz (text-to-speech) de tamaño extremadamente reducido, desarrollada por Ampixa. Su nombre proviene del nepalí "sano" (सानो, "pequeño") y describe con precisión su propuesta: voces neuronales de entre 26.435 y 2.272.145 parámetros capaces de ejecutarse en tiempo real sin nube ni NPU, tanto en un microcontrolador ESP32-S3 de unos 3 dólares como en el navegador mediante WebAssembly.

El modelo resuelve el problema de la síntesis de voz en dispositivos con recursos muy limitados, donde los sistemas TTS convencionales resultan inviables. Incluye un modelo G2P (grafema a fonema) para palabras ausentes de diccionario, de modo que el pipeline completo texto-a-audio de 24 kHz cabe en unos pocos cientos de kilobytes. En el Open TTS Leaderboard, la variante `heart-nano` registra el menor tiempo hasta el primer audio de la categoría de streaming en CPU (2,1 ms p50, 2,8 ms p95), con WER compuesto del 0,92 % y UTMOS de 3,88.

El repositorio (0,4 GB) aloja más de 40 voces en 17 idiomas, con licencia GPL-3.0 para los pesos y MIT para el runtime Python. La librería `sanotts` permite generar audio con un solo comando y existen implementaciones en C99 y WebAssembly para despliegue embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de streaming para TTS; decodificador armónico-más-ruido (DSP) en float16 en la variante `heart` 0.7.0; modelo G2P neuronal independiente para palabras fuera de diccionario |
| Parametros totales | 26.435 – 2.272.145 según variante (rango de la familia); `heart-nano` con G2P: 200.726 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | GGUF; pesos en float16 en el decodificador DSP |
| Idiomas soportados | 17: inglés, nepalí, hindi, vietnamita, indonesio, chino, alemán, francés, español, italiano, portugués, ruso, checo, rumano, turco, árabe y polaco (polaco solo en demo, pesos no alojados en el repositorio) |
| Licencia | GPL-3.0 (pesos); MIT (runtime Python core) |
| Formato de pesos | GGUF; archivos por voz de ~53 KB a 9,14 MB; implementación WebAssembly/JavaScript y C99 |

## Arquitectura y entrenamiento

sanoTTS emplea una arquitectura de síntesis neuronal de streaming con salida a 24 kHz. Cada voz combina un modelo acústico pequeño con un front end de fonemización: en Python se usa el espeak-ng de Piper (extra opcional `sanotts[piper]`), y para palabras fuera de diccionario se recurre a un modelo G2P neuronal dedicado (96.511 parámetros en `heart-nano`). La variante `heart` 0.7.0 sustituye el decodificador neuronal de 1,46 M de parámetros por un decodificador armónico-más-ruido de 75.218 parámetros en float16, reduciendo el total a 888.097 parámetros y 3,44 MB sin pérdida de calidad (de hecho, mejora el WER y el UTMOS frente a la versión de 2,27 M).

El entrenamiento se basa en destilación, según la etiqueta `distillation` del modelo, orientada a comprimir voces de calidad en presupuestos de parámetros mínimos. No se detallan en la información disponible el número de tokens de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la eficiencia extrema: el pipeline completo texto-a-audio cabe en 200 KB y se ejecuta en una sola hebra de CPU con NumPy, o en un ESP32-S3 enviando la señal por un GPIO a un amplificador LM386.

## Capacidades

- Síntesis de voz en streaming a 24 kHz con latencia de primera muestra de 2,1 ms p50 (CPU).
- Fonemización multilingüe mediante espeak-ng (Piper) y G2P neuronal para palabras desconocidas.
- 40+ voces en 17 idiomas, con múltiples tamaños de modelo por idioma.
- Ejecución en microcontroladores (ESP32-S3) mediante librería Arduino 0.2.0 y C99 (`mcu/src/snt_tiny.c`).
- Ejecución en navegador con WebAssembly y JavaScript (`sanotts-web`), sin servidor ni subida de datos.
- Manejo de texto con símbolos, números, horas y nombres propios (evaluado en el conjunto de 200 frases reservadas).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Asistentes de voz embebidos en microcontroladores: con 26.435–110.143 parámetros y ~53–215 KB por voz, el modelo cabe en la flash de un ESP32-S3 y sintetiza en tiempo real sin conexión, ideal para dispositivos IoT de bajo coste.
- Interfaces web accesibles sin servidor: `sanotts-web` sintetiza en el navegador vía WASM, de modo que aplicaciones de lectura en voz alta o accesibilidad pueden funcionar offline sin enviar texto a terceros.
- Sistemas de anuncios y avisos en transporte público o comercio: la latencia de 2,1 ms hasta el primer audio permite respuestas inmediatas en paneles y altavoces locales.
- Juguetes y dispositivos infantiles multilingües: las 12 voces nano de ~110 KB cubren diez idiomas (entre ellos español, alemán, francés, hindi y nepalí), adecuadas para productos con firmware de espacio reducido.
- Prototipado rápido de voces en investigación: la instalación con `pip install sanotts` y un comando (`sanotts say ... --voice ...`) permiten evaluar decenas de voces y tamaños sin infraestructura GPU.
- Localización de contenido en 17 idiomas: el pipeline G2P más TTS permite generar locuciones en varios idiomas desde un mismo entorno, útil para audiolibros breves, avisos y tutoriales.
- Evaluación comparativa de TTS en CPU: al ser un modelo de referencia en el Open TTS Leaderboard (categoría streaming CPU), sirve como baseline para medir latencia y calidad en hardware modesto.

## Benchmarks y rendimiento

| Modelo / variante | Parametros | WER (200 frases) | UTMOS | Latencia primera muestra | RTFx |
|---|---:|---:|---:|---:|---:|
| `heart-nano` (sanotts 0.5.7, leaderboard) | 200.726 (con G2P) | 0,92 % (compuesto) | 3,88 | 2,1 ms p50 / 2,8 ms p95 | 173 |
| `heart` 0.7.0 (`heart-dsp/`) | 888.097 | 2,83 % / 6,23 % (con símbolos) | 4,05 / 4,09 | No disponible | No disponible |
| `heart-2p27m` (`heart/`) | 2.272.145 | 3,27 % / 6,48 % (con símbolos) | 3,27 / 3,29 | No disponible | No disponible |
| `en-hfc-26k` | 26.435 | 4,23 % | 3,69 | No disponible | No disponible |
| `hfc-nano` | 110.143 | 3,89 % | 4,19 | No disponible | No disponible |

Los resultados de WER y UTMOS de las variantes `heart` y `hfc` proceden de 200 frases reservadas con los mismos evaluadores. Los datos de `heart-nano` provienen de la ejecución de los mantenedores con sanotts 0.5.7 (PR #69 del Open TTS Leaderboard); los clips publicados corresponden a 0.5.8, con un modelo G2P más pequeño.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU (una sola hebra con NumPy) y en microcontroladores sin memoria dedicada.
- Huella por voz: ~215 KB a 8,7 MB según variante; el repositorio completo ocupa 0,4 GB.
- Microcontroladores: ESP32-S3 (~3 USD) con salida por GPIO a un LM386 y altavoz; librería Arduino 0.2.0 y C99.
- Navegador: WebAssembly y JavaScript mediante `sanotts-web` 0.4.1, sin servidor.
- Cualquier GPU consumer o de datacenter es innecesaria; el modelo no está pensado para despliegue en vLLM, TGI ni llama.cpp, sino para la librería `sanotts`, el runtime WASM y el firmware C.
- Latencia: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en streaming CPU; RTFx de 173 en el leaderboard.
- Throughput: no se han publicado cifras de throughput más allá del RTFx indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS (`heart` 0.7.0) | 888.097 | Streaming, 24 kHz | WER 2,83 %, UTMOS 4,05 | GPL-3.0 (pesos), MIT (runtime) | Hugging Face, pip, WASM, ESP32 |
| Piper (referencia de front end) | No disponible | No disponible | No disponible | No disponible | Usado por sanoTTS para fonemización |
| Kokoro / otros TTS pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos con otros modelos TTS de tamaño similar; la única referencia cruzada es Piper, empleado como front end de fonemización vía espeak-ng, sin cifras propias en esta ficha.

## Limitaciones y advertencias

- Licencia GPL-3.0 en los pesos: el uso comercial requiere contacto con Ampixa Labs (yash@ampixa.com); el runtime Python core es MIT, pero los pesos no.
- El polaco está solo en la demo: sus pesos no se alojan en el repositorio de Hugging Face.
- El repositorio conserva una voz china antigua por compatibilidad; la demo usa la sustitución Xiaoya.
- Calidad inferior a modelos TTS grandes: los WER de las variantes nano (3,89–4,23 %) y el UTMOS de 3,69–4,19 reflejan un compromiso deliberado por el tamaño.
- El WER empeora notablemente con símbolos (6,23–6,48 % frente a 2,83–3,27 % en texto plano), por lo que la normalización de texto previa es importante en producción.
- Los benchmarks de `heart-nano` corresponden a sanotts 0.5.7; los clips y el G2P de 0.5.8 difieren, por lo que las cifras no son directamente trasladables a la versión actual.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez ante texto adversario.
- El modelo es solo TTS: no admite entrada de audio, visión, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Carpeta `en-hfc-26k`: https://huggingface.co/ampixa/sanoTTS/tree/main/en-hfc-26k
- Demo en vivo: https://tts.ampixa.com/sanoTTS
- Página del proyecto: https://ampixa.com/sanotts/
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?streaming-cpu=
- PR #69 del leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio GitHub: https://github.com/Ampixa/sanoTTS
- Contacto comercial: yash@ampixa.com
