# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-ASR-1.7B de Qwen, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un modelo de reconocimiento automatico del habla (ASR) con arquitectura `Qwen3ASRForConditionalGeneration` (etiqueta `qwen3_asr`) y plantilla de chat ChatML, lo que permite integrar entrada de audio mediante tokens especiales `<|audio_start|><|audio_pad|><|audio_end|>`.

El repositorio ofrece cuatro cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, con tamanos de archivo entre 1,51 GB y 2,17 GB. Esto permite desplegar un modelo de audio de ~2,35 B de parametros en equipos de consumo con 2-3 GB de RAM o VRAM, un umbral muy bajo para tareas de transcripcion y dialogo con audio.

Su relevancia actual radica en que facilita la inferencia local de un modelo ASR conversacional bajo licencia Apache 2.0, sin depender de APIs en la nube, y con soporte de plantilla Jinja2 y tool calling en el formato de chat. Los metadatos del Hub indican 2.031.739.904 parametros de pesos completos, mientras que la model card declara 2,35 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (`qwen3_asr`), transformer con entrada de audio |
| Parametros totales | 2,35 B segun model card; 2.031.739.904 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3ASRForConditionalGeneration`, un transformer condicional disenado para reconocimiento automatico del habla que recibe audio codificado como tokens especiales (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`) dentro de la plantilla ChatML. La plantilla Jinja2 embebida en el GGUF recoge el contenido de audio de los mensajes y lo inserta en el turno de usuario, lo que confirma que el modelo procesa audio ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo mediante conversion K-Quant estatica con llama.cpp, calibrada con el corpus `audio_speech_probes` (Audio-LLM & Neural TTS Prosody Corpus), compuesto por "Speech Prosody + Codec Dialogue + Anchor", con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). El proposito declarado de esta calibracion es ajustar el backbone LLM de TTS y audio-LLM con puntuacion natural del habla, etiquetas de emocion, pausas y cadencias de dialogo.

## Capacidades

- Reconocimiento automatico del habla (ASR) y generacion de texto condicionada por audio.
- Conversacion multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON en el prompt.
- Procesamiento de entrada de audio insertada como tokens especiales en el turno de usuario.
- Generacion de texto con temperatura por defecto de 1e-06 segun `generation_config.json`.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede procesar audio insertado como tokens `<|audio_pad|>` y devolver texto en un entorno sin conexion, gracias a que las cuantizaciones Q4_K_M y Q5_K_M caben en menos de 2,5 GB de memoria.
- Subtitulado y transcripcion de contenido multimedia: integrable en pipelines de procesamiento por lotes con llama.cpp u Ollama para generar transcripciones de archivos de audio de forma reproducible y con coste marginal nulo.
- Asistentes de voz conversacionales: la plantilla ChatML con soporte de system prompt y turnos de usuario permite construir dialogos con contexto de audio y respuestas de texto en aplicaciones de escritorio.
- Dictado y accesibilidad: ejecutable en portatiles con GPU integrada o CPU mediante Q4_K_M (1,51 GB), util para herramientas de dictado en tiempo real sin envio de datos a terceros.
- Agentes con tool calling sobre audio: el formato `<tool_call>` permite que el modelo, tras transcribir una orden hablada, invoque funciones como crear recordatorios, buscar informacion o controlar dispositivos.
- Prototipado de investigacion en ASR: las cuatro cuantizaciones permiten comparar calidad frente a coste computacional en una misma maquina, con Q8_0 como referencia casi indistinguible de BF16.
- Despliegue en LM Studio u Open WebUI: el GGUF con plantilla Jinja2 embebida (`--jinja` ready) permite cargar el modelo directamente en interfaces de chat locales con entrada de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results`, pero no incluye tablas con metricas (WER, MMLU, HumanEval u otras) ni comparaciones numericas.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion segun la model card: Q8_0 ~2,8 GB, Q6_K ~2,4 GB, Q5_K_M ~2,3 GB, Q4_K_M ~2,1 GB.
- Tamano de archivo: Q8_0 2,17 GB, Q6_K 1,82 GB, Q5_K_M 1,66 GB, Q4_K_M 1,51 GB.
- Cabe en GPU de consumo: cualquier GPU con 3 GB o mas de VRAM (por ejemplo, GTX 1060 6 GB, RTX 3050, RTX 4060) puede ejecutar Q4_K_M o Q5_K_M; Q8_0 requiere al menos 3 GB libres.
- GPU recomendadas para mayor throughput: A100, H100 o RTX 4090, aunque el modelo es pequeno y no las aprovecha plenamente; el cuello de botella sera el procesamiento de audio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio usa la libreria transformers como metadato, pero los pesos son GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-GGUF (este) | ~2,03-2,35 B | no disponible | GGUF (Q8_0 a Q4_K_M) | Apache 2.0 | Hugging Face, 1696 descargas |
| Qwen/Qwen3-ASR-1.7B (base) | ~2,03-2,35 B | no disponible | Safetensors (presumible) | Apache 2.0 | Hugging Face |
| Whisper large-v3 | ~1,55 B | no disponible | Safetensors, GGUF (via terceros) | MIT (segun fuentes publicas) | Hugging Face, ecosistema amplio |
| Otros ASR GGUF de ~1-2 B | no disponible | no disponible | GGUF | variable | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks publicados en la informacion proporcionada que permitan comparar calidad de transcripcion entre estas alternativas.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en distintos idiomas o acentos.
- Riesgo de alucinacion en transcripciones con audio ruidoso o de baja calidad: no hay datos publicados de WER que permitan acotarlo.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones o audios largos.
- La calibracion de las cuantizaciones se realizo con un corpus especifico de prosodia y dialogo (`audio_speech_probes`); el impacto en otras tareas de ASR no esta medido.
- El pipeline declarado en el Hub es `text-generation`, aunque el modelo base es de ASR; algunas herramientas pueden clasificarlo incorrectamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-ASR-1.7B.
- El repositorio tiene 0 likes y 1696 descargas; es una cuantizacion de terceros, no oficial de Qwen, por lo que la calidad de la conversion depende de ggufvault.
- El modelo declara 2,35 B de parametros en la model card frente a 2.031.739.904 en los metadatos del Hub; esta discrepancia debe tenerse en cuenta al estimar memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
