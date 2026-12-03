# jaykwok/MOSS-Transcribe-Diarize-JA-NSFW

## Resumen

MOSS-Transcribe-Diarize-JA-NSFW es un ajuste fino (fine-tune) del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, desarrollado por el usuario jaykwok. Se trata de un modelo de reconocimiento automatico del habla (ASR) con diarizacion de hablantes, especializado en transcripcion de japones hablado de dominio adulto (dialogo realista de accion real), manteniendo al mismo tiempo un rendimiento razonable en japones cotidiano estandar (SFW). El modelo resuelve el problema de la baja cobertura de vocabulario explicito en el modelo base (59,6% de recall frente al 99,3% de este fine-tune) y de los bucles de etiquetas de eventos acusticos no verbales.

La arquitectura subyacente es la del modelo base MOSS-Transcribe-Diarize, un modelo de tipo text2text-generation con codificador de audio y decodificador de lenguaje, con aproximadamente 908,5 millones de parametros totales (0,9B) en precision BF16. El modelo acepta audio de 16 kHz mono y produce transcripciones con marcas de tiempo y etiquetas de hablante (S01-S04). Esta pensado para fragmentos de audio de entre 60 y 180 segundos.

Su relevancia actual radica en que aborda dos problemas practicos del ASR de larga duracion: la diarizacion fiable en audio con multiples hablantes y la inhibicion de alucinaciones sobre segmentos no hablados (musica, BGM, ambiente). Ademas, ofrece cuantizaciones GGUF (BF16, F16, Q8_0, Q6_K, Q4_K_M) para despliegue en hardware modesto. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el contenido del dominio objetivo requiere consideraciones legales y eticas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para audio a texto (moss_transcribe_diarize), con codificador de audio y decodificador de lenguaje |
| Parametros totales | 908.513.280 (0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; se recomiendan fragmentos de audio de 60-180 s y `max_new_tokens=2048` |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M (GGUF); BF16 nativo en safetensors |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base OpenMOSS-Team/MOSS-Transcribe-Diarize: un sistema de audio a texto con codificador acustico y decodificador autorregresivo, disenado para producir transcripciones con marcas de tiempo y etiquetas de hablante en una sola pasada. El fine-tune se ha realizado sobre el checkpoint base en BF16, adaptandolo al dominio del japones adulto realista. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones tecnicas destacables documentadas por el autor son: (1) la mejora del recall de vocabulario explicito hasta el 99,3% en audio real no visto, (2) la reduccion de la tasa de alucinacion en segmentos no hablados de 40,96 a 14,13 caracteres por minuto (-65,5%), (3) la eliminacion total de bucles de etiquetas de eventos acusticos ([musica], [risa], etc.), pasando de 259 a 0 ocurrencias, y (4) la mejora de la diarizacion, con un MAE de hablante de 0,17 en audio real no visto y un limite de 4 hablantes por fragmento. El modelo se evalua con decodificacion greedy (`do_sample=False`) y `repetition_penalty=1.10`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en japones, con salida de texto plano y marcas de tiempo.
- Diarizacion de hablantes integrada, con etiquetas S01-S04 y un maximo de 4 hablantes por fragmento.
- Transcripcion de audio de larga duracion mediante fragmentacion en trozos de 60-180 segundos.
- Alta sensibilidad a vocabulario explicito del dominio adulto japones (99,3% de recall en pruebas).
- Inhibicion de alucinaciones en segmentos no hablados: musica, BGM y ambiente.
- Supresion de bucles de etiquetas de eventos acusticos.
- Mantenimiento de la precision general en japones estandar (JSUT, ReazonSpeech).
- Procesamiento de audio de 16 kHz mono en formato WAV o FLAC.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio de entrada mas alla de la transcripcion.

## Casos de uso

- Transcripcion de contenido de audio para adultos: el modelo esta especializado en dialogo realista de dominio adulto, con alta cobertura de vocabulario explicito y diarizacion fiable, lo que permite generar subtitulos o transcripciones etiquetadas por hablante en material de larga duracion.
- Generacion de subtitulos con marcas de tiempo: la salida incluye timestamps y etiquetas de hablante, adecuada para pipelines de subtitulado automatizado de video o audio.
- Indexacion y busqueda de archivos de audio: al transcribir con etiquetas de hablante, se puede construir un indice buscable sobre archivos de audio de larga duracion.
- Analisis de dialogos multi-hablante: la diarizacion con MAE de 0,17 en audio real permite separar intervenciones en conversaciones de hasta 4 hablantes, util para analisis de contenido o control de calidad.
- Procesamiento por lotes en produccion: con cuantizaciones GGUF (Q4_K_M, Q6_K) y 0,9B de parametros, se puede desplegar en hardware de gama media para transcripcion por lotes.
- Moderacion y clasificacion de contenido: la deteccion fiable de vocabulario explicito (99,3% de recall) permite etiquetar automaticamente audio por contenido sensible.
- Transcripcion de material SFW con bajo riesgo de falsos positivos: el modelo mantiene cero falsos positivos NSFW en pruebas SFW multi-hablante, por lo que puede usarse en transcripcion general de japones sin disparar alertas innecesarias.
- Investigacion en ASR de dominio: sirve como punto de partida para estudiar adaptacion de dominio, diarizacion y control de alucinaciones en modelos de 0,9B.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16, decodificacion greedy, `repetition_penalty=1.10`):

| Benchmark | Modelo | Micro CER | Mean CER | Speaker MAE | Max hablantes | Recall explicito / FP |
|---|---|---:|---:|---:|---:|---|
| Adulto real no visto (12 clips) | Base MOSS | 49,82% | 55,50% | 0,33 | 3 | 59,6% (87/146) |
| Adulto real no visto (12 clips) | JA-NSFW v1.1 | 40,28% | 44,30% | 0,17 | 4 | 99,3% (145/146) |
| SFW multi-hablante no visto (4 clips) | Base MOSS | 56,70% | 54,98% | 0,75 | 6 | 0 FP |
| SFW multi-hablante no visto (4 clips) | JA-NSFW v1.1 | 53,33% | 53,04% | 0,50 | 4 | 0 FP |
| Adulto publico multi-hablante (Eroge-V2, 4 streams) | Base MOSS | 24,77% | 26,73% | 1,25 | 8 | 26/42 |
| Adulto publico multi-hablante (Eroge-V2, 4 streams) | JA-NSFW v1.1 | 22,48% | 24,70% | 0,25 | 4 | 29/42 |
| Estudio japones (JSUT basic5000, 30 clips) | Base MOSS | 10,80% | 11,90% | — | 1 | — |
| Estudio japones (JSUT basic5000, 30 clips) | JA-NSFW v1.1 | 11,99% | 13,21% | — | 1 | — |
| TV japonesa (ReazonSpeech, 30 clips) | Base MOSS | 18,97% | 23,34% | — | 2 | — |
| TV japonesa (ReazonSpeech, 30 clips) | JA-NSFW v1.1 | 20,97% | 28,29% | — | 2 | — |

Estabilidad en audio largo (68 fragmentos, 3,11 h, 4 peliculas no vistas, 89,37 min de no-habla):

| Metrica | v1.0 | v1.1 | Delta |
|---|---:|---:|---:|
| Speech Micro CER | 64,08% | 49,01% | -15,07 pp |
| Tasa de alucinacion en no-habla (chars/min) | 40,96 | 14,13 | -65,5% |
| Etiquetas de eventos acusticos | 259 | 0 | -100% |
| Tasa de fallo en habla baja (25% RMS inferior) | 3,65% | 3,65% | 0,00 pp |
| Tasa de fallo global de segmento de habla | 2,78% | 1,83% | -0,95 pp |
| Tasa de bucle en pasada unica | 4,41% (3/68) | 2,94% (2/68) | -1,47 pp |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 0,9B parametros. En BF16 ocupa aproximadamente 1,8 GB de pesos; con overhead de activaciones y codificador de audio, se estima un uso de 3-5 GB de VRAM. En Q8_0, aproximadamente 1 GB de pesos; en Q4_K_M, aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM puede ejecutar el modelo en BF16. Una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamano, pero permiten procesamiento por lotes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares. Tambien en GPUs con 4-6 GB usando cuantizacion GGUF.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante los GGUF del repositorio companero, y potencialmente vLLM o TGI si el codigo personalizado es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo esta pensado para fragmentos de 60-180 s con `max_new_tokens=2048`, lo que condiciona el tiempo de inferencia por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jaykwok/MOSS-Transcribe-Diarize-JA-NSFW | 0,9B | Fragmentos de 60-180 s | Japones | Si (S01-S04) | Apache 2.0 | HF + GGUF |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | 0,9B | Fragmentos de 60-180 s | Japones (y otros, no detallado) | Si | Apache 2.0 | HF |
| jaykwok/MOSS-Transcribe-Diarize-JA-Anime | 0,9B | Fragmentos de 60-180 s | Japones | Si | Apache 2.0 (presumible) | HF |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la informacion proporcionada. La comparativa con el modelo base y la edicion Anime se basa en los datos del autor.

## Limitaciones y advertencias

- El modelo esta especializado en japones de dominio adulto realista; para anime o novelas visuales se recomienda la edicion JA-Anime.
- El CER en audio real de dominio adulto sigue siendo alto (40,28% micro CER en el conjunto no visto), por lo que la transcripcion puede contener errores sustanciales en condiciones acusticas dificiles.
- La diarizacion esta limitada a un maximo de 4 hablantes por fragmento; en audio con mas hablantes puede fusionar o confundir identidades.
- Riesgo de alucinacion en segmentos no hablados, aunque reducido (14,13 chars/min), no es cero; se recomienda validacion en produccion.
- El modelo tiene sesgo hacia el vocabulario explicito del dominio adulto, lo que puede producir falsos positivos en contextos ambiguos, aunque el autor reporta cero falsos positivos en pruebas SFW.
- La licencia Apache 2.0 permite uso comercial, pero el contenido de dominio adulto puede estar sujeto a restricciones legales segun la jurisdiccion; el modelo esta marcado como `not-for-all-audiences`.
- No se documentan capacidades de tool calling, agentes ni vision.
- El rendimiento en japones estandar es ligeramente inferior al modelo base (JSUT: 11,99% vs 10,80% CER; ReazonSpeech: 20,97% vs 18,97% CER), por lo que para transcripcion general puede ser preferible el modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW
- Cuantizaciones GGUF: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF
- Edicion Anime: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
