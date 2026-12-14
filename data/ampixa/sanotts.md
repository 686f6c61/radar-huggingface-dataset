# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de voces neuronales de síntesis de voz (text-to-speech) de tamano muy reducido, desarrollada por Ampixa Labs. Su propuesta central es llevar la síntesis de voz neuronal a hardware extremadamente limitado: el modelo mas pequeno, `heart-nano`, completa la conversion de texto a audio de 24 kHz con 200.726 parametros en total (104.215 para el decodificador de voz mas 96.511 para el modelo G2P), ejecutandose en una sola hebra de CPU en NumPy y en tiempo real sobre un microcontrolador ESP32-S3 de unos 3 dolares.

La familia cubre un rango de 104.215 a 2.272.145 parametros y ofrece mas de 40 voces en 17 idiomas (ingles, nepalí, hindi, vietnamita, indonesio, chino, aleman, frances, espanol, italiano, portugues, ruso, checo, rumano, turco, arabe y polaco). Ademas de la inferencia en Python, incluye compilaciones WebAssembly y JavaScript para ejecucion integra en el navegador sin servidor, lo que la hace relevante para aplicaciones de accesibilidad, dispositivos empotrados y entornos con conectividad limitada.

La version 0.7.0 introduce `heart` con 888.097 parametros y un decodificador armonico-mas-ruido de 75.218 parametros en float16, que sustituye al decodificador neuronal de 1,46 M de parametros y mejora tanto la tasa de error de palabra como la calidad percibida (UTMOS) respecto a la version anterior de 2,27 M. El proyecto se distribuye bajo licencia GPL-3.0, con un nucleo de ejecucion en Python bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz en streaming con decodificador armonico-mas-ruido (DSP) y modelo G2P separado; disenada para inferencia en CPU y microcontroladores |
| Parametros totales | 104.215 – 2.272.145 segun la voz; `heart-nano` = 200.726 (104.215 decodificador + 96.511 G2P); `heart` (0.7.0) = 888.097; voces nano = ~110.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en float16 para el decodificador DSP de `heart`; formato GGUF en los tags del repositorio; no se detallan otros esquemas |
| Idiomas soportados | 17: en, ne, hi, vi, id, zh, de, fr, es, it, pt, ru, cs, ro, tr, ar, pl |
| Licencia | GPL-3.0 (nucleo Python bajo MIT); consultas comerciales via Ampixa Labs |
| Formato de pesos | GGUF, bundles WebAssembly/JavaScript, pesos para la libreria `sanotts`; repositorio de 0,4 GB |
| Frecuencia de muestreo | 24 kHz |
| Huella por voz | ~215 KB a 8,7 MB |

## Arquitectura y entrenamiento

sanoTTS no es un transformer generativo de texto: es un sistema TTS completo compuesto por un front-end (fonemizacion y G2P) y un decodificador de audio. En la version 0.7.0, `heart` sustituye el decodificador neuronal de 1,46 M de parametros por un decodificador armonico-mas-ruido de 75.218 parametros en float16, lo que reduce el modelo a 888.097 parametros y 3,44 MB manteniendo el streaming. Las voces nano (~110.000 parametros) emplean el fonemizador de Piper via espeak-ng como extra opcional en Python. El modelo `heart-nano` combina un decodificador de 104.215 parametros con un modelo G2P de 96.511 parametros para palabras fuera de diccionario.

La model card menciona destilacion como tecnica de entrenamiento (tag `distillation`) y una evaluacion sobre 200 frases de Wikipedia reservadas, medida con Qwen3-ASR-1.7B para WER y UTMOS22-strong para calidad. No se especifican el numero de horas de audio de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es la eficiencia extrema: inferencia en una sola hebra de CPU, en WebAssembly sin servidor y en microcontroladores ESP32-S3 con salida por GPIO.

## Capacidades

- Sintesis de voz en streaming con baja latencia: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en la categoria CPU streaming del Open TTS Leaderboard.
- Conversion de texto a audio a 24 kHz con decodificador armonico-mas-ruido y decodificacion en float16.
- G2P neuronal para palabras ausentes de diccionario, con modelo dedicado de 96.511 parametros en `heart-nano`.
- Fonemizacion multilingue mediante Piper/espeak-ng en las voces nano.
- Ejecucion en el navegador via WebAssembly y JavaScript, sin servidor ni subida de datos.
- Ejecucion en microcontroladores (ESP32-S3) en tiempo real.
- 40+ voces en 17 idiomas, incluidas variantes de distinto tamano para un mismo idioma.
- Interfaz de linea de comandos (`sanotts say`) y libreria Python (`pip install sanotts`).
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking; no es un modelo de lenguaje.

## Casos de uso

- Dispositivos empotrados con voz: integrar `heart-nano` en un ESP32-S3 con salida por GPIO a un LM386 y un altavoz para dar voz a electrodomesticos, juguetes o wearables sin conexion a la nube.
- Accesibilidad web: usar los bundles WebAssembly para leer contenido en voz alta directamente en el navegador, sin enviar texto a un servidor, lo que preserva la privacidad del usuario.
- Interfaces de voz offline: sintetizar respuestas en asistentes locales o sistemas de navegacion sin conectividad, aprovechando la huella de ~215 KB a 8,7 MB por voz.
- Senalizacion y avisos en dispositivos IoT: generar mensajes hablados en 17 idiomas en hardware de bajo coste donde no cabe un modelo TTS convencional.
- Prototipado rapido de voces: emplear la CLI `sanotts say` con `--voice` para generar muestras en distintos idiomas y tamanos de modelo y comparar calidad y latencia antes de desplegar.
- Aplicaciones de bajo consumo en tiempo real: la latencia de 2,1 ms p50 hasta el primer audio permite conversaciones interactivas en CPU sin GPU ni NPU.
- Educacion y aprendizaje de idiomas: disponer de voces en nepalí, hindi, vietnamita, indonesio y otros idiomas en entornos con recursos de hardware minimos.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecucion de los mantenedores con sanotts 0.5.7, PR #69 del Open TTS Leaderboard; los clips de 0.5.8 usan el G2P mas pequeno):

| Metrica | heart-nano (0.5.7) |
|---|---|
| Tiempo hasta primer audio, p50 | 2,1 ms |
| Tiempo hasta primer audio, p95 | 2,8 ms |
| WER compuesto | 0,92 % |
| UTMOS | 3,88 |
| RTFx | 173 |

Comparativa interna de `heart` frente a `heart-2p27m` (200 frases reservadas, Qwen3-ASR-1.7B y UTMOS22-strong):

| Metrica | `heart` (0.7.0) | `heart-2p27m` (hasta 0.5.8) |
|---|---|---|
| Parametros | 888.097 | 2.272.145 |
| Tamano de carpeta | 3,44 MB | 9,14 MB |
| WER plano / con simbolos | 2,83 % / 6,23 % | 3,27 % / 6,48 % |
| UTMOS plano / con simbolos | 4,05 / 4,09 | 3,27 / 3,29 |

Voces nano (200 frases reservadas de Wikipedia):

| Voz | Parametros | WER plano / simbolos | UTMOS plano |
|---|---:|---|---:|
| `hfc-nano` | 110.143 | 3,89 % / 4,03 % | 4,19 |
| `amy-nano` | 110.143 | 4,06 % / no disponible | 4,04 |
| `kristin-nano` | 109.630 | 4,57 % / 5,14 % | 4,12 |
| `de-nano` | 110.143 | 8,33 % / 11,41 % | no disponible |
| `fr-nano` | 110.143 | 7,13 % / 10,54 % | 2,74 |
| `es-nano` | 110.143 | 5,12 % / 8,44 % | 2,18 |
| `it-nano` | 110.143 | 4,95 % / 6,69 % | 2,91 |

## Requisitos de hardware

- Inferencia en CPU: `heart-nano` corre en una sola hebra de CPU en NumPy; no requiere GPU ni NPU.
- Microcontroladores: ESP32-S3 (~3 dolares) en tiempo real, con salida por GPIO a un LM386 y un altavoz.
- Navegador: WebAssembly y JavaScript, sin servidor; el modelo se ejecuta en el cliente.
- VRAM estimada: no aplica, ya que el diseno es para CPU y microcontroladores; no se documentan requisitos de GPU.
- GPU recomendadas: no disponibles; el modelo no esta pensado para aceleracion GPU.
- Cabe en cualquier GPU consumer, pero no es su objetivo; el despliegue tipico es CPU, navegador o MCU.
- Opciones de despliegue: libreria `sanotts` (Python), CLI `sanotts say`, bundles `sanotts-web` en el navegador, pesos GGUF en el repositorio.
- Latencia: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en CPU streaming; RTFx de 173 en `heart-nano`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS (`heart-nano`) | 104.215 + 96.511 G2P | no disponible | WER 0,92 %, UTMOS 3,88, TTFA 2,1 ms p50 | GPL-3.0 | Hugging Face, navegador, MCU |
| sanoTTS (`heart` 0.7.0) | 888.097 | no disponible | WER 2,83 % plano, UTMOS 4,05 | GPL-3.0 | Hugging Face, navegador |
| Piper | no disponible en la informacion | no disponible | no disponible | no disponible | usado como fonemizador por sanoTTS |
| Modelos TTS neuronales convencionales | ordenes de magnitud mayores | no disponible | no disponible | variable | servidor/GPU |

No se dispone en la informacion proporcionada de datos comparativos de parametros, contexto ni rendimiento de alternativas como Piper o modelos TTS de mayor tamano; esos campos figuran como no disponibles.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial puede requerir consulta con Ampixa Labs; el nucleo Python es MIT, pero los pesos y bundles estan bajo GPL-3.0.
- Calidad variable por idioma: el WER va de 3,89 % en `hfc-nano` a 8,33 % en `de-nano` (11,41 % con simbolos), y el UTMOS de `es-nano` es 2,18 frente a 4,19 de `hfc-nano`.
- El polaco es solo de demostracion: sus pesos no estan alojados en el repositorio de Hugging Face.
- El repositorio conserva una voz china antigua por compatibilidad; la demo usa el reemplazo chino Xiaoya.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, tool calling ni agentes.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de los idiomas listados; esos datos figuran como no disponibles.
- El rendimiento en microcontroladores depende de la voz elegida: las voces de mayor tamano (hasta 2,27 M de parametros, 9,14 MB) pueden no caber en MCUs con poca memoria.
- La fonemizacion de las voces nano requiere el extra opcional `sanotts[piper]` en Python.

## Enlaces

- Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Demo en navegador: https://tts.ampixa.com/sanoTTS
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?streaming-cpu=
- PR #69 del leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio GitHub: https://github.com/Ampixa/sanoTTS
- Sitio de Ampixa Labs: https://ampixa.com
- Contacto comercial: yash@ampixa.com
