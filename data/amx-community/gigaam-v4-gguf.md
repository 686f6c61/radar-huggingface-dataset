# amx-community/GigaAM-v4-GGUF

## Resumen

GigaAM-v4 es un modelo de reconocimiento automático del habla (ASR) desarrollado por ai-sage, orientado principalmente al ruso con soporte adicional de inglés. Esta ficha cubre la distribución GGUF publicada por amx-community, que empaqueta el modelo original para el runtime audio.cpp, una implementación en C++ sobre ggml que no requiere Python, PyTorch ni cuDNN. El resultado es un modelo de 237 millones de parámetros que puede ejecutarse íntegramente en CPU, con soporte de streaming y marcas de tiempo a nivel de palabra.

La relevancia de este empaquetado reside en la eficiencia de despliegue: en una CPU de servidor con Intel AMX procesa audio unas 100 veces más rápido que en tiempo real, y en un solo núcleo mantiene el ritmo del habla en vivo. Incluye dos cabezas de decodificación (RNN-T y CTC), cada una con variantes `e2e` (puntuación y mayúsculas) y `raw` (texto en minúsculas sin puntuación), además de un modelo VAD propio para segmentar audio largo.

La licencia MIT del modelo base facilita su integración en productos comerciales. El repositorio ocupa 2,3 GB e incluye cuantizaciones Q8_0 y F16, lo que permite elegir entre máxima fidelidad respecto a la referencia PyTorch o la mitad de tamaño con una degradación mínima (0,3-0,5 % de palabras distintas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con decodificadores RNN-T y CTC (familia `gigaam_asr`) |
| Parametros totales | 237.423.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks de 160, 320 o 640 ms en streaming) |
| Tipos de cuantizacion | Q8_0 (matrices del encoder) y F16 |
| Idiomas soportados | ruso, inglés |
| Licencia | MIT |
| Formato de pesos | GGUF (para audio.cpp); pesos originales en safetensors en el modelo base |
| Tamano del repo | 2,3 GB |
| Muestreo de audio | cualquier frecuencia de muestreo y número de canales |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder típico de ASR: un encoder Transformer procesa las características acústicas y alimenta dos cabezas de decodificación alternativas. La cabeza RNN-T (transductor recurrente neuronal) permite decodificación en streaming con alineamiento temporal, mientras que la cabeza CTC ofrece una alternativa más simple y rápida. Ambas cabezas se distribuyen en dos variantes: `e2e`, que produce texto con puntuación y mayúsculas, y `raw`, que genera minúsculas sin puntuación.

El empaquetado GGUF de amx-community preserva la fidelidad numérica del checkpoint original: los ficheros F16 generan transcripciones idénticas byte a byte a la implementación de referencia en PyTorch (`modeling_gigaam.py` en CPU fp32) en 24 de 24 clips offline, y en streaming el texto coincide con `GigaAMStreaming` en 48 de 48 ejecuciones. La cuantización Q8_0 aplica cuantización de 8 bits solo a las matrices del encoder, manteniendo el resto en el formato original. La build de amx-community añade además activación automática de Intel AMX en CPUs Sapphire Rapids o posteriores, con una mejora de velocidad de 1,66× en modo offline. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento de voz offline sobre ficheros de audio completos, con salida de texto plano.
- Reconocimiento en streaming con chunks de 160, 320 o 640 ms y detección de fin de frase mediante VAD (`endpoint_silence_ms`).
- Marcas de tiempo a nivel de palabra (`return_timestamps=true`).
- Dos cabezas de decodificación seleccionables: RNN-T (por defecto, mejor calidad) y CTC (más ligera).
- Dos modos de salida por cabeza: `e2e` con puntuación y mayúsculas, `raw` en minúsculas sin puntuación.
- Segmentación de audio largo mediante el modelo VAD propio de GigaAM, con fronteras de segmento idénticas a `transcribe_longform`.
- Acepta cualquier frecuencia de muestreo y número de canales sin preprocesado manual.
- En la build de amx-community: confianza por palabra, hotwords, beam search y ambas cabezas en una sola pasada.
- Servicio HTTP compatible con la ruta `/v1/audio/transcriptions` de estilo OpenAI mediante `audiocpp_server`.
- Capacidades multilingües limitadas a ruso e inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo procesa audio largo segmentándolo con su VAD propio y genera texto con puntuación y marcas de tiempo por palabra, lo que facilita la revisión y la búsqueda dentro de la transcripción.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra y el modo streaming permiten generar subtítulos sincronizados sin necesidad de GPU, ejecutando el modelo en el mismo servidor de codificación.
- Asistentes de voz en vivo: con chunks de 160 ms y una latencia de unos 0,11 s desde el fin de frase hasta el texto completo, el modelo es adecuado para dictado y comandos por voz en aplicaciones de escritorio o móviles.
- Despliegue en dispositivos sin GPU: el modelo cabe en un vCPU con 1 GB de memoria (RSS pico de 0,31 GB) manteniendo 5× de margen en streaming, lo que habilita transcripción en entornos edge o contenedores pequeños.
- Procesamiento por lotes de archivos de audio: en una CPU Xeon con AMX, un pódcast en inglés de 40 minutos se transcribe en 14 s incluyendo la carga del modelo, lo que permite pipelines de ingestión de audio a gran escala.
- Integración en servicios backend existentes: `audiocpp_server` expone una API compatible con OpenAI, de modo que aplicaciones que ya consumen ese formato pueden cambiar de proveedor sin modificar el cliente.
- Transcripción bilingüe ruso-inglés: útil en entornos corporativos o académicos donde se alternan ambos idiomas, con WER de 4,36 % en ruso y 4,92 % en inglés sobre FLEURS.

## Benchmarks y rendimiento

Calidad (WER sobre los conjuntos de test completos de FLEURS, cabeza `e2e`, Q8_0, normalizadores de Whisper):

| Idioma | WER sin AMX | WER con AMX |
|---|---|---|
| Ruso | 4,36 % | 4,34 % |
| Inglés | 4,92 % | 4,86 % |

Velocidad:

| Máquina | Tarea | Tiempo |
|---|---|---|
| Xeon Gold 5412U, 24 hilos | Pódcast inglés de 40 min, Q8_0, proceso completo con carga | 23,2 s (upstream); 14,0 s con AMX |
| RTX 5060 Ti (CUDA) | Audio ruso de 10 min, Q8_0, proceso completo | 4,6 s (16 s en 12 hilos de un i7-10700K) |
| AMD Ryzen 9 5950X, 14 hilos (AVX2) | Audio ruso de 10 min, Q8_0 / F16 | 10,1 s / 8,3 s |
| Xeon Gold 5412U, 1 hilo | Streaming, chunks de 160 ms, Q8_0 + AMX | 25 ms por chunk (RTF 0,16) |
| 1 vCPU limitado a 1 GB | Streaming, chunks de 160 ms, Q8_0 + AMX | Mantiene el ritmo con 5× de margen; RSS pico 0,31 GB |

Fidelidad respecto a la referencia PyTorch (ficheros F16): transcripciones idénticas byte a byte en 24 de 24 clips offline; 134 de 134 chunks de una charla rusa de 50 minutos y 260 de 262 chunks de un pódcast de 97 minutos (los dos restantes difieren solo en puntuación); streaming idéntico en 48 de 48 ejecuciones. En Metal (Apple M1) el factor de tiempo real es 0,135 / 0,10 / 0,08 en streaming a 160 / 320 / 640 ms y 0,05 offline.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, los ficheros Q8_0 y F16 ocupan menos de 500 MB, por lo que caben holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 5060 Ti verificada con CUDA 13.3 en Linux (requiere el PR #1497 de audio.cpp upstream); Apple M1 verificada con backend Metal en la build de amx-community.
- CPU: Intel Xeon con AVX-512 y AMX (Sapphire Rapids o posterior) para máximo rendimiento; AMD Ryzen con AVX2 funciona sin AMX con un coste de velocidad moderado.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 4 GB de VRAM; también en CPU de un solo núcleo para streaming en vivo.
- Opciones de despliegue: `audiocpp_cli` (CLI), `audiocpp_server` (API compatible con OpenAI), backend CPU, Metal o CUDA; build upstream de audio.cpp o fork amx-community (rama `amx`) para funcionalidades extendidas.
- Latencia y throughput: 25 ms por chunk de 160 ms en un solo hilo con AMX (RTF 0,16); unos 0,11 s desde el fin de frase hasta el texto completo con chunks de 160 o 320 ms y 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Despliegue |
|---|---|---|---|---|---|
| GigaAM-v4 (este) | 237 M | ruso, inglés | streaming 160/320/640 ms; offline sin límite práctico con VAD | MIT | CPU, Metal, CUDA vía audio.cpp |
| GigaAM-Multilingual-v2 | no disponible | 21 idiomas | no disponible | no disponible | GGUF para audio.cpp (audio-cpp/audio.cpp-gguf) |
| GigaAM-v3 | no disponible | no disponible | no disponible | no disponible | GGUF para audio.cpp (audio-cpp/audio.cpp-gguf) |
| GigaAM-v4 para CrispASR | 237 M (mismo checkpoint) | ruso, inglés | no disponible | MIT | GGUF con layout propio, una cabeza por fichero (cstr/gigaam-v4-GGUF) |

No se han publicado en la información disponible resultados comparativos frente a modelos ASR de otros desarrolladores (Whisper, etc.).

## Limitaciones y advertencias

- Cobertura lingüística restringida a ruso e inglés; no es un modelo multilingüe general.
- El WER en inglés (4,92 %) es ligeramente superior al de ruso (4,36 %), lo que sugiere un entrenamiento centrado en ruso.
- Las funcionalidades avanzadas (CTC, confianza por palabra, hotwords, beam search, VAD propio, AMX) requieren la build de amx-community; el upstream de audio.cpp solo soporta RNN-T offline y streaming.
- En CUDA, la cuantización Q8_0 introduce divergencias de 4-5 palabras por cada ~1.090 respecto a la referencia (redondeo distinto de las matmuls en GPU); usar F16 si se requiere fidelidad estricta.
- En Metal, la puntuación y las mayúsculas pueden diferir en algunos puntos respecto a la CPU x86, aunque las palabras coinciden.
- El decodificador RNN-T token a token domina el tiempo de proceso en GPU (0,7 s de encoder frente al resto en el decodificador), lo que limita el beneficio de acelerar solo el encoder.
- Riesgo de alucinación en audio con ruido, música o habla solapada: no se han publicado métricas específicas en la información disponible.
- No se han publicado datos sobre sesgos demográficos o acústicos del modelo base.
- Aunque la licencia es MIT, conviene verificar las condiciones del checkpoint original ai-sage/GigaAM-v4 antes de un uso comercial a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/amx-community/GigaAM-v4-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- audio.cpp upstream: https://github.com/0xShug0/audio.cpp
- Fork amx-community de audio.cpp: https://github.com/amx-community/audio.cpp
- Documentación del modelo en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/gigaam_asr.md
- PR #1473 (streaming y timestamps en upstream): https://github.com/0xShug0/audio.cpp/pull/1473
- PR #1497 (soporte CUDA): https://github.com/0xShug0/audio.cpp/pull/1497
- GGUFs de otras versiones de GigaAM: https://huggingface.co/audio-cpp/audio.cpp-gguf
- GigaAM-v4 para CrispASR: https://huggingface.co/cstr/gigaam-v4-GGUF
- CrispASR: https://github.com/CrispStrobe/CrispASR
