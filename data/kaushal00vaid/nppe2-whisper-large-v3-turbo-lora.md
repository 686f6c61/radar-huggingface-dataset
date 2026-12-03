# Kaushal00Vaid/nppe2-whisper-large-v3-turbo-lora

## Resumen

El modelo `Kaushal00Vaid/nppe2-whisper-large-v3-turbo-lora` es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3-turbo` de OpenAI, especializado en transcripcion literal (verbatim) de audio en hindi. Lo desarrolla el usuario Kaushal00Vaid y se distribuye con licencia MIT. El modelo parte de la arquitectura encoder-decoder transformer propia de Whisper, con aproximadamente 809 millones de parametros totales, y se ha adaptado mediante LoRA (Low-Rank Adaptation) cuyos adaptadores se han fusionado en los pesos finales guardados.

El problema que resuelve es la transcripcion literal en hindi: a diferencia de una transcripcion "limpia" que normaliza o corrige el habla, la transcripcion verbatim conserva repeticiones, muletillas y disfluencias tal como se pronuncian. Esto es relevante para tareas de anotacion linguistica, analisis de discurso, subtitulado fiel y evaluacion de calidad de audio. El modelo se presenta como participante en una competicion (referida como "NPPE2" en el nombre y la model card) y esta entrenado sobre pares de audio etiquetado y transcripcion verbatim proporcionados por dicha competicion.

La relevancia actual del modelo es acotada: se trata de un ajuste fino de nicho, con muy pocas descargas (37) y sin interacciones (0 likes) en el momento de la consulta, orientado a un idioma y una tarea concretos. No obstante, para quien necesite ASR verbatim en hindi sobre la base de Whisper turbo, ofrece una alternativa ligera (repo de 1,6 GB) y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptadores LoRA fusionados |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large-v3-turbo procesa ventanas de audio de 30 s por segmento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`: un transformer encoder-decoder con atencion por bloques, disenado para mapear espectrogramas de audio (ventanas de 30 segundos) a secuencias de tokens de texto. Whisper large-v3-turbo reduce el numero de capas del decoder respecto a large-v3 para ganar velocidad de inferencia a costa de una ligera perdida de precision, manteniendo el encoder de large-v3. El ajuste fino se realizo mediante LoRA sobre pares de audio hindi y transcripcion verbatim del conjunto de datos de la competicion, y los adaptadores resultantes se fusionaron en los pesos del modelo base para producir el checkpoint final en safetensors.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo ASR). Tampoco se especifican hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la duracion del entrenamiento. La unica informacion adicional remite a `model_meta.json`, donde el autor afirma registrar el WER sobre conjunto de validacion y los ajustes de inferencia; dicho fichero no se ha incluido en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en hindi con salida de transcripcion literal (verbatim), preservando disfluencias y repeticiones.
- Transcripcion de audio en ventanas de hasta 30 segundos por segmento, segun el diseno de Whisper.
- Generacion de transcripciones con puntuacion y mayusculas segun el estilo aprendido del dataset de ajuste.
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo ASR).
- No se documenta soporte de agentes ni razonamiento multi-paso (no aplica).
- Capacidad multilingue limitada al hindi (etiqueta `hi`); el modelo base soporta mas idiomas, pero el ajuste fino esta orientado a hindi.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Anotacion linguistica de corpus orales en hindi: el modelo permite transcribir entrevistas o grabaciones de campo conservando muletillas y repeticiones, lo que facilita el analisis del habla natural sin postprocesado manual.
- Subtitulado fiel de contenido audiovisual en hindi: util para documentales o entrevistas donde se requiere reflejar exactamente lo dicho, incluidos titubeos, en lugar de una version normalizada.
- Evaluacion de calidad de locucion y doblaje: al transcribir literalmente, permite comparar lo pronunciado con el guion y detectar desviaciones, repeticiones o errores del hablante.
- Investigacion en procesamiento del habla: sirve como linea base ajustada para experimentos de ASR verbatim en hindi, con licencia MIT que facilita su uso academico y su redistribucion.
- Generacion de datasets de texto a partir de audio: transcripcion masiva de grabaciones hindi para construir corpus de entrenamiento de otros modelos de lenguaje o de TTS.
- Prototipado rapido de aplicaciones de dictado en hindi: al ser un checkpoint ligero (1,6 GB) y de licencia permisiva, se puede desplegar en entornos con recursos limitados para validar productos de voz antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el WER sobre conjunto de validacion se registra en `model_meta.json`, pero dicho fichero no se ha proporcionado, por lo que no se dispone de cifras verificables de WER, MMLU, HumanEval, GSM8K ni de ninguna otra metrica.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16: en torno a 1,6-2 GB para los pesos (809 M de parametros), mas memoria para activaciones y buffers de audio; en la practica, unos 2-4 GB.
- En cuantizacion de 8 bits: aproximadamente 0,8-1 GB de pesos; en 4 bits, unos 0,4-0,5 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers (con `pipeline("automatic-speech-recognition")`), vLLM no aplica de forma estandar a Whisper, llama.cpp/Ollama requeririan conversion a GGUF no documentada; TGI no es la via habitual para Whisper. La opcion mas directa es la libreria `transformers` de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio. Whisper large-v3-turbo esta disenado para ser mas rapido que large-v3, pero no se aportan cifras concretas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaushal00Vaid/nppe2-whisper-large-v3-turbo-lora | 809 M | Ventanas de 30 s | Hindi | MIT | Hugging Face (37 descargas) |
| openai/whisper-large-v3-turbo | Aprox. 809 M | Ventanas de 30 s | Multilingue (99 idiomas) | MIT | Hugging Face (ampliamente usado) |
| openai/whisper-large-v3 | Aprox. 1.550 M | Ventanas de 30 s | Multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-small | Aprox. 244 M | Ventanas de 30 s | Multilingue | MIT | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks ni de otros ajustes verbatim en hindi en la informacion proporcionada. El modelo destaca frente al base por su especializacion en hindi verbatim, pero pierde la cobertura multilingue del original y no aporta cifras publicas de mejora en WER.

## Limitaciones y advertencias

- Sesgos conocidos: al estar ajustado sobre un dataset de competicion no documentado, puede heredar sesgos de dominio, acento, genero o registro presentes en dichos datos; no se han auditado.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto no presente en el audio, especialmente en segmentos con ruido, silencios o audio musical; el modo verbatim no elimina este riesgo.
- Limitaciones de contexto e idioma: orientado exclusivamente a hindi; el rendimiento en otros idiomas no esta garantizado y probablemente sea degradado respecto al modelo base. La ventana de audio es de 30 segundos por segmento, lo que exige segmentacion para audios largos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y redistribucion, con la obligacion habitual de conservar el aviso de copyright y la licencia. No se documentan restricciones adicionales.
- Caveats para produccion: no hay benchmarks publicos ni WER verificable; el fichero `model_meta.json` que el autor cita no esta incluido en la informacion disponible. El modelo tiene muy poca traccion (37 descargas, 0 likes) y no ha sido validado de forma independiente. No se documentan variantes cuantizadas ni pasos de conversion a GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaushal00Vaid/nppe2-whisper-large-v3-turbo-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
