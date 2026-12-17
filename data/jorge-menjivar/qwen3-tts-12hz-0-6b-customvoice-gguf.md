# jorge-menjivar/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF es una conversion a formato GGUF del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen (Alibaba Cloud), realizada por el usuario jorge-menjivar. Se trata de un modelo text-to-speech de 602 millones de parametros que genera audio a una frecuencia de 12 Hz de tokens de codec, con nueve voces integradas seleccionables (`serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric`, `dylan`) y la posibilidad de recibir instrucciones opcionales para modular la locucion.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en llama.cpp, incluyendo CPU, mediante dos ficheros: un "talker" cuantizado a Q4_K_M (aproximadamente 361 MB) y un `mmproj` en BF16 (aproximadamente 603 MB) que contiene el predictor de codecs y el decodificador codec-a-waveform. El autor aporta un parche local al conversor de llama.cpp para soportar checkpoints sin encoder de hablante (variantes CustomVoice y VoiceDesign), lo que habilita la conversion de esta familia de modelos.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo original, y esta pensado para desarrolladores que quieran integrar sintesis de voz con voces predefinidas en entornos locales sin depender de GPUs de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (modelo de texto) + code predictor + codec decoder (code2wav); familia Qwen3-TTS con tokens de codec a 12 Hz |
| Parametros totales | 602.341.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (talker, con y sin importance matrix i1); mmproj en BF16/F16/F32 |
| Idiomas soportados | No disponible (el ejemplo de la model card usa `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (talker + mmproj), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS en su variante CustomVoice: un "talker" que procesa el texto de entrada y genera tokens de codec a una tasa de 12 Hz, un predictor de codecs y un decodificador codec-a-waveform (code2wav) que reconstruye la senal de audio. La variante CustomVoice no incluye encoder de hablante, por lo que no admite referencia de audio para clonacion; en su lugar ofrece nueve voces integradas identificadas por tokens especiales en el vocabulario (por ejemplo `<|spk_vivian|>`), con ids de codec desplazados respecto al vocabulario de texto.

La conversion a GGUF se realizo con llama.cpp `master` en el commit `b8d32bd`, con un parche local a `conversion/qwen3tts.py` que permite convertir checkpoints sin `vision_config`/`audio_config` (CustomVoice y VoiceDesign) escribiendo solo el lado de generacion y omitiendo el encoder de referencia del tokenizador de voz. La cuantizacion Q4_K_M usa la mezcla estandar de llama.cpp: Q4_K para matrices y `token_embd`, Q6_K para `attn_v`, `ffn_down` en 14 de 28 capas y para la cabeza `output`, y F32 para las normas. La variante i1 aplica una importance matrix calculada con `llama-imatrix` sobre `calibration_datav3.txt` (chunks de 512 tokens), aunque el propio autor advierte que la matriz procede de texto mientras el talker lee mayoritariamente tokens de codec, por lo que su beneficio no esta medido. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida en audio WAV mediante `llama-tts`.
- Seleccion entre nueve voces integradas: `serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric` y `dylan`.
- Control opcional mediante instrucciones para modular la locucion (variante CustomVoice).
- Generacion de tokens de codec a 12 Hz con decodificacion a waveform mediante el `mmproj`.
- Soporte de idioma ingles verificado en la model card (`--tts-lang english`); otros idiomas no documentados.
- No soporta clonacion de voz por referencia de audio (requiere encoder de hablante, ausente en esta variante).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada.

## Casos de uso

- Narracion de articulos y documentos en local: el modelo puede convertir texto en audio WAV con una de las nueve voces integradas usando `llama-tts` en CPU, lo que resulta adecuado para generar audiolibros o versiones habladas de contenido sin depender de servicios en la nube.
- Asistentes de voz en aplicaciones de escritorio: al ocupar aproximadamente 1 GB en disco con la cuantizacion Q4_K_M, puede integrarse en aplicaciones locales que necesiten respuestas habladas con una voz fija y baja huella de memoria.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones, mensajes o interfaces para usuarios con discapacidad visual, aprovechando la ejecucion en CPU y la licencia Apache 2.0 para distribucion.
- Generacion de avisos y locuciones para telefonia o IVR: el modelo permite pregenerar o sintetizar mensajes cortos con voces consistentes y control de estilo mediante instrucciones.
- Prototipado de interfaces conversacionales: investigadores pueden evaluar variantes de voz (nueve hablantes) y comparar estilos de locucion sin entrenar modelos propios.
- Pipelines de contenido multimedia: generacion automatizada de pistas de voz para videos, podcasts o demos tecnicas, integrando `llama-tts` en scripts de produccion.
- Evaluacion de cuantizaciones: el repositorio incluye ficheros Q4_K_M estatico e i1 con importance matrix, lo que permite comparar calidad de audio entre ambas variantes en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada por el autor es cualitativa: con `llama-tts` en CPU y una frase en ingles, Qwen3-ASR-1.7B transcribio ambas salidas (talker estatico e i1) palabra por palabra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor verifico la ejecucion en CPU. El peso combinado de talker Q4_K_M (361 MB) y mmproj BF16 (603 MB) es de aproximadamente 964 MB, por lo que el consumo de memoria deberia situarse en torno a 1-2 GB segun el runtime.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante llama.cpp.
- Compatibilidad con GPU de consumo: por su tamano (menos de 1 GB de pesos), es viable en cualquier GPU de consumo con unos pocos GB de VRAM, aunque no hay datos oficiales de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (`llama-tts` con `--mmproj`), y cualquier runtime que soporte GGUF con soporte de Qwen3-TTS.
- Latencia y throughput: no disponibles. La model card no reporta tiempos de generacion ni factores de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF (este) | 602 M | No disponible | GGUF (talker + mmproj) | Apache 2.0 | 9 voces integradas, sin clonacion |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | 602 M | No disponible | Pesos originales (safetensors) | Apache 2.0 | Modelo base sin cuantizar |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | 1.7 B (aproximado) | No disponible | GGUF | Apache 2.0 | Variante Base con encoder de hablante, permite referencia de voz |
| Qwen3-TTS-12Hz-0.6B-Base (variante Base) | 602 M | No disponible | Pesos originales | Apache 2.0 | Incluye encoder de hablante para clonacion |

## Limitaciones y advertencias

- La variante CustomVoice no incluye encoder de hablante, por lo que no admite clonacion de voz por audio de referencia.
- En el commit de llama.cpp usado, `llama-tts` no ofrece opcion para seleccionar una de las voces integradas; sin un runtime que inserte los tokens de hablante, el modelo elige una voz propia.
- La importance matrix de la variante i1 se calculo sobre texto, mientras el talker procesa principalmente tokens de codec; su beneficio no esta medido.
- Los ficheros GGUF son conversiones no oficiales del autor, sin afiliacion con el equipo de Qwen.
- Los tensores se escriben con las cuatro dimensiones (con unos finales); los lectores deben descartarlas.
- No hay datos publicados sobre sesgos, tasa de alucinacion, idiomas soportados ni calidad objetiva de audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Alibaba Cloud (Copyright 2026) y se recomienda revisar el aviso de licencia original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia Apache 2.0 del proyecto: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
- Dataset de calibracion para imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8/2c64bb691316d32915b188e495754ef34931ae71
