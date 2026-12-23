# ArifiLabs/Whisper-Large-v3-Turbo-GGUF

## Resumen

Whisper Large-v3-Turbo (GGUF) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por ArifiLabs. Se trata de la variante "turbo" de Whisper Large v3, en la que OpenAI reduce el decodificador a 4 capas, manteniendo cobertura multilingue de 99 idiomas con 808.903.808 parametros totales. El resultado es un modelo de transcripcion mas ligero y rapido que la version completa, pensado para entornos donde el coste de inferencia importa.

La version de ArifiLabs se distribuye como un unico archivo GGUF `Q5_0` de 581,8 MiB, integrado en el runtime nativo en C++20 `llama-voice.cpp` (v0.7.3) bajo la opcion `--lazy-whisper-stt`. La propuesta diferencial es que el modelo permanece cargado de forma perezosa: consume 0 MiB de VRAM en reposo y solo se carga cuando llega una peticion en un idioma fuera de los 14 cubiertos por el modelo principal Cohere Transcribe 2.0 Nano, que actua como STT primario.

Es relevante para desarrolladores que despliegan ASR en local o en servidores con GPUs compartidas: permite anadir cobertura de 99 idiomas con un coste de VRAM ausente hasta que se necesita, sin depender de Python ni de la libreria de OpenAI. El repo ocupa 0,6 GB y usa licencia MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador reducido a 4 capas (variante turbo) |
| Parametros totales | 808.903.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q5_0 (unico archivo publicado, 581,8 MiB) |
| Idiomas soportados | 99 idiomas (segun la model card); lista concreta no disponible |
| Licencia | MIT (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF (`whisper-large-v3-turbo-q5_0.gguf`) |

## Arquitectura y entrenamiento

Whisper Large-v3-Turbo deriva de Whisper Large v3, un transformer encoder-decoder para reconocimiento automatico del habla. La variante turbo reduce el decodificador de 32 capas a 4, lo que disminuye el numero de parametros hasta 808.903.808 y acelera la decodificacion manteniendo el encoder intacto. El modelo procesa audio en ventanas de 30 segundos y genera transcripciones con marcas de tiempo.

Este repositorio no entrena un modelo nuevo: es una conversion y cuantizacion a GGUF Q5_0 del checkpoint original de OpenAI. La model card no detalla el dataset de entrenamiento, el numero de tokens de audio/horas procesadas, ni si hubo etapas de ajuste (RLHF, DPO u otras). Tampoco especifica los detalles de la cuantizacion Q5_0 mas alla del tamano final del archivo y de que se uso una cache KV en F16 en las pruebas de referencia.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 99 idiomas.
- Transcripcion de audio con marcas de tiempo (funcion estandar de la familia Whisper).
- Integracion como fallback perezoso en `llama-voice-server` mediante `--lazy-whisper-stt`, con carga bajo demanda y 0 MiB de VRAM en reposo.
- Ejecucion sin Python mediante el CLI `llama-voice-cli` y el runtime C++20 `llama-voice.cpp`.
- Cobertura de idiomas complementaria al modelo primario Cohere Transcribe 2.0 Nano (14 idiomas).
- No dispone de capacidades de vision, generacion de texto libre, tool calling ni agentes; su tarea es exclusivamente STT.
- No se documenta modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- **Transcripcion multilingue en servidores con GPU compartida:** el modelo se mantiene descargado y se carga solo cuando una peticion solicita un idioma fuera de los 14 del STT primario, evitando ocupar VRAM en reposo.
- **Atencion al cliente por voz en varios idiomas:** como fallback de un pipeline STT principal, cubre llamadas en idiomas minoritarios sin desplegar un segundo runtime pesado.
- **Subtitulado y transcripcion de contenido en local:** el archivo GGUF de 581,8 MiB cabe en discos y VRAM modestos y permite transcribir audio sin enviar datos a servicios en la nube.
- **Integracion en aplicaciones C++ sin dependencias de Python:** el runtime `llama-voice.cpp` en C++20 permite incrustar el modelo en binarios nativos, util en entornos embebidos o de escritorio.
- **Pipelines de voz con dos niveles de servicio:** Cohere Nano atiende comandos cortos e idiomas mayoritarios con menor latencia; Whisper Turbo se activa para el resto, manteniendo cobertura total.
- **Transcripcion de reuniones y notas de voz con marcas de tiempo:** el formato de salida de Whisper permite anadir timestamps para segmentar el audio.
- **Evaluacion y benchmarking de STT:** la model card enlaza un comparador de audio en vivo frente a 25 modelos de la coleccion, util para medir calidad y latencia antes de adoptar el modelo.

## Benchmarks y rendimiento

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| Velocidad (audio corto, 3,18 s) | 4,0x RT via HTTP | En `llama-voice.cpp v0.7.3` |
| Velocidad (audio largo) | 30x a 45x RT | En `llama-voice.cpp v0.7.3` |
| WER | 0,0% | Prueba verificada por el autor; dataset no especificado |
| Tamano del archivo | 581,8 MiB (Q5_0, cache KV F16) | Archivo publicado |
| Latencia en idiomas del primario | Hasta 10x menor con Cohere Nano | Segun la model card, para comandos cortos |

Los datos provienen de la model card; no se publican resultados comparativos con MMLU, HumanEval o GSM8K, ya que no son aplicables a un modelo ASR. No se especifica el conjunto de evaluacion del WER ni las condiciones de hardware exactas.

## Requisitos de hardware

- VRAM en reposo: 0 MiB cuando se usa `--lazy-whisper-stt` (el modelo no se carga hasta que se solicita).
- VRAM en uso: no disponible de forma explicita; el archivo Q5_0 pesa 581,8 MiB y la cache KV se usa en F16, por lo que el consumo sera del orden de menos de 1 GB mas el overhead de la cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo es lo bastante pequeno para ejecutarse en GPU consumer, aunque la model card no lista modelos concretos.
- Cabe en GPU consumer: si, por tamano de pesos; no se indican modelos verificados.
- Despliegue: `llama-voice-server` y `llama-voice-cli` (runtime `llama-voice.cpp` v0.7.3). Se documenta uso en GGUF y no se menciona compatibilidad explicita con vLLM, Ollama, llama.cpp estandar o TGI.
- Throughput/latencia: 4,0x RT en audio corto de 3,18 s via HTTP y 30x a 45x RT en audio largo, medido en `llama-voice.cpp v0.7.3`.
- Hardware de referencia: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Whisper Large-v3-Turbo GGUF (ArifiLabs) | 808.903.808 | GGUF Q5_0 | 99 | MIT | Fallback lazy en llama-voice.cpp |
| openai/whisper-large-v3-turbo | 808.903.808 | Safetensors (original) | 99 | MIT | Modelo base sin cuantizar |
| Cohere Transcribe 2.0 Nano GGUF | no disponible | GGUF Q5_0 | 14 | no disponible | STT primario de baja latencia |

La unica alternativa comparable documentada en la propia ficha es Cohere Transcribe 2.0 Nano, disenado como STT primario para 14 idiomas con hasta 10x menor latencia en comandos cortos. No se dispone de datos de contexto ni de benchmarks comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no hace tool calling ni razonamiento general.
- El WER del 0,0% reportado corresponde a una prueba verificada por el autor sin dataset publico; no debe tomarse como cifra general.
- La cuantizacion Q5_0 puede degradar ligeramente la precision frente al checkpoint original en F16/BF16; no se aportan datos de esa comparacion.
- El repositorio solo publica un archivo Q5_0; no hay disponibles variantes Q4, Q8 ni F16 para ajustar calidad frente a tamano.
- La licencia de los pesos es MIT, pero el runtime y los scripts de conversion usan MITNC-1.0; conviene revisar esa licencia antes de uso comercial del runtime.
- El despliegue documentado depende del runtime `llama-voice.cpp`; el autor no garantiza compatibilidad con otros motores GGUF.
- La lista exacta de los 99 idiomas y el contexto de audio maximo no se detallan en la informacion proporcionada.
- Como cualquier modelo Whisper, puede alucinar texto en silencios o audio ruidoso y verse afectado por sesgos de transcripcion; no se documentan analisis especificos.
- La model card no indica hardware de referencia para las cifras de velocidad; los 30x-45x RT pueden variar segun GPU y carga.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de 26 GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
