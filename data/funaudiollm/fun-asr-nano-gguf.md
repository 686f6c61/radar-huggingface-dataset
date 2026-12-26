# FunAudioLLM/Fun-ASR-Nano-GGUF

## Resumen

Fun-ASR-Nano-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla Fun-ASR-Nano, publicado por FunAudioLLM (QwenAudio). Convierte audio en texto y genera subtitulos SRT ejecutandose en CPU con llama.cpp, sin dependencia de Python en inferencia. El paquete combina un codificador de audio y un decodificador basado en Qwen3-0.6B, con un detector de actividad de voz (VAD) opcional para delimitar segmentos.

El modelo suma 233.741.920 parametros de pesos completos en el Hub y el repositorio ocupa 2,3 GB al incluir las distintas cuantizaciones del decodificador. La evaluacion publicada por el autor se limita al chino mandarin: micro-CER del 8,35% en Q4_K_M, 8,25% en Q5_K_M y 8,30% en Q8_0 sobre 184 clips. Es relevante para despliegues locales de transcripcion en entornos sin GPU y para pipelines de subtitulado offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio con adaptador + decodificador autoregresivo Qwen3-0.6B (formato GGUF/GGML) |
| Parametros totales | 233.741.920 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 para el codificador; Q4_K_M, Q5_K_M y Q8_0 para el decodificador |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La inferencia se realiza con `llama-funasr-cli`, que requiere dos ficheros: el codificador de audio (`funasr-encoder-f16.gguf`, 469 MB, que integra el adaptador multimodal) y un decodificador Qwen3-0.6B cuantizado (`qwen3-0.6b-q4km.gguf` de 484 MB, `qwen3-0.6b-q5km.gguf` de 551 MB o `qwen3-0.6b-q8_0.gguf` de 805 MB). La segmentacion del habla se delega opcionalmente al VAD FSMN (`fsmn-vad.gguf`), que fija las marcas de inicio y fin de cada segmento para la salida SRT.

Los detalles de entrenamiento no estan disponibles en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta una evaluacion sobre 184 clips en mandarin con un CER muy estable entre cuantizaciones (diferencia de 0,10 puntos entre Q5_K_M y Q4_K_M), lo que sugiere que la cuantizacion del decodificador apenas degrada la transcripcion. Existe una variante de fichero unico, Fun-ASR-Nano-2512-GGUF, destinada a `audiocpp_cli` en lugar de `llama-funasr-cli`.

## Capacidades

- Transcripcion de voz a texto en chino e ingles, en local y sin Python en tiempo de inferencia.
- Generacion de subtitulos SRT con marcas temporales derivadas del detector de actividad de voz (opcion `--srt`).
- Deteccion de actividad de voz mediante el modelo FSMN-VAD para segmentar audio y evitar transcripciones de silencios.
- Intercambio de cuantizacion del decodificador sin cambiar el codificador, permitiendo ajustar precision frente a memoria.
- Ejecucion en CPU con llama.cpp, con soporte en Windows x64, Linux, macOS y Apple silicon.
- Integracion en herramientas de terceros, como CapsWriter-Offline, seleccionando el motor `fun_asr_nano`.
- Tool calling, modo de razonamiento y capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Subtitulado offline de grabaciones: `llama-funasr-cli --enc ... -m ... --vad fsmn-vad.gguf -a audio.wav --srt > audio.srt` produce cues con inicio y fin por segmento, util para transcripcion de reuniones o clases sin subir audio a la nube.
- Transcripcion en portatiles sin GPU: el codificador en F16 (469 MB) mas el decodificador Q4_K_M (484 MB) suman menos de 1 GB de pesos y se ejecutan en CPU, lo que permite dictado local y procesado por lotes de audios cortos.
- Pipelines de archivado de audio historico: la opcion de VAD y el bajo consumo de memoria facilitan procesar horas de material en segundo plano mediante scripts de shell.
- Generacion de subtitulos para video en Windows: el flujo documentado en `cmd.exe` convierte un MP3 en SRT colocando el codificador, el decodificador Q4 y el fichero FSMN-VAD junto al ejecutable precompilado.
- Aplicaciones de accesibilidad de escritura: el proyecto CapsWriter-Offline sugiere usar el motor `fun_asr_nano` para dictado en tiempo real en escritorio.
- Evaluacion e investigacion de ASR en mandarin: al incluir cuantizaciones Q4_K_M, Q5_K_M y Q8_0 se puede medir el impacto de la precision en CER sobre datasets propios de forma reproducible.
- Maquetacion de un servicio de transcripcion hibrido: mantener el codificador en F16 y servir el decodificador con cuantizacion reducida permite pasar de Q8 a Q4 cuando el presupuesto de RAM es ajustado, sin reentrenar ni cambiar el pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 184 clips en mandarin (micro-CER, cuantizacion solo del decodificador, con el codificador F16):

| Modelo / variante | Metrica | Resultado |
|---|---|---|
| Fun-ASR-Nano-GGUF Q4_K_M | micro-CER (184 clips zh) | 8,35% |
| Fun-ASR-Nano-GGUF Q5_K_M | micro-CER (184 clips zh) | 8,25% |
| Fun-ASR-Nano-GGUF Q8_0 | micro-CER (184 clips zh) | 8,30% |

No se han publicado resultados de benchmarks en la informacion disponible fuera de los micro-CER anteriores (no hay MMLU, HumanEval ni GSM8K, que ademas no aplican a un modelo de ASR).

## Requisitos de hardware

- VRAM/RAM: los pesos necesarios por ejecucion son 469 MB del codificador F16 mas el decodificador elegido (484 MB en Q4_K_M, 551 MB en Q5_K_M, 805 MB en Q8_0), a lo que se suma el VAD FSMN. El conjunto Q4_K_M se ejecuta con alrededor de 1 GB de memoria para pesos; la memoria total depende de la longitud del audio y del contexto de decodificacion.
- Cabe en CPU y en GPU de consumo: el repositorio esta orientado explicitamente a ejecucion en CPU, y en la informacion proporcionada no se detallan requisitos minimos de GPU ni aceleracion por CUDA.
- GPU recomendadas: no disponible. No se documentan pruebas sobre A100, H100 o RTX 4090.
- Despliegue: runtime llama-funasr-cli (llama.cpp) publicado por FunASR, con binarios por plataforma y verificacion por SHA-256; en Apple silicon el ejemplo usa el runtime v0.2.6. La variante de fichero unico Fun-ASR-Nano-2512-GGUF esta pensada para `audiocpp_cli`.
- Latencia y throughput: no disponible. La unica referencia de tiempo es el cue de ejemplo (00:00:00,770 --> 00:00:05,980) sobre un audio de muestra de un fichero `sample.wav`, sin mediciones de velocidad reproducidas en la informacion dada.
- Espacio en disco: descarga aproximada de 955 MB en el flujo de ejemplo (codificador F16, Q4_K_M, VAD y audio de muestra), mas el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Fun-ASR-Nano-GGUF | 233.741.920 (pesos completos) | No disponible | zh, en | Apache 2.0 | llama.cpp, CPU |
| Fun-ASR-Nano-2512-GGUF (version de fichero unico) | No disponible | No disponible | No disponible | Apache 2.0 (segun el repositorio principal) | audiocpp_cli |
| Fun-ASR-Nano-2512 (checkpoint original) | No disponible | No disponible | zh, en | Apache 2.0 (segun el repositorio principal) | Runtime original |
| Alternativas de ASR de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de ASR en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada cubre unicamente 184 clips en chino mandarin; no hay datos de rendimiento para el ingles declarado ni para acentos o dominios especificos.
- El CER del 8,25%-8,35% implica un volumen no despreciable de errores de transcripcion; conviene revision humana en usos con requisitos de exactitud.
- La ejecucion requiere dos ficheros sincronizados (codificador y decodificador) mas el VAD; mezclar versiones o usar el binario de `audiocpp_cli` con este paquete rompe el pipeline.
- La longitud de contexto y el limite de duracion de audio por inferencia no estan documentados, por lo que se recomienda segmentar previamente con el VAD.
- Riesgo de alucinacion en segmentos de silencio o ruido si no se usa el detector de actividad de voz; el propio repositorio remite a su guia de condiciones de test y efecto del VAD.
- La licencia Apache 2.0 permite uso comercial y modificacion, con obligacion de mantener avisos de licencia y atribucion; no se indican restricciones adicionales en la informacion disponible.
- No hay documentacion sobre sesgos linguisticos, comportamiento con hablantes multiples o superposicion de voces.
- El repositorio y el runtime tienen actualizaciones frecuentes (ultima actualizacion 2026-12-26); los ejemplos de la model card fijan commits concretos, conveniente fijar version al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Checkpoint original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Variante de fichero unico: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF
- Modelo VAD FSMN: https://huggingface.co/FunAudioLLM/fsmn-vad-GGUF
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Guia de subtitulos en Windows x64: https://github.com/QwenAudio/Fun-ASR#windows-subtitles
- Codigo del runtime llama.cpp: https://github.com/modelscope/FunASR/tree/main/runtime/llama.cpp
- Benchmark de 184 clips en mandarin: https://github.com/modelscope/FunASR/blob/main/runtime/llama.cpp/BENCHMARKS.md
- Runtime llama.cpp de FunASR: https://www.funasr.com/en/deploy/llama-cpp.html
- Guia de CapsWriter-Offline: https://github.com/modelscope/FunASR/blob/main/docs/community_projects.md#capswriter-offline
- Ejemplo en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-GGUF
- Audio de muestra: https://raw.githubusercontent.com/QwenAudio/SenseVoice/253be9f4d23d33b515931baf7b6ea57540577c55/runtime/llama.cpp/tests/sample.wav
- Articulo referenciado en los tags: arxiv:2407.04051 (https://arxiv.org/abs/2407.04051)
