# BuilderHelm/speaker-diarization-community-1-coreml

## Resumen

Speaker Diarization Community-1 · Core ML es una conversión a Core ML del modelo pyannote/speaker-diarization-community-1, desarrollada por BuilderHelm AI. Resuelve el problema de la diarización de hablantes (segmentación de audio por quién habla y cuándo) y la extracción de huellas de voz (voiceprints) de 256 dimensiones, ejecutándose de forma totalmente offline sobre Apple Silicon. Es relevante porque traslada un pipeline de diarización de referencia a un formato nativo de Apple (Core ML), permitiendo inferencia en el Neural Engine sin depender de servidores ni de frameworks de Python.

El modelo no es un LLM, sino un pipeline de cuatro etapas (segmentación, extracción de características FBank, embeddings WeSpeaker y agrupamiento PLDA/VBx) empaquetado en cuatro grafos Core ML. El payload de ejecución total es de 20,8 MB, lo que lo hace apto para aplicaciones macOS 14+ e iOS 17+. No se realizó reentrenamiento ni ajuste fino: los pesos son conversiones directas del checkpoint original de pyannote.

En la reunión AMI ES2004a (17,5 minutos, 4 hablantes) el pipeline alcanza 334× tiempo real (3,14 s de ejecución, 0,05 s de carga) bajo `CPU_AND_NE`, con un DER del 24,37% y detección de 4 de 4 hablantes. Está pensado para desarrolladores que necesitan diarización on-device en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 grafos Core ML: segmentación con powerset multi-hablante, extractor FBank Kaldi-compatible de 80 bins, embeddings WeSpeaker ResNet34-LM y proyección PLDA rho para agrupamiento VBx |
| Parametros totales | No disponible (no se publica el recuento; el payload de ejecución es de 20,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de segmentación de 10 s) |
| Tipos de cuantizacion | FP32 (Segmentation, FBank, PldaRho) y FP16 selectivo (Embedding, con operaciones de normalización y reducción en FP32) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlmodelc` (compilado) y `.mlpackage` (portátil) |
| Tamano del payload | 20,8 MB (runtime compilado), 41,3 MB (repositorio completo con mlpackages) |
| Plataformas | macOS 14+ e iOS 17+ sobre Apple Silicon |
| Unidades de cómputo | CPU y Neural Engine (`CPU_AND_NE`) |

## Arquitectura y entrenamiento

El pipeline replica la arquitectura del modelo base pyannote/speaker-diarization-community-1, compuesto por cuatro componentes encadenados. El grafo `Segmentation` (FP32, 5,73 MB) realiza segmentación multi-hablante con esquema powerset en ventanas de 10 segundos; se mantiene en FP32 para evitar el sobrecoste de conversión FP16/FP32 de la BiLSTM en el Neural Engine. El grafo `FBank` (FP32, 1,71 MB) extrae características de filterbank de 80 bins deterministas compatibles con Kaldi. El grafo `Embedding` (FP16 selectivo, 12,87 MB) es un WeSpeaker ResNet34-LM que produce embeddings de hablante de 256 dimensiones, con las operaciones de normalización y reducción en FP32. El grafo `PldaRho` (FP32, 0,20 MB) aplica la proyección PLDA rho para el agrupamiento bayesiano VBx con HMM. Los parámetros PLDA y la transformación x-vector se serializan en JSON (0,26 MB).

No se realizó reentrenamiento ni ajuste fino: todos los pesos son conversiones directas del checkpoint upstream fijado, con procedencia verificada por SHA-256. La innovación técnica principal es la aplicación selectiva de FP16 únicamente al modelo de embeddings, eliminando el sobrecoste de conversión de tipos en el Neural Engine y reduciendo el payload a 20,8 MB. El SDK asociado (BuilderHelmAudio) descarga el commit fijado, verifica los 21 archivos de runtime por SHA-256 y reutiliza la caché local de forma offline.

## Capacidades

- Diarización de hablantes offline: identifica quién habla y cuándo en audio multi-hablante, con límites de hablantes configurables (`minSpeakers`, `maxSpeakers`).
- Extracción de embeddings de hablante de 256 dimensiones mediante WeSpeaker ResNet34-LM.
- Reconocimiento de hablantes entre reuniones distintas mediante `SpeakerManager` (voiceprint matching persistente).
- Detección de actividad de voz (VAD) integrada en el pipeline de segmentación.
- Extracción de características FBank de 80 bins compatible con Kaldi.
- Agrupamiento bayesiano VBx con PLDA para asignación de hablantes.
- Ejecución on-device en el Neural Engine de Apple Silicon, sin conexión a red.
- Soporte de fuentes de audio híbridas RAM/disco para archivos largos.
- Salida detallada con turnos de habla y embeddings por hablante (`diarizeDetailed`).

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el pipeline segmenta una reunión completa y asigna cada turno a un hablante, integrándose con un motor ASR posterior para producir transcripciones etiquetadas. El límite configurable de hablantes (por ejemplo, 2 a 6) se ajusta al número esperado de participantes.
- Actas automáticas en aplicaciones macOS: una app nativa puede procesar el audio de una reunión de forma offline y generar un resumen con atribución de intervenciones, sin enviar audio a la nube y con latencia de 0,05 s de carga del modelo.
- Reconocimiento de hablantes recurrentes: mediante `SpeakerManager`, una aplicación puede mantener huellas de voz persistentes y reconocer a los mismos participantes en reuniones sucesivas, útil para asistentes personales o CRM de ventas.
- Análisis de llamadas de atención al cliente: la diarización permite separar las intervenciones del agente y del cliente para métricas de tiempo de habla, solapamientos y calidad de la conversación, todo procesado localmente.
- Investigación en ciencias sociales y lingüística: procesamiento por lotes de grabaciones de entrevistas o grupos focales en un Mac, con salida de turnos y embeddings para análisis cuantitativo, sin depender de infraestructura de servidores.
- Herramientas de accesibilidad: subtitulado en tiempo real con identificación de hablantes en apps de iOS para personas con discapacidad auditiva, aprovechando la ejecución en el Neural Engine y el rendimiento de 334× tiempo real.
- Indexación y búsqueda de archivos de audio: generación de índices por hablante sobre archivos de audio largos usando la fuente híbrida RAM/disco, para posterior búsqueda por voz o por persona.

## Benchmarks y rendimiento

Evaluado en la reunión AMI ES2004a (`Mix-Headset`, 17,5 minutos, 4 hablantes, anotaciones de referencia XML oficiales de AMI):

| Metrica | Valor |
|---|---|
| DER AMI (collar 0,25 s) | 24,37% |
| DER AMI (collar 0 s) | No disponible en la informacion proporcionada |
| Hablantes detectados | 4 / 4 |
| Cross-DER frente a referencia Core ML (collar 0 s) | 0,0002% |
| Velocidad | 334× tiempo real |
| Tiempo de ejecucion | 3,14 s |
| Tiempo de carga | 0,05 s |
| Unidad de computo | `CPU_AND_NE` (M5 Mac fisico) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con el modelo base en PyTorch) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en Apple Silicon usando memoria unificada. El payload de runtime es de 20,8 MB.
- GPU: no requiere GPU dedicada; usa el Neural Engine y la CPU de los chips Apple Silicon (validado en un M5 Mac).
- Cabe en cualquier Mac con Apple Silicon (M1 o posterior) y en dispositivos iOS 17+ compatibles; no requiere GPU de consumo tipo RTX.
- Opciones de despliegue: Core ML nativo a través del SDK BuilderHelmAudio (Swift), con bundles `.mlmodelc` compilados o `.mlpackage` portátiles para recompilación e inspección.
- Latencia y throughput: 334× tiempo real en AMI ES2004a (3,14 s para 17,5 minutos de audio), con 0,05 s de carga del modelo.
- Requisitos de sistema: macOS 14+ o iOS 17+.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | DER (AMI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Speaker Diarization Community-1 · Core ML (este) | Core ML | No disponible | Ventana de 10 s | 24,37% (collar 0,25 s) | CC BY 4.0 | Hugging Face |
| pyannote/speaker-diarization-community-1 | PyTorch | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros modelos de diarización comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con el modelo base pyannote, del que este es una conversión directa sin reentrenamiento. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El DER del 24,37% en AMI ES2004a indica un margen de error considerable en condiciones de reunión; no es adecuado para escenarios que exijan precisión muy alta sin validación previa.
- Solo se ha validado en una única reunión (AMI ES2004a) con un M5 Mac; el rendimiento en otros conjuntos de datos, acentos, ruido o número de hablantes no está documentado.
- Requiere hardware Apple Silicon y macOS 14+ o iOS 17+; no es portable a otras plataformas sin recompilación de los `.mlpackage`.
- Los idiomas soportados no están especificados; el comportamiento multilingüe no está documentado.
- Riesgo de confusión entre hablantes con voces similares o en condiciones de solapamiento, inherente a los sistemas de diarización.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario conservar la atribución indicada en `NOTICE.md`.
- El modelo base subyacente puede tener sus propias restricciones de licencia que deben verificarse antes de un uso comercial.
- No se realizó ajuste fino; cualquier mejora en dominios específicos requeriría trabajo adicional sobre el pipeline.
- El SDK verifica la integridad de los archivos por SHA-256, pero la descarga inicial requiere conexión; el uso posterior es offline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/speaker-diarization-community-1-coreml
- Modelo base pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Repositorio GitHub BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice para Mac (descarga): https://getzenvoice.com/download
