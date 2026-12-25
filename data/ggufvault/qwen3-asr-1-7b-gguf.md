# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-ASR-1.7B, un modelo multimodal orientado al reconocimiento automatico del habla (ASR) publicado por el equipo Qwen. Esta reproduccion concreta la mantiene el usuario ggufvault, que ha convertido los pesos originales con llama.cpp a cuatro niveles de cuantizacion estatica (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Qwen3ASRForConditionalGeneration, con aproximadamente 2.031.739.904 parametros segun los metadatos del Hub (la model card indica 2,35B), y acepta entradas de audio mediante marcadores especiales de audio en la plantilla ChatML. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales relevantes, lo que lo convierte en una opcion atractiva para transcripcion on-premise.

La relevancia de esta ficha radica en que ofrece una via practica de ejecucion local de un modelo ASR de tamano contenido (1,5-2,2 GB por fichero segun cuantizacion), con requisitos de memoria de entre 2,1 y 2,8 GB de RAM/VRAM, lo que lo hace viable en GPUs de consumo e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (qwen3_asr), transformer multimodal con entrada de audio |
| Parametros totales | 2.031.739.904 (metadatos del Hub); la model card indica 2,35B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos generados con llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (los pesos originales estan en safetensors, segun el modelo base) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3-ASR-1.7B, se clasifica como `Qwen3ASRForConditionalGeneration`, una arquitectura multimodal que combina un backbone tipo transformer con un modulo de procesamiento de audio. La plantilla de chat Jinja2 embebida en el GGUF inserta los tokens especiales `<|audio_start|>`, `<|audio_pad|>` y `<|audio_end|>` cuando el mensaje contiene un campo de audio, lo que confirma que el modelo consume representaciones acusticas y genera texto como salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF, DPO o similar en la documentacion proporcionada. La model card de la cuantizacion si detalla el proceso de calibracion empleado por ggufvault: un corpus denominado `audio_speech_probes` (Audio-LLM & Neural TTS Prosody Corpus) con composicion "Speech Prosody + Codec Dialogue + Anchor", calibrado con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, segun la etiqueta `automatic-speech-recognition`.
- Generacion de texto conversacional con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling mediante el formato `<tools>` y `<tool_call>` documentado en la model card.
- Procesamiento de entradas de audio a traves de los marcadores `<|audio_start|>`, `<|audio_pad|>` y `<|audio_end|>`.
- Compatibilidad con plantillas Jinja (`--jinja` en llama.cpp).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Transcripcion local de reuniones y llamadas: al ser un modelo ASR de ~2B en GGUF, puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada, procesando audio grabado y devolviendo texto con la plantilla ChatML.
- Subtitulado y actas automaticas on-premise: desplegado con Ollama o llama.cpp, permite procesar lotes de audio sin enviar datos a servicios en la nube, algo relevante en sectores con requisitos de privacidad.
- Asistentes de voz integrados en aplicaciones de escritorio: el modelo cabe en 2-3 GB de memoria (Q4_K_M ocupa 1,51 GB), por lo que puede integrarse en apps como LM Studio, Jan o Open WebUI para dictado y comandos por voz.
- Pipelines de transcripcion en servidores modestos: la compatibilidad con llama.cpp y la licencia Apache 2.0 permiten incluirlo en contenedores o servicios internos sin coste de licencia.
- Prototipado de sistemas conversacionales multimodales: la plantilla ChatML con soporte de audio y tool calling permite construir agentes que reciban voz y ejecuten funciones (por ejemplo, consultar bases de datos internas) en un entorno local.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles publicados (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permiten medir la degradacion de calidad ASR segun la cuantizacion en una misma infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio proporciona datos de calibracion y tamanos de fichero, pero no tablas de MMLU, WER ni otros indicadores.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card: Q8_0 requiere ~2,8 GB; Q6_K ~2,4 GB; Q5_K_M ~2,3 GB; Q4_K_M ~2,1 GB.
- GPU recomendadas: no disponibles de forma especifica; por tamano, cualquier GPU de consumo con 4 GB o mas de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB, RTX 4090) puede ejecutar la cuantizacion Q4_K_M o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU por su tamano reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 7,2 GB; cada fichero individual oscila entre 1,51 GB (Q4_K_M) y 2,17 GB (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-ASR-1.7B-GGUF | ~2,03B (metadatos) | no disponible | Si | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-ASR-1.7B | no disponible (mismo modelo base) | no disponible | Si | Apache 2.0 | Safetensors en Hugging Face |
| Whisper large-v3 (referencia) | no disponible en la informacion | no disponible | Si | MIT | no disponible |
| Otros modelos ASR en GGUF | no disponible | no disponible | Si | variable | no disponible |

La unica comparativa fiable con datos disponibles es frente al modelo base Qwen/Qwen3-ASR-1.7B, del que esta cuantizacion deriva. Para alternativas como Whisper u otros modelos ASR no se proporcionan datos suficientes en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas en esta ficha sobre transcripciones erroneas o inventadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio.
- La cuantizacion introduce perdida de precision; Q4_K_M y Q5_K_M pueden degradar la calidad ASR respecto a Q8_0, aunque no se ofrecen metricas concretas de ello.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3-ASR-1.7B por si tuviera condiciones adicionales.
- La model card menciona `temperature=1e-06` como valor por defecto de `generation_config.json`; valores mas altos pueden aumentar la variabilidad de las transcripciones.
- El pipeline declarado en el Hub es `text-generation`, mientras que las etiquetas incluyen `automatic-speech-recognition`; conviene verificar la configuracion del runtime para tareas de audio.
- El repositorio tiene 0 likes y 1.523 descargas en el momento de la consulta; no cuenta con validacion de la comunidad ni evaluaciones independientes publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/blob/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/blob/main/Qwen3-ASR-1.7B-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/blob/main/Qwen3-ASR-1.7B-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/blob/main/Qwen3-ASR-1.7B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
