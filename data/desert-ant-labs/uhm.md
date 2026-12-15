# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de clasificación de audio desarrollado por Desert Ant Labs, especializado en la detección de muletillas y disfluencias del habla ("uh", "um", "hmm") con precisión de frame de 20 ms. Funciona íntegramente en el dispositivo (on-device), sin necesidad de transcripción previa, y está entrenado en inglés con transferencia acústica a español, francés, alemán y neerlandés.

El modelo se distribuye como pesos int8 en formato Ant Kernels (25 MB) para las builds de Core ML en Apple y para Android, Linux, Windows, web y Node, acompañado de un clasificador Core ML opcional de 13 KB (`UhmLabel.mlmodel`) que etiqueta el tipo de muletilla en plataformas Apple. Su relevancia actual radica en que resuelve un problema concreto de producción —limpiar grabaciones de entrevistas, pódcasts o llamadas eliminando muletillas sin recortar palabras reales— con un modelo lo suficientemente pequeño para ejecutarse en móvil y navegador.

El repositorio ocupa 0,4 GB en total y acumula 25.862 descargas y 18 likes en Hugging Face, con licencia source-available de Desert Ant Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio por frames; pesos int8 en Ant Kernels) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 s; salida por frame de 20 ms |
| Tipos de cuantizacion | int8 (pesos en `ant/uhm.antk`) |
| Idiomas soportados | de, en, es, fr, nl |
| Licencia | desert-ant-labs-source-available (other) |
| Formato de pesos | Ant Kernels (`.antk`), Core ML (`.mlmodel`) |

## Arquitectura y entrenamiento

Uhm es un clasificador de audio que procesa audio mono a 16 kHz en ventanas de hasta 30 segundos y produce, para cada frame de 20 ms, una distribución softmax sobre 6 clases. Las clases corresponden a muletillas y categorías relacionadas; el etiquetado fino de tipo (`.uh`, `.um`, `.hmm`, `.and`, `.other`) lo realiza un clasificador Core ML separado (`UhmLabel.mlmodel`) que se apoya en el framework SoundAnalysis de Apple y solo está disponible en plataformas Apple.

El entrenamiento se realizó en inglés, con transferencia acústica a español, francés, alemán y neerlandés. No se han publicado en la información disponible el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detalla la arquitectura interna de la red más allá de su naturaleza de clasificador por frames y su empaquetado en Ant Kernels con pesos int8.

## Capacidades

- Detección de muletillas y disfluencias ("uh", "um", "hmm") con resolución temporal de 20 ms.
- Funcionamiento on-device sin necesidad de transcripción previa.
- Salida por frame con confianza (0 a 1) y marcas de inicio y fin en segundos.
- Presets de sesgo (`precision` 0.75, `balanced` 0.65, `recall` 0.50) para ajustar el equilibrio entre precisión y exhaustividad.
- Duración mínima de span configurable (0,12 s por defecto).
- Etiquetado del tipo de muletilla en plataformas Apple mediante SoundAnalysis; en el resto de plataformas el tipo es nulo.
- Reconciliación con transcripciones: ajusta los rangos de palabras del transcript para cortar muletillas sin recortar palabras reales (elimina palabras que corresponden a la muletilla, recorta palabras que se solapan y divide palabras que la contienen).
- Soporte multiplataforma mediante SDK en Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript (navegador con WebAssembly y Node nativo para linux-x64, linux-arm64 y darwin-arm64).
- Procesamiento de audio en memoria (`analyze(bytes:)`), desde fichero (`analyze(audioURL:)`) o PCM crudo (`analyze(samples:sampleRate:)`).
- Seguimiento de progreso y cancelación de tareas largas.

## Casos de uso

- Limpieza de entrevistas y pódcasts: el modelo localiza cada muletilla con precisión de 20 ms y, combinado con la reconciliación de palabras del transcript, permite cortar las muletillas sin dañar las palabras adyacentes. Es adecuado porque trabaja on-device y no requiere subir el audio a un servidor.
- Edición automática de vídeo en móvil: integrado vía Swift o Kotlin, detecta disfluencias en la pista de audio y genera marcas de corte para una app de edición en iOS o Android, con la ventaja de que el modelo pesa 25 MB y cabe en el paquete de la aplicación.
- Transcripción y subtitulado en navegador: la build JavaScript sobre WebAssembly permite marcar muletillas en el cliente antes de enviar el texto a un servicio de transcripción, reduciendo el ruido en los subtítulos finales.
- Herramientas de accesibilidad y práctica de oratoria: una app puede analizar la grabación del usuario y señalar dónde aparecen muletillas, con el preset `recall` para no perder ninguna y revisión manual posterior.
- Procesado por lotes en servidor: la build nativa de Node para linux-x64, linux-arm64 y darwin-arm64 permite ejecutar la detección sobre archivos largos en pipelines de postproducción, con seguimiento de progreso y cancelación.
- Filtrado previo en sistemas de reconocimiento del habla: al eliminar o marcar muletillas antes de la transcripción, se mejora la calidad del texto resultante en aplicaciones de dictado o atención al cliente.
- Análisis de calidad de llamadas: en un entorno empresarial, el modelo puede cuantificar la tasa de muletillas por agente o por llamada para métricas de formación, ejecutándose en el dispositivo sin enviar audio sensible a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos int8 ocupan 25 MB (`ant/uhm.antk`) más 13 KB del clasificador opcional (`UhmLabel.mlmodel`).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU y aceleradores on-device (Core ML en Apple, Ant Kernels en Android, Linux, Windows, web y Node).
- Cabe en cualquier dispositivo consumer: móviles iOS y Android, navegadores con WebAssembly, equipos de escritorio y servidores Node.
- Opciones de despliegue: SDK oficial en Swift (paquete `desert-ant-core` desde 7.0.0), Kotlin (`ai.desertant:uhm` con BOM 7.0.0) y JavaScript (`@desert-ant-labs/uhm`, con subruta `/native` para Node).
- Latencia y throughput: no disponibles; el SDK expone `phaseTimings.inferenceSec` para medir el tiempo de inferencia en cada ejecución.
- Descarga de pesos: el SDK descarga los pesos desde Hugging Face en el primer uso y los cachea.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Uhm es un clasificador especializado de muletillas on-device, una categoría muy específica para la que no se han aportado alternativas en la información disponible.

## Limitaciones y advertencias

- Entrenado en inglés con transferencia acústica a español, francés, alemán y neerlandés: el rendimiento en los idiomas no ingleses puede ser inferior y no se han publicado métricas por idioma.
- El etiquetado del tipo de muletilla (`.uh`, `.um`, `.hmm`, `.and`, `.other`) solo está disponible en plataformas Apple mediante SoundAnalysis; en JavaScript y Kotlin el campo `type` es nulo.
- La licencia `desert-ant-labs-source-available` es source-available, no open source; es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial.
- El modelo procesa ventanas de hasta 30 segundos, por lo que archivos más largos deben segmentarse o gestionarse mediante el SDK.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de robustez frente a ruido, acentos o audio de baja calidad.
- La detección se limita a muletillas y disfluencias; no realiza transcripción ni otras tareas de comprensión del habla.
- El umbral de confianza y la duración mínima de span son configurables, pero no se documentan valores recomendados por caso de uso más allá de los tres presets de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.1: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.1
- Demo: https://desertant.com/models/uhm/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/uhm.md
