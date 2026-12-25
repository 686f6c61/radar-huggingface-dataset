# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas de tiempo a nivel de palabra (word-timestamp refinement) desarrollado por Desert Ant Labs. No es un modelo de reconocimiento de voz propiamente dicho: recibe un transcript con timestamps aproximados generado por cualquier ASR (SpeechAnalyzer de Apple, Whisper, etc.) junto con el audio original, y devuelve las mismas palabras con tiempos de inicio y fin más precisos, de modo que subtítulos, cortes y resaltados caigan exactamente sobre la palabra.

La relevancia del modelo está en su despliegue totalmente on-device: ambas etapas caben en una descarga de 970 KB y refinan un resultado típico en pocos milisegundos. Está disponible como SDK nativo para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador mediante WebAssembly y Node en linux-x64, linux-arm64 y darwin-arm64), y cubre nueve idiomas: alemán, inglés, español, francés, italiano, japonés, coreano, portugués y chino. En Apple platforms se integra con SpeechAnalyzer (iOS 26 y posteriores) a través de `StreamingRefiner`.

La versión de pesos referenciada en la model card es v1.2.0. El repositorio de Hugging Face ocupa 0.0 GB (los pesos se distribuyen y descargan por el SDK, que los cachea), con 2.037 descargas y 21 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de refinamiento de timestamps; no se detalla la familia de arquitectura en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en tokens; ventana de búsqueda por palabra con contexto forward en modo streaming; ventanas de audio inferiores a 37 h para frecuencias distintas de 16 kHz |
| Tipos de cuantizacion | no disponible (formato de distribución propietario del SDK; no se especifican niveles de cuantización) |
| Idiomas soportados | Alemán (de), inglés (en), español (es), francés (fr), italiano (it), japonés (ja), coreano (ko), portugués (pt), chino (zh) |
| Licencia | desert-ant-labs-source-available (source-available, "other"; enlace: https://license.desertant.com/) |
| Formato de pesos | no disponible (descargados y cacheados por el SDK de Desert Ant; no se publica GGUF ni safetensors en el repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; describe un pipeline de refinamiento de dos etapas (`Both stages fit in a 970KB download`) que toma las palabras con timestamps emitidas por un ASR y el audio de origen a 16 kHz, y recalcula los límites de inicio y fin de cada palabra. En navegador la inferencia se ejecuta sobre "Ant Kernels" en WebAssembly, y en Node existen builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64, lo que indica un motor de inferencia propio y ligero orientado a dispositivos finales.

No se dispone de datos sobre volumen de entrenamiento, composición del dataset, tokenización ni técnicas de ajuste (RLHF/DPO) en la información proporcionada. El modelo aplica controles estructurales sobre las salidas: si la corrección cae en el borde de la ventana de búsqueda, si el rango corregido terminaría antes de empezar, o si en streaming falta el contexto forward en el búfer, la palabra conserva sus timestamps originales con el indicador `refined` a falso. Una palabra situada más de 1,2 s pasado el final del audio mantiene sus tiempos originales.

## Capacidades

- Refinamiento de marcas de tiempo a nivel de palabra (start y end) para transcripts de cualquier ASR, con ejemplo medido en la model card: `"world"` pasa de 2,61-3,04 s a 2,57-2,98 s.
- Soporte de forzado de alineamiento (forced alignment) entre texto y audio.
- Inferencia on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Integración con SpeechAnalyzer de Apple (iOS 26+) mediante `StreamingRefiner`; solo refina resultados finalizados y deja pasar sin cambios los resultados volátiles.
- Modo streaming con contexto forward: refina resultados finalizados conforme llega el audio, sin alterar la posición de lectura del archivo en `AVAudioFile`.
- Multilingüe en 9 idiomas con comprobación síncrona/asíncrona de soporte (`isSupported`) antes de ejecutar el pipeline.
- Validación de entrada: rechaza timestamps no finitos o fuera de -1 a 10.000.000 s, frecuencias de muestreo no positivas y audio vacío (`AlignError.invalidInput` en Swift, `IllegalArgumentException` en Kotlin, `RangeError` en JavaScript).
- No es un ASR: no transcribe audio ni genera texto; requiere un transcript previo.

## Casos de uso

- Subtitulado y karaoke precisos: a partir de una transcripción de Whisper o SpeechAnalyzer, Align acota los límites de cada palabra para que los subtítulos aparezcan y desaparezcan en el instante correcto, incluso en móvil sin conexión, gracias a los 970 KB del paquete.
- Edición de vídeo y generación automática de cortes: al pie de montaje o en apps de edición, se refinan los timestamps antes de calcular highlights y cuts, evitando cortar palabras a mitad; la operación requiere solo milisegundos por resultado.
- Transcripción en tiempo real en apps de notas o reuniones: usando `StreamingRefiner` sobre SpeechAnalyzer en iOS 26, las marcas de tiempo de los resultados finalizados se corrigen al vuelo sin almacenar todo el audio para un postproceso.
- Accesibilidad en aplicaciones Android: con el SDK de Kotlin, se refinan los tiempos de las palabras emitidas por el reconocedor del sistema para sincronizar resaltado de texto y lectura guiada en pantallas de transcripción.
- Pipelines de servidor en Node (linux-x64, linux-arm64, darwin-arm64): procesado por lotes de transcripciones para indexar y buscar palabras con exactitud temporal en plataformas de podcast o vídeo, mediante el subpath `/native`.
- Aplicaciones web en el navegador: el build WebAssembly permite refinar timestamps sin enviar el audio a un servidor, útil en herramientas de captions que deben mantener privacidad y funcionar sin red.
- Comprobación y corrección de postproducción lingüística: para idiomas soportados (es, fr, de, it, pt, ja, ko, zh, en) se agiliza la alineación de guiones y transcripciones en localizaciones, aunque en idiomas no soportados como el sueco el modelo devuelve las palabras sin cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta un ejemplo cualitativo de mejora de timestamps (`"world"` 2,61-3,04 s → 2,57-2,98 s) y la estimación de que el refinamiento típico tarda "unos pocos milisegundos" en dispositivo.

## Requisitos de hardware

- VRAM estimada: no aplica como requisito de GPU; el paquete completo de inferencia ocupa 970 KB de descarga, por lo que el consumo de memoria es muy bajo, aunque no se publican cifras exactas.
- GPU recomendadas: innecesarias; el diseño es on-device y se ejecuta en CPU en móviles, escritorio, servidores y navegador.
- Cabe en cualquier dispositivo consumer: iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador, con builds nativos de Node para linux-x64, linux-arm64 y darwin-arm64.
- Opciones de despliegue: SDK oficial de Desert Ant (Swift Package Manager, Maven `ai.desertant:bom:7.1.1` con `ai.desertant:align`, npm `@desert-ant-labs/align` para navegador y `/native` para Node). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se afirma un refinamiento típico en pocos milisegundos en dispositivo; no se publican valores numerosos de throughput. La latencia de streaming depende de la disponibilidad de contexto forward en el búfer.
- Requisito de audio: muestreo a 16 kHz; para frecuencias distintas de 16 kHz el audio debe ser inferior a 37 horas.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento público |
|---|---|---|---|---|---|---|
| Align (Desert Ant Labs) | Refinamiento de word timestamps sobre transcripts existentes | no disponible (paquete de 970 KB) | Ventana de búsqueda por palabra; audio < 37 h si no es 16 kHz | desert-ant-labs-source-available | SDK Swift, Kotlin, JS/Node; pesos v1.2.0 en HF | Solo ejemplo cualitativo; sin benchmarks publicados |
| Whisper (OpenAI) | ASR (transcripción) | 39 M–1550 M según variante | 30 s de audio por ventana | MIT | Modelos abiertos en HF | Benchmarks amplios publicados |
| wav2vec2 / MMS (Meta) | ASR y alineamiento forzado | ~95 M–1 B según modelo | Ventanas de audio variables | MIT/CC-BY-NC según variante | Pesos en HF | Benchmarks de WER publicados |

La diferencia clave es que Align no compite como ASR: se posiciona como refinador posterior a cualquier ASR, con un tamaño de 970 KB y ejecución nativa cross-platform, que es su principal ventaja frente a soluciones de alineamiento integradas en modelos ASR más pesados. No se dispone de datos comparativos de precisión entre Align y alternativas.

## Limitaciones y advertencias

- No es un modelo de transcripción: necesita palabras y audio como entrada; no genera texto.
- La licencia es source-available ("desert-ant-labs-source-available"); las condiciones exactas de uso comercial deben consultarse en https://license.desertant.com/ antes de integrarlo en producción.
- Solo nueve idiomas: para locales no soportados (por ejemplo, sueco) `refine` devuelve las palabras sin cambios y no lanza error; hay que comprobar con `isSupported` en el pipeline.
- Las comprobaciones de fallback (borde de ventana, rango invertido, contexto forward no disponible) son estructurales y no de precisión: una corrección plausible pero errónea puede aplicarse igualmente.
- Si el modelo falla al ejecutarse, `refine` lanza un error en lugar de caer a los timestamps originales, por lo que conviene gestionar excepciones en el flujo.
- En streaming solo se corrigen resultados finalizados; los resultados volátiles se entregan sin cambios.
- Restricciones de entrada: cada inicio y fin debe ser finito y estar entre -1 y 10.000.000 s; la frecuencia de muestreo debe ser positiva; audio no vacío; palabras más de 1,2 s por detrás del final del audio no se refinan.
- No se aportan datos de sesgo ni de tasas de error; la calidad del refinamiento depende de la calidad del transcript de entrada y del audio.
- El repositorio de Hugging Face no contiene pesos convencionales (tamaño 0.0 GB); los pesos se obtienen a través del SDK de Desert Ant, lo que introduce dependencia de esa librería y de su proceso de descarga y caché.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/align/tree/v1.2.0
- Licencia: https://license.desertant.com/
- Repositorio core (Swift, Kotlin, JavaScript y requisitos): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/align.md
- Paquete npm: `@desert-ant-labs/align`
- Maven: `ai.desertant:align` (BOM `ai.desertant:bom:7.1.1`)
