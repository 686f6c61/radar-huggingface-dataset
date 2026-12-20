# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de modelos neuronales de síntesis de voz (text-to-speech) de tamano extremadamente reducido, desarrollada por Ampixa. El nombre proviene del nepalí *sano* ("pequeno") y describe su propuesta central: voces neuronales de entre 26.435 y 2.272.145 parámetros que sintetizan audio a 24 kHz en tiempo real sin depender de la nube ni de aceleradores NPU. La variante más pequena, `en-hfc-26k`, ocupa un único archivo de 53 KB con 26.435 parámetros, mientras que `heart-nano` completa la cadena texto-a-audio en 200.726 parámetros (104.215 del modelo de voz y 96.511 del modelo G2P para palabras fuera de diccionario).

La relevancia de sanoTTS reside en su huella: cada voz ocupa entre ~215 KB y 8,7 MB, lo que permite ejecutarla en un microcontrolador ESP32-S3 de unos 3 dólares (salida por GPIO a un LM386 y un altavoz) o en el navegador mediante WebAssembly y JavaScript sin servidor. El repositorio incluye más de 40 voces en 17 idiomas (inglés, nepalí, hindi, vietnamita, indonesio, chino, alemán, francés, español, italiano, portugués, ruso, checo, rumano, turco, árabe y polaco), aunque el polaco es solo de demostración y sus pesos no están alojados en Hugging Face.

El proyecto se distribuye bajo licencia GPL-3.0 con un runtime Python bajo MIT, y el modelo se publica en formato GGUF además de los formatos propios de la librería `sanotts`. Con 561.138 descargas y 100 likes en el Hub, es una alternativa practica para despliegues de voz en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en streaming con modelo G2P auxiliar; decoder armónico-más-ruido (float16) en la variante `heart` 0.7.0 |
| Parametros totales | Rango de 26.435 a 2.272.145 según variante; `heart-nano` 200.726 (104.215 voz + 96.511 G2P); metadatos del Hub: 294.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (tag del repositorio); cuantizaciones específicas no disponibles |
| Idiomas soportados | 17 en la demo: en, ne, hi, vi, id, zh, de, fr, es, it, pt, ru, cs, ro, tr, ar, pl (polaco solo en demo, sin pesos en el repo); metadatos del Hub listan en, ne, hi, vi, id, zh |
| Licencia | GPL-3.0 (runtime Python bajo MIT); consultas comerciales a Ampixa Labs |
| Formato de pesos | GGUF y formatos propios de `sanotts`; carpetas por voz (`en-hfc-26k/`, `heart-dsp/`, `heart/`, `en-hfc-nano/`) |

## Arquitectura y entrenamiento

sanoTTS es una familia de modelos de TTS en streaming disenados para inferencia en CPU de un solo hilo y en microcontroladores. La variante `heart-nano` combina un modelo de voz de 104.215 parámetros con un modelo G2P de 96.511 parámetros que resuelve palabras ausentes de los diccionarios, sumando 200.726 parámetros para pasar de texto a audio a 24 kHz. En la versión 0.7.0, `heart` reduce su tamano a 888.097 parámetros (3,44 MB) sustituyendo el decoder neuronal de 1,46M parámetros por un decoder armónico-más-ruido de 75.218 parámetros en float16, manteniendo el streaming. La variante `heart-2p27m` conserva la arquitectura anterior de 2.272.145 parámetros.

El proyecto menciona destilación como técnica de entrenamiento y usa Piper (espeak-ng) para la fonemización en Python mediante el extra opcional `sanotts[piper]`. No se dispone de datos sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La librería `sanotts` (versión 0.7.1) y `sanotts-web` (0.4.1) ofrecen el runtime, con una implementación en C99 (`mcu/src/snt_tiny.c`) y una librería de Arduino 0.2.0 para el despliegue en microcontrolador.

## Capacidades

- Síntesis de voz en streaming a 24 kHz con latencia muy baja (2,1 ms p50 y 2,8 ms p95 de tiempo hasta el primer audio en la categoría CPU streaming del Open TTS Leaderboard).
- Ejecución en microcontrolador ESP32-S3 en tiempo real, con salida por GPIO a un amplificador LM386.
- Ejecución en navegador mediante WebAssembly y JavaScript, sin servidor ni subida de datos.
- Más de 40 voces en 17 idiomas, con voces específicas por idioma (`de-nano`, `ne-nano`, etc.).
- Modelo G2P integrado para palabras fuera de diccionario.
- Fonemización con Piper/espeak-ng en Python (extra opcional).
- Interfaz de línea de comandos (`sanotts say "texto" --voice ... -o salida.wav`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en un ESP32-S3 y sintetiza en tiempo real desde un GPIO hacia un LM386, lo que permite dotar de voz a wearables, electrodomésticos o juguetes sin conexión a la nube.
- Interfaces web accesibles sin servidor: mediante `sanotts-web` y WASM, la síntesis ocurre en el navegador del usuario, evitando enviar texto a un backend y reduciendo costes de infraestructura en aplicaciones de lectura en voz alta.
- Sistemas de anuncios y avisos en tiempo real: con 2,1 ms p50 hasta el primer audio, es adecuado para avisos de seguridad, navegación o domótica donde la latencia perceptible debe ser mínima.
- Localización multilingüe de contenido: las voces nano de ~110k parámetros cubren diez idiomas (entre ellos español, alemán, francés, hindi y nepalí), lo que facilita generar audio localizado en aplicaciones con presupuesto de almacenamiento reducido (~215 KB por voz).
- Prototipado y educación en TTS: el rango de 26k a 2,27M parámetros y la implementación en C99 y NumPy permiten estudiar la síntesis neuronal en entornos académicos con hardware modesto.
- Integración en cadenas de audio para kioscos o terminales de bajo coste: el footprint de 53 KB a 8,7 MB por voz permite almacenar decenas de voces en memoria flash y seleccionarlas dinámicamente según el idioma detectado.

## Benchmarks y rendimiento

| Modelo / variante | Parametros | WER (200 frases held-out) | UTMOS | Notas |
|---|---:|---:|---:|---|
| `heart-nano` (sanotts 0.5.7) | 200.726 | 0,92 % (compuesto) | 3,88 | RTFx 173; 2,1 ms p50 / 2,8 ms p95 hasta primer audio (CPU streaming) |
| `heart` (0.7.0, `heart-dsp/`) | 888.097 | 2,83 % / 6,23 % (plano / con símbolos) | 4,05 / 4,09 | 3,44 MB |
| `heart-2p27m` (`heart/`) | 2.272.145 | 3,27 % / 6,48 % (plano / con símbolos) | 3,27 / 3,29 | 9,14 MB |
| `hfc-nano` (`en-hfc-nano/`) | 110.143 | 3,89 % | 4,19 | — |
| `en-hfc-26k` | 26.435 | 4,23 % | 3,69 | Archivo único de 53 KB |

Los datos de `heart-nano` proceden de la ejecución de los mantenedores con sanotts 0.5.7 (PR #69 del Open TTS Leaderboard); las cifras de `heart`, `heart-2p27m`, `hfc-nano` y `en-hfc-26k` usan las mismas 200 frases held-out y los mismos evaluadores.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para CPU y microcontroladores. El footprint por voz va de ~215 KB a 8,7 MB.
- GPU recomendadas: no se requieren; el modelo corre en CPU de un solo hilo (NumPy) y en ESP32-S3.
- Cabe en consumer GPU: sí, con enorme margen; también en microcontroladores y navegador.
- Opciones de despliegue: `sanotts` (Python, con extra `sanotts[piper]` para fonemización), `sanotts-web` (WASM/JS), librería de Arduino 0.2.0 y C99 (`mcu/src/snt_tiny.c`), y GGUF.
- Latencia y throughput: 2,1 ms p50 y 2,8 ms p95 de tiempo hasta el primer audio en CPU streaming; RTFx 173 para `heart-nano`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS (`heart-nano`) | 200.726 | No disponible | WER 0,92 %, UTMOS 3,88, RTFx 173 | GPL-3.0 | Hugging Face, demo web, Arduino, C99 |
| sanoTTS (`en-hfc-26k`) | 26.435 | No disponible | WER 4,23 %, UTMOS 3,69 | GPL-3.0 | Hugging Face, WASM, C99 |
| Piper | No disponible | No disponible | No disponible | No disponible | Referenciado como fonemizador (espeak-ng) |
| Otros modelos TTS de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos TTS en la información proporcionada, salvo la referencia a Piper como componente de fonemización.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial; el runtime Python es MIT, pero los pesos y el modelo están bajo GPL-3.0. Las consultas comerciales deben dirigirse a Ampixa Labs.
- El polaco solo está disponible en la demo; sus pesos no se alojan en el repositorio de Hugging Face.
- El repositorio conserva una voz china antigua por compatibilidad; la demo usa la sustitución Xiaoya.
- Los metadatos del Hub listan solo seis idiomas (en, ne, hi, vi, id, zh), aunque la demo y la model card declaran 17; conviene verificar la disponibilidad real de pesos por idioma.
- El WER aumenta de forma notable cuando se incluyen símbolos (6,23 % en `heart` frente a 2,83 % en texto plano), lo que sugiere menor robustez ante puntuación y caracteres especiales.
- No hay información sobre sesgos, riesgo de alucinación en TTS (pronunciación incorrecta de nombres propios o números) ni sobre el dataset de entrenamiento.
- La latencia y el rendimiento citados corresponden a la ejecución de los mantenedores con sanotts 0.5.7; las cifras pueden variar en otras versiones o hardware.

## Enlaces

- Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Demo web: https://tts.ampixa.com/sanoTTS
- Página del proyecto: https://ampixa.com/sanotts/
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?streaming-cpu=
- PR del leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio GitHub: https://github.com/Ampixa/sanoTTS
- Carpeta `en-hfc-26k`: https://huggingface.co/ampixa/sanoTTS/tree/main/en-hfc-26k
- Contacto comercial: ashish@ampixa.com
