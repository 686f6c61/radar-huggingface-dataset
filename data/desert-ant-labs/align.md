# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas de tiempo a nivel de palabra (word-timestamp refinement) desarrollado por Desert Ant Labs. No es un modelo de reconocimiento de voz completo, sino una segunda etapa que se aplica sobre la salida de un ASR (como Whisper o SpeechAnalyzer de Apple) para corregir los tiempos de inicio y fin de cada palabra contra el audio original. El resultado es el mismo texto con marcas temporales mas precisas, lo que mejora subtitulos, resaltados y cortes.

El modelo esta disenado para ejecutarse en dispositivo (on-device) en un amplio abanico de plataformas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La distribucion se realiza mediante SDKs en Swift, Kotlin y JavaScript/TypeScript, con pesos alojados en Hugging Face y descargados en el primer uso. Soporta nueve idiomas (de, en, es, fr, it, ja, ko, pt, zh) y su licencia es source-available bajo terminos propios de Desert Ant Labs.

Su relevancia actual radica en que la precision temporal de los ASR suele ser insuficiente para tareas de edicion y sincronizacion fina, y Align resuelve ese problema con un coste minimo (unos 970 KB de descarga y pocos milisegundos por resultado tipico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de refinamiento de timestamps; libreria `litert`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de busqueda por palabra; audio >16 kHz limitado a menos de 37 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 9: aleman, ingles, espanol, frances, italiano, japones, coreano, portugues, chino |
| Licencia | desert-ant-labs-source-available (licencia propia, enlace en la model card) |
| Formato de pesos | no disponible (pesos descargados via SDK; libreria `litert`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card indica que Align consta de dos etapas ("Both stages fit in a 970KB download") y que se ejecuta mediante la libreria `litert`. En navegador funciona sobre "Ant Kernels in WebAssembly", y en Node se distribuye con builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion tecnica destacable documentada es su integracion con `SpeechAnalyzer` de Apple (iOS 26 y posteriores) mediante `StreamingRefiner`, que corrige los resultados finalizados en streaming mientras deja pasar sin cambios los resultados volatiles.

## Capacidades

- Refinamiento de marcas de tiempo a nivel de palabra sobre transcripciones ya existentes, corrigiendo inicio y fin de cada palabra contra el audio.
- Compatibilidad con la salida de cualquier ASR (SpeechAnalyzer de Apple, Whisper u otros).
- Ejecucion en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Soporte multilingue en nueve idiomas (de, en, es, fr, it, ja, ko, pt, zh).
- Modo streaming mediante `StreamingRefiner` en plataformas Apple, con correccion de resultados finalizados.
- Validacion de entrada: comprueba rangos de timestamps, tasa de muestreo y duracion del audio antes de procesar.
- Fallback estructural: conserva los timestamps originales cuando la correccion cae en el borde de la ventana de busqueda o cuando el rango corregido seria invalido.
- No es un modelo de generacion de texto ni de reconocimiento de voz por si mismo; no realiza tool calling ni razonamiento multi-paso.

## Casos de uso

- Generacion de subtitulos precisos: Align refina los timestamps de la transcripcion de un ASR para que cada subtitulo aparezca y desaparezca en el momento exacto de la palabra, reduciendo desfases perceptibles en video.
- Edicion de video basada en transcripcion: permite cortar y resaltar segmentos por palabra con precision, util en herramientas de edicion que localizan frases concretas en el audio.
- Resaltado de palabras en karaoke o lectura guiada: los tiempos por palabra corregidos permiten sincronizar animaciones o resaltados con el habla real.
- Integracion en pipelines de SpeechAnalyzer en Apple: mediante `StreamingRefiner` se corrigen los resultados finalizados en tiempo real sin cambiar el flujo de la app.
- Procesamiento en navegador: la build WebAssembly permite refinar timestamps en el cliente sin enviar audio a servidores, util para apps web de transcripcion.
- Servicios backend en Node: la build nativa para linux-x64, linux-arm64 y darwin-arm64 permite refinar lotes de transcripciones en servidor con baja latencia.
- Apps moviles Android: el SDK Kotlin integra el refinamiento en dispositivos Android con una descarga de aproximadamente 970 KB.
- Verificacion de idioma previa: `isSupported` permite decidir en tiempo de ejecucion si aplicar el refinamiento o conservar los timestamps originales en idiomas no soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para ejecucion en dispositivo con una descarga de aproximadamente 970 KB, por lo que no requiere GPU dedicada.
- GPU recomendadas: no aplica; se ejecuta en CPU y aceleradores locales de las plataformas soportadas (Core ML en Apple, Ant Kernels en WebAssembly, builds nativos en Node).
- Cabe en cualquier dispositivo consumer: si, incluidos moviles y navegadores.
- Opciones de despliegue: SDKs oficiales en Swift (Swift Package Manager), Kotlin (Maven, `ai.desertant:align`) y JavaScript/TypeScript (`@desert-ant-labs/align` para navegador y `/native` para Node).
- Latencia y throughput: la model card indica que refina un resultado tipico en "unos pocos milisegundos" en dispositivo; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con alternativas concretas (parametros, contexto, rendimiento y licencia de modelos comparables). No disponible.

## Limitaciones y advertencias

- Solo soporta nueve idiomas; en idiomas no soportados, `refine` devuelve las palabras sin cambios y no lanza error, por lo que conviene comprobar `isSupported` antes de construir el pipeline.
- Los fallbacks estructurales (borde de ventana, rango invalido, contexto no bufferizado en streaming) comprueban estructura pero no precision: una correccion plausible pero incorrecta puede aplicarse igualmente.
- Si el modelo falla al ejecutarse, `refine` lanza un error y no aplica fallback.
- Restricciones de entrada: los timestamps deben ser finitos y estar entre -1 y 10.000.000 segundos; la tasa de muestreo debe ser finita y positiva; el audio no puede estar vacio; audio a tasa distinta de 16 kHz debe durar menos de 37 horas.
- Una palabra situada mas de 1,2 s despues del final del audio conserva sus tiempos originales con `refined` en falso.
- En streaming, los resultados volatiles no se corrigen; solo los finalizados.
- Licencia source-available con terminos propios de Desert Ant Labs; es necesario revisar el enlace de licencia antes de un uso comercial en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o comportamiento en dominios acusticos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/align/tree/v1.2.0
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Licencia: https://license.desertant.com/
