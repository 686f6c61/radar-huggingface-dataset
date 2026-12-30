# axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ

## Resumen

Axiomorph-TinyASR-en-ru-uk-4DRVQ es una redistribucion ultracuantizada del modelo de reconocimiento automatico del habla (ASR) `TelegramMessenger/TinyASR`, publicada por `axiomorph-research`. Se trata de un modelo derivado mediante cuantizacion vectorial en cuatro dimensiones (`4D-VQ` / `4D-RVQ`) que comprime el checkpoint original en un contenedor `safetensors.gz` sin pickle, cargable desde NumPy puro o desde PyTorch. El modelo resuelve transcripcion de voz multilingue en ingles, ruso y ucraniano con una huella de disco de apenas 23-27 MiB, orientada a despliegue en el borde (edge) y entornos con ancho de banda restringido.

La relevancia del modelo radica en su politica de cuantizacion: reduce un checkpoint FP32 de 252,62 MiB a 27,28 MiB (9,26 veces menor) manteniendo diferencias de WER inferiores a 0,5 puntos porcentuales frente al original, lo que lo convierte en un reemplazo directo del checkpoint INT4 oficial de Telegram (31,85 MiB) con un 14,4 % menos de peso. Se publican dos niveles de despliegue: `parity_27m` (recomendado) y `compact_23m` (uso con restricciones de ancho de banda).

La arquitectura base es un Zipformer con decodificador TDT (Token-and-Duration Transducer), el mismo esquema empleado por TinyASR de Telegram, del que hereda idiomas, tokenizador y modo de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con decodificador TDT (Token-and-Duration Transducer); cuantizacion vectorial 4D-VQ / 4D-RVQ |
| Parametros totales | no disponible (tamano de checkpoint: 27,28 MiB `parity_27m`; 23,45 MiB `compact_23m`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR con decodificacion por chunks TDT, sin ventana documentada) |
| Tipos de cuantizacion | 4D-VQ y 4D-RVQ (codebooks FP16 256x4, indices uint8, residuales empaquetados en nibbles, tensores frontera INT4/INT8 en nibbles, escalas de grupo FP16) |
| Idiomas soportados | en, ru, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors comprimido con gzip (`model_vq4d.safetensors.gz`) + `vq4d_manifest.json`; descomprimible a safetensors float16/float32 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zipformer de `TelegramMessenger/TinyASR`, un diseno encoder-decodificador con atencion eficiente pensado para ASR de bajo coste, en este caso con decodificador TDT que predice conjuntamente tokens y duracion. Sobre los pesos originales, `axiomorph-research` aplica un esquema de cuantizacion vectorial de cuarta dimension (`4D-RVQ`, cuantizacion residual) con codebooks FP16 de 256 entradas y codebooks de cuatro dimensiones, empaquetando indices en `uint8` y residuales en nibbles.

No hay informacion disponible sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la documentacion proporcionada. La contribucion de este modelo no es el entrenamiento sino la compresion: el autor reporta que el contenedor se carga en CPU en 2,63 s sin PyTorch y con diferencia maxima absoluta 0,000000 entre el cargador en NumPy puro y el de PyTorch, lo que indica un proceso de compresion numericamente identico al de referencia tras la descompresion.

## Capacidades

- Reconocimiento automatico del habla en ingles, ruso y ucraniano con decodificacion TDT.
- Decodificacion `beam=4` como modo recomendado, con eliminacion de transcripciones vacias observadas en `beam=1` en `uk_ua`.
- Despliegue sin dependencias de framework: cargador puro en NumPy, sin PyTorch, con verificacion SHA-256 del contenedor.
- Carga directa en cualquier runtime Zipformer2 tras descomprimir a float16/float32.
- Contenedor sin pickle, senal de seguridad para pipelines de produccion.
- Empaquetado en dos niveles (`parity_27m` y `compact_23m`) con compromiso documentado entre tamano y precision.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion en movil o dispositivos empotrados: los 27,28 MiB del tier `parity_27m` permiten embarcar el modelo en aplicaciones Android/iOS o dispositivos de memoria limitada, con carga en CPU en 2,63 s sin PyTorch y depende unicamente de NumPy para la descompresion.
- Subtitulacion multilingue en tiempo real de reuniones con participantes anglofonos, rusofonos y ucranianos: el modelo transcribe los tres idiomas con un unico checkpoint, simplificando el enrutado por idioma y reduciendo el peso total desplegado en servidor.
- Puntos de atencion con ancho de banda bajo (IoT, redes 3G/LTE saturadas): el tier `compact_23m` (23,45 MiB, 26,4 % menor que el INT4 oficial) esta pensado para entornos donde el coste de descarga y almacenamiento del checkpoint es critico, asumiendo una penalizacion de 0,67 a 2,07 pp de WER.
- Moderacion de audio y transcripcion de llamadas en centros de contacto: el modelo puede desplegarse en nodos de borde para transcribir llamadas rusas y ucranianas en situ, evitando enviar audio a la nube, con la garantia de cero transcripciones vacias a `beam=4` sobre las 500 muestras evaluadas.
- Reemplazo directo de checkpoints TinyASR en produccion: cualquier pipeline que use el checkpoint INT4 oficial de Telegram (31,85 MiB) puede sustituirlo por `parity_27m` ganando 14,4 % de tamano sin regresiones estadisticamente significativas en las cuatro suites evaluadas (McNemar p entre 0,280 y 0,511).
- Integracion en entornos restringidos en seguridad: el contenedor `safetensors.gz` sin pickle evita la ejecucion de codigo arbitrario al cargar pesos y facilita auditorias SHA-256, adecuado para pipelines de despliegue con requisitos de integridad.
- ASR offline para archivado de grabaciones en lote: uso en CPU con NumPy puro permite procesar corpus historicos sin GPU, siempre que el backend de decodificacion TDT este implementado.

## Benchmarks y rendimiento

Evaluacion declarada por el autor con `TDT beam=4` sobre 200 muestras de `openslr/librispeech_asr` (`test-clean`) y 300 muestras de `google/fleurs` (`test`: 100 en_us, 100 ru_ru, 100 uk_ua).

| Modelo (`TDT beam=4`) | Tamano | LibriSpeech (200 en) WER / CER | FLEURS en_us (100) WER / CER | FLEURS ru_ru (100) WER / CER | FLEURS uk_ua (100) WER / CER |
|---|---|---|---|---|---|
| Official FP32 | 252,62 MiB | 4,297 % / 1,732 % | 8,986 % / 4,209 % | 7,094 % / 2,131 % | 7,594 % / 2,733 % |
| Official Telegram INT4 g64 | 31,85 MiB | 4,497 % / 1,861 % | 8,698 % / 4,350 % | 7,895 % / 2,668 % | 7,370 % / 2,774 % |
| `parity_27m` (4D-RVQ) | 27,28 MiB | 4,771 % / 1,842 % | 9,515 % / 4,540 % | 7,380 % / 1,941 % | 7,984 % / 2,725 % |
| `compact_23m` (4D-RVQ) | 23,45 MiB | 5,346 % / 2,251 % | 11,052 % / 5,152 % | 8,066 % / 2,024 % | 8,264 % / 2,494 % |

Resumen estadistico declarado por el autor para `parity_27m` a `beam=4`: cero transcripciones vacias y cero fugas de tokens especiales en las 500 muestras; todas las suites dentro de < +0,50 pp de WER frente a FP32 (LS +0,475 pp, en_us +0,481 pp, ru_ru +0,286 pp, uk_ua +0,391 pp); sin regresiones McNemar significativas (p entre 0,110 y 0,458 frente a FP32; p entre 0,280 y 0,511 frente a INT4); CER inferior a FP32 en ru_ru (-0,190 pp) y uk_ua (-0,008 pp).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita, pero el checkpoint pesa 23,45-27,28 MiB comprimido y 26,73-28,98 MiB sin comprimir, por lo que en memoria descomprimida ocupa una fraccion pequena de una GPU consumer; la evaluacion se realizo en CPU y CUDA.
- GPU recomendadas: no disponibles; el diseno y la verificacion se orientan a CPUs y GPUs modestas. Cualquier GPU NVIDIA con CUDA es suficiente dada la huella.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA actual y en CPUs de portatil; el autor reporta carga en frio en CPU en 2,63 s para 794 tensores.
- Opciones de despliegue: cargador puro NumPy (`axiomorph_tinyasr_4dvq_cli.py`, sin PyTorch) o descompresion a `safetensors` float16/float32 para runtimes Zipformer2 de terceros; no se documenta integracion directa con vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM).
- Latencia y throughput: no disponibles. La velocidad de inferencia cuantizada nativa depende del backend elegido; la descompresion restaura matrices float32/float16 en memoria al cargar.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Arquitectura | Licencia | WER FLEURS es/ru/uk | Disponibilidad |
|---|---|---|---|---|---|---|
| Official FP32 (TinyASR base) | 252,62 MiB | en, ru, uk | Zipformer + TDT | Apache-2.0 | 8,986 % en / 7,094 % ru / 7,594 % uk | HF (Telegram) |
| Official Telegram INT4 g64 | 31,85 MiB | en, ru, uk | Zipformer + TDT cuantizado INT4 | Apache-2.0 | 8,698 % en / 7,895 % ru / 7,370 % uk | HF (Telegram) |
| Axiomorph `parity_27m` | 27,28 MiB | en, ru, uk | Zipformer + TDT con 4D-RVQ | Apache-2.0 | 9,515 % en / 7,380 % ru / 7,984 % uk | HF (axiomorph-research) |
| Axiomorph `compact_23m` | 23,45 MiB | en, ru, uk | Zipformer + TDT con 4D-RVQ | Apache-2.0 | 11,052 % en / 8,066 % ru / 8,264 % uk | HF (axiomorph-research) |

No se han identificado otros modelos comparables independientes en la informacion disponible; los tres alternativas presentes son variantes del mismo modelo base.

## Limitaciones y advertencias

- Modo de decodificacion: bajo `beam=1` cada tier produjo un caso de transcripcion vacia en 100 muestras de `uk_ua`; el propio autor recomienda `beam=4` como modo por defecto.
- Compromiso de precision del tier `compact_23m`: penalizacion de WER de +0,67 a +2,07 pp frente a FP32, estadisticamente significativa (p < 0,04) en las cuatro suites.
- Tamano de muestra limitado: 100 muestras por idioma en FLEURS (~2.000 palabras) y 200 en LibriSpeech (~4.003 palabras); los intervalos bootstrap al 98,75 % (0,56-1,28 pp) superan el margen de 0,50 pp declarado, y los deltas p95 por muestra alcanzan +10,53 pp en en_us frente a FP32 y +11,76 a +13,33 pp frente a INT4.
- Riesgo de alucinacion en ASR: como todo modelo de reconocimiento, puede producir transcripciones incorrectas en audio ruidoso, solapado o con mezcla de idiomas; la evaluacion documentada no cubre condiciones acusticas adversas.
- Cobertura linguistica limitada a ingles, ruso y ucraniano; no se documenta deteccion automatica de idioma ni mezcla intra-utterance.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conservar avisos de licencia heredados de TinyASR.
- Integridad del contenedor: aunque es zero-pickle, la descompresion a float16/float32 y el rendimiento real de inferencia dependen del backend escogido; no se publican tiempos de inferencia medidos en GPU.
- El modelo no tiene descargas ni likes en el momento del registro, lo que limita su validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Otros enlaces (paper, blog, demo, repositorio): no disponibles en la informacion proporcionada.
