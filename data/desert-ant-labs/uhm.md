# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de deteccion de muletillas y disfluencias en audio ("uh", "um", "hmm") que funciona en dispositivo, desarrollado por Desert Ant Labs. A diferencia de los modelos de reconocimiento de voz, no necesita transcripcion: opera directamente sobre la senal acustica para localizar con precision de trama (hasta 20 ms) donde se producen las vacilaciones. Esta disenado para integrarse en pipelines de edicion de audio y video, transcripcion y accesibilidad.

El modelo se distribuye en multiples formatos optimizados para despliegue local (Core ML, Core AI, LiteRT/TFLite, ONNX) con tamanos de entre 24 MB y 98 MB, lo que lo hace apto para moviles, navegador y sistemas de escritorio. Esta entrenado en ingles con transferencia acustica a espanol, frances, aleman y neerlandes, y su repo ocupa 0,4 GB.

Su relevancia actual radica en la creciente demanda de herramientas de postproduccion automatica de audio en tiempo real y sin conexion, donde el coste de enviar audio a la nube es prohibitivo. La licencia es source-available propia (desert-ant-labs-source-available), no open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo acustico de clasificacion por tramas; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming por tramas; ventana no especificada) |
| Tipos de cuantizacion | fp16 (Core ML, Core AI, ONNX web), int8 weight-only (LiteRT), fp32 (ONNX referencia) |
| Idiomas soportados | de, en, es, fr, nl |
| Licencia | desert-ant-labs-source-available (no open source) |
| Formato de pesos | Core ML (.mlmodelc), Core AI (.aimodel), LiteRT (.tflite), ONNX (.onnx) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (tipo de red, numero de capas, atencion, etc.) en la informacion disponible. El modelo se presenta como un clasificador acustico de tramas que opera sobre audio mono a 16 kHz y produce spans con marcas de inicio, fin y confianza. La model card indica que esta entrenado en ingles con transferencia acustica a espanol, frances, aleman y neerlandes, lo que sugiere un entrenamiento multilingue parcial o un ajuste sobre representaciones acusticas compartidas.

El sistema incluye un etiquetador de tipo de muletilla (.uh, .um, .hmm, .and, .other) que en Apple corre sobre SoundAnalysis, y fuera de Apple devuelve `type: null`. Tambien incorpora reconciliacion con transcripciones: dado un listado de palabras con marcas temporales, ajusta los rangos para recortar muletillas sin cortar palabras reales. No se especifican volumen de datos, composicion del dataset ni si hubo RLHF o DPO; estos datos no estan disponibles.

## Capacidades

- Deteccion de muletillas ("uh", "um", "hmm") con precision de hasta 20 ms sobre audio a 16 kHz.
- Funcionamiento sin transcripcion: analiza la senal acustica directamente.
- Clasificacion del tipo de muletilla en plataformas Apple (uh, um, hmm, and, other).
- Reconciliacion con transcripciones para recorte sin perdida de palabras reales (ajuste, recorte y division de palabras).
- Control de equilibrio precision/recall mediante presets (precision 0.75, balanced 0.65, recall 0.50) y duracion minima de span configurable (0.12 s por defecto).
- Soporte multilingue por transferencia acustica: en, es, fr, de, nl.
- Ejecucion en dispositivo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Progreso y cancelacion en analisis de archivos largos.
- No realiza generacion de texto, razonamiento, codigo ni vision.

## Casos de uso

- Edicion automatica de podcasts y entrevistas: el modelo localiza cada muletilla con marcas de inicio y fin y, combinado con la reconciliacion de palabras, permite recortar el audio sin cortar palabras reales, reduciendo el tiempo de postproduccion manual.
- Transcripcion limpia en pipelines ASR: integrado tras un reconocedor, elimina las muletillas del texto y del audio antes de publicar la transcripcion, mejorando la legibilidad sin necesidad de un editor humano.
- Herramientas de accesibilidad y subtitulado: al detectar disfluencias en tiempo real en el dispositivo, permite generar subtitulos mas concisos y facilitar la lectura a personas con dificultades de procesamiento auditivo.
- Aplicaciones moviles de practica de idiomas: mide la fluidez del usuario contando y localizando muletillas durante una conversacion, con inferencia local (24-45 MB) que preserva la privacidad del audio.
- Analitica de calidad de llamadas en centros de atencion: procesa grabaciones en servidor con ONNX o LiteRT para cuantificar la tasa de muletillas por agente y sesion, sin enviar audio a servicios externos.
- Edicion en navegador de grabaciones de voz: usando el build WebAssembly + LiteRT.js, un editor web puede marcar y eliminar vacilaciones en el cliente sin subir el audio a un servidor.
- Preprocesado para entrenamiento de modelos de voz: limpia corpus de audio de muletillas antes de usarlos en ajuste fino de TTS o ASR.
- Filtrado en dispositivos de grabacion (Linux/Windows/Android): integrado en el SDK nativo, marca disfluencias al vuelo durante la captura para su posterior revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad aportada es la concordancia entre formatos: `uhm.tflite` (int8) coincide con `uhm.onnx` (fp32) en el 99,7-100 % de los argmax por trama, lo que indica una cuantizacion practicamente sin perdida en la decision por trama.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; los pesos ocupan entre 24 MB (LiteRT int8) y 98 MB (ONNX fp32), por lo que la huella de memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo pequeno, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada. En movil y navegador se ejecuta en CPU/NPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: SDK nativo Swift (Core ML/Core AI), Kotlin (LiteRT), JavaScript (WebAssembly + LiteRT.js en navegador, core nativo en Node), ONNX Runtime en Python y servidor.
- Latencia y throughput: no disponibles; la model card solo expone `phaseTimings.inferenceSec` para medir el tiempo de inferencia por ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uhm (desert-ant-labs) | Deteccion de muletillas en audio | no disponible | no disponible | source-available | HF + SDK multiplataforma |
| Whisper (OpenAI) | ASR | 39M-1.5B | 30 s de audio | MIT | Abierto, amplio ecosistema |
| Silero VAD | Deteccion de actividad de voz | no disponible | por tramas | MIT | Abierto |
| Wav2Vec2 (Meta) | Representaciones de audio / ASR | 95M-317M | variable | MIT/Apache | Abierto |

Uhm no es comparable directamente con modelos ASR como Whisper porque no transcribe: su tarea es la deteccion de disfluencias, un nicho con pocos modelos publicos. Frente a Silero VAD, que solo detecta voz vs. silencio, Uhm clasifica muletillas concretas. La comparativa de rendimiento cuantitativo no esta disponible.

## Limitaciones y advertencias

- Licencia source-available propia (desert-ant-labs-source-available), no open source: revisar los terminos en https://license.desertant.com/ antes de uso comercial.
- Entrenado principalmente en ingles; el soporte de es, fr, de y nl es por transferencia acustica, por lo que la precision en esos idiomas puede ser inferior y no esta cuantificada.
- La clasificacion del tipo de muletilla solo esta disponible en plataformas Apple (SoundAnalysis); en Kotlin y JavaScript el campo `type` es siempre `null`.
- No transcribe ni genera texto: requiere un ASR externo si se necesita transcripcion.
- Riesgo de falsos positivos en audio con ruido, musica o habla solapada; el preset de recall (0.50) aumenta las detecciones a costa de precision.
- No se han publicado datos sobre sesgos por acento, genero o edad.
- No hay informacion sobre el rendimiento en audio de baja calidad o con sample rate distinto de 16 kHz (el SDK remuestrea, pero el impacto no esta documentado).
- El modelo descarga pesos desde Hugging Face en el primer uso; en entornos sin red o con restricciones de salida hay que precachear los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.0
- Demo: https://desertant.com/models/uhm/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del SDK (requisitos): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Documentacion del modelo (fuente): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/uhm.md
