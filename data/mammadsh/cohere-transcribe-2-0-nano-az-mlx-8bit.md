# mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit

## Resumen

Cohere Transcribe 2.0 Nano AZ MLX 8-bit es una cuantización en 8 bits del modelo de reconocimiento automático de voz (ASR) `mammadsh/cohere-transcribe-2.0-nano-az`, derivado a su vez de `CohereLabs/cohere-transcribe-2.0-nano` y especializado en azerbaiyano (`az`). Lo publica el usuario `mammadsh` y está pensado para ejecución local en Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-audio`. El modelo resuelve transcripción de voz a texto en azerbaiyano con un peso en disco de solo 539 MB, lo que permite desplegarlo en portátiles sin GPU dedicada.

La arquitectura declarada en las etiquetas es `cohere_asr_v2` basada en FastConformer, con un cuantizado de 8 bits generado con `mlx_audio.convert --quantize --q-bits 8`. El autor reporta una carga de ~0,20 segundos y una velocidad de transcripción de ~80× tiempo real en Apple Silicon, además de un WER de 13,21 % en FLEURS-az test (greedy, BF16) y de 12,10 % en FLEURS-az dev. Es relevante porque cubre un idioma de bajos recursos (azerbaiyano) con licencia Apache 2.0 y sin necesidad de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (FastConformer) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (repo de 1,1 GB; artefacto citado de ~539 MB) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-audio (>= 0.6.12) |
| Modelo base | mammadsh/cohere-transcribe-2.0-nano-az, CohereLabs/cohere-transcribe-2.0-nano, ekremcet/cohere-transcribe-2.0-nano-tr |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `cohere_asr_v2` con encoder FastConformer, según las etiquetas de la model card. Esta versión es una cuantización MLX en 8 bits de un checkpoint afinado para azerbaiyano (`mammadsh/cohere-transcribe-2.0-nano-az`, v2), que a su vez parte de `CohereLabs/cohere-transcribe-2.0-nano` y comparte linaje con una variante turca (`ekremcet/cohere-transcribe-2.0-nano-tr`).

Los datos de afinado declarados en la model card incluyen `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `espnet/yodas2`, `Vaqif0000/sara-az-tts`, varios conjuntos TTS de `ughurabbasov` y `fsicoli/common_voice_22_0`. El autor indica que el entrenamiento combinó un 35 % de tokens `<|unklang|>` (modo auto) y un 65 % de `<|az|>`, de modo que `language="auto"` iguala la precisión de `language="az"`. No se especifican el número total de horas de audio ni el número de tokens de entrenamiento.

Como innovaciones prácticas, el autor documenta una estrategia de decodificación con prompt explícito `<|az|>` (id=35), guarda de bucles por periodos de tokens repetidos, límite de tokens escalado a la duración del audio y compuerta de silencio por RMS, destinada a evitar derivas de idioma y repeticiones en audio ruidoso o conversacional. También se menciona un modo de transcripción `clean` o `verbatim`.

## Capacidades

- Reconocimiento automático de voz (ASR) en azerbaiyano con salida de texto.
- Detección automática de idioma mediante `language="auto"` (equiparable a `language="az"` en habla limpia).
- Dos modos de transcripción: `clean` y `verbatim`.
- Decodificación greedy y beam search (`beam=4`), con mejora de WER/CER en esta última.
- Procesamiento local en Apple Silicon vía `mlx-audio`, con carga rápida (~0,20 s) y transcripción a ~80× tiempo real.
- Guarda de bucles y compuerta de silencio recomendadas por el autor para audio conversacional o ruidoso.
- No se declaran capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción offline en portátiles Apple Silicon: el modelo carga en ~0,20 s y transcribe a ~80× tiempo real, por lo que es adecuado para procesar grabaciones de reuniones o entrevistas en azerbaiyano sin conexión ni coste de API.
- Subtitulado de contenido en azerbaiyano: con WER de ~13 % en FLEURS-az test y ~11 % en WorldSpeech-dev (audio de difusión), sirve como primera pasada de subtítulos que luego se revisa manualmente.
- Archivado y búsqueda de audio histórico: al ser un modelo compacto (539 MB en 8 bits) puede ejecutarse en lote sobre horas de audio para indexar transcripciones en azerbaiyano.
- Asistentes de voz locales en azerbaiyano: integrado con `mlx-audio` y la guarda de bucles recomendada, puede alimentar pipelines de dictado o comandos por voz en aplicaciones de escritorio.
- Análisis de llamadas o atención al cliente: el modo `verbatim` y el prompt explícito `<|az|>` con guarda de bucles están pensados para audio conversacional ruidoso, útil en transcripción de llamadas.
- Investigación en ASR de bajos recursos: al ser Apache 2.0 y estar disponible en MLX, ONNX y PyTorch/BF16, facilita experimentos reproducibles en azerbaiyano con distintos backends.
- Evaluación comparativa de cuantizaciones: el autor reporta que la versión 8-bit no degrada frente a BF16 en FLEURS-az dev (12,10 % WER), lo que permite usarla como referencia en estudios de cuantización.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS Azerbaijani test (BF16) | WER greedy | 13,21 % |
| FLEURS Azerbaijani test (BF16) | CER greedy | 4,07 % |
| FLEURS Azerbaijani test (BF16) | WER beam=4 | 12,68 % |
| FLEURS Azerbaijani test (BF16) | CER beam=4 | 3,84 % |
| FLEURS-az dev `[0:200]`, language=auto, greedy (MLX 8-bit) | WER | 12,10 % |
| FLEURS-az dev `[0:200]`, language=auto, greedy (MLX 8-bit) | CER | 3,51 % |
| WorldSpeech-dev (524 clips, URL-disjoint), greedy | WER / CER | 11,34 % / 5,26 % |
| WorldSpeech-dev (524 clips, URL-disjoint), beam=4 | WER / CER | 11,02 % / 5,12 % |
| FLEURS-az test, language=auto vs language=az | WER | 13,24 % vs 13,21 % |

El autor también reporta una mejora de -2,10 pp de WER frente a la versión v1 MLX 8-bit (14,20 % → 12,10 % en FLEURS-az dev). No se han publicado resultados de benchmarks de terceros en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el artefacto cuantizado ocupa ~539 MB en disco; el repo completo pesa 1,1 GB. No se detalla el consumo en memoria en ejecución.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) es el objetivo declarado; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en Macs con Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA en esta versión MLX.
- Opciones de despliegue: `mlx-audio` (>= 0.6.12) para MLX; el autor enlaza además una build ONNX para navegador (WebGPU/WASM, 399 MB `q4f16` / 544 MB `q4`) y un checkpoint PyTorch/Transformers en BF16 (927 MB).
- Latencia y throughput: carga en ~0,20 s y transcripción a ~80× tiempo real en Apple Silicon (42,3 minutos de audio FLEURS-az en 31,5 s, según el autor).
- No se dispone de datos de latencia o throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-az test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit (este) | no disponible | no disponible | 13,21 % (BF16, greedy) | Apache 2.0 | MLX 8-bit, ~539 MB |
| mammadsh/cohere-transcribe-2.0-nano-az (BF16) | no disponible | no disponible | 13,21 % (greedy) | Apache 2.0 | PyTorch/Transformers, 927 MB |
| mammadsh/cohere-transcribe-2.0-nano-az-ONNX | no disponible | no disponible | no disponible | Apache 2.0 | ONNX q4f16/q4, 399/544 MB |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Modelo base multilingue (14 idiomas) |
| ekremcet/cohere-transcribe-2.0-nano-tr | no disponible | no disponible | no disponible | no disponible | Variante turca del mismo linaje |

Comparativa limitada a los artefactos del mismo linaje; no se dispone de datos de otros modelos ASR de azerbaiyano en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre azerbaiyano (`az`); no está entrenado ni evaluado para otros idiomas.
- Riesgo de alucinación y bucles de repetición en audio ruidoso, rápido o conversacional si se usa la decodificación greedy por defecto; el autor recomienda prompt explícito `<|az|>` con guarda de bucles.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos.
- Los benchmarks son declarados por el autor y no están verificados por terceros.
- No se documentan sesgos concretos ni calidad en acentos o dialectos distintos del azerbaiyano estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` y de los datasets empleados.
- La versión MLX está orientada a Apple Silicon; en otras plataformas debe usarse la build ONNX o el checkpoint BF16.
- No se especifica la longitud máxima de audio soportada ni el comportamiento con audio de muy larga duración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Modelo base BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo original Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante turca: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Build ONNX para navegador (referenciada en la model card): https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- Dataset de evaluación FLEURS-az: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
