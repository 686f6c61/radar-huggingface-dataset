# GetmanY1/wav2vec2-xlarge-48l-fi-471k-finetuned

## Resumen

wav2vec2-xlarge-48l-fi-471k-finetuned es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en voz de la Universidad Aalto (Aalto Speech). Se trata de un ajuste fino con CTC de un modelo wav2vec 2.0 X-Large preentrenado de forma autosupervisada sobre 471 000 horas de audio en finlandes, extraidas de archivos de radio y television, corpus parlamentarios y otros conjuntos de dominio publico.

El modelo emplea una arquitectura transformer de 48 capas con dimension de modelo 1280 y dimension feed-forward 5120, sumando 966 millones de parametros (962,5 millones segun los pesos safetensors publicados). Es el resultado de un pipeline de filtrado a gran escala descrito en el articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que parte de 2,1 millones de horas de audio bruto y aplica deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR.

Su relevancia reside en que demuestra que el preentrenamiento autosupervisado a gran escala con datos de emision reales mejora el WER en dominios dificiles (audio de television y radio) frente a baselines con el mismo numero de parametros, manteniendo una licencia Apache 2.0 que permite uso comercial. Esta pensado exclusivamente para finlandes y para la tarea de transcripcion de voz a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 X-Large: encoder transformer de 48 capas, dimension 1280, feed-forward 5120, con encoder convolucional de caracteristicas |
| Parametros totales | 962 540 962 (aprox. 966 M reportados en el paper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono; la ventana efectiva depende de la longitud de la senal) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 en configuracion X-Large: un encoder convolucional que convierte la forma de onda de 16 kHz en representaciones latentes, seguido de un encoder transformer de 48 capas con dimension de modelo 1280 y feed-forward de 5120. El preentrenamiento es autosupervisado (objetivo wav2vec 2.0 con enmascaramiento y cuantizacion contrastiva), realizado durante 400 000 actualizaciones con tasa de aprendizaje 1e-4 sobre 512 GPU, procesando aproximadamente un minuto de audio por GPU.

Los datos de preentrenamiento son 471 000 horas de habla finlandesa procedentes del Archivo de Radio y Television de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Las 2,1 millones de horas de audio bruto originales se filtraron mediante deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR con umbral tau = -0,10. El ajuste fino se realizo con CTC sobre 4600 horas transcritas (Parlamento finlandes y Lahjoita puhetta) durante 40 000 actualizaciones en 128 GPU, con el encoder convolucional congelado. La innovacion principal es el pipeline de filtrado de datos a escala y el analisis arquitectonico comparativo (transformer frente a Conformer y E-Branchformer) con parametros equiparables.

## Capacidades

- Transcripcion de voz a texto (ASR) en finlandes a partir de audio mono de 16 kHz.
- Salida a nivel de caracter mediante CTC (no genera puntuacion ni mayusculas de forma nativa salvo que el decodificador lo anada).
- Manejo de audio de emision real (radio y television) gracias al preentrenamiento sobre ese dominio.
- Funciona con el procesador `Wav2Vec2Processor` y el modelo `AutoModelForCTC` de la libreria transformers.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico.
- No es multilingue: solo finlandes.
- No dispone de modo thinking, vision ni audio de salida.

## Casos de uso

- Transcripcion de archivos audiovisuales de television y radio finlandeses: el preentrenamiento sobre el archivo KUVI y el filtrado por confianza de ASR hacen que el modelo rinda especialmente bien en audio de emision real (WER de 19,54 en el conjunto KAVI), un escenario donde los modelos genericos suelen degradarse.
- Subtitulado automatico de contenido en finlandes: integrado en un pipeline que segmenta el audio con VAD y aplica el modelo por fragmentos, permite generar subtitulos para plataformas de video con plazos ajustados.
- Transcripcion de sesiones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandes, por lo que es adecuado para digitalizar y buscar actas y debates (WER de 6,26 en FP'20).
- Investigacion en tecnologias del habla: sirve como baseline X-Large para comparar arquitecturas (Conformer, E-Branchformer) con el mismo numero de parametros en finlandes.
- Archivado y busqueda de fondos historicos de audio: la robustez en dominio de emision facilita la indexacion y recuperacion de material de archivo.
- Sistemas de dictado o asistencia por voz en finlandes: con un decodificador que anada puntuacion y un modelo de lenguaje externo, puede emplearse en aplicaciones de transcripcion de reuniones o notas de voz.
- Evaluacion de modelos de ASR en produccion: al ser Apache 2.0 y estar disponible en transformers, se puede desplegar como referencia interna para medir el WER de otros sistemas.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos X-Large ajustados, segun la Tabla III del paper. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de emision real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 48 capas (baseline previo, 158K horas) | 965,5 M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| Transformer, 48 capas (este modelo) | 965,5 M | 16,27 | 7,83 | 6,26 | 3,85 | 9,37 | 19,54 |
| Conformer, 48 capas | 964,7 M | 17,13 | 7,78 | 6,45 | 3,68 | 9,08 | 20,75 |
| E-Branchformer, 48 capas | 965,6 M | 16,74 | 7,63 | 6,38 | 4,45 | 9,13 | 19,96 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 962,5 M de parametros ocupan aproximadamente 3,9 GB; en fp16, unos 1,9 GB. Con activaciones y buffers de audio, un despliegue en fp16 cabe en torno a 3-4 GB de VRAM.
- GPU recomendadas: A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o incluso RTX 3060 de 12 GB para inferencia en fp16.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM en fp16; en fp32 conviene disponer de 8 GB.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; tambien puede exportarse a ONNX o ejecutarse con fairseq usando el checkpoint original. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no a CTC acustico).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional es el de un transformer de 48 capas sobre secuencias de audio de 16 kHz, por lo que el throughput depende del hardware y de la longitud de los fragmentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-xlarge-48l-fi-471k-finetuned (este) | 965,5 M | audio 16 kHz | 19,54 | Apache 2.0 | Hugging Face |
| wav2vec2-xlarge-48l-fi (baseline, 158K horas) | 965,5 M | audio 16 kHz | 22,42 | no disponible | Hugging Face |
| Conformer 48 capas (paper) | 964,7 M | audio 16 kHz | 20,75 | no disponible | checkpoint del paper |
| E-Branchformer 48 capas (paper) | 965,6 M | audio 16 kHz | 19,96 | no disponible | checkpoint del paper |

La comparativa se limita a los modelos del mismo paper, ya que no se dispone de datos de otros sistemas ASR en finlandes con parametros equiparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce finlandes; el uso con otros idiomas producira transcripciones incorrectas.
- No genera puntuacion, mayusculas ni formato: la salida CTC es una secuencia de caracteres que requiere postprocesado.
- Riesgo de alucinacion acustica: en audio con ruido, musica o silencios largos puede emitir texto espurio; conviene segmentar con VAD.
- Sesgos derivados del corpus: predominan el habla de emision (radio y television), el parlamento y Lahjoita puhetta, por lo que puede rendir peor en acentos regionales, habla infantil o jerga no representada.
- El WER en Lahjoita puhetta (16,27 %) y KAVI (19,54 %) sigue siendo alto para aplicaciones de transcripcion literal sin revision.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se documentan garantias ni soporte del autor.
- No hay cuantizaciones oficiales publicadas ni integracion con motores de inferencia de LLM; el despliegue requiere transformers o fairseq.
- El modelo base de preentrenamiento (wav2vec2-xlarge-48l-fi-471k) debe citarse correctamente en trabajos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-48l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-xlarge-48l-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
