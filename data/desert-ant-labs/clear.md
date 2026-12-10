# desert-ant-labs/clear

## Resumen

Clear es un modelo de mejora de voz (speech enhancement) desarrollado por Desert Ant Labs que realiza tres tareas en una sola pasada: reduccion de ruido, eliminacion de reverberacion (dereverb) y normalizacion de sonoridad (loudness). Convierte grabaciones de voz capturadas en entornos no controlados, como una cafetería, una habitacion sin tratar o un microfono Bluetooth, en audio con calidad de estudio a 48 kHz. Esta disenado para podcasters, creadores de video y aplicaciones de voz que necesitan calidad de audio profesional sin depender de servicios en la nube.

La caracteristica diferencial es su ejecucion completamente on-device: en Apple utiliza el Neural Engine a traves de Core ML, y en Android, Linux, Windows y navegador funciona mediante LiteRT (el runtime sucesor de TensorFlow Lite). El repositorio ocupa 0,3 GB y distribuye pesos en formato TFLite, ONNX y Core ML. La version actual de los pesos es la v0.3.0.

El modelo se distribuye bajo licencia source-available propia (desert-ant-labs-source-available), no como open source aprobada por la OSI, lo que condiciona su uso comercial. No se especifican parametros, arquitectura interna ni longitud de contexto, ya que se trata de un modelo de audio-audio y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo audio-to-audio; runtime Core ML y LiteRT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; no aplica ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos distribuidos para Core ML y LiteRT) |
| Idiomas soportados | no disponible (procesamiento de senal de voz, independiente del idioma) |
| Licencia | desert-ant-labs-source-available (source-available, no OSI) |
| Formato de pesos | TFLite, ONNX, Core ML |
| Frecuencia de salida | 48 kHz |
| Modalidad | audio-a-audio (mono por defecto; estereo opcional) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Version de pesos | v0.3.0 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de red, numero de capas, parametros o estrategia de entrenamiento). La model card unicamente describe el comportamiento de salida y los runtimes de despliegue: Core ML con ejecucion en el Apple Neural Engine y LiteRT para el resto de plataformas. El modelo procesa un canal a la vez, de modo que mantener un par estereo cuesta una pasada de inferencia por canal, medida por el autor en 1,8 veces el coste de una pasada mono.

El pipeline integra mastering conjunto de canales con una unica ganancia y una unica envolvente de limitador aplicadas a todos los canales, preservando la imagen estereo original. Incluye presets de sonoridad (por ejemplo, Spotify) y medicion de true peak en dBFS. No hay datos publicados sobre volumen de datos de entrenamiento, composicion del dataset ni uso de tecnicas como RLHF o DPO, algo esperable en un modelo de mejora de senal y no de lenguaje.

## Capacidades

- Reduccion de ruido: elimina HVAC, clics de teclado, ruido de raton, golpes en el microfono, zumbido de sala, ventiladores de portatil y fondo de cafeteria.
- Eliminacion de reverberacion: reduce el eco de habitaciones, oficinas y hoteles sin anadir reverberacion propia.
- Normalizacion de sonoridad: aplica mastering con presets (por ejemplo, Spotify) y reporta el true peak medido en dBFS.
- Salida a 48 kHz, mono por defecto y estereo opcional con modo `preserve`.
- Procesamiento on-device sin dependencia de la nube, con descarga y cache de pesos desde Hugging Face en el primer uso.
- SDKs nativos en Swift, Kotlin y JavaScript/TypeScript (navegador y Node).
- Medicion de rendimiento por fases (`phaseTimings.modelPredictSec`) y factor de tiempo real (`realtimeFactor`).
- Dos variantes con el mismo tamano y velocidad: `clear-studio` (por defecto, caracter de estudio silencioso) y `clear-natural` (seleccionable solo desde el SDK Swift).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es un modelo puramente de audio.

## Casos de uso

- Postproduccion de podcast: limpiar grabaciones hechas en casa o en exteriores y entregar audio a 48 kHz con sonoridad normalizada para plataformas como Spotify, usando los presets de mastering incluidos.
- Creacion de video y streaming: eliminar eco y ruido de fondo de la voz en grabaciones de camara o microfono de solapa antes de la edicion, sin subir el material a un servicio externo.
- Aplicaciones de voz en tiempo real en movil: integrar el SDK de iOS o Android para mejorar el audio de llamadas, notas de voz o asistentes, aprovechando la ejecucion en el Neural Engine o LiteRT.
- Reuniones y grabadoras de voz: limpiar el audio de reuniones capturado con microfonos integrados o Bluetooth, reduciendo el ruido de sala y el eco de oficinas sin tratar.
- Procesamiento por lotes en servidor: usar la variante Node del SDK para limpiar grandes volumenes de archivos de audio en pipelines de backend con LiteRT.
- Edicion en navegador: incorporar la version JavaScript en herramientas web de edicion de audio que procesen la voz en el cliente, sin coste de infraestructura en la nube.
- Accesibilidad y transcripcion: preprocesar audio ruidoso antes de pasarlo a sistemas de reconocimiento automatico del habla para mejorar la precision en entornos adversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida interna de coste: mantener estereo cuesta 1,8 veces una pasada mono. No hay datos de PESQ, STOI, SI-SDR ni comparaciones cuantitativas con otros modelos de mejora de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion on-device y no se publican requisitos de memoria.
- GPU recomendadas: no aplica en el sentido habitual; en Apple se ejecuta en el Neural Engine y en el resto de plataformas mediante LiteRT (CPU, GPU o aceleradores disponibles).
- Compatibilidad con GPU de consumo: no se especifica; el despliegue objetivo son dispositivos moviles, navegador y equipos de escritorio con los runtimes soportados.
- Opciones de despliegue: Core ML (iOS, macOS, tvOS, visionOS), LiteRT (Android, Linux, Windows, navegador), Node con nucleo nativo precompilado, y SDKs Swift, Kotlin y JavaScript.
- Latencia y throughput: no se publican cifras absolutas; el SDK expone `realtimeFactor` y desglose de tiempos por fase para medirlos en cada dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clear (desert-ant-labs) | audio-to-audio | Denoise + dereverb + loudness on-device | Source-available propia | Hugging Face, SDKs Swift/Kotlin/JS |
| DeepFilterNet | audio-to-audio | Denoise y dereverb en tiempo real | Open source (MIT/Apache segun version) | GitHub, pesos publicos |
| RNNoise | audio-to-audio | Supresion de ruido ligera | Open source (BSD) | GitHub, integrable en C |
| Adobe Podcast Enhance | servicio | Mejora de voz en la nube | Propietaria | Web |

No se dispone de datos publicados de rendimiento de Clear que permitan una comparacion cuantitativa con estas alternativas; la comparativa se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, robustez ni evaluacion objetiva de calidad; el rendimiento real depende del tipo de ruido y de la grabacion.
- Riesgo de artefactos o perdida de naturalidad en voces no vistas durante el entrenamiento, aunque el autor afirma que no introduce bombeo ni ruido musical.
- La licencia es source-available propia, no open source aprobada por la OSI; el uso comercial esta sujeto a los terminos del enlace de licencia del autor y debe revisarse antes de produccion.
- El modelo procesa un canal a la vez; el estereo duplica el coste de inferencia (1,8 veces medido por el autor).
- La seleccion de variante (`clear-natural`) solo esta disponible desde el SDK Swift; Kotlin y JavaScript usan la variante por defecto.
- La descarga inicial de pesos desde Hugging Face requiere conectividad; despues se cachean, pero el primer arranque no es totalmente offline.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, por lo que no debe evaluarse con benchmarks de LLM.
- No se especifican idiomas ni limitaciones linguisticas; al operar sobre senal de voz, la calidad puede variar segun el tipo de habla y el idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clear
- Pesos v0.3.0: https://huggingface.co/desert-ant-labs/clear/tree/v0.3.0
- Demo: https://desertant.com/models/clear/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
