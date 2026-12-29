# huaxel/TinyASR-GGUF

## Resumen

TinyASR-GGUF es una coleccion de conversiones al formato GGUF de los pesos oficiales de TelegramMessenger/TinyASR, un sistema de reconocimiento automatico del habla (ASR) publicado bajo licencia Apache-2.0. El repositorio, mantenido por el usuario huaxel, empaqueta 12 packs de modelos Zipformer2 que cubren 23 idiomas y anade los pesos de deteccion de actividad vocal (VAD) de Silero. La conversion se ha realizado con la herramienta `tinyasr_convert.py` de audio.cpp, usando cuantizacion Q4_0, y esta pensada para la familia `tinyasr` de la libreria audio.cpp.

El modelo base tiene aproximadamente 72,8 millones de parametros, lo que lo situa en la categoria de modelos ASR ligeros, adecuados para ejecucion en CPU o en GPUs de gama baja. Su relevancia actual radica en que ofrece reconocimiento de voz multilingue (incluido espanol) en un formato portable y cuantizado, facil de integrar en aplicaciones locales sin depender de APIs de terceros.

No obstante, conviene senalar que el repositorio solo incluye los packs basados en el encoder Zipformer2; los packs oficiales que usan el encoder Zapformer de TinyASR aun no estan convertidos. Ademas, el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zipformer2 (familia TinyASR); los packs Zapformer no estan incluidos |
| Parametros totales | 72.769.469 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 |
| Idiomas soportados | ar, az, cs, de, en, es, fa, fr, hi, id, it, km, mr, ms, pl, pt, ru, sk, tr, uk, ur, uz, zh (23 idiomas) |
| Licencia | Apache-2.0 (pesos VAD de Silero bajo MIT) |
| Formato de pesos | GGUF |
| Libreria | audio.cpp |
| Tamano del repositorio | 0,5 GB |
| Revision fuente | 0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239 |

## Arquitectura y entrenamiento

El modelo base, TelegramMessenger/TinyASR, emplea un encoder Zipformer2 para la tarea de reconocimiento automatico del habla. La conversion a GGUF realizada en este repositorio no modifica los pesos ni reentrena el modelo: solo cambia el contenedor y la codificacion de almacenamiento a Q4_0, actualizando los metadatos de licencia y procedencia a Apache-2.0. Los packs convertidos provienen de los ficheros oficiales `.tzf.gz` y del fichero `silero_vad.onnx.gz` de la revision indicada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, ni innovaciones tecnicas especificas del entrenamiento. Tampoco se detallan mecanismos como decodificacion especulativa o atencion lineal. La unica innovacion operativa documentada es el propio proceso de conversion a GGUF para audio.cpp.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 23 idiomas, incluido espanol.
- Deteccion de actividad vocal (VAD) integrada mediante los pesos de Silero.
- Ejecucion local y portable gracias al formato GGUF y a la libreria audio.cpp.
- Modelos ligeros (72,8 millones de parametros) aptos para dispositivos con recursos limitados.
- Soporte multilingue por packs: cada fichero GGUF cubre un conjunto concreto de idiomas (por ejemplo, `tinyasr-en-es-it-pt-q4_0.gguf` para ingles, espanol, italiano y portugues).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, dado que se trata de un modelo especificamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo puede convertir audio en texto en tiempo real o en diferido, con la ventaja de ejecutarse localmente sin enviar datos a servicios externos, gracias a su tamano reducido y a la cuantizacion Q4_0.
- Subtitulado de videos: al soportar packs multilingues como `tinyasr-en-es-it-pt-q4_0.gguf`, permite generar subtitulos en varios idiomas europeos dentro de un mismo pipeline de edicion.
- Asistentes de voz en dispositivos embebidos: su huella de 72,8 millones de parametros y el formato GGUF lo hacen viable en Raspberry Pi o moviles con audio.cpp, integrándose con el VAD de Silero para activar la escucha solo cuando hay voz.
- Atencion al cliente con transcripcion de llamadas: puede procesar grabaciones de centros de contacto en varios idiomas (ingles, espanol, frances, aleman, portugues, etc.) para alimentar sistemas de analisis de calidad o busqueda sobre transcripciones.
- Accesibilidad y dictado: permite implementar dictado por voz en aplicaciones de escritorio o moviles sin conexion, con soporte para idiomas como espanol, frances, aleman, hindi o chino segun el pack elegido.
- Analisis de contenido audiovisual en investigacion: investigadores pueden transcribir corpus multilingues de forma reproducible usando los digests SHA256 publicados (`SHA256SUMS` y `SOURCE_SHA256SUMS`) para garantizar la integridad de los pesos.
- Pipelines de procesamiento de audio por lotes: la ligereza del modelo permite transcribir grandes volumenes de audio en CPU, reduciendo costes frente a soluciones basadas en GPU o APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 72,8 millones de parametros en Q4_0 y un repositorio de 0,5 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y probablemente tambien GPUs integradas.
- Cabe en consumer GPU: si, con amplio margen; tambien es viable en CPU.
- Opciones de despliegue: audio.cpp (libreria nativa del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con otros sistemas ASR ligeros multilingues (por ejemplo, variantes de Whisper o wav2vec2), pero no se han aportado metricas que permitan una comparacion rigurosa. Por tanto, la comparativa cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-GGUF (huaxel) | 72,8 M | no disponible | Apache-2.0 | GGUF | Hugging Face |
| Alternativas ASR ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura incompleta: solo se han convertido los 12 packs Zipformer2; los packs oficiales basados en el encoder Zapformer de TinyASR aun no estan incluidos.
- Cuantizacion unica: solo se ofrece Q4_0, sin variantes de mayor o menor precision que permitan ajustar calidad frente a tamano.
- Sin benchmarks publicados: no hay metricas de WER u otras que permitan evaluar la calidad real de la transcripcion.
- Riesgo de alucinacion en ASR: como todo sistema de reconocimiento, puede producir transcripciones erroneas en audio ruidoso, con acentos marcados o en idiomas poco representados.
- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado por terceros (TelegramMessenger) no se detalla la composicion del dataset ni posibles sesgos linguisticos.
- Restricciones de licencia: los pesos son Apache-2.0, lo que permite uso comercial; los pesos VAD de Silero estan bajo MIT, por lo que conviene conservar las atribuciones correspondientes.
- Estado del repositorio: sin descargas ni interacciones registradas, lo que sugiere que la conversion es reciente y no ha sido validada por la comunidad.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes; su uso esta limitado a ASR y VAD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huaxel/TinyASR-GGUF
- Modelo base oficial: https://huggingface.co/TelegramMessenger/TinyASR
- Libreria audio.cpp: no disponible (no se proporciona URL en la informacion)
- Pesos VAD de Silero: https://github.com/snakers4/silero-vad
