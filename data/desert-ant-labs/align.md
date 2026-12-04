# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas de tiempo a nivel de palabra (word timestamps) desarrollado por Desert-Ant-Labs. No es un modelo de reconocimiento de voz al uso: recibe una transcripcion ya existente junto con el audio original y devuelve las mismas palabras con tiempos de inicio y fin corregidos, de modo que subtitulos, cortes y resaltados caigan exactamente sobre la palabra pronunciada. Es compatible con transcripciones producidas por cualquier ASR, como Whisper o `SpeechAnalyzer` de Apple.

El modelo esta disenado para ejecucion en dispositivo (on-device) y es extremadamente compacto: 560 KB en formato Core ML compilado, con refinamiento tipico en pocos milisegundos. Se distribuye como SDK multiplataforma (Swift, Kotlin, JavaScript/Node) bajo la libreria `litert`/`tflite`, con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows y Node, y cubre nueve idiomas (de, en, es, fr, it, ja, ko, pt, zh).

Su relevancia actual reside en que resuelve un problema recurrente en pipelines de ASR: los reconocedores entregan tiempos imprecisos que degradan la experiencia de subtitulado y edicion. Align corrige esos tiempos sin reejecutar el reconocimiento, con un coste computacional minimo y sin salir del dispositivo, lo que lo hace adecuado para aplicaciones de transcripcion, accesibilidad y edicion de audio en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo compilado Core ML / LiteRT-TFLite orientado a refinamiento de alineamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (ventana de busqueda por palabra; audio de hasta 37 horas a frecuencias distintas de 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos compilados de 560 KB en Core ML) |
| Idiomas soportados | de, en, es, fr, it, ja, ko, pt, zh (9 idiomas) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Core ML compilado; LiteRT/TFLite (tag `litert`, `tflite`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su naturaleza de red compilada para Core ML y LiteRT/TFLite, orientada a inferencia en dispositivo. El modelo opera como refinador: recibe palabras con marcas de tiempo aproximadas y la senal de audio a 16 kHz, y busca la ubicacion precisa de cada palabra dentro de una ventana alrededor de su tiempo original. Los pesos ocupan 560 KB en Core ML compilado, lo que sugiere una red muy pequena y especializada.

No se han publicado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. Si se documenta el comportamiento de fallback: cuando la correccion cae en el borde de la ventana de busqueda, cuando el rango corregido terminaria antes de empezar o cuando el contexto futuro no esta bufferizado en streaming, el modelo conserva las marcas originales y marca `refined` como falso. Estos fallbacks comprueban estructura, no precision.

## Capacidades

- Refinamiento de marcas de tiempo a nivel de palabra sobre transcripciones existentes de cualquier ASR (Whisper, `SpeechAnalyzer` de Apple, etc.).
- Entrada de audio a 16 kHz con validacion de frecuencia de muestreo, rangos de tiempo (-1 a 10.000.000 s) y audio no vacio.
- Soporte de nueve idiomas con comprobacion previa de idioma (`isSupported`); en idiomas no soportados devuelve las palabras sin cambios sin lanzar error.
- Integracion en streaming con `StreamingRefiner` en plataformas Apple (iOS 26 y posteriores) sobre `SpeechAnalyzer`, corrigiendo solo resultados finalizados.
- Ejecucion en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y Node.
- SDK en Swift, Kotlin y JavaScript/TypeScript (subruta `/native` con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64).
- Descarga y cache de pesos desde Hugging Face en el primer uso.
- No realiza reconocimiento de voz, traduccion ni generacion de texto: su unica funcion es el alineamiento temporal.

## Casos de uso

- Subtitulado automatico preciso: se pasa la transcripcion de un ASR junto al audio y Align ajusta los tiempos de cada palabra para que los subtitulos aparezcan y desaparezcan en el instante correcto, algo critico en accesibilidad y cumplimiento de estandares de subtitulado.
- Edicion de audio y video basada en texto: en herramientas de edicion que permiten cortar por palabras, los tiempos refinados garantizan que los cortes caigan exactamente sobre el inicio y fin de cada palabra, evitando fragmentos truncados.
- Generacion de resaltados y clips: para crear fragmentos destacados a partir de transcripciones (podcasts, entrevistas, clases), los tiempos precisos permiten seleccionar frases completas sin desfases.
- Busqueda y navegacion dentro de audio: indexar transcripciones con marcas de tiempo fiables permite saltar a la palabra exacta en un reproductor, util en apps de notas de voz y reuniones.
- Pipelines de ASR en movil: integrado con `SpeechAnalyzer` mediante `StreamingRefiner`, refina resultados finalizados en tiempo real en iOS, sin enviar audio a la nube.
- Transcripcion multilingue en dispositivo: aplicaciones de dictado y transcripcion en los nueve idiomas soportados que necesitan tiempos precisos sin coste de servidor.
- Postprocesado de transcripciones existentes: cualquier pipeline que ya produzca texto con timestamps aproximados (por ejemplo, lotes de Whisper) puede refinarlos en local con un coste minimo de 560 KB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; los pesos ocupan 560 KB en Core ML compilado, por lo que la huella de memoria es minima y cabe en cualquier dispositivo movil.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU/Neural Engine en Apple y aceleracion en dispositivo en Android, Linux, Windows y Node.
- Cabe en GPU de consumo: si, con margen amplio; el modelo esta disenado para ejecucion en dispositivo, no para servidores con GPU dedicada.
- Opciones de despliegue: SDK propio (`desert-ant-core`) en Swift, Kotlin y JavaScript/Node; formatos Core ML y LiteRT/TFLite.
- Latencia y throughput: refinamiento tipico en pocos milisegundos por resultado en dispositivo, segun la model card; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Align (desert-ant-labs) | Refinador de word timestamps on-device | no disponible (560 KB Core ML) | no disponible | source-available | Hugging Face + SDK multiplataforma |
| Whisper (OpenAI) | ASR completo | 39M-1.55B | 30 s de audio | MIT | Abierto, ampliamente desplegado |
| wav2vec 2.0 (Meta) | ASR / representaciones | 95M-317M | variable | MIT / CC-BY-NC segun variante | Abierto |
| WhisperX | Pipeline de alineamiento con ASR | depende de Whisper + modelo de alineamiento | 30 s por segmento | segun componentes | Codigo abierto |

Align no compite con los ASR completos: se usa junto a ellos para corregir sus marcas de tiempo. Frente a soluciones de alineamiento forzado basadas en modelos acusticos mayores (como las usadas en WhisperX), Align destaca por su tamano (560 KB) y su ejecucion en dispositivo, aunque no se dispone de datos publicos de precision comparativa.

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source: es necesario revisar los terminos en https://license.desertant.com/ antes de uso comercial o redistribucion.
- Solo nueve idiomas; en idiomas no soportados devuelve las palabras sin cambios, sin error, lo que puede pasar desapercibido.
- Los fallbacks por borde de ventana, rango invalido o contexto no bufferizado comprueban estructura, no precision: una correccion plausible pero incorrecta puede persistir.
- No es un modelo de reconocimiento de voz: requiere una transcripcion previa y el audio correspondiente.
- Si el modelo falla al ejecutarse, `refine` lanza un error en lugar de aplicar fallback, lo que exige gestion de errores en produccion.
- Validacion estricta de entrada: tiempos finitos entre -1 y 10.000.000 s, frecuencia de muestreo positiva y audio no vacio; audio a frecuencia distinta de 16 kHz debe ser menor de 37 horas.
- Una palabra mas de 1,2 s posterior al final del audio no se refina y conserva sus tiempos originales.
- No se publican datos de sesgos, tasas de alucinacion ni evaluacion de precision por idioma; conviene validar con muestras propias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/align/tree/v1.1.0
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
