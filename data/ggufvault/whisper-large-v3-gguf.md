# ggufvault/whisper-large-v3-GGUF

## Resumen

whisper-large-v3-GGUF es la version cuantizada en formato GGUF de openai/whisper-large-v3, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de 1.54B de parametros. Lo publica el usuario ggufvault, que genera los binarios con la herramienta de whisper.cpp y llama.cpp a partir de los pesos originales, con el objetivo de facilitar su despliegue local en entornos sin GPU de gama alta.

El modelo resuelve la transcripcion de audio a texto en ocho idiomas (ingles, chino, aleman, espanol, ruso, coreano, frances y japones) con una arquitectura WhisperForConditionalGeneration (encoder-decoder transformer con espectrograma log-Mel como entrada). Su relevancia actual radica en que ofrece tres niveles de cuantizacion (q8_0, q5_0 y q4_0) que reducen el peso de 1.66 GB a 0.89 GB, permitiendo ejecutar un modelo ASR de calidad cercana a BF16 en CPU, portatiles modestos o GPUs de consumo con poca VRAM.

El repositorio ocupa 3.6 GB e incluye los ficheros binarios listos para whisper-cli, Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (encoder-decoder transformer) |
| Parametros totales | 1.54B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | q8_0, q5_0, q4_0 (GGML estatico) |
| Idiomas soportados | en, zh, de, es, ru, ko, fr, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF / binario GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de Whisper: el encoder procesa espectrogramas log-Mel de audio de 30 segundos y el decoder genera los tokens de transcripcion de forma autorregresiva. Los pesos originales de openai/whisper-large-v3 se han convertido a formato GGML y cuantizado a precision de 8, 5 y 4 bits con las herramientas de whisper.cpp y llama.cpp. No se ha realizado ningun ajuste fino sobre el modelo base.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; remite al model card de openai/whisper-large-v3 para esos datos. La innovacion tecnica de esta publicacion es la cuantizacion estatica: q8_0 pesa 1.66 GB con calidad casi indistinguible de BF16, q5_0 baja a 1.08 GB y q4_0 a 0.89 GB, con requisitos minimos de RAM/VRAM de ~2.3 GB, ~1.7 GB y ~1.5 GB respectivamente.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio en los ocho idiomas listados.
- Pipeline `automatic-speech-recognition`, compatible con la libreria transformers en su version original.
- Inferencia local offline con whisper-cli, Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Cuantizaciones estaticas K-quant/I-quant seleccionables segun presupuesto de memoria.
- No dispone de tool calling, capacidades de agente, vision, audio output, razonamiento multi-paso ni modo think. Es un modelo exclusivamente de traduccion de voz a texto.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: los binarios q8_0 o q5_0 permiten procesar audio sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Subtitulado de videos: generar subtitulos en varios idiomas (incluido espanol) desde ficheros WAV con whisper-cli, sin necesidad de GPU dedicada.
- Actas y notas de podcast: transcripcion por segmentos de 30 s aprovechando el tiempo bajo de inferencia en CPU con q5_0.
- Sistemas de accesibilidad: dictado o transcripcion en tiempo cuasi-real en portatiles consumer, usando q4_0 por su huella de 0.89 GB.
- Pipelines de analisis de audio en servidor sin GPU: procesado por lotes en CPU con llama.cpp y cola de trabajos.
- Integracion en asistentes de escritorio (Open WebUI, Jan, LM Studio): entrada de voz para interfaces conversacionales en local.
- Investigacion en ASR: linea base reproducible y ligera para comparar experimentos frente al whisper-large-v3 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card de la cuantizacion no incluye metricas del hf-asr-leaderboard ni comparaciones numericas con el modelo base; solo afirma cualitativamente que q8_0 es practicamente indistinguible de BF16.

## Requisitos de hardware

- VRAM/RAM minima: ~2.3 GB para q8_0, ~1.7 GB para q5_0 y ~1.5 GB para q4_0, segun las tablas del model card.
- Tipo de computo: CPU (AVX2/AVX512) y GPU (CUDA, Metal, Vulkan, rocBLAS).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB libres (por ejemplo GTX 1650 o superior, RTX 2060/3060/4090, Apple Silicon con Metal); A100 o H100 no son necesarias y estarian muy sobredimensionadas.
- Tambien cabe en portatiles sin GPU usando cuantizaciones q5_0 o q4_0.
- Opciones de despliegue: whisper.cpp (whisper-cli), llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/whisper-large-v3-GGUF | 1.54B | 30 s por segmento (no detallado) | apache-2.0 | GGUF (q8_0, q5_0, q4_0) | Cuantizacion local; pesos 0.89-1.66 GB |
| openai/whisper-large-v3 | 1.55B (uesto segun autor) | 30 s por segmento | apache-2.0 | safetensors / PyTorch | Modelo base; requiere transformer completo y mas VRAM |
| openai/whisper-large-v2 | no disponible en la informacion | 30 s por segmento | apache-2.0 | safetensors / PyTorch | Version anterior; q8_0 disponible con cuantizacion propia |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de otras cuantizaciones oficiales de ggufvault en la informacion |

## Limitaciones y advertencias

- El model card no documenta sesgos; al ser una cuantizacion del modelo de OpenAI, hereda los sesgos del base (acento, ruido de fondo, idioma).
- Riesgo de alucinacion de texto en audio con ruido o silencio prolongado, tipico de modelos Whisper sin VAD.
- La cuantizacion q4_0 puede degradar la precision en audio complejo; el autor recomienda q8_0 como maximo calidad y q5_0/q4_0 para presupuestos ajustados.
- Solo cubre ocho idiomas; no se garantiza transcripcion en otros idiomas no listados.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se debe revisar el model card del base antes de produccion.
- Los tokens de cuantizacion q4_0/q5_0/q8_0 son estaticos de K-quant; no se incluyen variantes K-quant o imatrix en este repo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: puede considerarse una publicacion reciente, sin validacion de la comunidad.
- Para produccion, verificar la integridad de los shards y la compatibilidad de whisper-cli/llama.cpp con la version GGUF generada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/whisper-large-v3-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- q8_0 (1.66 GB): https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q8_0.bin
- q5_0 (1.08 GB): https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q5_0.bin
- q4_0 (0.89 GB): https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q4_0.bin
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizaciones GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
