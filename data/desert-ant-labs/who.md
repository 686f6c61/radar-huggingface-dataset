# desert-ant-labs/who

## Resumen

Who es un modelo de diarización de hablantes (speaker diarization) desarrollado por Desert Ant Labs, distribuido bajo una licencia source-available propia. Su función es etiquetar quién habla en cada momento de una grabación de audio o vídeo, devolviendo turnos por hablante con marcas de tiempo de inicio y fin, numerados por orden de primera aparición. Está pensado para podcasts, entrevistas, llamadas y reuniones, y admite grabaciones de cualquier duración.

El modelo está diseñado para ejecución en dispositivo (on-device): en plataformas Apple corre sobre el Neural Engine mediante Core ML, y en Android, Linux, Windows, navegador y Node se apoya en los Ant Kernels del SDK de Desert Ant Labs. El SDK descarga 32 MB de pesos en 8 bits junto con los ficheros de soporte, y según el autor una grabación de un minuto se procesa en 19 ms en un iPhone 18 Pro. El repositorio de Hugging Face ocupa 0,4 GB e incluye los pesos de la versión v0.3.5.

La relevancia actual del modelo radica en que ofrece diarización con marcas de tiempo y detección de solapamiento (cuando dos personas hablan a la vez se marcan ambas) sin depender de la nube, con un pipeline declarado de voice-activity-detection y métricas DER publicadas por el propio autor sobre AMI, VoxConverse, NOTSOFAR-1, Earnings-21, DiPCo y CHiME-6. El estado declarado del modelo es beta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa secciones de 5 minutos en una pasada, con emparejamiento de voces entre secciones; 5 minutos es la ventana operativa, no un contexto de tipo LLM) |
| Tipos de cuantizacion | pesos en 8 bits (8-bit weights) según la model card; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | desert-ant-labs-source-available (licencia propia, etiquetada como `other` en Hugging Face) |
| Formato de pesos | Core ML en Apple (cinco programas Core ML compilados en el dispositivo por el SDK Swift) y Ant Kernels en el resto de plataformas; el formato de los ficheros publicados en el repo no se detalla |

Datos adicionales del repositorio: ID `desert-ant-labs/who`, pipeline `voice-activity-detection`, librería `desert-ant`, tamaño del repo 0,4 GB, 7154 descargas, 32 likes, creado el 2026-07-03 y actualizado el 2026-12-23. Etiquetas: audio, speaker-diarization, diarization, speech, on-device, core-ml, voice-activity-detection.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o modelo de embeddings de hablante), ni los datos de entrenamiento, el número de tokens o las técnicas de ajuste empleadas. La model card tampoco menciona RLHF, DPO ni innovaciones de decodificación.

Los aspectos técnicos que sí se describen son de despliegue e inferencia: el modelo procesa cada sección de cinco minutos en una sola pasada y después empareja las voces entre secciones para mantener la identidad de los hablantes a lo largo de grabaciones largas; numera a los hablantes en orden de primera aparición; y marca simultáneamente a ambos hablantes cuando hay solapamiento. En Apple, el SDK Swift compila cinco programas Core ML en el dispositivo, mientras que en Android, Linux, Windows y navegador se ejecuta sobre los Ant Kernels. En Node, emplea Core ML en macOS y los Ant Kernels en Linux. La creación de la instancia no descarga nada: la carga del modelo ocurre en la primera llamada a `diarize` o `download(progress:)`, fuera del hilo de llamada.

## Capacidades

- Diarización de hablantes con marcas de tiempo: devuelve `speakerCount` y una lista de turnos con `speaker`, `start` y `end` en segundos desde el inicio de la grabación.
- Numeración de hablantes por orden de primera aparición (0, 1, 2, ...).
- Detección de solapamiento: cuando dos personas hablan a la vez, se marcan las dos.
- Procesamiento de grabaciones de cualquier duración mediante secciones de cinco minutos en una pasada y emparejamiento de voces entre secciones.
- Entrada desde fichero (`diarize(contentsOf:)`) o desde muestras mono decodificadas a cualquier frecuencia de muestreo (por ejemplo, 48 kHz), con remuestreo interno a 16 kHz en el ejemplo de Kotlin.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- SDK con APIs en Swift, Kotlin y JavaScript/TypeScript.
- No se mencionan capacidades de generación de texto, visión, tool calling, agentes ni modo de razonamiento; el modelo es específicamente de audio y diarización.

## Casos de uso

- Etiquetado de transcripciones por hablante: el modelo devuelve los turnos con inicio y fin en segundos, de modo que un pipeline de ASR puede asignar cada segmento transcrito al hablante activo en ese intervalo. Es adecuado porque la salida ya está alineada temporalmente y numerada por orden de aparición.
- Podcasts y entrevistas: al procesar grabaciones de cualquier duración con emparejamiento de voces entre secciones de cinco minutos, se puede generar un índice de "quién habla cuándo" para dividir episodios, saltar a la siguiente intervención de un invitado o cortar en cada cambio de hablante.
- Reuniones y llamadas: con DER declarado de 0,126 en AMI (headset mix, reuniones completas), 0,162 en NOTSOFAR-1 de campo lejano hasta 4 hablantes y 0,277 en Earnings-21 (2-20 hablantes), el modelo sirve para atribuir intervenciones en actas automáticas y resúmenes de reunión.
- Procesamiento local en móvil sin nube: al ejecutarse sobre el Neural Engine en Apple y sobre Ant Kernels en Android, con 32 MB de pesos en 8 bits descendidos por el SDK, permite diarizar en el propio dispositivo grabaciones de voz sin enviar audio a servidores, lo que reduce exposición de datos personales.
- Edición automática de audio y vídeo: usar los cambios de hablante para cortar pistas, aplicar enfoque de cámara o generar capítulos; el modelo marca solapamientos, lo que permite identificar segmentos donde el corte simple no es válido.
- Análisis de grabaciones largas en servidores Linux o en navegador: la disponibilidad del SDK en Node (Core ML en macOS, Ant Kernels en Linux) y en navegador permite integrar la diarización en pipelines backend o en herramientas web sin depender de un runtime Python específico.
- Búsqueda por hablante en archivos de audio: al numerar los hablantes de forma consistente a lo largo de la grabación gracias al emparejamiento entre secciones, se pueden construir índices para localizar las intervenciones de un participante concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (métricas no verificadas, `verified: false`). El repositorio incluye un campo `model-index` truncado en la información disponible; los datos completos leídos son los siguientes:

| Conjunto de evaluación | Condiciones | Muestras | DER |
|---|---|---|---|
| AMI meetings | Headset mix, reuniones completas | 16 | 0,126 |
| VoxConverse | Grabaciones completas, hasta 4 hablantes | 86 | 0,084 |
| VoxConverse | Grabaciones completas, 2-21 hablantes | 232 | 0,175 |
| NOTSOFAR-1 meetings | Campo lejano, reuniones completas, hasta 4 hablantes | 65 | 0,162 |
| NOTSOFAR-1 meetings | Campo lejano, reuniones completas, 3-8 hablantes | 129 | 0,243 |
| Earnings-21 calls | Llamadas completas, 2-20 hablantes | 44 | 0,277 |
| DiPCo dinner parties | Campo lejano, sesiones completas | 10 | 0,411 |
| CHiME-6 dinner parties | Campo lejano, sesiones completas | 2 | 0,399 |

Todas las métricas son Diarization Error Rate (DER), con tipo de tarea `voice-activity-detection` / nombre "Speaker diarization". No se han publicado en la información disponible resultados de otros benchmarks ni comparativas numéricas con modelos rivales por parte del autor. Dato de latencia declarado: una grabación de un minuto se procesa en 19 ms en un iPhone 18 Pro.

## Requisitos de hardware

- Inferencia on-device: el SDK descarga 32 MB de pesos en 8 bits y ficheros de soporte, por lo que el modelo está pensado para ejecutarse en teléfonos, tabletas y ordenadores de consumo, no en GPU de centro de datos.
- Apple: ejecución sobre el Neural Engine (iOS, macOS, tvOS, visionOS); el SDK Swift compila cinco programas Core ML en el dispositivo. El dato de latencia del autor (19 ms por minuto de audio) corresponde a un iPhone 18 Pro.
- Android, Linux, Windows y navegador: ejecución sobre los Ant Kernels del SDK de Desert Ant Labs; en Node, Core ML en macOS y Ant Kernels en Linux.
- VRAM/GPU de centro de datos: no disponible; no hay datos publicados sobre ejecución en A100, H100 ni RTX 4090.
- Opciones de despliegue documentadas: SDK nativo de Desert Ant Labs (Swift Package `desert-ant-core` versión 7.1.1 o superior, BOM de Kotlin `ai.desertant:bom:7.1.1` y paquete npm `@desert-ant-labs/who`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 19 ms por minuto de audio en iPhone 18 Pro según el autor; no hay más mediciones publicadas.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables en la información disponible. La model card no incluye comparativas con otros sistemas de diarización. Cualquier comparación numérica requeriría consultar los benchmarks públicos de diarización (por ejemplo, los resultados publicados en los propios conjuntos AMI, VoxConverse o NOTSOFAR-1), que no forman parte de la información proporcionada.

| Aspecto | Who (desert-ant-labs) | Alternativas |
|---|---|---|
| Tarea | Diarización de hablantes con marcas de tiempo y solapamiento | no disponible |
| Parámetros | no disponible | no disponible |
| Licencia | desert-ant-labs-source-available | no disponible |
| Despliegue | On-device multiplataforma vía SDK propio (Core ML, Ant Kernels) | no disponible |
| DER declarado | 0,084 a 0,411 según conjunto y condiciones | no disponible |

## Limitaciones y advertencias

- Estado beta: la model card declara el modelo como "Beta"; no se especifica estabilidad de la API ni garantías de producción.
- Datos de arquitectura y entrenamiento ausentes: no se publican arquitectura, parámetros, datos de entrenamiento ni idiomas soportados, lo que dificulta evaluar sesgos y comportamiento fuera de los conjuntos declarados.
- Requisito de hardware específico: fuera de Apple, la ejecución depende de los Ant Kernels del SDK propietario; no hay soporte documentado para runtimes de código abierto como ONNX Runtime, PyTorch o vLLM.
- Métricas declaradas por el autor y no verificadas: todos los valores de DER llevan `verified: false`.
- Degradación en escenarios difíciles: el DER sube a 0,399 en CHiME-6 y 0,411 en DiPCo (campo lejano con cenas y solapamientos), y a 0,277 en Earnings-21 con hasta 20 hablantes; el rendimiento es sensible a las condiciones acústicas y al número de hablantes.
- Tamaño de muestra pequeño en varios conjuntos: 16 muestras en AMI, 2 en CHiME-6 y 10 en DiPCo, lo que reduce la fiabilidad estadística de esos resultados.
- Licencia source-available: la licencia `desert-ant-labs-source-available` no es una licencia de código abierto estándar; cualquier uso comercial, redistribución o despliegue debe revisarse en https://license.desertant.com/ antes de adoptarlo en producción.
- Riesgo de errores de atribución: como todo sistema de diarización, puede confundir hablantes con voces similares o en segmentos cortos y solapados; conviene validar umbrales y etiquetado de solapamiento en cada caso de uso.
- Idiomas: no disponibles; no hay confirmación de qué idiomas o acentos están cubiertos por el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.5: https://huggingface.co/desert-ant-labs/who/tree/v0.3.5
- Demo: https://desertant.com/models/who/
- Licencia: https://license.desertant.com/
- Repositorio del SDK y documentación: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documento fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/who.md
- Requisitos Swift del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Paquete npm: `@desert-ant-labs/who`
