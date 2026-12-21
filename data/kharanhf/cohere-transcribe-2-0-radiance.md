# KharanHF/cohere-transcribe-2.0-radiance

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.000 millones de parámetros, desarrollado por Cohere y Cohere Labs como sucesor de `cohere-transcribe-03-2026`. Su rasgo diferencial es que, además de transcribir, genera marcas de tiempo a nivel de palabra, detecta el idioma hablado y puede producir transcripciones literales (verbatim) o limpias, funcionando también como alineador forzado (forced aligner). Soporta 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.

La ficha describe el repositorio `KharanHF/cohere-transcribe-2.0-radiance`, que no es un checkpoint estándar de Hugging Face sino un contenedor autocontenido de 4,03 GiB en formato propio `RAD2` para el runtime radiance. Incluye los pesos en bf16 (1370 tensores), dos vocabularios (16.384 tokens de decodificador y 14.965 de alineamiento), la cadena de tokenización y la plantilla de chat en un único fichero. El modelo subyacente es un encoder-decoder de tipo conformer con decodificador autorregresivo, y el contenedor añade una cabeza CTC de 14.965 clases en el bloque 8 del encoder más una cabeza de frontera de palabra en el bloque 24 para refinar los tiempos.

Es relevante porque combina ASR multilingüe de tamaño medio con alineamiento temporal a nivel de palabra fiable (desviación media de 9 ms y máxima de 32 ms respecto a la referencia en los 28 clips de prueba del release), algo habitualmente resuelto con modelos separados, y todo bajo licencia Apache 2.0 con pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder conformer (encoder con bloques conformer y decodificador autorregresivo); cabezas adicionales CTC de 14.965 clases (bloque 8) y de frontera de palabra (bloque 24) |
| Parametros totales | 2B (modelo base Cohere Transcribe 2); 1370 tensores en el contenedor radiance |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | bf16 en el contenedor `RAD2`; no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `RAD2` (contenedor propietario de radiance, 4,03 GiB); no carga con `AutoModelForSpeechSeq2Seq.from_pretrained` |

Datos adicionales del contenedor: vocabulario del decodificador de 16.384 tokens, vocabulario de alineamiento de 14.965 tokens, 1370 pesos en bf16, tamaño del repo en Hugging Face de 4,3 GB. Dos de los 1827 tensores del checkpoint original no se escriben (`preprocessor.featurizer.fb` y `.db`, el banco de filtros del extractor de características, que radiance reconstruye desde `processor_config.json`).

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo conformer: el encoder procesa el audio con módulos de convolución y atención, y el decodificador genera la transcripción de forma autorregresiva. Sobre esta base, el modelo incorpora dos cabezas especializadas para el alineamiento temporal: una cabeza CTC de 14.965 clases situada en el bloque 8 del encoder produce el alineamiento inicial, y una cabeza de frontera de palabra en el bloque 24 lo refina. El encoder emplea atención con `head_dim` 160 (8 cabezas sobre dimensión 1280), normalización de batch en el conformer, 48 módulos de convolución k9 y cuatro convoluciones dilatadas en la cabeza de frontera.

En el contenedor radiance se aplican dos transformaciones respecto al checkpoint original. Primero, la normalización de batch del conformer se pliega (fold) en la afinidad por canal propia del modo evaluación, convirtiendo cuatro tensores por bloque (`running_mean`, `running_var`, `weight`, `bias`) en dos vectores; el plegado introduce un error relativo de aproximadamente 1,7e-3 por capa, atribuible al redondeo bf16 de las constantes plegadas. Segundo, la plantilla de chat es la de radiance y no la del checkpoint: es un prompt de seis tokens consultado token a token para que el marcador de inicio de palabra sea un único id.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El modelo base tiene un hermano menor, Cohere Transcribe 2 Nano, con 450M parámetros y las mismas funcionalidades.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con detección automática del idioma hablado.
- Marcas de tiempo a nivel de palabra (word timestamps) mediante `timestamp_granularities[]=word`, con precisión de 9 ms de media y 32 ms en el peor caso frente a la referencia en los 28 clips de prueba.
- Alineamiento forzado (forced alignment) de texto y audio.
- Dos modos de transcripción: literal (verbatim, tal como se habla) y limpia.
- Compatibilidad con la API de OpenAI: expone `/v1/audio/transcriptions` con `response_format=verbose_json` y `/v1/chat/completions`, que devuelve una transcripción idéntica byte a byte porque la plantilla está fijada en el contenedor.
- Ejecución en GPU AMD (probada en Radeon AI PRO R9700, `gfx1201`) con kernels propios: `attn_dense`, `conv2d` con `groups`, `conv1d_dw` simétrico, `qk_norm_rope` en forma neox con `rot/2 = 80`, `conv1d` con stride uno y padding, más `subframe_expand` y `seg_groupnorm`.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Subtitulado y transcripción de vídeo con marcas de tiempo por palabra: el modelo devuelve inicios y finales por palabra con precisión de milisegundos, lo que permite generar subtítulos SRT/VTT sincronizados sin un alineador externo.
- Actas y notas de reuniones multilingües: con detección automática de idioma y 14 idiomas soportados, puede transcribir reuniones donde se mezclan hablantes de distintos idiomas y elegir entre transcripción literal o limpia según el uso.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra permiten construir índices a nivel de palabra sobre horas de audio y saltar al instante exacto de una consulta.
- Atención al cliente y call centers: transcripción de llamadas con tiempos por palabra para analítica de conversación, cumplimiento normativo y búsqueda en grabaciones.
- Alineamiento forzado en pipelines de datos de voz: el modelo actúa como forced aligner para etiquetar corpus de audio con transcripciones conocidas, útil en la preparación de datasets de TTS o ASR.
- Despliegue en infraestructura AMD: al ejecutarse con kernels propios en `gfx1201`, cubre entornos con GPU AMD Radeon AI PRO R9700 donde las pilas CUDA no están disponibles.
- Integración como servicio compatible con OpenAI: la API `/v1/audio/transcriptions` permite sustituir proveedores externos en aplicaciones existentes sin cambiar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER en Common Voice, FLEURS, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas internas del contenedor radiance frente a la referencia:

| Metrica | Resultado |
|---|---|
| Transcripciones exactas (28 clips de prueba) | 12 de 28 exactas; ninguna vacía |
| Desviacion de inicio de palabra (host) | 9 ms de media, 32 ms en el peor caso |
| Desviacion de inicio de palabra (GPU AMD R9700) | 2,3 ms de media sobre 924 palabras; todos los recuentos de palabras idénticos |
| Desviacion frente a la referencia en GPU | 10 ms de media, 39 ms en el peor caso |
| Coste de staging del encoder por paso de decodificacion | 26 µs de un paso de 21 ms en host |
| Precision de plegado de batch norm | Error relativo ~1,7e-3 por capa |

Las diferencias en los clips no exactos son variaciones menores de transcripción (por ejemplo `Nyaragongo` por `Nyiragongo`, `子供たち` por `子どもたち`, o una coma).

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 4,03 GiB en bf16, por lo que se necesita aproximadamente 4-5 GB de VRAM para los pesos más el estado de activaciones y caché del decodificador.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`) es la GPU validada en el release; no se documentan pruebas en NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no hay datos específicos; con ~4 GB de pesos en bf16 es plausible en GPUs de consumo con 8 GB o más, pero no está verificado en la información proporcionada.
- Opciones de despliegue: el contenedor `RAD2` solo se sirve con radiance (servidor compatible con la API de OpenAI en el puerto 8321); no carga con `transformers` pese a que la model card incluya fragmentos de `AutoProcessor`/`AutoModelForSpeechSeq2Seq` referidos al release upstream. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de decodificacion de 21 ms en host; en GPU AMD el cross-attention re-proyecta claves y valores en cada paso, lo que supone entre un tercio y la mitad de un paso de decodificacion con 25 s de audio (el caché por secuencia es trabajo pendiente).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps por palabra | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 | 2B | 14 | Si (CTC + cabeza de frontera) | Apache 2.0 | Pesos abiertos (contenedor radiance) |
| Cohere Transcribe 2 Nano | 450M | 14 (mismas funciones) | Si | Apache 2.0 | Pesos abiertos |
| `cohere-transcribe-03-2026` | No disponible | No disponible | No documentado | No disponible | Predecesor en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (Whisper, Parakeet, Canary, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un checkpoint de Hugging Face: los fragmentos de `AutoProcessor.from_pretrained` y `AutoModelForSpeechSeq2Seq.from_pretrained` de la model card no cargan este fichero; solo funciona con el runtime radiance en formato `RAD2`.
- El contenedor fija la plantilla de chat: una petición no puede elegir una plantilla distinta, y `/v1/chat/completions` devuelve exactamente la misma transcripción que `/v1/audio/transcriptions`.
- El plegado de la normalización de batch introduce un error relativo de ~1,7e-3 por capa; es una aproximación numérica deliberada, no una pérdida de precisión accidental.
- Rendimiento en GPU validado solo en AMD Radeon AI PRO R9700 (`gfx1201`); no hay datos de NVIDIA ni de otras arquitecturas.
- El cross-attention re-proyecta claves y valores en cada paso de decodificacion, lo que penaliza la latencia en audios largos (25 s de audio o más); el caché por secuencia está pendiente.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- No se documentan limitaciones de longitud máxima de audio ni de idioma más allá de la lista de 14 idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del runtime radiance, que es una pieza separada del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KharanHF/cohere-transcribe-2.0-radiance
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Hermano Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
