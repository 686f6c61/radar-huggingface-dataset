# KharanHF/cohere-transcribe-2.0-radiance

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) de codigo abierto con 2.000 millones de parametros, desarrollado por Cohere y Cohere Labs como sucesor de `cohere-transcribe-03-2026`. Su innovacion principal es la incorporacion de marcas de tiempo a nivel de palabra mediante un cabezal CTC de 14.965 clases situado en el bloque 8 del encoder, refinado por un cabezal de fronteras de palabra en el bloque 24. Ademas, detecta el idioma hablado y permite generar transcripciones literales (verbatim) o limpias, y funciona como alineador forzado.

La ficha que nos ocupa, `KharanHF/cohere-transcribe-2.0-radiance`, no es un checkpoint de Hugging Face al uso, sino un contenedor autocontenido en formato `RAD2` para el servidor de inferencia [radiance](https://codeberg.org/StillDeadcode/radiance). Empaqueta los pesos en bf16, ambos vocabularios (16.384 tokens para el decodificador y 14.965 para la alineacion), la cadena de tokenizadores y la plantilla de chat en un unico archivo de 4,03 GiB. No se carga con `AutoModelForSpeechSeq2Seq.from_pretrained`, sino sirviendolo con radiance.

Es relevante porque demuestra una via de empaquetado alternativa para modelos ASR con alineacion a nivel de palabra, con un backend de host funcional y una ruta GPU aun pendiente. El rendimiento reportado en los 28 clips de prueba es de 12 transcripciones exactas, sin salidas vacias, y desviaciones de inicio de palabra de 9 ms de media y 28 ms en el peor caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer con RoPE, QK normalization, SwiGLU y RMSNorm; decodificador Transformer ligero con grouped-query attention) |
| Parametros totales | 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos del contenedor); no se documentan otras |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | contenedor `RAD2` propio de radiance (no safetensors ni GGUF); 1.370 tensores en bf16, 4,03 GiB |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura encoder-decoder basada en Conformer. El encoder es un FastConformer con rotary position embeddings, QK normalization, activaciones SwiGLU y RMSNorm, que extrae representaciones acusticas a partir de un espectrograma log-Mel de audio remuestreado a 16 kHz y promediado a mono. El decodificador es un Transformer ligero con grouped-query attention y un vocabulario de 16.384 tokens. La alineacion se obtiene con un cabezal CTC de 14.965 clases en el bloque 8 del encoder, refinado por un cabezal de fronteras de palabra en el bloque 24.

El contenedor de radiance introduce dos transformaciones respecto al checkpoint original. Primero, la batch norm del conformer se pliega en la afinidad por canal propia del modo de evaluacion, de modo que cuatro tensores por bloque (`running_mean`, `running_var`, `weight`, `bias`) pasan a dos vectores; el plegado introduce un error relativo de aproximadamente 1,7e-3 por capa, coherente con el redondeo propio de bf16. Segundo, la plantilla de chat se sustituye por la de radiance, ya que la del checkpoint lee `language` y `transcript_mode` de un bloque de contenido que el mensaje de chat de radiance no transporta; la plantilla horneada es un prompt de seis tokens con el marcador de inicio de palabra como un unico id. De los 1.827 tensores del checkpoint no se escriben dos (`preprocessor.featurizer.fb` y `.db`), que radiance reconstruye desde `processor_config.json`. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Marcas de tiempo a nivel de palabra: el cabezal CTC de 14.965 clases y el cabezal de fronteras de palabra permiten obtener inicio y fin de cada palabra.
- Deteccion automatica del idioma hablado.
- Dos modos de transcripcion: literal (verbatim, tal como se habla) y limpia.
- Alineacion forzada (forced alignment) de transcripciones existentes sobre el audio.
- Entrada de audio por archivo o URL, con remuestreo automatico a 16 kHz y conversion a mono.
- Servicio compatible con la API de transcripciones (`/v1/audio/transcriptions`) con `response_format=verbose_json` y `timestamp_granularities[]=word`; `/v1/chat/completions` devuelve una transcripcion identica byte a byte porque la plantilla esta fijada en el contenedor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Subtitulado y sincronizacion de video: las marcas de tiempo a nivel de palabra permiten generar subtitulos con tiempos de entrada y salida por palabra, utiles para plataformas que exigen sincronizacion fina o para resaltado tipo karaoke.
- Transcripcion de reuniones y actas: el modelo gestiona audio de 14 idiomas y puede alternar entre transcripcion literal y limpia, lo que facilita generar actas legibles a partir de grabaciones con muletillas.
- Alineacion forzada de corpus: dado un texto ya transcrito manualmente, el modelo actua como alineador forzado para obtener los tiempos de cada palabra, util en investigacion linguistica y en la construccion de datasets de voz.
- Indexacion y busqueda de archivos de audio: las transcripciones con marcas de tiempo permiten indexar grabaciones y saltar al instante exacto donde se pronuncia un termino.
- Atencion al cliente y analitica de llamadas: la deteccion de idioma y la transcripcion multilingue permiten procesar llamadas en varios idiomas sin enrutamiento manual previo.
- Accesibilidad: generacion de transcripciones en directo o diferidas para personas con discapacidad auditiva, con marcas de tiempo que permiten seguir el audio.
- Pipeline de datos para entrenamiento de modelos de voz: la alineacion a nivel de palabra y la salida literal facilitan la creacion de corpus etiquetados para TTS y ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion son los de la release del contenedor sobre sus 28 clips de prueba:

| Metrica | Resultado |
|---|---|
| Transcripciones exactas frente a la referencia | 12 de 28 |
| Salidas vacias | 0 |
| Desviacion media de inicio de palabra | 9 ms |
| Desviacion maxima de inicio de palabra | 28 ms (dentro de una trama de espectrograma de 10 ms) |
| Coste de staging de filas del encoder para cross-attention (host) | 26 µs de un paso de 21 ms |
| Error relativo del plegado de batch norm | ~1,7e-3 por capa |

Las discrepancias en los clips restantes son variaciones menores (`Nyaragongo` por `Nyiragongo`, `子供たち` por `子どもたち`, una coma), no fallos de transcripcion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU, ya que el contenedor solo dispone de backend de host; los pesos en bf16 ocupan 4,03 GiB, por lo que en una hipotetica ruta GPU se situarian en torno a esa cifra mas overhead de activaciones.
- GPU recomendadas: no disponible; no hay kernel de tarjeta para dos operaciones necesarias (masked group norm sobre el clip completo y subframe expansion).
- Cabe en GPU consumer: no disponible por la ausencia de ruta GPU.
- Opciones de despliegue: servidor radiance (unico soportado por este contenedor); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de decodificacion de 21 ms en host, con 26 µs dedicados al staging de filas del encoder para la cross-attention; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo por palabra | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0 (este, via radiance) | 2B | 14 | Si (CTC + cabezal de fronteras) | apache-2.0 | Contenedor RAD2, solo host |
| Cohere Transcribe 2 Nano | 450M | 14 (mismas funciones) | Si | no disponible | Hugging Face (CohereLabs) |
| cohere-transcribe-03-2026 | no disponible | no disponible | No documentado | no disponible | Hugging Face (CohereLabs) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El contenedor no se carga con `AutoProcessor` ni `AutoModelForSpeechSeq2Seq`; los ejemplos de transformers de la model card describen el release upstream, no este archivo.
- Solo hay backend de host: no existe ruta GPU porque faltan kernels para la masked group norm sobre el clip completo y la subframe expansion.
- La plantilla de chat esta fijada en el contenedor; una peticion no puede elegir otra, y `/v1/chat/completions` devuelve exactamente la misma transcripcion que `/v1/audio/transcriptions`.
- El plegado de batch norm introduce un error relativo de ~1,7e-3 por capa, aunque el autor lo atribuye al redondeo propio de bf16.
- En los 28 clips de prueba solo 12 transcriben exactamente; las diferencias son menores pero existen (nombres propios, kanji y puntuacion).
- No se documentan sesgos conocidos, riesgo de alucinacion medido, limites de contexto ni restricciones adicionales de la licencia apache-2.0 para uso comercial.
- La re-proyeccion de claves y valores de la cross-attention en cada paso (coste estimado de un tercio a la mitad de un paso de decodificacion) queda como trabajo pendiente para la ruta GPU.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/KharanHF/cohere-transcribe-2.0-radiance
- Modelo upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo hermano Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Servidor radiance: https://codeberg.org/StillDeadcode/radiance
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
