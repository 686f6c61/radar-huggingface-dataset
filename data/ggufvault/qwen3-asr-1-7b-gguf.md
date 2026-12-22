# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-ASR-1.7B, un modelo de la familia Qwen3 orientado al reconocimiento automatico del habla (ASR) y con arquitectura `Qwen3ASRForConditionalGeneration` (tipo `qwen3_asr`). La cuantizacion la realiza el usuario ggufvault mediante conversion estatica K-Quant con llama.cpp, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse en entornos locales como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base cuenta con aproximadamente 2,03 mil millones de parametros segun los metadatos del Hub (la model card indica 2,35B), lo que lo situa en la gama de modelos pequenos aptos para hardware de consumo. Su relevancia actual radica en que permite desplegar un modelo de audio-LLM (reconocimiento de voz integrado con un backbone de lenguaje) en maquinas con 2-3 GB de RAM/VRAM, sin depender de APIs en la nube.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio ocupa 7,2 GB e incluye las cuatro variantes de cuantizacion, con la Q4_K_M (1,51 GB) recomendada como opcion equilibrada por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (`qwen3_asr`), transformer multimodal con backbone de lenguaje y entrada de audio |
| Parametros totales | 2.031.739.904 (~2,03B segun metadatos del Hub; la model card indica 2,35B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3ASRForConditionalGeneration`, una variante de la familia Qwen3 disenada para tareas de reconocimiento automatico del habla. El modelo combina un backbone de lenguaje con tokens especiales de audio (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`) que se insertan en el prompt mediante la plantilla ChatML embebida en el GGUF. La plantilla Jinja2 incluida en el repositorio gestiona mensajes de sistema, contenido multimodal con audio y el prompt de generacion del asistente.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los documenta. La cuantizacion se realizo con llama.cpp usando un corpus de calibracion denominado `audio_speech_probes` (composicion: Speech Prosody + Codec Dialogue + Anchor), con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion), orientado a preservar puntuacion natural, etiquetas de emocion, pausas y cadencias de dialogo en modelos de audio y TTS. La configuracion de generacion del modelo base usa `temperature=1e-06`.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto mediante tokens especiales de audio en el prompt.
- Generacion de texto conversacional con plantilla ChatML.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la model card.
- Capacidad de procesamiento multimodal de audio integrada en el backbone de lenguaje.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede procesar audio en local insertando los tokens de audio en el prompt ChatML, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado y generacion de actas en tiempo casi real: al ejecutarse en hardware de consumo con cuantizaciones Q4_K_M o Q5_K_M, permite desplegar pipelines de transcripcion en portatiles o estaciones de trabajo sin GPU dedicada de gama alta.
- Asistentes de voz integrados en aplicaciones de escritorio: la compatibilidad con Ollama y LM Studio facilita integrar el modelo en aplicaciones locales que reciben audio del microfono y generan respuestas de texto.
- Procesamiento por lotes de archivos de audio en servidores modestos: la variante Q8_0 (2,17 GB) ofrece calidad cercana a BF16 con un consumo de memoria de ~2,8 GB, adecuada para transcripcion masiva en CPU o GPU de gama media.
- Sistemas de accesibilidad: transcripcion de contenido hablado a texto para personas con discapacidad auditiva, ejecutandose en dispositivos locales con la cuantizacion Q4_K_M (1,51 GB, ~2,1 GB de RAM/VRAM).
- Integracion en agentes conversacionales con tool calling: la plantilla ChatML con soporte de `<tool_call>` permite que el modelo, tras transcribir una instruccion hablada, invoque funciones o herramientas definidas por el desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y un corpus de calibracion, pero no incluye tablas numericas de MMLU, WER, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun la model card:
  - Q8_0: ~2,8 GB (fichero de 2,17 GB)
  - Q6_K: ~2,4 GB (fichero de 1,82 GB)
  - Q5_K_M: ~2,3 GB (fichero de 1,66 GB)
  - Q4_K_M: ~2,1 GB (fichero de 1,51 GB)
- GPU recomendadas: no disponibles de forma especifica; por el tamano del modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, asi como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU con 3-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-GGUF (este) | ~2,03B (2,35B segun model card) | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | Cuantizacion de Qwen/Qwen3-ASR-1.7B para ejecucion local |
| Qwen/Qwen3-ASR-1.7B (base) | ~2,03B | no disponible | safetensors (transformers) | apache-2.0 | Modelo original sin cuantizar; requiere transformers y mayor memoria |
| Whisper (variantes pequenas) | 39M-1,5B | 30 s de audio por ventana | multiples | MIT / Apache | Modelo ASR clasico; no es un audio-LLM con tool calling |
| Otros audio-LLM cuantizados en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas ASR puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card del repositorio cuantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base Qwen/Qwen3-ASR-1.7B por si anade condiciones adicionales.
- Caveats para produccion: la cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; para tareas criticas se recomienda Q8_0 o Q6_K. La model card no documenta metricas de calidad tras la cuantizacion, por lo que conviene validar con un conjunto propio antes de desplegar. El pipeline declarado en el Hub es `text-generation`, aunque las etiquetas incluyen `automatic-speech-recognition`; verificar la integracion real de audio en el runtime elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q5_K_M.gguf
