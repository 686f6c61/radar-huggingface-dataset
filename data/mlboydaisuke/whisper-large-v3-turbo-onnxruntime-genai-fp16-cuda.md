# mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp16-cuda

## Resumen

Whisper large-v3-turbo es el modelo de reconocimiento automatico del habla (ASR) de OpenAI, una version destilada de Whisper large-v3 en la que el decodificador se reduce de 32 a 4 capas, manteniendo el codificador intacto. Este repositorio concreto, publicado por el usuario mlboydaisuke, no es un modelo nuevo sino una exportacion del checkpoint oficial a formato ONNX Runtime GenAI en precision fp16 y con el execution provider de CUDA, pensada para ejecutarse en Windows sobre GPU NVIDIA.

El problema que resuelve es practico: el modelo original de OpenAI se distribuye en formato PyTorch y requiere transformers para la inferencia, mientras que esta exportacion permite cargarlo con la libreria onnxruntime-genai en un unico proceso, con un grafo encoder/decoder precompilado y sin dependencia del stack de PyTorch. El autor documenta una correccion necesaria en el builder de ONNX Runtime GenAI 0.19.0, porque el exportador original falla al generar el cross-attention K/V cache para arquitecturas con distinto numero de capas en encoder y decoder.

La relevancia es acotada pero clara: para despliegues de ASR en Windows con GPU consumer, esta exportacion ofrece una alternativa ligera (1,8 GB de repo) con latencia medida de 81 ms hasta el primer token y un RTF de 0,0123 sobre una RTX 5080 Laptop, con una degradacion de WER practicamente nula frente al modelo fp32 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX Runtime GenAI |
| Parametros totales | no disponible (el checkpoint base whisper-large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; max_length de decodificacion configurado a 448 tokens) |
| Tipos de cuantizacion | fp16 (pesos en media precision, sin cuantizacion de enteros) |
| Idiomas soportados | no disponibles en la model card; el modelo base Whisper large-v3-turbo es multilingue (el ejemplo usa ingles y los benchmarks cubren en, zh y ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, genai_config.json, tokenizer y procesador de audio) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un encoder Transformer que procesa espectrogramas Mel de audio y un decoder autorregresivo reducido a 4 capas (frente a las 32 del large-v3 original), lo que rebaja el coste de decodificacion manteniendo el codificador de 32 capas. La exportacion a ONNX Runtime GenAI genera dos grafos separados, encoder y decoder, con pesos en fp16 y un `genai_config.json` que fija el execution provider CUDA.

No se aportan datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF) en la informacion disponible; esa informacion corresponde a la model card oficial de OpenAI, no a este repositorio. La innovacion tecnica destacable de esta publicacion es la correccion del builder: ONNX Runtime GenAI 0.19.0 generaba un par K/V de cross-attention por capa del encoder en lugar de por capa del decoder, lo que provocaba un `IndexError: index 4 is out of range` al exportar Whisper turbo (32 capas de encoder, 4 de decoder). El autor aplica `patch_genai_whisper.py` para alinear ambos bucles y propone el arreglo en el PR microsoft/onnxruntime-genai#2940, abierto y sin fusionar a fecha de la publicacion.

## Capacidades

- Transcripcion de audio a texto (ASR) en multiples idiomas, con el idioma indicado explicitamente en el prompt mediante el token de idioma.
- Transcripcion sin marcas de tiempo (`<|notimestamps|>`) o con marcas de tiempo, segun el prompt.
- Traduccion de audio a texto en ingles mediante la tarea `translate` de Whisper (capacidad heredada del modelo base; no verificada en esta exportacion).
- Procesamiento de audio mediante el procesador multimodal integrado de onnxruntime-genai (`og.Audios.open`).
- Decodificacion greedy con `max_length` configurable y `batch_size` configurable.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision ni audio-vision; solo entrada de audio y salida de texto.
- Capacidad multilingue heredada del checkpoint base, aunque la model card no enumera los idiomas soportados.

## Casos de uso

- Transcripcion de reuniones en Windows: cargar el modelo con onnxruntime-genai en una estacion de trabajo con GPU NVIDIA y procesar clips de hasta 30 s de forma secuencial, aprovechando el RTF de 0,0123 medido para transcribir audio mucho mas rapido que en tiempo real.
- Subtitulado por lotes de contenido audiovisual: el decoder de 4 capas reduce el coste por token, lo que permite procesar grandes volumenes de clips con `batch_size` mayor que uno y generar subtitulos en el idioma detectado.
- Dictado y notas de voz en aplicaciones de escritorio: la exportacion fp16 cabe en 1,8 GB de repositorio y se integra en un proceso Python sin PyTorch, lo que simplifica el empaquetado de una app nativa de Windows.
- Preprocesado de pipelines de datos de voz: transcribir corpus de audio (entrevistas, llamadas, podcasts) para alimentar indices de busqueda o sistemas de analitica, usando el execution provider CUDA para acelerar el proceso.
- Prototipado de asistentes de voz: el modelo se puede encadenar con un LLM y un motor de sintesis para construir un asistente conversacional local, con la transcripcion como primer eslabon.
- Evaluacion comparativa de backends de inferencia: sirve como referencia para medir el rendimiento de ONNX Runtime GenAI frente a transformers o faster-whisper en el mismo hardware, dado que el autor publica el runner y los resultados en windows-audio-zoo.
- Despliegue en entornos con GPU consumer: al estar pensado para Windows y CUDA, encaja en estaciones con RTX 40/50 o portatiles gaming, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 150 clips de test de FLEURS (50 de en_us, 50 de cmn_hans_cn y 50 de ja_jp, 1806 s en total), decodificacion greedy, idioma indicado en el prompt, tras un clip de calentamiento no cronometrado. RTF = tiempo de transcripcion / tiempo de audio; primer token = desde la apertura del clip hasta el primer token decodificado, incluido el encoder.

| Dispositivo | Execution provider | WER en | CER zh | CER ja | RTF | Primer token |
|---|---|---|---|---|---|---|
| RTX 5080 Laptop | CUDA | 5,22 % | 9,16 % | 3,79 % | 0,0123 | 81 ms |

Referencia del mismo autor: transformers fp32 en CPU del mismo equipo, 5,13 % / 9,11 % / 3,83 %. 148 de las 150 respuestas coinciden con las de la exportacion fp32 en CPU. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos fp16 y un repositorio de 1,8 GB, la inferencia cabe holgadamente en GPUs con 8 GB o mas, aunque el autor no publica una cifra de consumo.
- GPU recomendadas: NVIDIA con soporte CUDA 13 y cuDNN 9; el autor verifica una RTX 5080 Laptop. Cualquier GPU NVIDIA moderna (RTX 30/40/50, A100, H100) deberia funcionar con el execution provider CUDA.
- Cabe en GPU consumer: si, el autor lo ejecuta en una GPU de portatil.
- Opciones de despliegue: onnxruntime-genai-cuda 0.19.0 con onnxruntime-gpu 1.31.1, wheels de nvidia-cuda-runtime 13.5.37 y nvidia-cudnn-cu13 9.28.1.4, Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token a 81 ms de media y RTF de 0,0123 en la RTX 5080 Laptop; equivale a transcribir unas 81 veces mas rapido que tiempo real en ese equipo.
- Nota de despliegue en Windows: es necesario anadir al PATH los directorios de DLLs de `site-packages\nvidia\...\bin`, porque los wheels de CUDA y cuDNN no los registran automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este repo (whisper-large-v3-turbo ONNX fp16 CUDA) | no disponible | 30 s por clip | multilingue (heredado) | MIT | ONNX Runtime GenAI | Optimizado para Windows + CUDA; WER 5,22 % en FLEURS en |
| openai/whisper-large-v3-turbo | no disponible | 30 s por clip | multilingue | MIT | safetensors (PyTorch) | Checkpoint original; requiere transformers |
| whisper-large-v3-turbo-onnxruntime-genai-fp32 (mismo autor) | no disponible | 30 s por clip | multilingue | MIT | ONNX Runtime GenAI | Version fp32 para CPU; referencia de calidad (5,13 % WER en) |
| faster-whisper (CTranslate2) | no disponible | 30 s por clip | multilingue | MIT | CTranslate2 | Alternativa comun para inferencia acelerada; sin datos comparativos en esta informacion |

No se dispone de datos de rendimiento de las alternativas en el mismo hardware, salvo la referencia fp32 en CPU del propio autor.

## Limitaciones y advertencias

- Es una exportacion, no un modelo nuevo: la calidad depende integramente del checkpoint openai/whisper-large-v3-turbo y de la fidelidad del export a ONNX.
- La metadata del Hub marca `base_model_relation: quantized`, pero los pesos son fp16 sin cuantizacion de enteros; el autor lo aclara en la model card y conviene no interpretarlo como un modelo cuantizado.
- El builder oficial de ONNX Runtime GenAI 0.19.0 falla al exportar Whisper turbo sin el parche; el PR con el arreglo (microsoft/onnxruntime-genai#2940) seguia abierto y sin fusionar a fecha de publicacion.
- La exportacion esta pensada y verificada solo para Windows con CUDA; no se documenta soporte para Linux, macOS ni otros execution providers.
- Ventana de audio de 30 s por clip (propia de Whisper); los audios mas largos requieren segmentacion externa.
- El idioma debe indicarse en el prompt; no se documenta deteccion automatica de idioma en esta exportacion.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comun a toda la familia Whisper; no se han publicado evaluaciones especificas de este efecto.
- Sesgos linguisticos y de acento heredados del dataset de entrenamiento original de OpenAI; no evaluados en esta publicacion.
- Licencia MIT, por lo que el uso comercial esta permitido; conviene revisar igualmente las condiciones del checkpoint base de OpenAI.
- Fiabilidad del repositorio: 71 descargas y 0 likes en el momento de la consulta, mantenido por un autor individual; para produccion conviene validar el export con datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp16-cuda
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Exportacion fp32 para CPU del mismo autor: https://huggingface.co/mlboydaisuke/whisper-large-v3-turbo-onnxruntime-genai-fp32
- Runner, resultados y scripts de evaluacion: https://github.com/john-rocky/windows-audio-zoo
- Parche del builder: https://github.com/john-rocky/windows-audio-zoo/blob/main/pc/patch_genai_whisper.py
- Pull request con el arreglo del builder: https://github.com/microsoft/onnxruntime-genai/pull/2940
