# iapp/OpenThai2.0-ASR-Streaming

## Resumen

OpenThai2.0-ASR-Streaming (publicado internamente como OpenThai2.1 ASR Streaming) es un modelo de reconocimiento automatico del habla (ASR) en tailandes con capacidad de transcripcion en tiempo real, desarrollado por iApp Technology como parte de la familia OpenThai (anteriormente OpenThaiGPT) y lanzado junto con AIEAT. Se trata de un fine-tune del modelo NVIDIA Nemotron 3.5 ASR Streaming 0.6B, adaptado especificamente al tailandes mediante 12.373 horas de audio en ese idioma mas 961 horas en ingles.

El modelo emplea una arquitectura de encoder FastConformer con atencion cacheada (cache-aware streaming) y decoder RNN-Transducer, con 640,4 millones de parametros en total. Su caracteristica principal es que transcribe mientras la persona habla, con una latencia configurable en tiempo de decodificacion entre 80 y 1120 ms, ofreciendo cuatro ajustes de latencia distintos a partir de un unico conjunto de pesos.

Es relevante porque cubre un nicho poco atendido: ASR en streaming de calidad para tailandes, un idioma con escasez de herramientas abiertas. Ademas, incorpora prompts de idioma (`th-TH` para salida integramente en escritura tailandesa y `th-mix` para conservar palabras inglesas en caracteres latinos), lo que resulta practico en un contexto donde el code-switching tailandes-ingles es habitual. La version 2.1 mejora la escritura de palabras inglesas y el rendimiento del servidor de referencia respecto a la 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer con streaming cache-aware + decoder RNN-Transducer, condicionado por prompt (NeMo `EncDecRNNTBPEModelWithPrompt`) |
| Parametros totales | 640,4 millones (0,64B): encoder 609,1 M (24 capas FastConformer, anchura 1.024), capa de prompt de idioma 4,5 M, decoder RNN-T 16,2 M (LSTM de 2 capas y 640 unidades), red conjunta 10,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventana de atencion configurable mediante `att_context_size`: `[56,0]`, `[56,3]`, `[56,6]`, `[56,13]` para latencias de 80, 320, 560 y 1120 ms respectivamente. Audio de cualquier duracion si se corta en pausas |
| Tipos de cuantizacion | no disponible (pesos en 32 bits; existe exportacion ONNX de la version 2.0) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | OpenThai Community License 1.0 (gratuita para investigacion, docencia, uso personal y pruebas, y para uso comercial por organizaciones con ingresos anuales de hasta 10 millones de USD; por encima requiere licencia Enterprise). El modelo base NVIDIA se distribuye bajo OpenMDW License Agreement 1.1 |
| Formato de pesos | `.nemo` (dos ficheros de 2,56 GB cada uno, pesos de 32 bits); exportacion ONNX disponible para la version 2.0 |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de ASR neuronal end-to-end de NVIDIA NeMo: un encoder FastConformer de 24 capas y dimension 1.024 que procesa caracteristicas log-mel de 128 bandas a 16 kHz, seguido de un decoder RNN-Transducer (LSTM de dos capas con 640 unidades) y una red conjunta. La innovacion clave es el mecanismo de atencion cache-aware, que permite procesar el audio por bloques manteniendo un estado de cache, de modo que la decodificacion puede realizarse de forma incremental con distintas latencias sin reentrenar el modelo. La variante `EncDecRNNTBPEModelWithPrompt` anade una capa de prompt de idioma de 4,5 M de parametros que condiciona la salida (escritura tailandesa completa frente a mezcla con latin).

El entrenamiento parte del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` y lo afina con 12.373 horas de habla tailandesa y 961 horas de ingles (LibriSpeech). El tokenizer resultante tiene 14.988 piezas: las 13.087 multilingues originales de NVIDIA mas 1.901 piezas nuevas especificas del tailandes. La version 2.1 anadio 6.000 pasos de entrenamiento adicionales con mas clips `th-mix` que contienen palabras en ingles, sin degradar la precision en tailandes (todas las pruebas quedan dentro de 0,3 puntos respecto a la 2.0). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del corpus tailandes.

## Capacidades

- Transcripcion de voz a texto en tailandes en tiempo real, con latencia configurable de 80, 320, 560 o 1120 ms.
- Transcripcion por lotes de ficheros de audio completos (procesamiento offline).
- Manejo de audio de cualquier duracion cuando se segmenta en pausas, como hace el servidor de referencia incluido.
- Soporte de code-switching tailandes-ingles mediante prompts: `th-TH` produce salida integramente en escritura tailandesa; `th-mix` conserva palabras inglesas en caracteres latinos.
- Procesamiento de audio mono a 16 kHz con 128 bandas log-mel.
- Deteccion de pausas y etiquetado de hablantes en el servidor de referencia (segmentacion de grabaciones con silencios).
- Ejecucion en GPU NVIDIA, GPU Apple (via `CHINDA_DEVICE=mps`) y CPU.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo puro de ASR.

## Casos de uso

- Subtitulado en directo de retransmisiones y reuniones: con 560 ms de latencia el modelo puede generar subtitulos casi sincronizados en tailandes, adecuado para television, webinars o videoconferencias donde el publico necesita seguir el audio en tiempo real.
- Transcripcion de reuniones y actas: el servidor de referencia segmenta por pausas y etiqueta hablantes, lo que permite generar transcripciones diarizadas de reuniones largas sin limite de duracion de audio.
- Atencion al cliente por voz: integrado en un pipeline de telefonia o VoIP, transcribe las llamadas en streaming para alimentar sistemas de analisis, busqueda o agentes conversacionales, con la ventaja de que el modelo es pequeno (2,6 GB de pesos) y cabe en infraestructura modesta.
- Generacion de subtitulos para archivos multimedia: procesamiento por lotes de videos y podcasts en tailandes, con la opcion `th-mix` para preservar terminos tecnicos en ingles tal como se pronuncian.
- Investigacion linguistica y sociolinguistica: la variante `th-mix` y los resultados por dominio (FLEURS, GigaSpeech2, TVSpeech, LOTUSDIS, Isan) permiten estudiar el code-switching y el habla dialectal, incluido el isan.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en vivo de clases, charlas o eventos en tailandes, desplegable en CPU de servidor (8 hilos) a velocidad 4x tiempo real para audio pregrabado o en directo a 560/320 ms.
- Analisis de contenido audiovisual a escala: con un H100 procesando ficheros a 257x tiempo real, se pueden transcribir grandes volumenes de archivo para indexacion, busqueda o moderacion.

## Benchmarks y rendimiento

Resultados de porcentaje de caracteres erroneos (CER, menor es mejor) a 560 ms de latencia:

| Conjunto de prueba | v2.0 (`th-TH`) | v2.1 (`th-TH`) |
|---|---:|---:|
| FLEURS | 8,47 | 8,23 |
| GigaSpeech2 | 15,35 | 15,42 |
| TVSpeech | 12,41 | 12,36 |
| LOTUSDIS | 20,77 | 20,56 |
| Isan | 34,90 | 34,64 |
| Media | — | 18,24 |

Escritura de palabras inglesas en caracteres latinos con `th-mix` (TVSpeech, 560 ms; recall / precision / F1):

| Modelo | Recall | Precision | F1 |
|---|---:|---:|---:|
| OpenThai 2.0 | 13,7% | 22,6% | 17,0 |
| OpenThai 2.1 | 22,5% | 28,1% | 25,0 |
| Typhoon (referencia) | 16,1% | 30,6% | 21,1 |

Rendimiento del servidor de referencia:

| Plataforma | Ficheros (velocidad) | Streams en directo a 560 ms |
|---|---|---|
| NVIDIA H100 | ~257x tiempo real | 24 por proceso; 48 con `CHINDA_WORKERS=2` |
| CPU de servidor, 8 hilos | ~4x tiempo real | 1 (sostenible a 560 y 320 ms) |
| Apple M3 Max, 1 hilo | ~3x tiempo real | 1 (sostenible a 560 y 320 ms) |

Tras la correccion del detector de pausas (23 de noviembre de 2026), con ruido blanco anadido sobre 12 grabaciones de TVSpeech: el CER paso de 38,4% a 23,0% a 5 dB SNR y de 78,7% a 35,8% a 0 dB SNR; sin ruido se mantuvo en 12,4%.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,6 GB solo para los pesos; en CPU el consumo total ronda los 6,5 GB de RAM.
- GPU recomendadas: NVIDIA H100 para maximo throughput (24 streams por proceso a 560 ms); cualquier GPU NVIDIA con suficiente memoria para 2,6 GB de pesos sirve para uso individual.
- GPU de consumo: cabe en GPUs consumer con al menos 4 GB de VRAM, aunque la model card no detalla modelos concretos; el modelo base de 0,6B es manejable en tarjetas como RTX 3060 o superiores.
- Opciones de despliegue: NeMo (libreria nativa), servidor de referencia incluido (con variables `CHINDA_WORKERS` y `CHINDA_DEVICE`), exportacion ONNX (version 2.0) para otros runtimes. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 80-1120 ms de latencia segun ajuste; 257x tiempo real en H100 para ficheros; 4x en CPU de 8 hilos; 3x en Apple M3 Max con un hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Notas |
|---|---|---|---|---|---|
| OpenThai2.0-ASR-Streaming (2.1) | 0,64B | th, en | Si, 80-1120 ms | OpenThai Community 1.0 (comercial con limite de 10 M USD) | Fine-tune tailandes de Nemotron; CER medio 18,24 a 560 ms |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0,6B | Multilingue | Si | OpenMDW 1.1 | Modelo base; no especializado en tailandes |
| Typhoon (referencia en la model card) | no disponible | th, en | no disponible | no disponible | Usado como comparacion en escritura de ingles con `th-mix` (F1 21,1 frente a 25,0) |

No se dispone en la informacion proporcionada de mas alternativas comparables de ASR en streaming para tailandes.

## Limitaciones y advertencias

- Precision desigual por dominio: el CER en habla dialectal isan (34,64) y en LOTUSDIS (20,56) es notablemente peor que en FLEURS (8,23), lo que limita su uso en contextos dialectales o de audio dificil.
- Sensibilidad al ruido: aunque la correccion de noviembre de 2026 mejoro mucho el comportamiento con ruido (CER de 78,7% a 35,8% a 0 dB SNR), en condiciones muy ruidosas la precision sigue siendo baja.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir texto plausible pero incorrecto, especialmente con nombres propios, cifras o terminos tecnicos.
- Cobertura limitada a tailandes e ingles; no soporta otros idiomas.
- La licencia OpenThai Community 1.0 restringe el uso comercial a organizaciones con ingresos (o presupuesto, en el sector publico) de hasta 10 millones de USD anuales; por encima se requiere licencia Enterprise de pago.
- La version 2.1 es la publicada, pero el servicio alojado OpenThai ASR Realtime de iApp sigue ejecutando la 2.0; la exportacion ONNX disponible corresponde tambien a la 2.0.
- El etiquetado de hablantes puede dividir en exceso grabaciones con muchos silencios casi totales; no se probo con reuniones online reales.
- Requiere audio mono a 16 kHz; el rendimiento en otras frecuencias de muestreo o canales no esta documentado.
- No dispone de capacidades de razonamiento, tool calling ni agentes; su uso en pipelines debe combinarse con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Exportacion ONNX (version 2.0): https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming-ONNX
- Servicio alojado OpenThai ASR Realtime: https://iapp.co.th/docs/speech/speech-to-text/realtime
- Paper de referencia (arXiv): https://arxiv.org/abs/2509.18722
- Contacto para licencia Enterprise: sale@iapp.co.th
