# jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF

## Resumen

MOSS-Transcribe-Diarize-JA-NSFW-GGUF es la distribucion en formato GGUF del modelo jaykwok/MOSS-Transcribe-Diarize-JA-NSFW, un modelo de reconocimiento automatico del habla (ASR) en japones con diarizacion de hablantes, especializado en audio conversacional adulto y contenido explicito. Lo publica el usuario jaykwok y deriva del modelo original OpenMOSS-Team/MOSS-Transcribe-Diarize, sobre el que se ha realizado un ajuste fino orientado a mejorar la transcripcion de audio real con habla adulta, la deteccion de palabras explicitas y la reduccion de alucinaciones en segmentos no hablados.

La relevancia de esta version GGUF es que permite ejecutar el modelo completo (encoder de audio mas decodificador de texto) sobre llama.cpp oficial, sin PyTorch ni Transformers, mediante un adaptador en Python puro basado en ctypes. Esto reduce drasticamente los requisitos de despliegue: el decodificador Q8_0 ocupa 610 MB y el proyector de audio BF16 600 MB, por lo que cabe en GPU de consumo y en CPU.

El modelo combina un encoder de audio tipo Whisper-Medium con fusion temporal 4x y un adaptador VQAdaptor, acoplado a un decodificador Qwen3-0.6B. El conjunto suma 596.049.920 parametros. La licencia es Apache 2.0 y el unico idioma declarado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio Whisper-Medium + fusion temporal 4x + VQAdaptor, acoplado a decodificador Qwen3-0.6B (transformer multimodal audio-texto) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; `--chunk-max-s` por defecto 180 s) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M (decodificador); BF16 y F16 para el proyector de audio |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyector de audio se distribuye como GGUF separado (`mmproj-*`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal audio-texto: un encoder de audio basado en Whisper-Medium con fusion temporal de factor 4 y un adaptador VQAdaptor que proyecta las representaciones acusticas al espacio del decodificador de lenguaje, que es un Qwen3-0.6B. La inferencia se realiza con decodificacion voraz (`temperature=0`) y una penalizacion de repeticion de 1.10 identica a la de Hugging Face, e intercala anclas temporales de 5 segundos en digitos dentro del prompt del decodificador. El adaptador `inference/` ejecuta el encoder de audio directamente sobre el backend GGML usando SDPA en F32 puro (`ggml_soft_max_ext`) para evitar desbordamiento de atencion en FP16 en las capas profundas de Whisper.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la version JA-NSFW `v1.1` se entreno para mejorar el reconocimiento de habla adulta real, aumentar la recall de palabras explicitas (hasta 99,3 %) y reducir alucinaciones en segmentos no hablados (-65,5 % de caracteres por minuto en ruido no hablado) y bucles de etiquetas de eventos acusticos (de 259 a 0). Los pesos GGUF se actualizaron a la revision `v1.1` en diciembre de 2026 y el adaptador de inferencia se fijo a `ggml-org/llama.cpp` `v1.1.1` (`b12977`), validando los tamanos de struct al arrancar por dependencia de ABI.

## Capacidades

- Reconocimiento automatico del habla en japones con marcas de tiempo y segmentacion por pausas.
- Diarizacion de hablantes (identificacion de quien habla en cada segmento), con etiquetas `[S01]`, `[S02]`, etc. en la salida SRT.
- Manejo de audio de larga duracion mediante chunking automatico basado en pausas (`--chunk-max-s`, por defecto 180 s).
- Salida estructurada en `.srt` y `.json`, ademas de texto plano.
- Soporte de hotwords (`--hotwords`) para sesgar la transcripcion hacia vocabulario concreto.
- Deteccion y transcripcion de contenido adulto explicito en japones, con alta recall de palabras explicitas (99,3 % en el conjunto de evaluacion del autor).
- Reduccion de alucinaciones en segmentos no hablados y de bucles de etiquetas de eventos acusticos.
- Ejecucion en CPU o GPU (`--device auto|cuda|gpu|cpu`, `--gpu-index`) sobre llama.cpp oficial, sin PyTorch.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de audio conversacional adulto en japones: el ajuste fino JA-NSFW `v1.1` mejora la CER en audio real adulto hasta 40,28 % (frente a 49,82 % del modelo base) y la recall de palabras explicitas hasta 99,3 %, lo que lo hace adecuado para catalogar o subtitular contenido para adultos.
- Generacion de subtitulos SRT con diarizacion: la salida `--srt --speaker-labels` produce subtitulos con prefijos `[S01]` por hablante, util para postproduccion de video multicanal o podcasts.
- Transcripcion de reuniones y entrevistas en japones: el chunking por pausas y el manejo de audio largo (hasta 180 s por defecto, configurable) permiten procesar grabaciones extensas sin truncamientos.
- Indexacion y busqueda de archivos de audio: la salida JSON estructurada con marcas temporales y hablantes facilita la construccion de indices de busqueda sobre archivos de audio o video.
- Analisis de contenido y moderacion: la deteccion fiable de palabras explicitas y la reduccion de alucinaciones en segmentos no hablados permiten clasificar o marcar contenido sensible con menos falsos positivos.
- Despliegue en hardware modesto: con Q4_K_M (378 MB) o Q8_0 (610 MB) para el decodificador y 600 MB para el proyector de audio, el modelo cabe en GPU de consumo o incluso en CPU, lo que permite transcripcion local sin servicios en la nube.
- Investigacion en ASR y diarizacion: al ejecutarse sobre llama.cpp oficial con un adaptador en Python puro, sirve como banco de pruebas reproducible para estudiar cuantizacion, atencion en F32 y fusion temporal en modelos de audio.

## Benchmarks y rendimiento

Datos publicados en la model card (BF16, modelo base frente a JA-NSFW `v1.1`):

| Evaluacion | Metrica | MOSS base | JA-NSFW v1.1 |
|---|---|---|---|
| Audio adulto real japones reservado (12 clips) | CER micro / MAE de hablante | 49,82 % / 0,33 | 40,28 % / 0,17 |
| Audio adulto real japones reservado (12 clips) | Recall de palabras explicitas | 59,6 % | 99,3 % |
| Multihablante SFW reservado (4 clips) | CER micro / falsos positivos | 56,70 % / 0 | 53,33 % / 0 |
| Voz adulta publica multihablante (Eroge-V2, 4 streams) | CER micro / truncamientos | 24,77 % / 0 | 22,48 % / 0 |
| JSUT publico (30 clips) | CER micro | 10,80 % | 11,99 % |
| ReazonSpeech publico (30 clips) | CER micro | 18,97 % | 20,97 % |
| Suite de 4 peliculas largas no vistas (68 chunks, 3,11 h) | Alucinacion no hablada (chars/min) / etiquetas de evento | 40,96 / 259 (v1.0) | 14,13 / 0 |

El autor indica que las tablas completas, incluidas las metricas de recall en habla silenciosa, estan en la model card del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16/F16 (1,12 GB decodificador + 600 MB proyector), unos 1,2 GB en Q8_0 (610 MB + 600 MB) y unos 1,0 GB en Q4_K_M (378 MB + 600 MB). El adaptador usa SDPA en F32 en el encoder de audio, por lo que conviene reservar margen adicional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema. En CPU tambien es viable gracias al tamano reducido.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en CPU.
- Opciones de despliegue: llama.cpp oficial `v1.1.1` (`b12977`) mediante el adaptador `inference/` incluido (Python puro con ctypes); no requiere PyTorch ni Transformers. El adaptador esta fijado a esa version por dependencia de ABI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El chunking por defecto es de 180 s y la decodificacion es voraz (`temperature=0`), lo que reduce la latencia frente a muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-JA-NSFW-GGUF (este) | 596 M | chunking por pausas, 180 s por defecto | ja | Apache 2.0 | GGUF (llama.cpp) |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | no disponible | no disponible | no disponible | no disponible | safetensors |
| Whisper-Medium | 769 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF |
| Qwen3-0.6B (decodificador de este modelo) | 596 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |

La comparacion con Whisper-Medium es la mas directa en tamano y funcion ASR, pero Whisper no incluye diarizacion nativa ni el ajuste fino para audio adulto en japones. El modelo base OpenMOSS-Team/MOSS-Transcribe-Diarize carece de cuantizaciones GGUF oficiales y de adaptador para llama.cpp, por lo que este fork anade valor en despliegue. No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se ha validado para otros idiomas y la model card declara unicamente `ja`.
- El ajuste fino esta orientado a contenido adulto explicito; el rendimiento en audio SFW multihablante es peor en CER (53,33 % frente a 40,28 % en audio adulto), por lo que no es la mejor opcion para dominios genericos.
- La CER en audio real sigue siendo alta (40,28 % en el conjunto reservado del autor); no es un modelo de precision de nivel produccion para transcripcion general.
- Riesgo de alucinacion en segmentos no hablados, aunque reducido en `v1.1` (14,13 chars/min frente a 40,96 en `v1.0`); conviene filtrar segmentos sin habla.
- El adaptador `inference/` esta fijado a `llama.cpp` `v1.1.1` (`b12977`) por dependencia de ABI; actualizar llama.cpp puede romper la compatibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado a partir de audio adulto puede estar sujeto a normativa local sobre material explicito; el modelo esta marcado como `not-for-all-adultos` en Hugging Face.
- El modelo base y el ajuste fino no documentan sesgos especificos ni composicion del dataset; no hay garantias sobre equidad entre hablantes, acentos o edades.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe usarse para tareas que no sean ASR o diarizacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF
- Modelo base del ajuste fino: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW
- Modelo original OpenMOSS: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- llama.cpp v1.1.1: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
- Binarios llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
