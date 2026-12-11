# BuilderHelm/Speaker-Diarization-Community-1-CoreML

## Resumen

Speaker Diarization Community-1 Core ML es una conversión a Core ML del modelo pyannote/speaker-diarization-community-1, publicada por BuilderHelm AI. Resuelve la tarea de diarización de hablantes (segmentar un audio en turnos de voz y asignar cada turno a un hablante) junto con la extracción de voiceprints de 256 dimensiones mediante un extractor WeSpeaker ResNet34-LM. Su relevancia radica en que permite ejecutar todo el pipeline de forma totalmente offline sobre Apple Silicon, aprovechando la Neural Engine y manteniendo un payload de runtime de solo 20,8 MB.

El pipeline consta de cuatro etapas empaquetadas como grafos Core ML independientes: segmentación multi-hablante con powerset de 10 s, extracción de características FBank de 80 bins compatible con Kaldi, extracción de embeddings de hablante y proyección PLDA rho para el clustering bayesiano VBx. La segmentación, FBank y PLDA se mantienen en FP32, mientras que el modelo de embeddings aplica FP16 selectivo para evitar la sobrecarga de casts BiLSTM en la Neural Engine.

No se realizó reentrenamiento ni ajuste fino: todos los pesos son conversiones directas del checkpoint upstream fijado. El modelo está pensado para Macs con Apple Silicon (macOS 14+) y dispositivos iOS 17+, con validación sobre un Mac M5 físico en modo `CPU_AND_NE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 etapas: segmentación powerset multi-hablante (BiLSTM), extractor FBank Kaldi-compatible, embeddings WeSpeaker ResNet34-LM y proyección PLDA rho para VBx |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de segmentación de 10 s (powerset multi-hablante) |
| Tipos de cuantizacion | FP32 (Segmentation, FBank, PldaRho) y FP16 selectivo (Embedding, con norm/reduction en FP32) |
| Idiomas soportados | no disponible (la diarización es independiente del idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.mlmodelc` compilados y `.mlpackage` portables (Core ML) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint pyannote/speaker-diarization-community-1, sin reentrenamiento ni ajuste fino. El pipeline se compone de cuatro grafos Core ML: `Segmentation` (5,73 MB, FP32), que realiza segmentación powerset multi-hablante en ventanas de 10 s y evita el churn de casts FP16/FP32 del BiLSTM en la Neural Engine; `FBank` (1,71 MB, FP32), extractor determinista de filterbank de 80 bins compatible con Kaldi; `Embedding` (12,87 MB, FP16 selectivo), extractor WeSpeaker ResNet34-LM de embeddings de hablante de 256 dimensiones con operaciones de normalización y reducción en FP32; y `PldaRho` (0,20 MB, FP32), proyección PLDA rho para el clustering bayesiano VBx. Los parámetros PLDA y la transformación x-vector se serializan en JSON FP32.

La innovación técnica principal es la aplicación selectiva de FP16 únicamente al modelo de embeddings, manteniendo el resto del pipeline en FP32, lo que elimina la sobrecarga de conversión de tipos en la Neural Engine y reduce el payload total de runtime a 20,8 MB. Se incluyen tanto los bundles `.mlmodelc` precompilados como los `.mlpackage` portables para recompilación e inspección.

## Capacidades

- Diarización de hablantes offline multi-hablante sobre audio de reuniones y conversaciones.
- Extracción de voiceprints de 256 dimensiones mediante WeSpeaker ResNet34-LM.
- Segmentación powerset multi-hablante con ventanas de 10 s.
- Extracción de características FBank de 80 bins compatible con Kaldi.
- Clustering de hablantes mediante PLDA rho y HMM bayesiano VBx.
- Reconocimiento de hablantes entre reuniones (cross-meeting) mediante `SpeakerManager` del SDK BuilderHelmAudio.
- Límites de hablantes configurables (mínimo y máximo) en la API `OfflineDiarizerConfiguration`.
- Ejecución en Neural Engine, CPU o combinación `CPU_AND_NE`.
- Verificación de integridad de los 21 archivos de runtime por SHA-256 y caché local offline.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el pipeline segmenta el audio en turnos y asigna cada turno a un hablante, permitiendo generar transcripciones atribuidas por participante en aplicaciones de notas de reunión para macOS e iOS.
- Actas automáticas en dispositivos Apple: al ejecutarse de forma totalmente offline sobre Neural Engine, encaja en apps de productividad que procesan audio local sin enviar datos a la nube, cumpliendo requisitos de privacidad.
- Identificación de participantes recurrentes: mediante `SpeakerManager` y los voiceprints de 256 dimensiones, se puede reconocer a la misma persona en distintas reuniones y mantener un directorio de hablantes persistentes.
- Análisis de llamadas de atención al cliente: la diarización permite separar agente y cliente en grabaciones, habilitando métricas de tiempo de habla por rol y análisis de interacción.
- Investigación en ciencias sociales y lingüística: procesamiento por lotes de corpus de audio en un Mac para obtener turnos de habla y embeddings de hablante sin depender de infraestructura GPU en la nube.
- Herramientas de accesibilidad: subtitulado en tiempo casi real con etiquetas de hablante en apps de iOS para personas con discapacidad auditiva, aprovechando el rendimiento de 334× tiempo real.
- Preprocesamiento para pipelines de ASR: la salida de diarización puede alimentar un sistema de reconocimiento de voz para producir transcripciones separadas por hablante en aplicaciones de dictado y documentación.

## Benchmarks y rendimiento

Evaluación sobre AMI ES2004a (`Mix-Headset`, 17,5 minutos, 4 hablantes, anotaciones de referencia XML oficiales de AMI):

| Compute | AMI DER (collar 0,25 s) | AMI DER (collar 0 s) | Hablantes detectados | Cross-DER vs referencia (collar 0 s) |
|---|---:|---:|---:|---:|
| Neural Engine (`CPU_AND_NE`) | 24,37% | no disponible en la información | 4 / 4 | 0,0002% |

Rendimiento de ejecución: 334× tiempo real (3,14 s de tiempo de pared para 17,5 minutos de audio), 0,05 s de tiempo de carga, bajo `CPU_AND_NE` en un Mac M5 físico. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en Apple Silicon usando memoria unificada. El payload de runtime es de 20,8 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para Apple Neural Engine y CPU en chips Apple Silicon (M1 en adelante).
- Cabe en cualquier Mac con Apple Silicon (macOS 14+) y dispositivos iOS 17+; validado en un Mac M5.
- Opciones de despliegue: Core ML de forma nativa, SDK BuilderHelmAudio para Swift, y bundles `.mlmodelc` precompilados o `.mlpackage` portables.
- Latencia y throughput: 334× tiempo real en `CPU_AND_NE` sobre Mac M5 (3,14 s para 17,5 minutos de audio); tiempo de carga de 0,05 s.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Contexto / ventana | Ejecución | Notas |
|---|---|---|---|---|---|
| Speaker Diarization Community-1 Core ML (este) | Core ML (`.mlmodelc`, `.mlpackage`) | CC BY 4.0 | Ventanas de 10 s | Apple Silicon (ANE/CPU) | Conversión del modelo pyannote; 24,37% DER en AMI ES2004a |
| pyannote/speaker-diarization-community-1 | PyTorch | no disponible en la información | no disponible | GPU/CPU genérica | Modelo base upstream; sin datos de DER en la información disponible |
| Otros modelos de diarización (p. ej. pyannote/speaker-diarization-3.1) | PyTorch | no disponible en la información | no disponible | GPU/CPU genérica | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La validación se limita a un único conjunto de evaluación (AMI ES2004a) y a un único dispositivo físico (Mac M5); el rendimiento en otros entornos puede diferir.
- El DER de 24,37% con collar de 0,25 s indica un margen de error considerable en la atribución de turnos; no es adecuado para aplicaciones que exijan precisión de nivel humano.
- El modelo está restringido a Apple Silicon (macOS 14+) e iOS 17+; no se puede desplegar en GPUs NVIDIA, AMD ni en servidores Linux convencionales.
- Los idiomas soportados no están documentados; aunque la diarización es en principio independiente del idioma, no hay validación multilingüe publicada.
- Riesgo de confusión entre hablantes con voces similares o en condiciones de ruido, solapamiento de voz o audio de baja calidad.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario conservar el aviso de atribución incluido en `NOTICE.md`.
- No se realizó reentrenamiento ni ajuste fino, por lo que las limitaciones del modelo upstream se heredan íntegramente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Speaker-Diarization-Community-1-CoreML
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio SDK: https://github.com/BuilderHelm/BuilderHelmAudio
- Página del producto ZenVoice: https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
