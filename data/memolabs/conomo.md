# memolabs/conomo

## Resumen

Conomo es un paquete de reconocimiento automático del habla (ASR) distribuido por Memolabs para su software Memo. No se trata de un modelo de lenguaje generativo, sino de un sistema de transcripción de voz a texto empaquetado en formato ONNX para inferencia local, con un tamaño de archivo de 67,8 MB en su versión actual para Open Memo 0.9.1. El modelo trabaja con audio mono a 16 kHz y está compuesto por un encoder, un decoder y un joiner, lo que corresponde a una arquitectura de tipo RNN-T (transducer).

El repositorio distribuye dos variantes: la versión actual para Open Memo 0.9.1, con cuantización dinámica INT8 por canal aplicada al encoder, y una versión original INT8 v1 para instalaciones existentes de Memo Agent, que incluye además un detector de voz Silero VAD bajo licencia MIT. La relevancia de este modelo radica en su enfoque de inferencia completamente local y en su tamaño reducido, adecuado para aplicaciones de dictado y transcripción en escritorio sin dependencia de servicios en la nube.

La información pública disponible es limitada: el repositorio tiene 0 descargas y 1 like, y la model card no proporciona detalles sobre datos de entrenamiento, benchmarks ni parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder, decoder y joiner en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica por canal en el encoder) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (Apache 2.0 para la version Open Memo; OpenMDW 1.1 para Memo Agent v1; Silero VAD bajo MIT) |
| Formato de pesos | ONNX (archivo tar.gz de 67,8 MB) |

## Arquitectura y entrenamiento

Conomo emplea una arquitectura de transducer (RNN-T) compuesta por tres componentes separados en formato ONNX: un encoder, un decoder y un joiner, junto con el vocabulario de tokens. Este diseño es habitual en sistemas ASR de streaming y permite transcripción incremental. La versión para Open Memo 0.9.1 aplica cuantización dinámica INT8 por canal al encoder, lo que reduce el tamaño del artefacto a 67,8 MB.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de horas de audio utilizadas, la composición del dataset ni si se aplicaron técnicas de ajuste fino o destilación. La versión Memo Agent v1 incluye un detector de voz Silero VAD bajo licencia MIT, lo que sugiere un pipeline de detección de actividad vocal previa a la transcripción.

## Capacidades

- Reconocimiento automático del habla en ingles con audio mono a 16 kHz.
- Inferencia local mediante ONNX, sin necesidad de conexión a servicios externos.
- Integración con el worker de Open Memo y con Silent Dictation (configurable mediante variables de entorno `SILENT_DICTATION_CONOMO_MODEL_DIR` y `SILENT_DICTATION_CONOMO_WORKER`).
- Detección de actividad vocal en la versión Memo Agent v1 mediante Silero VAD.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Dictado por voz en escritorio: el modelo transcribe audio de 16 kHz en local, adecuado para funciones de dictado integradas en aplicaciones como Silent Dictation sin enviar audio a la nube.
- Transcripción de reuniones o notas de voz en ingles: el pipeline con Silero VAD de la versión Memo Agent permite segmentar y transcribir grabaciones locales.
- Asistentes de escritorio con privacidad: al ejecutarse íntegramente en ONNX local, es apto para entornos donde el audio no puede salir del dispositivo.
- Integración en aplicaciones Electron o de escritorio: el tamaño reducido (67,8 MB) facilita el empaquetado dentro de instaladores de software.
- Accesibilidad: subtitulado o captura de voz en tiempo real en aplicaciones de escritorio en ingles.
- Pipelines de automatización de notas: combinación con un detector de voz para procesar grabaciones por lotes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es de 67,8 MB en INT8, por lo que la huella de memoria es muy reducida y probablemente cabe en CPU.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia local en ONNX y no requiere GPU.
- Compatibilidad con GPU de consumo: no disponible, pero el tamaño sugiere que puede ejecutarse en CPU sin problemas.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), integrado en el worker de Open Memo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conomo (Memolabs) | no disponible | audio 16 kHz | no disponible | Other (Apache 2.0 / OpenMDW 1.1) | Hugging Face, ONNX |
| Whisper (OpenAI) | no disponible en esta ficha | audio 16 kHz | no disponible | MIT | Hugging Face, multiples formatos |
| Silero VAD | no disponible | audio | no disponible | MIT | Hugging Face, ONNX |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- No se dispone de datos de entrenamiento ni de evaluación, lo que dificulta estimar su precisión en dominios específicos.
- La licencia es "other" con condiciones distintas según la variante (Apache 2.0 para Open Memo, OpenMDW 1.1 para Memo Agent v1); es necesario revisar cada licencia antes de uso comercial.
- El modelo está diseñado para integrarse con el worker de Memo; su uso fuera de ese ecosistema puede requerir desarrollo adicional.
- Al ser un modelo ASR, no ofrece capacidades de razonamiento, generación ni tool calling.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico; no hay datos publicados para cuantificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/memolabs/conomo
- Archivo del modelo Open Memo 0.9.1: https://huggingface.co/memolabs/conomo/blob/main/Open-Memo-conomo-851b191855f1e6ea0b1ac16991694ef216012b9835f84301e484bfcf27bddaac.tar.gz
- Manifiesto del modelo: https://huggingface.co/memolabs/conomo/blob/main/conomo-model-manifest.json
- Licencia Apache 2.0: https://huggingface.co/memolabs/conomo/blob/main/LICENSE.Apache-2.0
- Archivo Memo Agent v1 INT8: https://huggingface.co/memolabs/conomo/blob/main/conomo-asr-int8-v1.zip
- Manifiesto de checksums v1: https://huggingface.co/memolabs/conomo/blob/main/conomo-asr-int8-v1.json
- Licencia OpenMDW 1.1: https://huggingface.co/memolabs/conomo/blob/main/LICENSE.OpenMDW-1.1
- Licencia Silero VAD (MIT): https://huggingface.co/memolabs/conomo/blob/main/LICENSE.silero-vad
