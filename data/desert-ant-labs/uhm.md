# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de clasificación de audio desarrollado por Desert Ant Labs, diseñado para detectar y localizar con precisión de trama (20 ms) muletillas y disfluencias del habla («uh», «um», «hmm») en grabaciones de audio. Se distribuye como pesos int8 en formato propietario Ant Kernels (25 MB) junto con un clasificador Core ML opcional (13 KB) para etiquetar el tipo de muletilla en plataformas Apple.

El modelo resuelve un problema concreto de edición y transcripción de audio: localizar exactamente dónde aparecen las muletillas para poder recortarlas sin cortar palabras reales, sin necesidad de disponer de una transcripción previa. Está entrenado en inglés y aplica transferencia acústica a español, francés, alemán y neerlandés, y se ejecuta íntegramente en dispositivo (iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node).

Su relevancia actual radica en el despliegue on-device con un tamaño muy reducido (0,4 GB de repositorio, 25 MB de pesos), lo que permite integrarlo en SDK nativos (Swift, Kotlin, JavaScript) para edición automática de podcast, limpieza de entrevistas y preprocesado de audio para ASR sin enviar datos a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio por tramas; detalles de red no publicados) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventanas de audio de hasta 30 s |
| Tipos de cuantización | int8 (pesos en Ant Kernels) |
| Idiomas soportados | Alemán, inglés, español, francés, neerlandés |
| Licencia | desert-ant-labs-source-available (source-available, no open source estándar) |
| Formato de pesos | Ant Kernels (.antk, int8), Core ML (.mlmodel), ONNX (etiqueta en tags) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de bloques, mecanismo de atención o convolución). Lo que sí se especifica es el comportamiento funcional: el modelo procesa audio mono a 16 kHz en ventanas de hasta 30 segundos y produce, para cada trama de 20 ms, una distribución softmax sobre 6 clases. Ese diseño por tramas es el que permite la localización «frame-precise» de las muletillas con resolución de 20 ms.

El entrenamiento se realizó en inglés, con transferencia acústica a español, francés, alemán y neerlandés. No se publican el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. Como componente auxiliar, el modelo incluye `UhmLabel.mlmodel`, un clasificador Core ML independiente que distingue tipos de muletilla («uh», «um», «hmm», «and», «other») y que se ejecuta sobre el framework SoundAnalysis de Apple; fuera de plataformas Apple, el campo de tipo queda vacío (`null`).

## Capacidades

- Detección de muletillas y disfluencias («uh», «um», «hmm») con resolución de 20 ms por trama.
- Funcionamiento sin transcripción: analiza el audio directamente.
- Clasificación del tipo de muletilla en plataformas Apple mediante `UhmLabel.mlmodel`.
- Ajuste del equilibrio precisión/recall mediante presets de umbral: `.precision` (0,75), `.balanced` (0,65) y `.recall` (0,50).
- Duración mínima configurable de los tramos detectados (0,12 s por defecto; ejemplo de 0,08 s en la documentación).
- Reconciliación con transcripciones: recibe las palabras del transcript y devuelve rangos ajustados, eliminando palabras que corresponden a la muletilla, recortando palabras que se solapan y dividiendo palabras que la contienen.
- Ejecución on-device multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node.
- SDK nativos en Swift, Kotlin y JavaScript, con descarga y caché de pesos desde Hugging Face.
- Soporte de audio de entrada en cualquier formato legible por AVFoundation en Apple (decodificado a 16 kHz mono), o PCM crudo mediante `analyze(samples:sampleRate:)`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento: es exclusivamente un clasificador de audio.

## Casos de uso

- Edición automática de podcast y entrevistas: el modelo localiza cada muletilla con precisión de 20 ms y, usando el preset `.precision` (umbral 0,75), permite recortar automáticamente sin revisión manual, reduciendo el tiempo de edición de horas a minutos.
- Limpieza de audio previa a transcripción ASR: eliminar muletillas antes de pasar el audio a un sistema de reconocimiento de voz mejora la calidad del transcript y evita que el ASR transcriba «uh» o «um» como palabras.
- Reconciliación con transcripciones existentes: pasando las palabras del transcript junto al audio, el modelo devuelve rangos ajustados que permiten cortar muletillas sin perder audio de palabras reales, incluso cuando una palabra contiene una muletilla en su interior.
- Análisis de fluidez en formación y coaching de oratoria: cuantificar la frecuencia y duración de muletillas por minuto en grabaciones de práctica para dar feedback objetivo al hablante.
- Procesado de audio en el dispositivo sin conexión: aplicaciones móviles de grabación y notas de voz que limpian el audio localmente (25 MB de pesos) sin enviar datos a servidores, relevante por privacidad y coste.
- Pipelines de servidor en Node o Linux: usando el subpath `/native` (precompilado para linux-x64, linux-arm64 y darwin-arm64), integrar la detección en un pipeline de postproducción por lotes.
- Aplicaciones web de edición de audio: la build de navegador sobre WebAssembly permite detectar muletillas en el cliente sin backend.
- Investigación en disfluencias multilingües: el modelo cubre cinco idiomas (alemán, inglés, español, francés, neerlandés) y puede usarse como extractor de características o etiquetador para estudios de habla espontánea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos ocupan 25 MB en int8 (Ant Kernels) y 13 KB el clasificador Core ML, por lo que la huella de memoria es mínima y compatible con dispositivos móviles.
- GPU recomendadas: no aplica; el modelo está pensado para ejecución on-device en CPU/GPU/NPU del dispositivo (Core ML en Apple, Ant Kernels en el resto).
- Cabe en cualquier GPU de consumo y en dispositivos móviles de gama media; no requiere GPU dedicada.
- Opciones de despliegue: SDK Swift (Apple), SDK Kotlin (Android), SDK JavaScript (navegador vía WebAssembly y Node vía `/native` para linux-x64, linux-arm64 y darwin-arm64), Core ML en Apple, y pesos ONNX según los tags del repositorio.
- Latencia y throughput: no disponibles; la API expone `result.phaseTimings.inferenceSec` para medir el tiempo de inferencia en tiempo de ejecución.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (detección de muletillas on-device con resolución de trama) es específica y no se han encontrado alternativas con datos verificables en la información disponible.

## Limitaciones y advertencias

- El entrenamiento se realizó únicamente en inglés; el soporte de español, francés, alemán y neerlandés depende de transferencia acústica, por lo que el rendimiento en esos idiomas puede ser inferior y no se han publicado métricas por idioma.
- La clasificación del tipo de muletilla («uh», «um», «hmm», «and», «other») solo funciona en plataformas Apple mediante SoundAnalysis; en JavaScript y Kotlin el campo `type` es siempre `null`.
- La licencia es «desert-ant-labs-source-available», no una licencia open source estándar; es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial.
- El modelo solo detecta muletillas y disfluencias; no transcribe, no genera texto y no debe usarse para otras tareas de audio.
- El umbral de confianza y la duración mínima afectan directamente a falsos positivos y falsos negativos; en producción conviene calibrar el preset (`precision`, `balanced`, `recall`) según si el recorte es automático o revisado.
- El modelo requiere audio mono a 16 kHz (la decodificación la hace el SDK en Apple; en otros entornos debe proporcionarse PCM mono).
- No se publican datos de sesgo, tasas de alucinación (no aplica en clasificación) ni métricas de robustez frente a ruido, acentos o audio de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.1: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.1
- Demo: https://desertant.com/models/uhm/
- Licencia: https://license.desertant.com/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
