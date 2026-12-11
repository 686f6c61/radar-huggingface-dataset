# iapp/OpenThai2.1-ASR-Streaming-20261202

## Resumen

OpenThai2.1-ASR-Streaming es un modelo de reconocimiento automático del habla (ASR) en tailandés diseñado para transcripción en tiempo real. Lo desarrolla iApp Technology dentro del proyecto OpenThai (antes OpenThaiGPT) y se presenta como un fine-tune en tailandés del modelo base de NVIDIA `nemotron-3.5-asr-streaming-0.6b`. Su propuesta central es transcribir voz tailandesa mientras se habla, con un retardo configurable entre 80 y 1120 ms, usando un único modelo con cuatro ajustes de latencia seleccionables en el momento de la decodificación.

La arquitectura combina un encoder FastConformer con memoria de caché para streaming y un decoder RNN-Transducer, con un total de 640,4 millones de parámetros. Incorpora además una capa de prompt de idioma de 4,5 millones de parámetros que permite alternar entre salida íntegramente en escritura tailandesa (`th-TH`) o con palabras inglesas en alfabeto latino (`th-mix`). El modelo se distribuye en formato NeMo (`.nemo`) con pesos de 32 bits, en dos ficheros de 2,56 GB cada uno.

La versión 2.1 mantiene la misma arquitectura y nombres de fichero que la 2.0, mejora la escritura de palabras inglesas en latino con el prompt `th-mix` (F1 de 25,0 frente a 17,0 en TVSpeech a 560 ms) y multiplica por tres el número de streams en vivo que un solo H100 puede atender con el servidor de referencia. Es relevante para equipos que necesitan ASR en tailandés de baja latencia con control fino del compromiso entre latencia y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer con cache para streaming + decoder RNN-Transducer, condicionado por prompt (NeMo `EncDecRNNTBPEModelWithPrompt`) |
| Parametros totales | 640,4 millones (encoder 609,1 M, capa de prompt de idioma 4,5 M, decoder RNN-T 16,2 M, red conjunta 10,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; audio de cualquier duración si se corta en pausas. Ventanas de atención por ajuste: `[56,0]`, `[56,3]`, `[56,6]`, `[56,13]` |
| Tipos de cuantizacion | No disponible (pesos en 32 bits; export ONNX disponible para la versión 2.0) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | OpenThai Community License 1.1 (gratuita para investigación, docencia, uso personal y pruebas, y para uso comercial en organizaciones con ingresos de grupo de hasta 10 millones de USD anuales; por encima, licencia Enterprise) |
| Formato de pesos | `.nemo` (NeMo), 32 bits; export ONNX de la versión 2.0 en `iapp/OpenThai2.0-ASR-Streaming-ONNX` |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido de dos componentes: un encoder FastConformer de 24 capas y 1024 dimensiones (609,1 M de parámetros) que procesa espectrogramas log-mel de 128 bandas a 16 kHz, y un decoder RNN-Transducer formado por una LSTM de dos capas de 640 unidades (16,2 M) más una red conjunta (10,7 M). El encoder emplea atención con caché, lo que permite procesar audio de forma incremental sin recalcular el pasado. La capa de prompt de idioma (4,5 M) condiciona la salida para que el modelo escriba todo en escritura tailandesa (`th-TH`) o transcriba las palabras inglesas en alfabeto latino (`th-mix`).

El entrenamiento partió del modelo base de NVIDIA y se realizó con 12.373 horas de voz tailandesa y 961 horas de inglés (LibriSpeech). El tokenizador tiene 14.988 piezas: las 13.087 multilingües de NVIDIA más 1.901 piezas nuevas específicas de tailandés. La versión 2.1 añadió 6.000 pasos de entrenamiento con más clips `th-mix` que contienen palabras inglesas. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación. La innovación principal es la capacidad de streaming con cuatro ajustes de latencia seleccionables en decodificación, que abarcan desde 80 ms hasta 1120 ms de retardo.

## Capacidades

- Reconocimiento de voz en streaming en tailandés con latencia configurable (80, 320, 560 y 1120 ms) mediante `att_context_size`.
- Transcripción de audio de cualquier duración si se corta en pausas, como hace el servidor de referencia incluido.
- Salida íntegramente en escritura tailandesa con el prompt `th-TH`.
- Salida con palabras inglesas en alfabeto latino con el prompt `th-mix`, mejorada en la versión 2.1.
- Reconocimiento de inglés además del tailandés (entrenado con LibriSpeech).
- Procesamiento incremental con caché de atención, apto para audio en vivo.
- Ejecución en GPU NVIDIA, GPU de Apple (MPS) y CPU.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo de retransmisiones y eventos: con el ajuste de 320 o 560 ms el modelo genera texto mientras se habla, adecuado para subtítulos que deben aparecer con poco retardo sobre la voz original.
- Actas de reuniones en tailandés: el servidor de referencia corta el audio en pausas y permite transcribir conversaciones de duración arbitraria, con la opción de etiquetar hablantes.
- Atención al cliente por voz: la transcripción en tiempo real con latencia de 560 ms permite alimentar sistemas de respuesta o de análisis de sentimiento durante la llamada.
- Búsqueda y análisis de archivos de audio: con un H100 el modelo transcribe ficheros unas 257 veces más rápido que tiempo real, lo que hace viable indexar grandes volúmenes de grabaciones.
- Transcripción mixta tailandés-inglés en entornos técnicos: el prompt `th-mix` conserva los términos ingleses en alfabeto latino, útil en soporte informático o documentación con jerga en inglés.
- Despliegue en el borde o en equipos sin GPU: en CPU con 8 hilos transcribe ficheros a unas 4 veces tiempo real y mantiene un stream en vivo a 560 y 320 ms; en un Apple M3 Max con un hilo, unas 3 veces tiempo real.
- Servicios de accesibilidad en tailandés: la transcripción en vivo con latencia baja puede alimentar aplicaciones de ayuda auditiva o de lectura en directo.

## Benchmarks y rendimiento

Tasa de caracteres incorrectos (%) con el prompt `th-TH` a 560 ms de latencia:

| Conjunto de prueba | Version 2.0 | Version 2.1 |
|---|---:|---:|
| FLEURS | 8,47 | 8,23 |
| GigaSpeech2 | 15,35 | 15,42 |
| TVSpeech | 12,41 | 12,36 |
| LOTUSDIS | 20,77 | 20,56 |
| Isan | 34,90 | 34,64 |
| Media | no disponible | 18,24 |

Palabras inglesas escritas en alfabeto latino con `th-mix` en TVSpeech a 560 ms (recall / precisión / F1):

| Modelo | Recall | Precision | F1 |
|---|---:|---:|---:|
| OpenThai2.1 | 22,5% | 28,1% | 25,0 |
| OpenThai2.0 | 13,7% | 22,6% | 17,0 |
| Typhoon | 16,1% | 30,6% | 21,1 |

Rendimiento de inferencia documentado:

| Plataforma | Ficheros | Stream en vivo |
|---|---|---|
| NVIDIA H100 | ~257x tiempo real | ~24 streams por proceso a 560 ms (~48 con dos procesos) |
| CPU de servidor, 8 hilos | ~4x tiempo real | Mantiene a 560 y 320 ms |
| Apple M3 Max, 1 hilo | ~3x tiempo real | Mantiene a 560 y 320 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: unos 2,6 GB solo para los pesos en 32 bits; en CPU el consumo total ronda los 6,5 GB de RAM.
- GPU recomendadas: NVIDIA H100 para máximo throughput (unas 257 veces tiempo real y hasta 48 streams en vivo con dos procesos); el modelo cabe holgadamente en cualquier GPU consumer con más de 3 GB de VRAM.
- Cabe en GPU consumer: sí, con 2,6 GB de pesos cualquier GPU con 4 GB o más es suficiente; también se ejecuta en GPU de Apple mediante `CHINDA_DEVICE=mps`.
- Opciones de despliegue: NeMo (librería nativa del modelo), servidor de referencia incluido en el repositorio (con variables `CHINDA_WORKERS` y `CHINDA_DEVICE`), export ONNX para la versión 2.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: retardos de 80 a 1120 ms según ajuste; throughput de ~257x tiempo real en H100 y ~4x en CPU de 8 hilos para ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Streaming | 640,4 M | th, en | 80-1120 ms configurable | OpenThai Community 1.1 (comercial limitada a 10 M USD de ingresos) | Hugging Face, NeMo |
| OpenThai2.0-ASR-Streaming | 640,4 M | th, en | 80-1120 ms configurable | OpenThai Community 1.1 | Hugging Face, tag `v2.0` |
| NVIDIA nemotron-3.5-asr-streaming-0.6b | 0,6 B (aprox.) | multilingüe | streaming | OpenMDW 1.1 | Hugging Face, NeMo |
| Typhoon (referencia de ASR tailandés) | no disponible | th, en | no disponible | no disponible | no disponible |

La comparación con Typhoon solo está disponible para la métrica de palabras inglesas en latino (F1 de 25,0 frente a 21,1 a favor de OpenThai2.1). No se dispone de datos de parámetros, contexto ni licencia de Typhoon en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en variedades dialectales es desigual: en Isan la tasa de caracteres incorrectos alcanza el 34,64%, muy por encima del 8,23% de FLEURS.
- La licencia OpenThai Community 1.1 restringe el uso comercial a organizaciones con ingresos de grupo de hasta 10 millones de USD anuales; por encima se requiere licencia Enterprise de pago.
- El modelo base de NVIDIA se distribuye bajo OpenMDW 1.1, cuyos términos se mantienen sin cambios en el repositorio; es necesario revisar ambas licencias.
- El detector de pausas se ha corregido para no perder habla en grabaciones ruidosas, pero el propio autor indica que las reuniones en línea reales no se probaron; en condiciones de 0 dB SNR la tasa de error seguía siendo del 35,8%.
- El etiquetado de hablantes puede fragmentar grabaciones con muchas pausas casi silenciosas.
- El servicio alojado OpenThai ASR Realtime de iApp sigue ejecutando la versión 2.0, no la 2.1.
- El export ONNX disponible corresponde a la versión 2.0, no a la 2.1.
- No se documentan mecanismos de mitigación de sesgos ni tasas de alucinación específicas para ASR en la información disponible.
- Los pesos en 32 bits duplican el espacio frente a una cuantización de 16 bits; no se documentan opciones de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Export ONNX de la versión 2.0: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming-ONNX
- Servicio alojado OpenThai ASR Realtime: https://iapp.co.th/docs/speech/speech-to-text/realtime
- Paper de referencia (arXiv): https://arxiv.org/abs/2509.18722
- Repositorio de assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
