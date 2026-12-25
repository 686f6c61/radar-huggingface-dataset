# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de modelos de síntesis de voz (text-to-speech) de tamaño ultrarreducido desarrollada por ampixa (Ampixa Labs, Ashish) y publicada bajo licencia GPL-3.0. El nombre procede del nepalí *sano* (सानो, "pequeño") y describe con precisión la propuesta: voces neuronales de entre 26.435 y 2.272.145 parámetros que sintetizan audio a 24 kHz en streaming sin depender de la nube ni de aceleradores NPU. El caso más extremo de la familia, `en-hfc-26k`, completa toda la cadena de texto a audio en 26.435 parámetros y un único fichero de 53 KB.

La relevancia del proyecto está en su rango de despliegue: el modelo funciona en tiempo real sobre un microcontrolador ESP32-S3 de unos 3 dólares (salida por un GPIO hacia un LM386 y un altavoz) y también en el navegador mediante WebAssembly y JavaScript, sin servidor. La versión `heart-nano` (201.726 parámetros en total, incluyendo el modelo G2P) ocupa el primer puesto en la categoría de streaming en CPU del Open TTS Leaderboard en tiempo hasta el primer audio, con 2,1 ms de mediana y 2,8 ms en p95.

El repositorio distribuye pesos en formato GGUF y un catálogo de 64 voces en 30 idiomas, con un demo web que sirve 31 voces en 17 idiomas. En el momento de la ficha acumula 578.395 descargas y 267 likes en Hugging Face, y el proyecto publica versiones frecuentes (sanotts 0.7.1, sanotts-web 0.4.1, librería Arduino 0.2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en streaming con front-end G2P; decodificador armónico-más-ruido (H+N) en float16 en `heart` 0.7.0; detalles de capas no disponibles |
| Parametros totales | 26.435 – 2.272.145 según la voz; 294.279 en los metadatos del Hub; `heart-nano` 201.726 (104.215 de voz + 96.511 de G2P) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repo); pesos en float16 en el decodificador de `heart` 0.7.0; resto no disponible |
| Idiomas soportados | 30: inglés, nepalí, hindi, vietnamita, indonesio, chino, alemán, francés, español, italiano, portugués, ruso, checo, rumano, turco, árabe, polaco, neerlandés, tamil, bengalí, telugu, ucraniano, japonés, griego, maratí, hebreo, coreano, sueco, urdu y persa |
| Licencia | GPL-3.0 para los pesos; el núcleo de Python es MIT; consultas comerciales con Ampixa Labs |
| Formato de pesos | GGUF; ficheros de voz de ~215 KB a 8,7 MB (53 KB para `en-hfc-26k`); WebAssembly y JavaScript para el navegador |

## Arquitectura y entrenamiento

La familia sanoTTS se compone de dos piezas encadenadas: un modelo G2P (grafema a fonema) de 96.511 parámetros en el caso de `heart-nano`, que resuelve las palabras ausentes del diccionario, y un modelo acústico en streaming que produce audio a 24 kHz. Para las voces nano de ~110 k parámetros, la fonemización delega en espeak-ng a través de un extra opcional (`pip install "sanotts[piper]"`), lo que sugiere la reutilización de componentes del ecosistema Piper. La inferencia completa de `heart-nano` puede ejecutarse en NumPy sobre un único hilo de CPU.

En la versión 0.7.0, `heart` sustituye el decodificador neuronal de 1,46 M parámetros por un decodificador armónico-más-ruido de 75.218 parámetros en float16, reduciendo el modelo de 2.272.145 a 888.097 parámetros y el tamaño de la carpeta de 9,14 MB a 3,44 MB. El modelo de 2,27 M sigue disponible como `heart-2p27m`. La etiqueta `distillation` del repositorio indica que el entrenamiento emplea destilación, aunque no se publican el número de tokens, la composición del corpus, ni si se aplicaron RLHF o DPO. Los valores de WER y UTMOS se calculan sobre 200 frases reservadas con los mismos evaluadores en todas las voces, lo que permite comparar versiones dentro de la propia familia.

## Capacidades

- Síntesis de voz en streaming a 24 kHz con tiempos de primer audio de 2,1 ms de mediana y 2,8 ms en p95 en la categoría de CPU del Open TTS Leaderboard.
- Generación de audio en tiempo real sobre un ESP32-S3 mediante la librería Arduino 0.2.0 y el código C99 `mcu/src/snt_tiny.c`.
- Ejecución en el navegador mediante WebAssembly y JavaScript (`sanotts-web`), sin servidor ni subida de texto.
- Identificación de las 64 voces del catálogo en 30 idiomas, incluidas las voces nano de ~110 k parámetros en inglés (Amy, HFC, Kristin), alemán, francés, español, italiano, vietnamita, ruso, hindi, indonesio y nepalí.
- Modelo G2P de respaldo para palabras fuera de diccionario, con pronunciación de nombres propios y topónimos extranjeros.
- Normalización de texto enriquecido: el modelo distingue entre texto plano y texto con símbolos a la hora de reportar WER y UTMOS, lo que indica manejo de cifras, horas y puntuación.
- Ejecución sin GPU, sin NPU y sin acceso a red.
- No dispone de tool calling, function calling, capacidad de agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistente de voz en microcontroladores: la voz `en-hfc-26k` (26.435 parámetros, 53 KB) cabe en la flash de un ESP32-S3 y sintetiza en tiempo real por un GPIO hacia un LM386, lo que permite dispositivos de voz sin conexión a red ni nube.
- Aplicaciones web accesibles sin servidor: `sanotts-web` ejecuta la síntesis en el cliente con WebAssembly, de modo que el texto del usuario nunca sale del navegador; es adecuado para lectores de pantalla, interfaces de accesibilidad y avisos en tiempo real.
- Dispositivos domésticos y de automoción: las voces nano de ~215 KB permiten actualizaciones por OTA triviales y arranque instantáneo en altavoces inteligentes, paneles de ascensor o sistemas de anuncios ferroviarios.
- Evaluación y prototipado rápido en CPU: `heart-nano` corre en NumPy sobre un hilo de CPU con RTFx 173, suficiente para generar corpus de audio sintético, datos de aumento de audio o pruebas de regresión de pipelines de ASR.
- Multilingueidad a escala: el catálogo cubre 30 idiomas, entre ellos hindi, nepalí, tamil, bengalí, telugu, urdu y persa, con lo que se puede dar soporte a mercados asiáticos y de Oriente Medio desde un mismo runtime.
- Sistemas empotrados con presupuesto de almacenamiento limitado: el tamaño de 3,44 MB de la carpeta `heart-dsp/` (888.097 parámetros, WER del 2,83 %) la hace viable en dispositivos con menos de 8 MB de flash.
- Investigación en TTS extrema: los resultados publicados (WER 2,83 % con `heart` 0.7.0 frente a 3,27 % con `heart-2p27m`) permiten usar la familia como referencia para estudiar el límite inferior de parámetros en síntesis neuronal.

## Benchmarks y rendimiento

| Modelo | Parametros | WER (texto plano) | WER (con simbolos) | UTMOS (plano / simbolos) | Notas |
|---|---:|---:|---:|---:|---|
| `en-hfc-26k` | 26.435 | 4,23 % | no disponible | 3,69 | 200 frases reservadas |
| `heart` 0.7.0 (`heart-dsp/`) | 888.097 | 2,83 % | 6,23 % | 4,05 / 4,09 | Decodificador H+N en float16 |
| `heart-2p27m` | 2.272.145 | 3,27 % | 6,48 % | 3,27 / 3,29 | Versión previa de `heart` |
| `hfc-nano` | 110.143 | 3,89 % | no disponible | 4,19 | 200 frases reservadas |
| `heart-nano` (run 0.5.7) | 201.726 (voz 104.215 + G2P 96.511) | Composite WER 0,92 % | no disponible | 3,88 | RTFx 173; 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en CPU streaming |

Los datos de `heart-nano` proceden de la ejecución de los mantenedores de sanotts 0.5.7 (PR #69 del Open TTS Leaderboard); los clips publicados son de 0.5.8, con el modelo G2P reducido. Los resultados de `en-hfc-26k`, `hfc-nano`, `heart` y `heart-2p27m` usan las mismas 200 frases reservadas y los mismos evaluadores, por lo que son comparables entre sí.

## Requisitos de hardware

- Inferencia en CPU sin GPU: `heart-nano` se ejecuta en NumPy sobre un único hilo de CPU con RTFx 173, es decir, unas 173 veces más rápido que el tiempo real.
- Rango de memoria por voz: de 53 KB (`en-hfc-26k`) a 8,7 MB (`heart-2p27m`); las voces nano ocupan ~215 KB cada una y `heart` 0.7.0, 3,44 MB.
- Microcontroladores: ESP32-S3 (unos 3 USD) con salida por GPIO a un LM386 y altavoz; compatible con la librería Arduino 0.2.0 y el fichero C99 `mcu/src/snt_tiny.c`.
- Navegador: WebAssembly y JavaScript mediante `sanotts-web` 0.4.1, sin requisitos de servidor.
- VRAM en GPU: no disponible, el proyecto no documenta requisitos de VRAM por tratar la CPU y el MCU como objetivos principales.
- Opciones de despliegue: `pip install sanotts` (CLI `sanotts say "..." --voice heart-nano -o hello.wav`), `pip install "sanotts[piper]"` para la fonemización con espeak-ng, `sanotts-web` para el navegador, librería Arduino y C99 para microcontroladores, y pesos GGUF en el repositorio.
- Latencia: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en la categoría de CPU streaming del Open TTS Leaderboard.
- No se publican cifras de throughput en GPU ni requisitos de VRAM para decodificación en aceleradores, ya que los modelos están pensados para inferencia en CPU y dispositivos empotrados.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| sanoTTS (`heart-nano`) | 201.726 (voz 104.215 + G2P 96.511) | no disponible | WER composite 0,92 %; UTMOS 3,88; RTFx 173; TTFA 2,1 ms p50 | GPL-3.0 (pesos), MIT (runtime Python) | Hugging Face, `pip install sanotts`, demo web, Arduino |
| sanoTTS (`heart` 0.7.0) | 888.097 | no disponible | WER 2,83 %; UTMOS 4,05 | GPL-3.0 | Hugging Face, `pip install sanotts` |
| sanoTTS (`en-hfc-26k`) | 26.435 | no disponible | WER 4,23 %; UTMOS 3,69 | GPL-3.0 | Hugging Face, `sanotts-web`, Arduino 0.2.0 |
| Piper (referencia del ecosistema) | no disponible | no disponible | no disponible en la información proporcionada | MIT | `pip install "sanotts[piper]"` (extra para fonemización) |

No se dispone de datos publicados de otros sistemas de TTS ultraligeros directamente comparables en parámetros y entorno de ejecución (microcontrolador y WASM) en la información proporcionada; cualquier comparación fuera de la propia familia quedaría sin cifras verificables. Piper aparece únicamente como dependencia opcional para espeak-ng, no como modelo con niveles de rendimiento documentados en este repositorio.

## Limitaciones y advertencias

- Riesgo de alucinación acústica: el WER empeora de forma notable al exponer el modelo a texto con símbolos (de 2,83 % a 6,23 % en `heart` 0.7.0 y de 3,27 % a 6,48 % en `heart-2p27m`), lo que indica degradación con cifras, abreviaturas y puntuación.
- Cobertura desigual por idioma: la model card declara 30 idiomas en el catálogo, pero los metadatos del Hub listan seis (en, ne, hi, vi, id, zh) y el tag de licencia y idiomas solo enumera seis; conviene verificar el soporte real del idioma objetivo antes de integrar.
- Polaco solo está disponible en el demo: sus pesos no se alojan en este repositorio de Hugging Face. El repositorio conserva además la voz china antigua por compatibilidad, mientras que el selector en vivo usa su reemplazo Xiaoya, por lo que la correspondencia entre voces del picker y ficheros del repo no es uno a uno.
- Requiere `pip install "sanotts[piper]"` para la fonemización con espeak-ng en las voces nano; sin este extra, la cobertura léxica depende únicamente del G2P de respaldo.
- Licencia GPL-3.0 para los pesos: es una licencia copyleft que condiciona la integración en productos propietarios. El núcleo Python es MIT, pero las consultas comerciales deben dirigirse a Ampixa Labs (ashish@ampixa.com).
- Calidad de voz limitada por el tamaño: los UTMOS publicados oscilan entre 3,27 y 4,19, muy por debajo de sistemas de varios cientos de millones de parámetros; adecuado para avisos, IoT y accesibilidad, pero no para audiolibros o doblaje.
- El modelo no gestiona entradas de audio ni visión, no soporta tool calling ni agentes, y no dispone de longitud de contexto documentada, por lo que no debe plantearse como motor de conversación de larga duración.
- Los resultados de benchmark provienen de ejecuciones y versiones concretas (sanotts 0.5.7 para los datos de `heart-nano` en el leaderboard, mientras los clips corresponden a 0.5.8 con G2P reducido); hay que fijar la versión del runtime al reproducir cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Carpeta `en-hfc-26k`: https://huggingface.co/ampixa/sanoTTS/tree/main/en-hfc-26k
- Demo en vivo: https://tts.ampixa.com/sanoTTS
- Página del proyecto en Ampixa: https://ampixa.com/sanotts/
- Sitio del autor: https://ampixa.com
- Contacto comercial: ashish@ampixa.com
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- PR #69 del Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio de código: https://github.com/Ampixa/sanoTTS
- Imagen del flujo MCU: https://raw.githubusercontent.com/Ampixa/sanoTTS/master/docs/assets/saanotts-mcu-hero.png
