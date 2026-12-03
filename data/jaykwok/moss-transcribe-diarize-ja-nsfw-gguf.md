# jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF

## Resumen

MOSS-Transcribe-Diarize-JA-NSFW-GGUF es una distribucion en formato GGUF del modelo jaykwok/MOSS-Transcribe-Diarize-JA-NSFW, un sistema de reconocimiento automatico del habla (ASR) con diarizacion de hablantes especializado en japones. El modelo deriva del trabajo original OpenMOSS-Team/MOSS-Transcribe-Diarize y ha sido ajustado por el autor jaykwok para mejorar el rendimiento en audio adulto en japones, incluyendo una mejora sustancial en la recuperacion de vocabulario explicito y en la reduccion de alucinaciones sobre segmentos no hablados.

La arquitectura combina un codificador de audio basado en Whisper-Medium con fusion temporal 4x y un adaptador VQ, acoplado a un decodificador de lenguaje Qwen3-0.6B. El conjunto suma aproximadamente 596 millones de parametros y se distribuye como pesos cuantizados en GGUF para su uso con llama.cpp, junto con un adaptador en Python puro basado en ctypes que permite ejecutar la inferencia sobre las librerias oficiales de ggml-org sin necesidad de PyTorch ni Transformers.

Su relevancia practica radica en dos factores: por un lado, ofrece transcripcion con etiquetado de hablantes y salida en SRT/JSON sobre hardware modesto gracias a las cuantizaciones de 4 a 8 bits; por otro, su ajuste especifico para contenido adulto en japones lo hace adecuado para nichos donde los modelos ASR genericos presentan alta tasa de error y alucinaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Whisper-Medium con fusion temporal 4x y adaptador VQ, acoplado a decodificador Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M; proyector de audio en BF16 y F16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder multimodal. El codificador de audio es un Whisper-Medium con fusion temporal 4x y un adaptador VQAdaptor que proyecta las representaciones acusticas al espacio del decodificador. Este ultimo es un Qwen3-0.6B que genera la transcripcion intercalando anclas temporales digitales cada 5 segundos, lo que permite alinear el texto con marcas de tiempo y facilitar la diarizacion.

La inferencia en el adaptador incluido ejecuta el codificador de audio directamente sobre el backend GGML usando atencion SDPA en F32 puro (ggml_soft_max_ext), lo que evita el desbordamiento de atencion en FP16 en las capas profundas de Whisper. La decodificacion es greedy (temperature=0) con repetition_penalty=1.10, replicando el comportamiento de Hugging Face. El modelo base fue ajustado por el autor para contenido adulto en japones; la model card reporta mejoras en CER sobre audio real adulto (de 49,82% a 40,28%), en MAE de hablante (de 0,33 a 0,17) y en recall de palabras explicitas (de 59,6% a 99,3%), a costa de un ligero empeoramiento en corpus genericos como JSUT y ReazonSpeech. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Reconocimiento automatico del habla en japones con salida de texto transcrito.
- Diarizacion de hablantes: etiqueta segmentos por hablante (S01, S02, etc.) y reporta MAE de hablante de 0,17 en el conjunto de evaluacion adulto.
- Generacion de marcas de tiempo mediante anclas temporales cada 5 segundos.
- Salida estructurada en formato SRT y JSON.
- Chunking automatico basado en pausas para audio largo (configurable con --chunk-max-s, por defecto 180 s).
- Soporte de hotwords para sesgar el reconocimiento hacia vocabulario especifico (--hotwords).
- Procesamiento de audio en multiples formatos (WAV nativo; MP3, MP4, MKV via ffmpeg).
- Ejecucion en CPU o GPU (CUDA) mediante llama.cpp.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Transcripcion de contenido adulto en japones: el ajuste especifico eleva el recall de vocabulario explicito al 99,3% y reduce las alucinaciones sobre segmentos no hablados en un 65,5%, lo que lo hace adecuado para catalogar y subtitular este tipo de material con fidelidad.
- Generacion de subtitulos SRT con etiquetas de hablante: la salida directa en SRT con --speaker-labels permite producir subtitulos listos para publicacion en plataformas que requieren identificacion de interlocutores.
- Diarizacion de entrevistas y podcasts en japones: el modelo separa hablantes y produce JSON estructurado con marcas temporales, util para pipelines de postproduccion y busqueda dentro del audio.
- Transcripcion de reuniones y actas: el chunking por pausas permite procesar grabaciones largas en hardware de consumo, generando texto alineado temporalmente para su volcado a sistemas de gestion documental.
- Analisis de corpus audiovisual para investigacion: la salida JSON con timestamps y hablantes facilita el analisis cuantitativo de turnos de palabra y duraciones en estudios de linguistica o sociologia.
- Moderacion y clasificacion de audio: la reduccion de falsos positivos en segmentos no hablados (0 en el conjunto SFW multi-hablante) permite usar el modelo como primer filtro para detectar contenido hablado antes de aplicar clasificadores posteriores.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (378 MB) y Q8_0 (610 MB) permiten ejecutar la transcripcion en GPUs de consumo o incluso en CPU, sin dependencia de PyTorch.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Base MOSS | JA-NSFW v1.1 |
|---|---|---|---|
| Audio adulto real en japones (12 clips) | CER micro / MAE de hablante | 49,82% / 0,33 | 40,28% / 0,17 |
| Audio adulto real en japones (12 clips) | Recall de palabras explicitas | 59,6% | 99,3% |
| Multi-hablante SFW (4 clips) | CER micro / falsos positivos | 56,70% / 0 | 53,33% / 0 |
| Voz adulta multi-hablante publica (Eroge-V2, 4 streams) | CER micro / truncamientos | 24,77% / 0 | 22,48% / 0 |
| JSUT / ReazonSpeech (30 clips cada uno) | CER micro | 10,80% / 18,97% | 11,99% / 20,97% |
| Suite de 4 peliculas largas no vistas (68 chunks, 3,11 h) | Alucinacion no hablada (chars/min) / etiquetas de evento | 40,96 / 259 (v1.0) | 14,13 / 0 |

## Requisitos de hardware

- VRAM estimada: el decodificador Q4_K_M ocupa 378 MB y Q8_0 610 MB; el proyector de audio requiere 600 MB adicionales en BF16 o F16. El total en Q8_0 con proyector BF16 ronda 1,2 GB, y en BF16 completo unos 1,72 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para las cuantizaciones pequenas; para BF16 completo se recomienda 4 GB o mas. Funciona en A100, H100, RTX 4090 y GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante) e incluso en CPU, dado el reducido tamano del modelo.
- Opciones de despliegue: llama.cpp oficial v1.1.0 (b12774) mediante el adaptador Python incluido basado en ctypes; requiere las librerias ggml-base, ggml, llama y los backends correspondientes. No se menciona soporte para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El chunking por defecto es de 180 s y la decodificacion es greedy, lo que prioriza determinismo sobre velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-JA-NSFW-GGUF | 596 M | no disponible | ja | Apache 2.0 | GGUF |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | no disponible | no disponible | no disponible | no disponible | safetensors |
| Whisper-Medium | 769 M | 30 s de audio por ventana | multilingue | MIT | safetensors, GGUF, etc. |
| Qwen3-0.6B (componente decodificador) | 596 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |

La comparacion con Whisper-Medium es la mas directa por tamano y por compartir el codificador de audio. La diferencia principal es que este modelo anade diarizacion y un decodificador de lenguaje que permite marcas temporales y salida estructurada, ademas del ajuste especifico para japones adulto. No se dispone de datos de benchmarks comparativos con Whisper-Medium en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; no soporta otros idiomas de forma fiable.
- El ajuste esta orientado a contenido adulto, lo que puede introducir sesgos hacia ese dominio y degradar ligeramente el rendimiento en corpus genericos (el CER en JSUT sube de 10,80% a 11,99% y en ReazonSpeech de 18,97% a 20,97%).
- Contenido marcado como not-for-all-adultes: no apto para todos los publicos; requiere filtrado si se despliega en entornos abiertos.
- Riesgo de alucinacion en segmentos no hablados, aunque reducido respecto a v1.0 (de 40,96 a 14,13 chars/min en la suite de peliculas).
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el dominio de aplicacion pueden estar sujetos a normativa adicional segun la jurisdiccion.
- El adaptador de inferencia esta fijado a la version v1.1.0 (b12774) de llama.cpp por dependencia de ABI via ctypes; actualizaciones de llama.cpp pueden romper la compatibilidad.
- No se dispone de informacion sobre sesgos demograficos, de genero o de otro tipo en la model card.
- El CER en audio adulto real sigue siendo elevado (40,28%), por lo que la transcripcion puede requerir revision humana en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW-GGUF
- Modelo base: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-NSFW
- Modelo original: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- llama.cpp release v1.1.0: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0
