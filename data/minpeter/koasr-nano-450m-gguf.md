# minpeter/koasr-nano-450m-gguf

## Resumen

KoASR-Nano-450M GGUF es la distribucion cuantizada del modelo de reconocimiento automatico del habla (ASR) `minpeter/koasr-nano-450m` en su version V4.0, desarrollado por el usuario minpeter como parte de la KoASR Commercial-Safe Korean ASR Suite. El modelo resuelve la transcripcion de audio en coreano con soporte de code-switching hacia ingles, japones y chino, incorporando de forma nativa la eliminacion de muletillas y tartamudeos tipicos del habla espontanea. Con 456 millones de parametros, esta disenado para inferencia en dispositivo (on-device) y entornos con recursos limitados.

La relevancia actual del modelo radica en su licencia Apache-2.0 limpia, sin derivados de datasets con restricciones no comerciales (el autor indica 0% AI Hub y 0% CC-BY-NC), lo que lo hace apto para uso comercial sin las ataduras habituales de otros modelos ASR coreanos. Ademas, preserva marcas de tiempo a nivel de palabra con resolucion de 10 ms y ofrece modos de salida `clean` y `verbatim`.

El artefacto publicado aqui es exclusivamente GGUF, pensado para el runtime `transcribe.cpp` y la aplicacion de dictado `hex`, en cuantizaciones Q8_0 y BF16. El modelo base en safetensors se aloja en el repositorio `minpeter/koasr-nano-450m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `cohere-transcribe`; mapeo de tensores `cohere_v2` con cabecera CTC) |
| Parametros totales | 456.018.823 (455.985.527 + 14.716 tokens de vocabulario de alineacion CTC) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tensores `ts.*` en F32) y BF16 (tensores `ts.*` en F32) |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), chino (zh); con code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime `transcribe.cpp` / `hex`); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el mapeo de tensores se corresponde con `cohere_v2` y que el modelo incorpora una cabecera de alineacion CTC con un vocabulario de 14.716 tokens. El artefacto GGUF conserva 33 tensores de alineacion forzada (`ts.*`) con resolucion temporal de 10 ms fijados en F32 para no degradar la precision de las marcas de tiempo. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el tratamiento diferenciado de los tensores de alineacion temporal: aunque el resto del modelo se cuantiza a Q8_0, los 33 tensores de marcas de tiempo se mantienen en F32, lo que permite preservar marcas de palabra a 10 ms pese a la compresion. El autor declara que no requiere supresion externa de tokens (0 de 290 alucinaciones de silencio y 0 fugas de caracteres CJK de forma nativa).

## Capacidades

- Transcripcion de voz a texto en coreano con soporte de code-switching hacia ingles, japones y chino.
- Eliminacion nativa de muletillas y tartamudeos en coreano (modo `clean`), preservandolos en modo `verbatim`.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Salida sin puntuacion mediante el modo `nopnc` (el autor declara 0,0000% de fuga de puntuacion).
- Estilo de salida conmutable: `clean` y `verbatim` con diff de tachado a nivel de palabra.
- Deteccion de idioma automatica o forzada (`ko` o Auto).
- Sin soporte documentado de tool calling, function calling, agentes ni capacidades multimodales mas alla del audio.

## Casos de uso

- Dictado por voz en escritorio: integrado en la aplicacion `hex` (macOS, Linux, Windows), el modelo transcribe dictado en coreano en tiempo real eliminando muletillas, con un consumo de memoria de unos 505 MiB en Q8_0, adecuado para equipos sin GPU dedicada.
- Transcripcion de reuniones y entrevistas: el modo `verbatim` conserva el habla literal y las marcas de tiempo de 10 ms permiten alinear la transcripcion con el audio para posteriores busquedas o subtitulado.
- Generacion de subtitulos: las marcas de tiempo a nivel de palabra facilitan la creacion de subtitulos sincronizados en produccion de video en coreano.
- Limpieza de transcripciones espontaneas: el modo `clean` reduce un 71,0% de muletillas segun la benchmark del autor, util para convertir grabaciones informales en texto legible para documentacion o actas.
- Procesamiento por lotes en servidores sin GPU: con 503 MiB en disco y 505 MiB de RSS en CPU, el modelo puede desplegarse en contenedores o entornos edge para transcribir grandes volumenes de audio coreano.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo real en dispositivos de gama baja gracias a su reducido consumo de memoria y a la inferencia en CPU con 4 hilos.
- Atencion al cliente con audio: transcripcion de llamadas en coreano con code-switching a ingles para su posterior analisis, con licencia Apache-2.0 que permite uso comercial.

## Benchmarks y rendimiento

El autor publica una comparativa en CPU (AMD Ryzen Threadripper PRO 3945WX, 4 hilos) frente a `mlboydaisuke/qwen3_asr_1.7b_ko-LiteRT` en INT8:

| Runtime / artefacto | Licencia | Huella en disco | Memoria pico (RSS) | Tiempo en CPU (4 hilos) | KoCER con limpieza (Gate 6B) | Marcas de tiempo |
|---|---|---|---|---|---|---|
| koasr-nano-450m-v4-Q8_0.gguf | Apache-2.0 | 503,35 MiB | 505,01 MiB | 11,24 s | 11,78% (71,0% muletillas eliminadas) | Si (10 ms) |
| koasr-nano-450m-v4-BF16.gguf | Apache-2.0 | 898,27 MiB | 2.640,52 MiB | 11,08 s | 11,78% | Si (10 ms) |
| qwen3_asr_1.7b_ko-LiteRT INT8 | Derivado de AI Hub | 2.568,37 MiB | 4.341,80 MiB | 17,15 s | 14,70% (25,0% muletillas eliminadas) | No |

Los audios de prueba fueron `airpods_0087.wav` (4,67 s) y `x1c_hex_0466.opus` (7,25 s). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en Q8_0 el consumo de memoria es de aproximadamente 505 MiB de RSS y en BF16 de unos 2.640 MiB.
- GPU recomendadas: no se especifican; el autor menciona soporte Metal y Vulkan en `hex` para Q8_0, ademas de CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada; el artefacto Q8_0 ocupa 503,35 MiB en disco.
- Opciones de despliegue: `transcribe.cpp` (CLI `transcribe-cli`) y la aplicacion `hex`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,24 s de tiempo total en CPU con 4 hilos para los dos audios de prueba (4,67 s y 7,25 s); el autor indica que es 1,53 veces mas rapido que la alternativa LiteRT INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Huella en disco | Marcas de tiempo |
|---|---|---|---|---|---|---|
| koasr-nano-450m-v4 (este) | 456 M | ko, en, ja, zh | Apache-2.0 | GGUF | 503,35 MiB (Q8_0) | Si (10 ms) |
| qwen3_asr_1.7b_ko-LiteRT INT8 | 1,7 B (aprox.) | ko | Derivado de AI Hub | LiteRT | 2.568,37 MiB | No |
| Modelo base minpeter/koasr-nano-450m | 456 M | ko, en, ja, zh | Apache-2.0 | safetensors | no disponible | Si (10 ms) |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para coreano; el rendimiento en ingles, japones y chino se limita al code-switching y no se documenta de forma independiente.
- No se publican datos sobre sesgos demograficos, acentos regionales ni robustez ante ruido ambiental.
- Riesgo de alucinacion en silencios: el autor declara 0 de 290 casos, pero es una medicion propia y no verificada de forma independiente.
- La arquitectura y los datos de entrenamiento no estan detallados, lo que dificulta auditar el comportamiento en dominios especificos.
- Aunque la licencia es Apache-2.0 y el autor declara 0% de datasets restringidos, la procedencia de los datos debe verificarse en `DATA_ATTRIBUTION.md` antes de un uso comercial critico.
- Depende del runtime `transcribe.cpp` y la aplicacion `hex`; no hay soporte documentado para otros motores de inferencia, lo que limita la portabilidad.
- No dispone de soporte de tool calling, agentes ni otras capacidades mas alla de ASR.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Modelo base en Hugging Face: https://huggingface.co/minpeter/koasr-nano-450m
- Coleccion KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
- Repositorio `hex`: https://github.com/anomalyco/hex
