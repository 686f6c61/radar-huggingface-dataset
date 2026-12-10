# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificación de idioma hablado (spoken language identification) desarrollado por Desert-Ant-Labs. Su función es determinar en qué idioma se está hablando en un fragmento de audio de entre 5 y 30 segundos, antes de enviar ese audio a un sistema de reconocimiento automático del habla (ASR). De este modo, se puede enrutar la grabación al transcriptor correcto y evitar transcripciones erróneas cuando el idioma no está claro.

El modelo cubre 102 idiomas y devuelve una puntuación de confianza por idioma, además de una marca de fiabilidad (`isReliable`) que se activa cuando las dos mejores predicciones están demasiado próximas. Está diseñado explícitamente para ejecución en dispositivo (on-device), sin conexión a internet, con un tamaño de 5,0 MB en formato Core ML para plataformas Apple y 10,7 MB en LiteRT para Android, Linux, Windows y Node.

La relevancia actual del modelo radica en su orientación a edge computing: latencia de 7,6 ms en un MacBook Pro, empaquetado nativo para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, y distribución mediante SDKs en Swift, Kotlin y JavaScript. La versión de pesos publicada es v0.2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de audio; empaquetado Core ML y LiteRT/TFLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 a 30 segundos |
| Tipos de cuantizacion | no disponible (pesos distribuidos como Core ML de 5,0 MB y LiteRT de 10,7 MB) |
| Idiomas soportados | 102 idiomas (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, zh, zu; la model card lista además bo, br, fo, haw, ht, jw, la, mg, nn, sa, si, sq, su, tk, tl, tt, yi) |
| Licencia | desert-ant-labs-source-available (source-available, no open source; enlace: https://license.desertant.com/) |
| Formato de pesos | Core ML (Apple) y LiteRT/TFLite (resto de plataformas); safetensors no disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. La model card lo describe como un clasificador de audio para identificación de idioma hablado, empaquetado en dos formatos de despliegue: Core ML para Apple (con soporte declarado de Apple Neural Engine) y LiteRT/TFLite para el resto de plataformas, incluyendo ejecución en navegador mediante WebAssembly y LiteRT.js. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o horas de audio, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO.

Sí se documenta el comportamiento de salida: el modelo produce una distribución de probabilidad sobre 102 idiomas y expone una señal de fiabilidad derivada de la separación entre las dos mejores predicciones. Esa lógica de "top-2 demasiado próximas" es una innovación práctica orientada a producción, ya que permite degradar de forma controlada (preguntar al usuario o usar un modelo general) en lugar de forzar una predicción errónea. También destaca el procesamiento de audio a cualquier frecuencia de muestreo: el SDK acepta muestras decodificadas a 44.100 Hz o 16.000 Hz y gestiona internamente el remuestreo.

## Capacidades

- Identificación del idioma hablado sobre fragmentos de 5 a 30 segundos de audio.
- Salida con idioma predicho, confianza numérica, lista de candidatos ordenados y marca de fiabilidad.
- Cobertura de 102 idiomas, con especial atención a lenguas africanas y de bajos recursos (kam, kea, luo, nso, umb, wo, ny, lg, ln) junto a los idiomas mayoritarios.
- Ejecución completamente offline y en dispositivo, sin llamadas de red tras la descarga inicial del modelo.
- Acepta audio desde fichero o muestras decodificadas a cualquier frecuencia de muestreo.
- SDKs nativos en Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript (navegador con WebAssembly y Node con núcleo nativo precompilado).
- Descarga diferida del modelo en el primer uso, sin bloqueo del hilo llamante.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un clasificador de audio puro.

## Casos de uso

- Enrutado previo a transcripción: antes de lanzar un modelo ASR, Ear identifica el idioma del clip y selecciona el transcriptor adecuado. Es el caso de uso principal declarado por el autor y el que justifica la métrica de "recognizer routing accuracy".
- Aplicaciones móviles de dictado multilingüe: la app captura 5-30 s de voz, llama a `identify` en el dispositivo y carga el modelo ASR correspondiente, sin enviar audio a un servidor y sin coste de red.
- Atención al cliente con colas multilingües: los audios entrantes se clasifican por idioma antes de asignarse a un agente o a un flujo automatizado, con la ventaja de que los 10,7 MB del modelo LiteRT permiten ejecutarlo en el propio servidor de recepción sin GPU.
- Moderación y analítica de contenido de audio: agregación de estadísticas de idioma sobre grandes volúmenes de grabaciones (podcasts, llamadas, vídeos) procesando en local y evitando subir material sensible a terceros.
- Transcripción en navegador: mediante `@desert-ant-labs/ear` con LiteRT.js y WebAssembly, una aplicación web puede detectar el idioma de una grabación del micrófono antes de decidir qué servicio de transcripción invocar.
- Sistemas de accesibilidad y asistentes de voz: selección automática del paquete de idioma de síntesis o de reconocimiento en función del idioma detectado, con la marca `isReliable` para pedir confirmación al usuario cuando la confianza es baja.
- Preprocesado en pipelines de datos de voz: etiquetado de idioma de corpus para entrenamiento o evaluación de modelos ASR, filtrando clips mal etiquetados o de idioma no deseado antes de entrar en el pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Idiomas | Clips (5-30 s) | Precisión de identificación | Precisión de enrutado de transcriptor |
|---|---|---|---|---|
| Common Voice (test) | 15 | 7.500 | 0,980 | 0,990 |
| VoxPopuli (test) | 16 | 3.221 | 0,993 | 0,998 |
| Multilingual LibriSpeech (test) | 7 | 2.660 | 0,992 | 0,997 |
| NST (noruego y sueco, test) | 2 | 1.000 | 0,996 | 1,000 |
| Inglés en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1, test) | 1 | 1.660 | 0,977 | 0,980 |

Datos de rendimiento en dispositivo declarados: 7,6 ms de inferencia en un MacBook Pro. No se han publicado cifras de throughput ni latencia para Android, Linux, Windows o navegador en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 5,0 MB (Core ML) o 10,7 MB (LiteRT) en almacenamiento y se ejecuta en CPU, GPU integrada o aceleradores neuronales.
- GPU dedicadas: no requiere A100, H100 ni RTX 4090; el diseño está orientado a hardware de consumo y móvil.
- Cabe en cualquier GPU de consumo y en la práctica totalidad de dispositivos móviles actuales; en Apple se beneficia del Neural Engine vía Core ML.
- Opciones de despliegue: SDKs oficiales de Desert-Ant-Labs (`ai.desertant:ear` en Kotlin/Android, paquete Swift `Ear`, `@desert-ant-labs/ear` en npm), sobre Core ML y LiteRT/TFLite. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 7,6 ms por inferencia en MacBook Pro según el autor. Throughput no disponible.
- Almacenamiento del repositorio: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ear (desert-ant-labs) | Clasificador de idioma hablado | 102 | 5-30 s | source-available | Core ML, LiteRT, SDKs Swift/Kotlin/JS |
| Modelos LID de Whisper (OpenAI) | Modelo ASR con detección de idioma integrada | ~99 | 30 s | MIT (pesos) | PyTorch, whisper.cpp, faster-whisper |
| VoxLingua107 (SpeechBrain) | Clasificador de idioma hablado | 107 | variable | Apache 2.0 | PyTorch, SpeechBrain |
| MMS-LID (Meta) | Clasificador de idioma hablado | 126 | variable | CC-BY-NC 4.0 | PyTorch, Transformers |

No se dispone de resultados de benchmarks comparativos directos entre Ear y estos modelos en la información proporcionada, por lo que la comparación de precisión no puede establecerse con rigor. La diferencia principal es de empaquetado y despliegue: Ear está pensado para ejecución nativa en dispositivo con tamaños de 5-10,7 MB, mientras que las alternativas citadas se distribuyen como pesos de PyTorch y requieren un runtime más pesado.

## Limitaciones y advertencias

- Ventana de audio limitada: el modelo está diseñado para 5-30 segundos; no se documenta comportamiento con clips más cortos o más largos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La precisión de 0,977 en inglés bajo condiciones ruidosas (AMI, CHiME-6, NOTSOFAR-1) es la más baja de las publicadas, lo que sugiere degradación en audio con ruido de fondo o solapamiento de hablantes.
- No se detalla el rendimiento por idioma: la cobertura de 102 idiomas no implica precisión homogénea, y las lenguas de bajos recursos del listado (kam, kea, luo, nso, umb, wo) probablemente tengan menos datos de entrenamiento.
- Riesgo de confusión entre lenguas próximas (noruego/sueco, español/portugués, lenguas eslavas); el autor mitiga esto con la marca `isReliable`, que conviene comprobar siempre en producción.
- Licencia `desert-ant-labs-source-available`: no es una licencia de código abierto. Es imprescindible revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial, redistribución o modificación; la información disponible no detalla las condiciones concretas.
- Dependencia de los SDKs propietarios del fabricante para el despliegue; no se documenta una vía de ejecución con runtimes genéricos más allá de los ficheros Core ML y LiteRT.
- No apto para tareas de generación, razonamiento o procesamiento de texto: es exclusivamente un clasificador de audio.
- Descarga del modelo en el primer uso: en entornos sin red o con conectividad restringida hay que preempaquetar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos v0.2.0: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/ear.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
