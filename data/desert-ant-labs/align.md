# desert-ant-labs/align

## Resumen

Align es un modelo de refinamiento de marcas de tiempo a nivel de palabra (word-timestamp refinement) desarrollado por Desert Ant Labs. No es un modelo de reconocimiento de voz en sentido estricto: recibe una transcripción con timestamps aproximados —procedente de cualquier ASR como Whisper o SpeechAnalyzer de Apple— junto con el audio original, y devuelve las mismas palabras con marcas de inicio y fin más precisas. El pipeline declarado en Hugging Face es `automatic-speech-recognition`, aunque su función real es el alineamiento forzado (forced alignment) sobre transcripciones existentes.

Su relevancia radica en el despliegue: el modelo está diseñado para ejecutarse en dispositivo (on-device) con un peso total de descarga de 970 KB, lo que lo hace viable en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. En Apple, se integra con `SpeechAnalyzer` (iOS 26 y posteriores) mediante `StreamingRefiner`, corrigiendo únicamente los resultados finalizados. Soporta nueve idiomas: alemán, inglés, español, francés, italiano, japonés, coreano, portugués y chino.

La librería declarada es `litert` y el repositorio ocupa 0.0 GB según los metadatos de Hugging Face. La licencia es propietaria de código disponible (`desert-ant-labs-source-available`), con enlace a los términos en license.desertant.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de búsqueda por palabra; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en 970 KB; formato concreto no indicado) |
| Idiomas soportados | de, en, es, fr, it, ja, ko, pt, zh (9 idiomas) |
| Licencia | desert-ant-labs-source-available (propietaria, código disponible) |
| Formato de pesos | no disponible (librería `litert`; pesos descargados desde Hugging Face y cacheados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. La model card indica que el proceso consta de dos etapas ("both stages") que en conjunto ocupan 970 KB de descarga, y que el modelo se ejecuta sobre "Ant Kernels" en WebAssembly para la build de navegador, con builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64 en Node. La librería declarada es `litert`, lo que sugiere un runtime de inferencia ligero orientado a dispositivo, pero no se especifica si la arquitectura es un transformer, una red convolucional o un modelo híbrido.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se describe ninguna innovación técnica concreta más allá del propio diseño de refinamiento en dos etapas y la integración con `StreamingRefiner` para el pipeline de `SpeechAnalyzer` de Apple, que corrige solo los resultados finalizados y deja pasar sin cambios los volátiles.

## Capacidades

- Refinamiento de marcas de tiempo a nivel de palabra sobre transcripciones existentes: recibe palabras con inicio y fin aproximados y devuelve los mismos términos con tiempos más ajustados.
- Alineamiento forzado (forced alignment) entre audio y transcripción, independiente del ASR de origen (Whisper, `SpeechAnalyzer` de Apple o cualquier otro).
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Integración con `SpeechAnalyzer` de Apple (iOS 26 y posteriores) mediante `StreamingRefiner`, con corrección de resultados finalizados en streaming.
- Soporte multilingüe en nueve idiomas: alemán, inglés, español, francés, italiano, japonés, coreano, portugués y chino.
- Comprobación de idioma soportado (`isSupported`) antes de procesar; en idiomas no soportados devuelve las palabras sin cambios y sin lanzar error.
- Validación de entrada: comprueba que los timestamps estén entre -1 y 10.000.000 segundos, que la frecuencia de muestreo sea positiva y finita, y que el audio no esté vacío.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Subtitulado y generación de captions: el modelo ajusta los timestamps de cada palabra para que los subtítulos aparezcan y desaparezcan en el instante correcto, algo crítico en plataformas de vídeo donde un desfase de 200 ms resulta perceptible. Al ejecutarse on-device con 970 KB, puede integrarse en apps móviles de edición de vídeo sin depender de la nube.
- Edición de vídeo y podcast basada en transcripción: los cortes y highlights se calculan sobre los timestamps refinados, de modo que el corte cae exactamente en el inicio de la palabra. Es adecuado porque el refinamiento se hace en milisegundos sobre el resultado típico, según la model card.
- Búsqueda y navegación por audio: en aplicaciones de notas de voz o grabaciones de reuniones, los timestamps precisos permiten saltar a la palabra exacta buscada. La integración con `StreamingRefiner` permite refinar mientras llega el audio.
- Pipeline de ASR en producción con Whisper: si ya se dispone de una transcripción de Whisper con timestamps aproximados, Align actúa como postprocesador que mejora la precisión temporal sin cambiar el texto ni el modelo de reconocimiento.
- Accesibilidad en apps Apple: con `SpeechAnalyzer` en iOS 26 y posteriores, el `StreamingRefiner` se acopla al pipeline existente y corrige los rangos de audio por palabra (`audioTimeRange`) que consumen las funciones de accesibilidad.
- Procesamiento por lotes en servidor con Node: la build `/native` para linux-x64, linux-arm64 y darwin-arm64 permite refinar transcripciones en backend sin GPU, útil para normalizar archivos de audio ya transcritos.
- Aplicaciones Android con Kotlin: el SDK `ai.desertant:align` permite refinar timestamps en dispositivo en apps de grabación o dictado, con validación síncrona de idioma mediante `Align.isSupported`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso total de descarga es de 970 KB, por lo que la huella de memoria es mínima y no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecución on-device en CPU y, en navegador, sobre WebAssembly (Ant Kernels).
- Cabe en cualquier dispositivo consumer: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, según la model card.
- Opciones de despliegue: SDK nativo Swift (paquete `desert-ant-core` desde 7.0.1), Kotlin (`ai.desertant:align` con BOM 7.0.1), JavaScript (`@desert-ant-labs/align` para navegador y `/native` para Node con builds linux-x64, linux-arm64 y darwin-arm64).
- Latencia y throughput: la model card indica que refina "un resultado típico en unos pocos milisegundos on-device"; no se dan cifras más concretas.
- Los pesos se descargan de Hugging Face en el primer uso y se cachean; es posible descargarlos antes (por ejemplo, durante el onboarding) o distribuirlos con la aplicación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Align (Desert Ant Labs) | Refinamiento de timestamps / forced alignment on-device | no disponible (970 KB de pesos) | no disponible | desert-ant-labs-source-available (propietaria) | Hugging Face, SDK Swift/Kotlin/JS |
| Whisper (OpenAI) | ASR completo con timestamps aproximados | 39M a 1.55B según variante | 30 s de audio por ventana | MIT | Abierto, ampliamente disponible |
| WhisperX | Pipeline de forced alignment sobre Whisper | depende del modelo de alineamiento (wav2vec2) | no aplica | según componentes | Código abierto en Python |
| SpeechAnalyzer (Apple) | ASR del sistema con timestamps | no disponible | no disponible | propietaria de Apple | iOS 26 y posteriores |

La comparación es aproximada: Align no compite con Whisper como ASR, sino como postprocesador de timestamps. Frente a WhisperX, Align destaca por su tamaño (970 KB) y su ejecución on-device en móvil, mientras que WhisperX depende de modelos wav2vec2 más pesados y de un entorno Python. No se dispone de datos de precisión comparada para ninguno de los tres.

## Limitaciones y advertencias

- El modelo no corrige el texto de la transcripción: solo ajusta los timestamps. Un error de reconocimiento en las palabras persiste.
- Las comprobaciones de respaldo (fallback) verifican la estructura pero no la precisión: una corrección que parezca plausible pero sea incorrecta se aplica igualmente, según advierte la model card.
- Si el modelo falla al ejecutarse, `refine` lanza un error y no aplica fallback.
- En idiomas no soportados, `refine` devuelve las palabras sin cambios y sin lanzar error; es responsabilidad del integrador comprobar el idioma con `isSupported` antes de construir el pipeline.
- Una palabra situada más de 1,2 s después del final del audio no tiene material contra el que refinarse y conserva sus tiempos originales con `refined` en falso.
- En streaming, las palabras cuyo contexto futuro aún no está en el búfer conservan sus timestamps originales.
- El audio a una frecuencia distinta de 16 kHz debe ser más corto de 37 horas; los timestamps deben estar entre -1 y 10.000.000 segundos.
- La licencia `desert-ant-labs-source-available` es propietaria de código disponible: es necesario revisar los términos en license.desertant.com antes de un uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al no generar texto el riesgo de alucinación es estructuralmente bajo.
- La model card advierte de que el contenido de Hugging Face se genera desde el repositorio `desert-ant-core` y que las ediciones allí se sobrescriben.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/align
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/align/tree/v1.2.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentación del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/align.md
