# BuilderHelm/speaker-diarization-community-1-coreml

## Resumen

Speaker Diarization Community-1 Core ML es una conversión a Core ML del pipeline de diarización de hablantes `pyannote/speaker-diarization-community-1`, empaquetada por BuilderHelm para su ejecución completamente local en Apple Silicon (macOS 14+ e iOS 17+). El modelo resuelve el problema de segmentar una grabación de audio en turnos de habla atribuidos a hablantes concretos, sin enviar datos a la nube y aprovechando la Neural Engine del hardware Apple.

No se trata de un modelo nuevo entrenado desde cero, sino de una conversión directa de grafos (no de un fine-tuning) de los pesos upstream: segmentación con pérdida powerset multi-clase, extracción de embeddings WeSpeaker ResNet34-LM de 256 dimensiones y clustering mediante PLDA/x-vector. El paquete incluye además un grafo de extracción de features FBank determinista que replica el filtro Kaldi, lo que permite eliminar dependencias de audio externas en el dispositivo.

La relevancia actual radica en su rendimiento medido: sobre el corpus AMI (ES2004a, 17,5 minutos, 4 hablantes) alcanza un DER del 24,37% con collar de 0,25 s y procesa el audio a 334,6× tiempo real en Neural Engine, con una divergencia de solo 0,0002% respecto a la referencia PyTorch. Es una opción práctica para diarización on-device en aplicaciones de reuniones, transcripción y análisis de llamadas en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: segmentación (BiLSTM, powerset multi-clase) + embeddings WeSpeaker ResNet34-LM + clustering PLDA/VBx |
| Parametros totales | no disponible (el embedding ResNet34-LM ocupa ~25 MB en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas fijas de segmentación de 10 s (audio de entrada) |
| Tipos de cuantizacion | FP32 (Segmentation, FBank, PldaRho), FP16 selectivo (Embedding, con operaciones de normalización y reducción en FP32) |
| Idiomas soportados | no disponible (independiente del idioma en la práctica, pero no se declara) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML `.mlmodelc` compilado y `.mlpackage` sin compilar; JSON para matrices PLDA y transformación x-vector |

## Arquitectura y entrenamiento

El artefacto es una conversión de grafos Core ML MLProgram desde PyTorch, no un modelo reentrenado. El pipeline encadena cuatro componentes: `FBank` (extracción de features tipo Kaldi en FP32), `Segmentation` (red BiLSTM con loss powerset multi-clase según Plaquet y Bredin, INTERSPEECH 2023, que modela directamente múltiples hablantes solapados en cada ventana de 10 s), `Embedding` (WeSpeaker ResNet34-LM, que produce vectores de 256 dimensiones L2-normalizados) y `PldaRho` (clustering bayesiano con PLDA y transformación x-vector, según Landini et al., 2022).

La innovación técnica destacable es la estrategia de precisión selectiva: mantener `Segmentation`, `FBank` y `PldaRho` en FP32 y aplicar FP16 solo al embedding elimina el churn de casts FP16/FP32 del BiLSTM en la Neural Engine, lo que según el autor se traduce en 6,7× menos tiempo de carga y 2× más velocidad en ANE con DER idéntico. El build está fijado a revisiones inmutables del upstream (`pyannote/speaker-diarization-community-1@3533c8cf`) con toolchain declarado (Python 3.11.18, PyTorch 2.8.0, torchaudio 2.8.0, pyannote-audio 4.0.0, coremltools 9.0, Xcode 27.2) y verificación SHA-256 de los 5 ficheros fuente y 21 ficheros de runtime.

No se dispone de información sobre el número de tokens o composición del dataset de entrenamiento original, ya que corresponde al modelo upstream y no se detalla en la model card.

## Capacidades

- Diarización de hablantes completa: detección de actividad de voz, segmentación de turnos y atribución de identificadores de hablante locales a la grabación.
- Detección de cambios de hablante y segmentación de habla con marcas temporales.
- Extracción de embeddings de hablante de 256 dimensiones L2-normalizados (WeSpeaker), reutilizables para reconocimiento de hablante entre reuniones.
- Configuración de límites de hablantes (`minSpeakers`/`maxSpeakers`, por ejemplo 2 a 6) en la API de Swift.
- Ejecución offline total, sin conexión de red ni envío de audio a servidores.
- Aceleración por Neural Engine y CPU con selección de unidades de cómputo (`computeUnits: .neuralEngine`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo puramente de audio.

## Casos de uso

- Transcripción de reuniones en apps macOS/iOS: el pipeline diariza el audio localmente (334,6× tiempo real en ANE) y permite etiquetar cada fragmento transcrito con su hablante sin salir del dispositivo.
- Actas automáticas de videollamadas: con límites de hablantes configurables (2-6), se adapta a reuniones de equipo y produce turnos con marcas temporales listas para post-procesado.
- Reconocimiento de hablante entre reuniones: los embeddings de 256 dimensiones permiten asignar nombres conocidos a hablantes nuevos mediante `SpeakerManager`, útil en agendas de contactos o CRM.
- Análisis de llamadas de atención al cliente: la diarización local permite separar agente y cliente en grabaciones, calculando tiempos de habla y solapamientos sin exponer datos personales.
- Investigación cualitativa y etnografía: procesar entrevistas o grupos focales en lote en un Mac, obteniendo segmentos por hablante para codificación posterior.
- Accesibilidad y subtitulado en directo diferido: etiquetar quién habla en contenido pregrabado para subtítulos enriquecidos en apps iOS/macOS.
- Cumplimiento y privacidad: al ejecutarse íntegramente on-device con Core ML, encaja en flujos con requisitos de residencia de datos o RGPD donde no se permite subir audio a la nube.

## Benchmarks y rendimiento

Evaluado sobre AMI ES2004a (`Mix-Headset`, 17,5 minutos, 4 hablantes) en Apple M5, build release:

| Cómputo | Carga | Inferencia | Throughput | DER (collar 0,25 s) | DER (collar 0 s) | Hablantes | Cross-DER vs referencia |
|---|---|---|---|---|---|---|---|
| Neural Engine (ANE) | 0,05 s | 3,14 s | 334,6× RT | 24,37% | 29,12% | 4 / 4 | 0,0002% |
| CPU | 0,05 s | 9,71 s | 108,1× RT | 24,37% | 29,12% | 4 / 4 | 0,0002% |

No se han publicado otros resultados de benchmarks (por ejemplo, comparativas con otros modelos de diarización) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M-series) con Neural Engine; mínimo declarado iOS 17.0 / macOS 14.0.
- Memoria: no se declara VRAM ni huella de memoria; el embedding ResNet34-LM ocupa ~25 MB en disco y el repositorio completo figura como 0,0 GB.
- GPU/acceleradores: Neural Engine (ANE) o CPU; no se menciona soporte de GPU discreta ni de CUDA.
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con chip M-series); no aplica a GPUs NVIDIA/AMD.
- Despliegue: Core ML mediante la librería Swift `BuilderHelmAudio` (`OfflineDiarizer.load`); también se distribuyen `.mlpackage` sin compilar para integración con Xcode/coremltools. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 3,14 s para 17,5 minutos de audio en ANE (334,6× RT) y 9,71 s en CPU (108,1× RT) según la medición del autor en M5.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Community-1 Core ML) | Conversión Core ML de pyannote Community-1 | Ventanas de 10 s | DER 24,37% (AMI, collar 0,25 s); 334,6× RT en ANE | CC-BY-4.0 | Hugging Face (Core ML) |
| pyannote/speaker-diarization-community-1 | Pipeline PyTorch original | Ventanas de 10 s | Referencia del anterior (cross-DER 0,0002%) | no disponible en la información | Hugging Face |
| Otras alternativas de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de terceros comparables en la información proporcionada; la comparativa se limita al modelo upstream del que deriva.

## Limitaciones y advertencias

- Es una conversión de grafos, no un modelo nuevo: hereda íntegramente los sesgos y errores del pipeline pyannote Community-1 subyacente.
- DER del 24,37% en AMI indica que aproximadamente una cuarta parte del tiempo de habla se atribuye incorrectamente en ese corpus; no es adecuado para escenarios que exijan precisión muy alta sin post-procesado.
- El rendimiento se ha medido en un único conjunto (AMI ES2004a, 4 hablantes, audio Mix-Headset); no hay evidencia publicada sobre otras condiciones acústicas, número de hablantes o idiomas.
- Los identificadores de hablante son locales a cada grabación; el reconocimiento entre reuniones requiere gestionar embeddings externamente y puede acumular error.
- Requiere hardware Apple con iOS 17+/macOS 14+; no es portable a otras plataformas sin reconversión.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución indicada en `NOTICE.md` y respetar la licencia del modelo upstream.
- No se declaran idiomas soportados ni evaluación multilingüe; el comportamiento en lenguas distintas a las de los corpus de evaluación es desconocido.
- Al ser un artefacto publicado con 0 descargas y 0 likes, no hay validación independiente de la comunidad sobre el build ni sobre la paridad declarada.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de falsos positivos en detección de actividad de voz y en la asignación de turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/speaker-diarization-community-1-coreml
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Revisión upstream fijada: https://huggingface.co/pyannote/speaker-diarization-community-1/tree/3533c8cf8e369892e6b79ff1bf80f7b0286a54ee
- Autor: https://huggingface.co/BuilderHelm
- Ficheros de atribución y procedencia citados en la model card: `NOTICE.md` y `provenance.json` (en el repositorio del modelo)
- Paper de segmentación (Plaquet y Bredin, INTERSPEECH 2023): no se proporciona URL en la información disponible
- Paper de embeddings (WeSpeaker, ICASSP 2023): no se proporciona URL en la información disponible
- Paper de clustering (Landini et al., 2022): no se proporciona URL en la información disponible
