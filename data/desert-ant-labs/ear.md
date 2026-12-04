# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificación de idioma hablado (spoken language identification) desarrollado por Desert-Ant-Labs. Su función es determinar en qué idioma se está hablando en un fragmento de audio de entre 5 y 30 segundos, antes de pasarlo a un sistema de transcripción. De este modo, permite enrutar el audio al modelo de reconocimiento de voz (ASR) correcto, evitando transcripciones erróneas cuando el idioma no se conoce de antemano. Cubre 102 idiomas y devuelve una puntuación de confianza por idioma, marcando el resultado como poco fiable cuando las dos hipótesis principales están demasiado próximas.

El modelo está diseñado para inferencia totalmente en el dispositivo (on-device), sin conexión a red. Se distribuye en dos formatos: Core ML para plataformas Apple (iOS, macOS, tvOS, visionOS), con un peso de 5,0 MB, y LiteRT/TFLite para Android, Linux, Windows, navegador y Node, con 10,7 MB. La latencia declarada es de 7,6 ms en un MacBook Pro, lo que lo hace adecuado para aplicaciones móviles y sistemas embebidos con requisitos estrictos de privacidad y consumo.

La relevancia actual del modelo reside en su papel como componente de enrutamiento dentro de pipelines de voz multilingües: es un clasificador ligero, no un modelo generativo, y su utilidad es la de reducir errores en cascada en sistemas de transcripción, subtitulado o asistentes de voz que operan con hablantes de idiomas diversos. La licencia es propietaria de código disponible (source-available), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; se distribuye como grafo LiteRT/TFLite y Core ML) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 5 a 30 segundos por clip |
| Tipos de cuantización | No disponible (pesos ya optimizados para edge: 5,0 MB Core ML, 10,7 MB LiteRT) |
| Idiomas soportados | 102 idiomas (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, zh, zu) |
| Licencia | desert-ant-labs-source-available (propietaria, código disponible) |
| Formato de pesos | LiteRT/TFLite, Core ML (con versión etiquetada v0.2.0) |
| Tamaño del repositorio | 0,1 GB |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Latencia declarada | 7,6 ms en MacBook Pro |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni representación de entrada). Se sabe que es un clasificador de audio que opera sobre clips de 5 a 30 segundos y que produce una distribución de probabilidad sobre 102 idiomas, con una salida adicional de fiabilidad basada en la separación entre las dos clases más probables. El modelo se distribuye compilado para LiteRT y Core ML, lo que implica que el grafo se ha optimizado para ejecución en CPU, GPU móvil o Neural Engine de Apple.

Tampoco se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco probables en un clasificador de este tipo). Los benchmarks publicados por el autor se evalúan sobre conjuntos de test de Common Voice, VoxPopuli, Multilingual LibriSpeech, NST y un conjunto propio de condiciones en inglés (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1), lo que sugiere un entrenamiento con datos de habla multilingüe de distintos dominios y condiciones acústicas, incluyendo audio de reuniones y entornos ruidosos.

Como innovación destacable, el modelo incorpora una señal de fiabilidad (`isReliable`) que permite al sistema llamante decidir si acepta la detección o si, por el contrario, pregunta al usuario o recurre a un modelo general. Esta funcionalidad es relevante en producción porque convierte un clasificador cerrado en un componente con gestión explícita de la incertidumbre.

## Capacidades

- Identificación de idioma hablado entre 102 idiomas a partir de 5 a 30 segundos de audio.
- Salida de confianza por idioma y lista de candidatos ordenados por probabilidad.
- Indicador de fiabilidad (`isReliable`) que marca resultados ambiguos cuando las dos hipótesis principales están próximas.
- Enrutamiento a reconocedores ASR: la métrica "recognizer routing accuracy" mide la precisión de seleccionar el modelo de transcripción correcto.
- Ejecución totalmente en el dispositivo, sin conexión a red, con pesos de 5,0 MB (Core ML) y 10,7 MB (LiteRT).
- Acepta audio desde fichero o muestras decodificadas a cualquier frecuencia de muestreo (el SDK remuestrea internamente; el ejemplo Kotlin usa 16 kHz).
- Soporte multiplataforma mediante SDK: Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador con WebAssembly y LiteRT.js; Node con núcleo nativo precompilado).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Su capacidad es exclusivamente de clasificación de audio.

## Casos de uso

- Enrutamiento previo a transcripción en asistentes de voz multilingües: el sistema captura los primeros segundos de audio, llama a Ear para identificar el idioma y selecciona el modelo ASR adecuado, evitando transcribir en el idioma equivocado. La ventana de 5 a 30 segundos y la latencia de 7,6 ms permiten hacerlo en tiempo real antes de iniciar la transcripción completa.
- Subtitulado automático de vídeo con hablantes de idiomas diversos: en una plataforma de contenido generado por usuarios, Ear clasifica cada segmento de audio y asigna el motor de subtitulado correspondiente, con la ventaja de que el procesamiento ocurre en el dispositivo del usuario y no requiere subir el audio a un servidor.
- Aplicaciones móviles de aprendizaje de idiomas: la app puede detectar si el estudiante está practicando el idioma objetivo o ha cambiado al materno, y adaptar el ejercicio o la corrección en consecuencia, todo de forma offline y con un consumo de batería mínimo gracias al tamaño reducido del modelo.
- Atención al cliente telefónica automatizada: en una centralita que recibe llamadas en 102 idiomas, Ear identifica el idioma del cliente en los primeros segundos y deriva la llamada al agente o al flujo IVR con el idioma correcto, reduciendo la fricción inicial y los menús de selección manual.
- Indexación y búsqueda de archivos de audio corporativos: en un archivo de reuniones, entrevistas o notas de voz, Ear etiqueta cada grabación con su idioma para permitir búsquedas filtradas por idioma y para seleccionar el modelo de transcripción por lotes adecuado.
- Cumplimiento y privacidad en el sector sanitario o legal: al ejecutarse íntegramente en el dispositivo, permite clasificar el idioma de grabaciones sensibles sin que el audio abandone el terminal, lo que facilita el cumplimiento de requisitos de protección de datos en entornos regulados.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la detección del idioma permite activar el motor de reconocimiento de voz y de síntesis adecuado en aplicaciones de transcripción en vivo, sin intervención manual del usuario.
- Enrutamiento en dispositivos IoT y asistentes de hogar: con pesos de 10,7 MB en LiteRT, el modelo cabe en dispositivos con recursos limitados y permite que un altavoz inteligente identifique el idioma de la orden antes de enviarla al servicio en la nube, reduciendo el ancho de banda y la latencia percibida.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). La métrica "recognizer routing accuracy" mide la precisión de seleccionar el reconocedor ASR correcto.

| Dataset | Idiomas | Clips | Precisión de identificación | Precisión de enrutamiento |
|---|---|---|---|---|
| Common Voice | 15 | 7.500 | 0,980 | 0,990 |
| VoxPopuli | 16 | 3.221 | 0,993 | 0,998 |
| Multilingual LibriSpeech | 7 | 2.660 | 0,992 | 0,997 |
| NST (noruego y sueco) | 2 | 1.000 | 0,996 | 1,000 |
| Inglés en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1) | 1 | 1.660 | 0,977 | 0,980 |

Los clips evaluados tienen entre 5 y 30 segundos de duración. No se han publicado en la información disponible resultados comparativos con otros modelos de identificación de idioma, ni métricas de latencia o throughput más allá de los 7,6 ms declarados en MacBook Pro.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU, GPU integrada o Neural Engine. El peso en disco es de 5,0 MB (Core ML) y 10,7 MB (LiteRT).
- GPU recomendadas: no requiere GPU dedicada. En Apple se beneficia del Neural Engine; en Android y Linux se ejecuta sobre LiteRT con aceleración por CPU o GPU móvil.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles de gama media; no necesita GPU de centro de datos (A100, H100) para inferencia.
- Opciones de despliegue: SDK oficial para Swift (paquete `desert-ant-core` desde 6.0.1), Kotlin (`ai.desertant:bom:6.0.1` y `ai.desertant:ear`), JavaScript (`@desert-ant-labs/ear` con `@litertjs/core` para navegador, o subruta `/native` para Node). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia: 7,6 ms por inferencia en MacBook Pro según el autor. No se publican datos de throughput ni de latencia en dispositivos móviles.
- Memoria: no se especifica el consumo de RAM en inferencia; por el tamaño de los pesos, es previsible que sea muy reducido, pero el dato no está disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con otros modelos de identificación de idioma hablado (por ejemplo, clasificadores basados en Whisper, VoxLingua107 o modelos de langid comerciales). Los datos disponibles no permiten establecer una comparativa rigurosa de parámetros, contexto, rendimiento o licencia frente a alternativas.

| Modelo | Tipo | Idiomas | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|
| Ear (desert-ant-labs) | Clasificador de audio LiteRT/Core ML | 102 | Source-available propietaria | Sí (5,0-10,7 MB) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no transcribe, no traduce y no responde a instrucciones; solo clasifica el idioma del audio.
- Requiere clips de entre 5 y 30 segundos; no se documenta el comportamiento con audios más cortos o más largos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La precisión cae en condiciones acústicas adversas: el conjunto de inglés en cuatro condiciones (incluyendo AMI, CHiME-6 y NOTSOFAR-1, con ruido y solapamiento de hablantes) obtiene 0,977 frente a 0,993 en VoxPopuli, lo que sugiere degradación en audio de reuniones y entornos ruidosos.
- Riesgo de confusión entre idiomas próximos (por ejemplo, noruego y sueco, o variedades del árabe); el modelo mitiga parcialmente este riesgo con el indicador `isReliable`, pero no lo elimina.
- No se documentan sesgos por acento, género, edad o procedencia de los hablantes; dado el origen de los datos (Common Voice, VoxPopuli, MLS), es previsible un sesgo hacia variedades con mayor representación en esos corpus.
- La licencia es propietaria de tipo source-available (`desert-ant-labs-source-available`), con enlace a https://license.desertant.com/. No es una licencia de código abierto y puede imponer restricciones al uso comercial, a la redistribución o al uso en determinados productos; es imprescindible revisar los términos antes de integrarlo en producción.
- La model card indica que el contenido del repositorio se genera desde `docs/models/ear.md` en el repositorio `desert-ant-core`; los cambios en Hugging Face pueden sobrescribirse.
- El modelo se descarga en el primer uso según el SDK (`downloads on first use`), lo que implica que la primera llamada puede requerir conectividad y añadir latencia.
- No se especifican requisitos de memoria RAM ni comportamiento en dispositivos de gama baja; conviene validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos etiquetados v0.2.0: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/ear.md
- Requisitos del SDK para Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos del SDK para Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos del SDK para JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
