# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas temporales a nivel de palabra (word timestamps) para transcripciones de audio, desarrollado por Desert-Ant-Labs. No es un modelo de reconocimiento de voz en si: recibe una transcripcion ya existente —procedente de Apple SpeechAnalyzer, Whisper o cualquier otro ASR— junto con el audio original, y devuelve las mismas palabras con tiempos de inicio y fin corregidos contra la senal de audio. El problema que resuelve es el desalineamiento tipico de los timestamps generados por reconocedores, que provoca subtitulos desincronizados, cortes de video imprecisos y resaltados mal delimitados.

La relevancia del modelo reside en su extremo minimalismo y su orientacion a dispositivo: los pesos compilados en Core ML ocupan 560 KB y refinan un resultado tipico en pocos milisegundos sin salir del dispositivo. Soporta nueve idiomas (aleman, ingles, espanol, frances, italiano, japones, coreano, portugues y chino) y se distribuye mediante SDKs nativos para Swift, Kotlin y JavaScript, con despliegue en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y Node.

La informacion disponible no detalla la arquitectura interna ni el numero de parametros; los datos publicados se centran en el formato de despliegue (LiteRT/TFLite, Core ML), el tamano de los artefactos y la API de integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal compilado para Core ML y LiteRT/TFLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de busqueda por palabra; audio de hasta 37 horas a sample rates distintos de 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos compilados; 560 KB en Core ML) |
| Idiomas soportados | de, en, es, fr, it, ja, ko, pt, zh (9 idiomas) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML compilado, LiteRT/TFLite; descarga desde Hugging Face con cache local |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (tipo de red, capas, mecanismo de atencion) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones como decodificacion especulativa. Lo unico documentado es el paradigma funcional: el modelo actua como refinador de alineamiento forzado sobre una transcripcion dada, buscando en una ventana alrededor de cada palabra la posicion mas probable en el audio.

El diseno tecnico destacable es la integracion con el ecosistema de despliegue: compilacion a Core ML para plataformas Apple, a LiteRT/TFLite para Android y Linux, y un binding nativo para Node con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64. En Apple, se engancha a SpeechAnalyzer (iOS 26 o posterior) mediante `StreamingRefiner`, que graba el audio pasado al analizador y corrige solo los resultados finalizados, dejando intactos los volatiles.

## Capacidades

- Refinamiento de marcas temporales de inicio y fin a nivel de palabra sobre una transcripcion existente.
- Alineamiento forzado (forced alignment) contra el audio original, con correccion tipica de decenas de milisegundos (ejemplo de la model card: de 2.61-3.04 s a 2.57-2.98 s).
- Integracion con cualquier ASR: Apple SpeechAnalyzer, Whisper u otros, siempre que se aporten palabras y audio.
- Refinamiento en streaming sobre resultados finalizados mediante `StreamingRefiner` en Apple.
- Soporte multilingue para nueve idiomas con comprobacion previa de idioma (`isSupported`); en idiomas no soportados devuelve las palabras sin cambios y sin lanzar error.
- Validacion de entrada: tiempos finitos entre -1 y 10.000.000 segundos, sample rate positivo, audio no vacio y limite de 37 horas para audio distinto de 16 kHz.
- Ejecucion en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y Node.
- No realiza reconocimiento de voz, traduccion, diarizacion ni generacion de texto.

## Casos de uso

- Subtitulado y captioning: refinar los timestamps de un ASR antes de generar subtitulos garantiza que cada palabra aparezca y desaparezca en el instante correcto, lo que reduce la desincronizacion en plataformas de video.
- Edicion de video automatizada: los cortes y resaltados basados en transcripcion necesitan limites de palabra precisos; Align corrige los tiempos para que los clips empiecen y terminen exactamente en la palabra buscada.
- Busqueda y resaltado en audio: en aplicaciones de podcast o grabaciones de reuniones, los timestamps refinados permiten saltar al instante exacto de una mencion y resaltar la frase en la transcripcion.
- Accesibilidad en tiempo real: con `StreamingRefiner` sobre SpeechAnalyzer en iOS 26, se pueden ofrecer subtitulos en vivo con temporizacion ajustada sin enviar audio a la nube.
- Procesamiento por lotes en servidor: el binding de Node con binarios precompilados permite refinar transcripciones de archivos de audio en pipelines de backend (Linux x64/arm64) sin GPU.
- Aplicaciones moviles offline: con 560 KB de pesos, el modelo cabe en el binario de una app Android o iOS y funciona sin conexion, util para grabadoras de voz y notas de reunion.
- Mejora de pipelines ASR existentes: se puede insertar como etapa de postproceso sobre la salida de Whisper u otros motores sin cambiar el reconocedor subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una cifra cualitativa de latencia ("pocos milisegundos" por resultado tipico en dispositivo) y el tamano de los pesos (560 KB en Core ML), sin metricas de precision de alineamiento ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo corre en CPU/NPU en dispositivo. Los pesos Core ML ocupan 560 KB.
- GPU recomendadas: no se requieren GPU dedicadas; el despliegue objetivo son dispositivos Apple (Neural Engine/CPU), Android (CPU/NNAPI via LiteRT) y servidores CPU.
- Compatibilidad con GPU de consumo: irrelevante para este modelo; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: SDK Swift (`desert-ant-core` 6.1.0 o posterior), SDK Kotlin (`ai.desertant:align`), paquete npm `@desert-ant-labs/align` con subruta `/native` para Node, y artefactos LiteRT/TFLite. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: "pocos milisegundos" por resultado tipico en dispositivo segun la model card; no se publican cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con alternativas de alineamiento forzado (por ejemplo, Montreal Forced Aligner, WhisperX o el alineador de Whisper) en la informacion proporcionada. La comparacion cualitativa posible se limita a caracteristicas de despliegue:

| Modelo | Tipo | Tamano | Despliegue | Licencia |
|---|---|---|---|---|
| Align (Desert-Ant-Labs) | Refinador de timestamps | 560 KB (Core ML) | On-device, SDK nativo | Source-available |
| Alineadores clasicos (MFA, WhisperX) | Alineamiento forzado | Mayor, dependiente de modelo acustico | Servidor/CPU, Python | Varía (GPL/MIT/Apache) |
| Reconocedores ASR con timestamps (Whisper) | ASR completo | Cientos de MB a GB | On-device o servidor | MIT/Apache |

Los datos de rendimiento comparado no estan disponibles.

## Limitaciones y advertencias

- No es un modelo ASR: requiere una transcripcion previa; no transcribe audio por si mismo.
- Solo cubre nueve idiomas; para otros devuelve los timestamps originales sin error, lo que puede pasar desapercibido si no se comprueba `isSupported`.
- Los fallbacks estructurales (correccion en el borde de la ventana de busqueda, rango invertido o contexto de streaming no disponible) comprueban la estructura pero no la precision: una correccion plausible pero incorrecta puede colarse.
- Si el modelo falla al ejecutarse, `refine` lanza un error en lugar de aplicar un fallback.
- No se publican datos de sesgos, tasas de alucinacion (no aplica generacion de texto, pero si posibles correcciones erroneas) ni evaluaciones de precision por idioma.
- Licencia source-available con terminos propios (enlace a license.desertant.com): no es una licencia open source aprobada por OSI; es imprescindible revisar las condiciones antes de uso comercial o redistribucion.
- La descarga de pesos se realiza desde Hugging Face en el primer uso y se cachea; en entornos sin red o con politicas de datos estrictas hay que predescargar o empaquetar los pesos.
- El limite de 37 horas para audio distinto de 16 kHz y las restricciones de rango de tiempos condicionan el procesamiento de archivos muy largos o metadatos anomalos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/align/tree/v1.1.0
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
