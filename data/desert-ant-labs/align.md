# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas de tiempo a nivel de palabra (word timestamps) desarrollado por Desert Ant Labs. No es un modelo de reconocimiento de voz en sentido estricto: recibe una transcripción ya generada por otro sistema (por ejemplo, `SpeechAnalyzer` de Apple o Whisper) junto con el audio original, y devuelve las mismas palabras con marcas de inicio y fin más precisas. El ejemplo publicado en la model card muestra el ajuste de `"world"` de 2.61-3.04 s a 2.57-2.98 s.

Su relevancia práctica está en el despliegue: ambas etapas caben en una descarga de 970 KB y refinan un resultado típico en pocos milisegundos en el propio dispositivo. Está disponible para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con SDK en Swift, Kotlin y JavaScript, y soporta nueve idiomas (de, en, es, fr, it, ja, ko, pt y zh).

La información pública disponible no detalla la arquitectura interna, el número de parámetros ni el volumen de datos de entrenamiento, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de refinamiento de timestamps, no un ASR completo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de búsqueda por palabra; fallback si la corrección cae en el borde) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en un descarga de 970 KB para ambas etapas) |
| Idiomas soportados | 9: aleman, ingles, espanol, frances, italiano, japones, coreano, portugues y chino |
| Licencia | desert-ant-labs-source-available (licencia "other", enlace a license.desertant.com) |
| Formato de pesos | no disponible (distribución vía Hugging Face y SDK propietario `desert-ant`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo: no indica si se trata de un transformer, un modelo acústico ligero o una combinación de etapas. Lo único que se explicita es que el sistema consta de dos etapas que, en conjunto, ocupan una descarga de 970 KB, y que en navegador se ejecuta sobre los "Ant Kernels" en WebAssembly; en Node se distribuye compilado de forma nativa para linux-x64, linux-arm64 y darwin-arm64.

Tampoco se publican datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de ajuste. El modelo se integra con `SpeechAnalyzer` de Apple (iOS 26 y posteriores) mediante `StreamingRefiner`, que graba el audio pasado al analizador y corrige las marcas de tiempo de los resultados finalizados; los resultados volátiles se devuelven sin cambios.

## Capacidades

- Refinamiento de marcas de tiempo a nivel de palabra sobre transcripciones producidas por otros sistemas (Whisper, `SpeechAnalyzer` de Apple u otros).
- Procesamiento en streaming mediante `StreamingRefiner` en plataformas Apple, con corrección de resultados finalizados.
- Ejecución en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- SDK en Swift, Kotlin y JavaScript/TypeScript, con compilaciones nativas precompiladas para linux-x64, linux-arm64 y darwin-arm64.
- Comprobación previa de idioma soportado (`isSupported`): si el idioma no está soportado, `refine` devuelve las palabras sin cambios y no lanza excepción.
- Validación de entrada: tiempos finitos entre -1 y 10.000.000 segundos, frecuencia de muestreo positiva y finita, audio no vacío; audio a frecuencia distinta de 16 kHz debe durar menos de 37 horas.
- Fallback estructural: mantiene la marca original si la corrección cae en el borde de la ventana de búsqueda, si el rango corregido terminaría antes de empezar, si la palabra está más de 1,2 s después del final del audio o si falta contexto futuro en streaming.
- No es un modelo de generación de texto ni de razonamiento: no hay tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Subtitulado y generación de captions: el modelo ajusta las marcas de inicio y fin de cada palabra para que los subtítulos aparezcan y desaparezcan sincronizados con el habla, partiendo de la transcripción de un ASR como Whisper.
- Edición automática de vídeo y podcast: los cortes y los clips destacados ("highlights") se pueden colocar sobre límites de palabra exactos en lugar de estimaciones aproximadas del ASR.
- Karaoke y resaltado de texto sincronizado: al refinar las marcas por palabra, la interfaz puede resaltar la palabra que se está pronunciando en tiempo real.
- Búsqueda y navegación dentro de audio: marcas de tiempo fiables permiten saltar a la frase exacta en grabaciones largas, reuniones o entrevistas.
- Pipelines de transcripción en móvil: en iOS 26 o superior, `StreamingRefiner` se acopla a `SpeechAnalyzer` y corrige las marcas sin salir del dispositivo, con una descarga de 970 KB y latencia de milisegundos.
- Procesamiento por lotes en servidor: la compilación nativa de Node para linux-x64 y linux-arm64 permite refinar transcripciones en pipelines backend sin depender de GPU.
- Aplicaciones web de transcripción: la compilación de navegador sobre WebAssembly permite refinar marcas en cliente, sin enviar audio a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un ejemplo cualitativo de refinamiento (`"world"` de 2.61-3.04 s a 2.57-2.98 s) y la afirmación de que el refinamiento de un resultado típico tarda "unos pocos milisegundos" en dispositivo, sin cifras de precisión ni comparativas.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo no está pensado para GPU. La descarga completa de ambas etapas es de 970 KB.
- GPU recomendadas: no disponible; el diseño es explícitamente on-device y de CPU.
- Compatibilidad con GPU de consumo: no relevante para el caso de uso previsto.
- Despliegue: SDK propio `desert-ant` (Swift Package Manager, Maven/BOM de `ai.desertant` y npm `@desert-ant-labs/align`). En navegador se ejecuta sobre Ant Kernels en WebAssembly; en Node se usa el subpath `/native` con binarios para linux-x64, linux-arm64 y darwin-arm64.
- Latencia y throughput: "unos pocos milisegundos" por resultado típico según la model card; no se publican cifras de throughput.
- Los pesos se descargan de Hugging Face en el primer uso y se cachean; el SDK permite forzar la descarga previa (por ejemplo, durante el onboarding).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la alternativa más directa es usar las marcas de tiempo nativas de un ASR como Whisper, que suele producir alineaciones aproximadas a nivel de palabra; Align se presenta precisamente como un refinador sobre esas salidas. No hay cifras públicas que permitan comparar precisión, latencia o tamaño con alternativas como los alineadores forzados clásicos.

| Modelo | Tipo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| Align (desert-ant-labs) | Refinador de timestamps | no disponible | no disponible | source-available | 970 KB, 9 idiomas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un ASR: necesita una transcripción previa y el audio correspondiente; no transcribe por sí solo.
- Solo soporta nueve idiomas; para el resto devuelve las palabras sin cambios y sin lanzar error, por lo que conviene comprobar `isSupported` antes de construir el pipeline.
- Los fallbacks comprueban estructura, no precisión: una corrección plausible pero incorrecta se aplica igualmente.
- Si el modelo falla al ejecutarse, `refine` lanza un error en lugar de aplicar un fallback.
- Las palabras situadas más de 1,2 s después del final del audio conservan sus tiempos originales con `refined` en falso.
- En streaming solo se corrigen los resultados finalizados; los volátiles pasan sin cambios.
- Restricciones de licencia: la licencia es "desert-ant-labs-source-available", no una licencia open source estándar; hay que revisar los términos en license.desertant.com antes de un uso comercial.
- El audio a una frecuencia distinta de 16 kHz debe durar menos de 37 horas.
- No se publican datos de sesgos, tasas de alucinación ni evaluaciones de precisión, lo que dificulta estimar su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/align/tree/v1.2.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
