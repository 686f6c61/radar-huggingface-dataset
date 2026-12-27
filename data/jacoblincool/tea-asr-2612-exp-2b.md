# JacobLinCool/TEA-ASR-2612-exp-2B

## Resumen
TEA-ASR-2612-exp-2B es un modelo experimental de reconocimiento automatico del habla (ASR) desarrollado por JacobLinCool, obtenido por ajuste fino (fine-tuning) del checkpoint CohereLabs/cohere-transcribe-2.0. Esta especializado en mandarin de Taiwan (escritura en chino tradicional) y en situaciones de code-switching mandarin-ingles dentro de una misma intervencion. El modelo genera directamente caracteres en chino tradicional y mantiene el ingles en su idioma original, sin necesidad de aplicar conversiones posteriores de escritura simplificada a tradicional.

Con 2.147.146.103 parametros (etiqueta 2B) y un checkpoint BF16 autocontenido de 4,3 GB en el repositorio, el modelo se distribuye bajo licencia Apache 2.0 y se puede cargar con Transformers estandar para inferencia offline. Ademas, el repositorio incluye un entorno de ejecucion en Python (`tea_asr`) que anade decodificacion contextual con hotwords personalizadas y transcripcion incremental en streaming de baja latencia (primer texto visible operativo objetivo de 1-2 s; P95 medido de 1,367 s con una A100 tras calentamiento). Es relevante ahora porque cubre un nicho poco atendido: ASR de produccion para hablantes de Taiwan que alternan entre mandarin e ingles en contextos tecnicos y corporativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformers, `cohere_asr_v2` (secuencia a secuencia audio-texto de Cohere Transcribe 2.0) |
| Parametros totales | 2.147.146.103 (metadatos de pesos del Hub: 2.147.268.983) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | checkpoint en BF16; no se documentan cuantizaciones (GGUF, int8, etc.) |
| Idiomas soportados | zh (chino tradicional, mandarin de Taiwan), en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 autocontenido; repo de 4,3 GB) |

## Arquitectura y entrenamiento
El modelo parte de CohereLabs/cohere-transcribe-2.0 (revision e7a14c47621a0b2f905fe22e42f601ac0e218201) y es un fine-tuning suyo: se carga en Transformers mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, con `dtype=torch.bfloat16`, `attn_implementation="sdpa"` y `use_kernels=False`. La entrada es audio mono float32 a 16 kHz; la salida se obtiene con `processor.apply_transcription_request(..., language=None, transcript_mode="verbatim")`, que prepara el prompt de decodificacion imprescindible para este modelo. Los datos de entrenamiento declarados son JacobLinCool/TEA-ASR-Synthetic-Speech, JacobLinCool/common_voice_19_0_zh-TW, CAiRE/ASCEND, openslr/librispeech_asr y google/fleurs. No se documenta el numero total de tokens ni si hubo RLHF o DPO.

En la inferencia, la decodificacion de referencia usa prompt de idioma automatico, modo literal (verbatim), busqueda con 3 haces, parada temprana, penalizacion de longitud 0,0, BF16 y lotes de 48 sin hotwords; el decodificador prohibe repetir una secuencia de 12 tokens dentro de una misma generacion para limitar salidas descontroladas. El paquete `tea_asr` anade decodificacion contextual: las hotwords refuerzan continuaciones plausibles de tokens y suprimen refuerzos repetidos; una lista vacia desactiva el sesgo. El runtime tambien soporta grafos CUDA (`enable_cuda_graph`) y sesiones de streaming que emiten un prefijo `committed_delta` (solo anadir) y un `partial` revisable, con marcas `truncated` cuando un segmento puede faltar texto.

## Capacidades
- Reconocimiento de voz offline en mandarin de Taiwan (salida directa en chino tradicional) y en ingles, incluido code-switching mandarin-ingles dentro de una misma locucion.
- Transcripcion en modo literal (verbatim) con prompt de idioma automatico recomendado por el autor.
- Hotwords personalizadas en tiempo de ejecucion para nombres propios, terminos tecnicos o frases cortas.
- Streaming incremental de baja latencia con texto revisable y prefijo confirmado, mediante el paquete `tea_asr`.
- Entrada de audio por fichero (el lector remezcla a mono y remuestrea a 16 kHz) o por tuberia de PCM entero de 16 bits con signo, little-endian, mono a 16 kHz, por stdin.
- Salida estructurada por lineas JSON en modo CLI con `--delta` (`committed_delta` y `partial`).
- Evaluacion separada de habla bilingue espontanea, habla mixta de Taiwan y tramos largos de ingles sintetico.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio del locutor ni tool calling.

## Casos de uso
- Transcripcion de reuniones tecnicas en Taiwan: reuniones con terminologia de ingenieria en ingles dentro de frases en mandarin; se usan hotwords para acronimos y productos y se emite texto en chino tradicional listo para publicar.
- Subtitulado y actas en tiempo casi real: sesiones en streaming con `committed_delta` y `partial` permiten mostrar texto provisional y consolidarlo con una latencia objetivo de 1-2 s primer visible, adecuado para subtitulado de directos o actas automaticas.
- Atencion al cliente en centros de soporte chino-ingles: transcripcion verbatim de llamadas con cambio de idioma, util como paso previo a analitica de calidad y busqueda de menciones.
- Aplicaciones de accesibilidad para usuarios de chino tradicional: dictado o transcripcion continua que respeta la grafia de Taiwan sin postprocesado OpenCC.
- Investigacion sociolinguistica sobre code-switching: separacion explicita de evaluaciones (habla bilingue espontanea, habla mixta de Taiwan, ingles sintetico largo) y metricas por subconjunto, utiles para estudios reproducibles de alternancia de codigos.
- Integracion en pipelines de ingesta de audio por lotes: el ejemplo de Transformers con lotes de BF16 y busqueda de 3 haces permite transcribir acumulos de grabaciones WAV/FLAC de 16 kHz mono en un servidor con A100 u H100.
- Uso como base para nuevos fine-tunings: al estar liberado con Apache 2.0 y ser un checkpoint estandar de Transformers con prompt de decodificacion documentado, sirve para adaptar ASR a dominios concretos de Taiwan.

## Benchmarks y rendimiento
El autor informa de un error mixto sensible a la escritura del **7,08 %** sobre 5.499 clips reservados de Common Voice zh-TW, con el conjunto de comparacion usando prompt de idioma automatico, modo verbatim, busqueda de 3 haces, parada temprana, penalizacion de longitud 0,0, BF16 y lotes de 48 sin hotwords. La comparacion incluye la columna del checkpoint base 2B original y la columna de conversion OpenCC s2tw aplicada solo a la salida del modelo original (TEA-ASR usa su salida directa); en la informacion proporcionada la tabla esta cortada y no se ven las cifras completas ni las demas filas.

No hay en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales (son irrelevantes para un modelo ASR). La unica cifra de latencia conocida es el P95 de primer texto visible de 1,367 s en una A100 tras calentamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay cifra publicada; con 2.147 M de parametros en BF16 el peso ocupa unos 4,3 GB (tamano del repositorio), por lo que se necesita margen adicional para activaciones y lotes.
- GPU recomendadas: NVIDIA con soporte BF16; el autor indica haber probado en Linux, Python 3.12, PyTorch 2.9.1 con CUDA 12.9 y Transformers 5.27.1, con una A100 para las mediciones de latencia.
- GPU de consumo: no se provide una lista de GPUs de consumo verificadas; con pesos de unos 4,3 GB en BF16, las tarjetas de 12-24 GB (por ejemplo, RTX 4090) son el rango plausible para lotes pequenos, pero no hay datos oficiales al respecto.
- Opciones de despliegue: Transformers (`AutoModelForSpeechSeq2Seq` + `AutoProcessor`) y el runtime `tea_asr` incluido (CLI y API Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: objetivo de primer texto visible en 1-2 s; P95 medido en una A100 de 1,367 s tras calentamiento. El runtime recomienda un reconocedor por cada worker CUDA concurrente y una sesion nueva por cada entrada. Throughput de transcripcion offline no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEA-ASR-2612-exp-2B | 2.147 M | no disponible | zh (TW, tradicional), en | apache-2.0 | Hugging Face (repo oficial) |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible en la informacion proporcionada | no disponible | no detallado (base del modelo) | no disponible en la informacion proporcionada | Hugging Face |
| TEA-ASR-2612-exp-Nano | no disponible (variante Nano de la misma familia) | no disponible | zh (TW), en | apache-2.0 (misma familia) | Hugging Face |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el checkpoint base 2B original tiene un error mixto sensible a la escritura mayor que TEA-ASR segun la comparacion del autor; las cifras exactas de esa tabla no estan visibles en la informacion proporcionada. No hay terceros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias
- Modelo experimental (`exp`): la sufijacion y la model card lo califican como adaptacion experimental; no hay garantia de estabilidad de API ni de mantenimiento.
- La tuberia generica de ASR de Transformers en la version probada (5.27.1) omite el prompt del decodificador que el modelo necesita; hay que usar `tea_asr` o el ejemplo explicito con `processor.apply_transcription_request`.
- Para el streaming, un `truncated` en la actualizacion puede significar texto perdido: hay que comprobar `event.truncated` antes de fiarse del segmento final.
- La prohibicion de repetir 12 tokens dentro de una generacion limita salidas desbocadas, pero puede interferir con repeticiones deliberadas (canciones, enumeraciones, correcciones de voz).
- La model card y la documentacion del runtime estan mayoritariamente en ingles y chino; no hay version en castellano.
- Sesgos conocidos: no se documentan de forma explicita; al estar especializado en habla de Taiwan, el rendimiento fuera de ese acento o variedad y en otros registros no esta cuantificado.
- Riesgo de alucinacion: en ASR se manifiesta como inserciones o derivas en audio ruidoso o silencioso; no hay cifras publicadas sobre tasas de insercion.
- Cobertura de idiomas: solo zh (mandarin de Taiwan) y en; no se declaran otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay advertencias restrictivas adicionales en la informacion disponible.
- Datos de entrenamiento: no se documenta composicion detallada ni volumen de horas o tokens, lo que dificulta auditar el origen del audio sintetico incluido en el conjunto de fine-tuning.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B
- Variante Nano: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision de referencia del base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Runtime `tea_asr`: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/tree/main/tea_asr
- Evaluacion (evaluation.json): https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/blob/main/evaluation.json
- Procedencia de pesos (provenance.json): https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/blob/main/provenance.json
- Dataset JacobLinCool/TEA-ASR-Synthetic-Speech: https://huggingface.co/datasets/JacobLinCool/TEA-ASR-Synthetic-Speech
- Dataset JacobLinCool/common_voice_19_0_zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Dataset CAiRE/ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
