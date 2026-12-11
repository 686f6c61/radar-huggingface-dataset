# flowmind-app/faster-whisper-large-v3-turbo

## Resumen

faster-whisper-large-v3-turbo es una conversion del modelo de reconocimiento automatico del habla (ASR) openai/whisper-large-v3-turbo al formato de CTranslate2, realizada originalmente por Mobius Labs y rehospedada por flowmind-app. No se trata de un modelo nuevo ni de un entrenamiento propio: es un artefacto de despliegue que empaqueta los pesos de Whisper large-v3-turbo en FP16 para su uso con la libreria faster-whisper y otros proyectos basados en CTranslate2. El objetivo es ofrecer inferencia ASR mas rapida y con menor huella de memoria que la implementacion original de OpenAI, manteniendo la calidad de transcripcion del modelo base.

Whisper large-v3-turbo es una variante optimizada de Whisper large-v3 en la que el decodificador se reduce de 32 a 4 capas, lo que rebaja drasticamente el coste computacional del decodificado manteniendo el encoder completo. Esto lo hace especialmente atractivo para transcripcion en tiempo casi real y para despliegues en hardware modesto. El modelo es multilingue y soporta transcripcion y traduccion al ingles desde decenas de idiomas.

Este repositorio concreto tiene un interes practico limitado fuera de la aplicacion FlowMind: es un espejo de un espejo, con 0 descargas y 0 likes, creado para que la app no dependa de repositorios de terceros. Para cualquier uso general conviene referenciar directamente el repositorio original de Mobius Labs o el modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (repo de 1,6 GB en FP16; el modelo base ronda los 809 M de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun la arquitectura Whisper estandar; no confirmado en la info) |
| Tipos de cuantizacion | FP16 en el repo; convertible a int8, int8_float16, int16, float32 mediante la opcion `compute_type` de CTranslate2 |
| Idiomas soportados | multilingue (la model card indica "Multilingual model (large-v3-turbo)"; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin, config.json, tokenizer.json, preprocessor_config.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder disenado para ASR. La innovacion de la variante turbo es la reduccion del decodificador a 4 capas (frente a las 32 de large-v3), lo que disminuye el coste de decodificacion sin tocar el encoder. La entrada es audio muestreado a 16 kHz procesado como espectrograma log-Mel, y la salida son tokens de texto con marcas de tiempo.

Este repositorio no entrena nada: aplica `ct2-transformers-converter` sobre `openai/whisper-large-v3-turbo` con `--quantization float16`, copiando `tokenizer.json` y `preprocessor_config.json`. No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO; esos detalles corresponden al modelo base de OpenAI y no se reproducen aqui. La conversion a CTranslate2 permite inferencia con kernels optimizados (incluido int8) y es la base de faster-whisper.

## Capacidades

- Transcripcion automatica del habla (ASR) multilingue con marcas de tiempo por segmento.
- Traduccion de audio a texto en ingles (task translate de Whisper).
- Deteccion automatica de idioma.
- Procesamiento de audio en ventanas de 30 s con decodificacion por segmentos.
- Inferencia acelerada mediante CTranslate2, con soporte de cuantizacion int8 en carga.
- Integracion directa con la API de faster-whisper (`WhisperModel.transcribe`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No soporta vision ni audio como salida; solo entrada de audio y salida de texto.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo procesa audio de 16 kHz y devuelve segmentos con marcas de tiempo, adecuado para generar actas o subtitulos automaticos en pipelines de post-procesado.
- Generacion de subtitulos para video: la salida con timestamps por segmento permite construir ficheros SRT/VTT; la velocidad de la variante turbo y la cuantizacion int8 lo hacen viable en servidores sin GPU dedicada.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas para su posterior analisis de sentimiento o busqueda, aprovechando el soporte multilingue.
- Dictado y notas de voz en aplicaciones: integracion via faster-whisper en backend o en local con CTranslate2, con latencia reducida gracias al decodificador de 4 capas.
- Indexacion y busqueda de archivos de audio: transcripcion masiva por lotes con cuantizacion int8 para reducir coste de CPU/GPU en grandes volumenes.
- Investigacion en ASR y evaluacion de pipelines: al ser un artefacto CTranslate2 reproducible, sirve como baseline para comparar tecnicas de decodificacion o cuantizacion.
- Traduccion de contenido audiovisual al ingles: uso de la tarea translate de Whisper para generar transcripciones en ingles a partir de audio en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,6 GB en FP16, por lo que la inferencia en FP16 requiere aproximadamente 2 GB de VRAM; en int8 se reduce a alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). La variante turbo esta pensada para funcionar bien incluso en GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU con cuantizacion int8.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, el fork de Mobius Labs de faster-whisper, y cualquier wrapper que consuma modelos CTranslate2. No es compatible con vLLM, llama.cpp ni Ollama, que no soportan el formato CTranslate2.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del `compute_type` elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-large-v3-turbo (este repo) | no disponible (repo 1,6 GB FP16) | 30 s por segmento | CTranslate2 | MIT | Hugging Face (espejo de FlowMind) |
| mobiuslabsgmbh/faster-whisper-large-v3-turbo | no disponible | 30 s por segmento | CTranslate2 | MIT | Hugging Face (original) |
| openai/whisper-large-v3-turbo | no disponible en la info | 30 s por segmento | PyTorch (safetensors/bin) | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible en la info | 30 s por segmento | PyTorch | MIT | Hugging Face |

La diferencia principal frente a los originales es el formato: CTranslate2 frente a PyTorch, lo que se traduce en mayor velocidad y menor uso de memoria a costa de perder flexibilidad para fine-tuning con el ecosistema Transformers.

## Limitaciones y advertencias

- Es un espejo de un espejo: el autor no es el desarrollador original; para trazabilidad conviene usar mobiuslabsgmbh/faster-whisper-large-v3-turbo o openai/whisper-large-v3-turbo.
- Repositorio con 0 descargas y 0 likes; sin validacion comunitaria ni garantias de mantenimiento.
- No es un modelo de lenguaje general: no admite prompts arbitrarios, tool calling ni razonamiento; solo transcripcion y traduccion de audio.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no inteligible, comportamiento conocido de la familia Whisper.
- Sesgos de idioma y acento heredados del modelo base; el rendimiento puede degradarse en variedades dialectales o idiomas de bajos recursos.
- Licencia MIT, por lo que el uso comercial esta permitido segun los terminos del repositorio; no obstante, verificar la licencia del modelo base en OpenAI por si hubiera condiciones adicionales.
- La cuantizacion agresiva (int8) puede degradar el WER; conviene validar en el dominio de uso antes de produccion.
- Requiere audio a 16 kHz; el preprocesado incorrecto afecta directamente a la calidad de la transcripcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-large-v3-turbo
- Repositorio original de Mobius Labs: https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper: https://github.com/systran/faster-whisper
- Fork de Mobius Labs de faster-whisper: https://github.com/mobiusml/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
