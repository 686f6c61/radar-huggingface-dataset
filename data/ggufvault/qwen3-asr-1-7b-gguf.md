# ggufvault/Qwen3-ASR-1.7B-GGUF

## Resumen
`ggufvault/Qwen3-ASR-1.7B-GGUF` es la conversion a cuantizacion estatica K-Quant (GGUF) del modelo `Qwen/Qwen3-ASR-1.7B`, publicada por el usuario ggufvault el 14 de diciembre de 2026. El artefacto esta pensado para ejecutar el modelo base en entornos locales mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin depender de una GPU de datacenter ni de APIs externas. La arquitectura declarada es `Qwen3ASRForConditionalGeneration` (etiqueta `qwen3_asr`), con aproximadamente 2.031 millones de parametros almacenados en pesos, aunque la model card del cuantizador anuncia 2,35B.

El modelo base pertenece a la familia Qwen3-ASR de Alibaba (1.7B de parametros nominales) y esta orientado a reconocimiento automatico del habla y a tareas audio-LLM, si bien la libreria predominante en el repositorio es transformers con pipeline `text-generation`. El repositorio incluye cuatro variantes de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamanos de entre 1,51 GB y 2,17 GB, y una plantilla de chat ChatML adaptada con tokens de audio (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`).

Su relevancia ahora reside en que permite desplegar un modelo de la familia Qwen3-ASR en hardware de consumo con requisitos de memoria del orden de 2,1-2,8 GB, con licencia Apache 2.0 y compatibilidad con los principales runtimes locales de GGUF. A fecha de la consulta acumula 1.599 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (`qwen3_asr`), transformer con soporte de entrada de audio |
| Parametros totales | 2.031.739.904 segun metadatos del Hub (la model card declara 2,35B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico, generados con llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio original en transformers) |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Plantilla de chat | ChatML con soporte de bloque de audio y de tool calling |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 1.599 / 0 |
| Fecha de creacion | 2026-12-14 |

Ficheros disponibles y requisitos declarados por el autor:

| Cuantizacion | Fichero | Tamano | RAM/VRAM minima |
|---|---|---:|---:|
| Q8_0 | `Qwen3-ASR-1.7B-Q8_0.gguf` | 2,17 GB | ~2,8 GB |
| Q6_K | `Qwen3-ASR-1.7B-Q6_K.gguf` | 1,82 GB | ~2,4 GB |
| Q5_K_M | `Qwen3-ASR-1.7B-Q5_K_M.gguf` | 1,66 GB | ~2,3 GB |
| Q4_K_M | `Qwen3-ASR-1.7B-Q4_K_M.gguf` | 1,51 GB | ~2,1 GB |

## Arquitectura y entrenamiento
El modelo base se presenta como `Qwen3ASRForConditionalGeneration`, una variante de la familia Qwen3 adaptada a identificar y transcribir/entender audio con un backbone transformer autoregresivo de 1,7B de parametros nominales. La plantilla Jinja2 incrustada en el GGUF confirma que la entrada combina texto de sistema, tokens de audio (`<|audio_start|><|audio_pad|><|audio_end|>`) y una secuencia de generacion en el turno del asistente, por lo que el modelo funciona como un audio-LLM condicionado al audio, no como un transformer de solo texto puro.

No se dispone de informacion sobre el corpus de entrenamiento del modelo original (numero de tokens, composicion del dataset, si se aplico RLHF/DPO o alguna tecnica de decodificacion especulativa) porque la model card proporcionada corresponde al cuantizador y no al autor original. En cuanto al proceso de cuantizacion, el autor declara conversion K-Quant estatica con llama.cpp usando el corpus de calibracion `audio_speech_probes` (composicion: Speech Prosody + Codec Dialogue + Anchor), disenado para calibrar LLM con backbone de audio y TTS, con `--chunks 40 --chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. La configuracion de generacion de origen fija `temperature=1e-06`.

## Capacidades
- Reconocimiento automatico del habla (ASR): transcripcion de audio condicionada a continuum de tokens de audio inyectados en el prompt, segun la plantilla ChatML equipada con `<|audio_start|>`, `<|audio_pad|>` y `<|audio_end|>`.
- Conversacion multi-turno con formato ChatML y bloque de sistema opcional, con endpoints compatibles declarados en los tags (`endpoints_compatible`, `conversational`).
- Tool calling / function calling: la model card documenta un formato explicito con bloque `<tools>` en el sistema y respuesta `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Generacion de texto covariada con el backbone de audio-LLM (el pipeline declarado es `text-generation`).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI gracias a la plantilla jinja con flag `--jinja`.
- Cadenas de razonamiento de varios pasos y agentes: no hay documentacion especifica en la informacion disponible; el proyecto original Qwen3-ASR no incluye en esta ficha evidencia de agentes autonomos.
- Modo thinking, vision o audio bidireccional generativo: no disponible en la informacion proporcionada.

## Casos de uso
- Transcripcion local de reuniones y notas de voz: el GGUF Q4_K_M (1,51 GB) puede cargarse en un portatil con 8 GB de RAM y transcribir audio sin enviar datos a la nube; la licencia Apache 2.0 permite uso corporativo interno.
- Subtitulado y actas en tiempo casi real en un equipo de desarrollo: el modelo se integra via llama.cpp con la plantilla ChatML y un preprocesador que inyecta los tokens `<|audio_start|><|audio_pad|><|audio_end|>` a partir de la salida del codificador de audio.
- Asistentes de voz embebidos en Raspberry Pi o mini-PCs: las cuatro cuantizaciones caben en 2,1-2,8 GB de memoria, y el runtime llama.cpp funciona en CPU ARM/x86 sin GPU dedicada.
- Pipelines de atencion al cliente con function calling: la plantilla de tool calling documentada permite construir un asistente conversacional que decide cuando invocar APIs (consultas de pedidos, cambios de direccion) en funcion de lo dictado por el usuario.
- Etiquetado y anotacion de prosodia para investigacion en TTS: el corpus de calibracion y la salida textual permiten enriquecer datasets de habla con puntuacion, pausas y etiquetas de emocion.
- Servicio de transcripcion propia autoalojado en un servidor con una RTX 3060 o superior: con Q8_0 (2,17 GB) se obtiene la mejor fidelidad de cuantizacion posible y se pueden servir varias peticiones concurrentes con llama.cpp server u Ollama.
- Prototipado en LM Studio o Jan para evaluacion por parte de equipos de investigacion: el fichero GGUF y la plantilla jinja permiten cargar el modelo con un click para comparar cuantizaciones Q4_K_M frente a Q8_0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio etiqueta el modelo con `eval-results`, pero la model card no incluye tabla numerica de MMLU, WER u otras metricas. Tampoco se informa de latencia ni de throughput.

## Requisitos de hardware
- VRAM/RAM minima declarada por el autor: ~2,1 GB (Q4_K_M), ~2,3 GB (Q5_K_M), ~2,4 GB (Q6_K) y ~2,8 GB (Q8_0), cifras que incluyen overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) permite mantener el modelo en VRAM; una RTX 3060 6 GB o superior es comoda para servir con llama.cpp server u Ollama.
- GPU de datacenter (A100, H100, L40S) no son necesarias; sobran para esta carga y el rendimiento estara limitado por el paradigma secuencial de decodificacion, no por memoria.
- Cabe en cualquier consumer GPU moderna; incluso en modo CPU puro funciona con 4 GB de RAM libre en un portatil o mini-PC.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los endpoints compatibles estan declarados explicitamente en los tags. Tambien puede convertirse a otros formatos desde el modelo base `Qwen/Qwen3-ASR-1.7B` en transformers.
- Latencia y throughput: no disponible. Con un modelo de 1,7B en cuantizacion Q4_K_M y una RTX 4060 serian esperables decenas de tokens por segundo en generacion, pero el dato no aparece publicado en la model card y no debe tomarse como measurement oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3-ASR-1.7B-GGUF | 2,03B en GGUF (2,35B declarados) | No disponible | Apache 2.0 | Hugging Face, GGUF listo para llama.cpp/Ollama |
| Qwen/Qwen3-ASR-1.7B (modelo base original) | 1,7B | No disponible | Apache 2.0 | Hugging Face, formato transformers |
| Otros GGUF de la familia Qwen3-ASR | No disponible | No disponible | No disponible | Depende del cuantizador |

No se han encontrado en la informacion disponible otros modelos comparables con datos de benchmarks para establecer una comparativa cuantitativa. Cualquier comparacion de calidad entre este GGUF y el modelo base original seria especulativa, ya que los unicos datos publicados son los tamanos de fichero y las notas cualitativas del autor.

## Limitaciones y advertencias
- La model card del cuantizador declara 2,35B de parametros, mientras que los metadatos del Hub reportan 2.031.739.904 parametros: el desajuste no se explica en la documentacion y conviene verificarlo con el config del modelo base.
- El tamano declarado del repo (7,2 GB) supera la suma de los cuatro GGUF enumerados (~7,16 GB en el total agregado pero no son simultaneamente necesarios), lo que sugiere ficheros adicionales no documentados en el README.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni benchmarks publicados; no se puede garantizar rendimiento multilingue ni calidad de transcripcion sin evaluacion propia.
- El pipeline declarado es `text-generation`, pero el modelo esta disenado para consumir audio: usarlo como LLM de texto puro sin la entrada de audio correspondiente no respeta su proposito y puede degradar la calidad.
- La calibracion del cuantizador se hizo sobre un corpus especifico de prosodia y dialogo (`audio_speech_probes`), lo que puede sesgar sutilmente la retencion de calidad en dominios muy distintos.
- La licencia Apache 2.0 permite uso comercial y modificacion, siempre que se mantengan los avisos de copyright y la atribucion;
- Riesgo de alucinacion en transcripciones de audio con ruido, solapamiento de hablantes o acentos poco representados: no hay evaluaciones WER publicadas para cuantificar este comportamiento.
- El prompt formato ChatML requiere pasar tokens de audio (`<|audio_start|><|audio_pad|><|audio_end|>`) via jinja o un wrapper propio; el runtime debe soportar la plantilla incrustada, lo que en llama.cpp obliga a usar `--jinja`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Ficheros GGUF directos:
  - Q8_0: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
  - Q6_K: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q6_K.gguf
  - Q5_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q5_K_M.gguf
  - Q4_K_M: https://huggingface.co/ggufvault/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q4_K_M.gguf
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos especificos del repositorio en la informacion disponible.
