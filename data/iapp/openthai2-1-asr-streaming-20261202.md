# iapp/OpenThai2.1-ASR-Streaming-20261202

## Resumen

OpenThai2.1-ASR-Streaming es un modelo de reconocimiento automatico del habla (ASR) en tailandes con capacidad de transcripcion en tiempo real ("streaming"), desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT). Es un ajuste fino del modelo base NVIDIA Nemotron 3.5 ASR Streaming 0.6B y resuelve el problema de transcribir voz tailandesa mientras se habla, con una latencia configurable de solo 80 a 1120 ms, en lugar de esperar a que termine el audio completo.

El modelo tiene 640,4 millones de parametros (0,64B) y emplea una arquitectura cache-aware streaming FastConformer como encoder junto con un decoder RNN-Transducer y una capa de prompt de idioma. Es relevante porque ofrece una solucion open source (con licencia comunitaria) para ASR streaming en tailandes, un idioma con relativamente pocos recursos, y ademas soporta cierta mezcla de ingles, lo que lo hace util para entornos reales de habla bilingue.

La version 2.1 mantiene la misma arquitectura y nombres de fichero que la 2.0, mejora la escritura de palabras inglesas en alfabeto latino con el prompt `th-mix` y publica un servidor de referencia que soporta mas flujos en vivo simultaneos. El modelo esta entrenado con 12.373 horas de voz tailandesa y 961 horas de ingles (LibriSpeech).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-aware streaming FastConformer (encoder) + RNN-Transducer (decoder), condicionado por prompt (NeMo `EncDecRNNTBPEModelWithPrompt`) |
| Parametros totales | 640,4 millones (0,64B): encoder 609,1 M (24 capas, 1024 de ancho), capa de prompt 4,5 M, decoder RNN-T 16,2 M (LSTM de 2 capas y 640), red conjunta 10,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; audio de cualquier duracion si se corta en pausas; latencias de 80, 320, 560 y 1120 ms (`att_context_size` `[56,0]`, `[56,3]`, `[56,6]`, `[56,13]`) |
| Tipos de cuantizacion | no disponible (pesos de 32 bits en los ficheros `.nemo`); exportacion ONNX disponible para la version 2.0 |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | OpenThai Community License 1.0 (basada en OpenMDW 1.1 de NVIDIA) |
| Formato de pesos | `.nemo` (NeMo), 32-bit; exportacion ONNX para la version 2.0 |
| Tamano del repositorio | 10,3 GB (dos ficheros `.nemo` de 2,56 GB cada uno) |
| Entrada | audio mono a 16 kHz (128 bandas log-mel) |
| Tokenizer | 14.988 piezas: 13.087 multilingues de NVIDIA y 1.901 nuevas en tailandes |
| Memoria | ~2,6 GB para los pesos; ~6,5 GB de RAM en total en CPU |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer con atencion cache-aware, que le permite procesar audio en streaming manteniendo un estado interno (cache) en lugar de requerir el audio completo, con un decoder RNN-Transducer basado en una LSTM de dos capas de 640 unidades y una red conjunta. Una capa de prompt de idioma de 4,5 millones de parametros condiciona la salida: el prompt `th-TH` produce todo en escritura tailandesa, mientras que `th-mix` escribe las palabras inglesas en alfabeto latino. La latencia se selecciona en el momento de la decodificacion mediante el parametro `att_context_size`, con cuatro ajustes predefinidos.

El entrenamiento utilizo 12.373 horas de voz tailandesa y 961 horas de ingles (LibriSpeech). La version 2.1 se entreno con 6.000 pasos adicionales con mas clips `th-mix` que contienen palabras inglesas, lo que mejoro la recuperacion de terminos en latin (F1 de 17,0 a 25,0 en TVSpeech a 560 ms) manteniendo la precision en tailandes dentro de 0,3 puntos respecto a la 2.0. Se corrigieron ademas problemas reportados por usuarios: la escritura de ำ como un solo caracter, el corte de pausas en grabaciones con muchos silencios y la deteccion de pausas en audio ruidoso (el error de caracteres con ruido blanco a 5 dB SNR bajo de 38,4% a 23,0%, y a 0 dB de 78,7% a 35,8%).

## Capacidades

- Transcripcion de voz a texto en tailandes en tiempo real (streaming), con latencia configurable de 80, 320, 560 o 1120 ms.
- Transcripcion de audio completo (procesamiento por lotes) a unas 257 veces la velocidad real en una NVIDIA H100.
- Manejo de habla bilingue tailandes-ingles: con el prompt `th-mix` escribe palabras inglesas en alfabeto latino.
- Deteccion y gestion de pausas para segmentar audio de cualquier duracion.
- Soporte de multiples flujos en vivo simultaneos mediante un servidor de referencia (unas 24 por proceso en H100 a 560 ms, 48 con dos procesos).
- Ejecucion en CPU (unas 4 veces la velocidad real con 8 hilos) y en GPU de Apple (M3 Max, unas 3 veces la velocidad real con 1 hilo).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulacion en directo de retransmisiones y television: el modelo transcribe voz tailandesa con 560 ms de latencia, adecuado para subtitulos en vivo donde el desfase debe ser minimo; el ajuste de 80 ms permite aplicaciones de subtitulado casi instantaneo.
- Actas y transcripcion de reuniones: el servidor de referencia corta el audio en pausas y mantiene varios flujos simultaneos, lo que permite transcribir reuniones de varias horas con hablantes que se alternan.
- Atencion al cliente por voz: integrado en un pipeline de telefonia, el modelo convierte el audio del cliente en texto en tiempo real para alimentar un sistema de respuesta o un agente conversacional, con soporte de mezcla tailandes-ingles para terminos tecnicos.
- Transcripcion de archivos de audio y video por lotes: a 257 veces la velocidad real en H100, permite procesar grandes archivos de archivo (podcasts, grabaciones de clase) de forma economica.
- Accesibilidad para personas con discapacidad auditiva: genera subtitulos en tiempo real en aplicaciones de videollamada o conferencias, con la opcion de latencia de 320 o 560 ms segun el equilibrio entre precision y retardo.
- Analitica de contenido audiovisual: transcripcion masiva de emisiones de TV (evaluado en TVSpeech y GigaSpeech2) para indexacion, busqueda y moderacion de contenido en tailandes.
- Asistentes de voz en dispositivos con recursos limitados: el modelo ocupa unos 2,6 GB de pesos y puede ejecutarse en CPU, lo que permite desplegarlo en servidores sin GPU o en equipos Apple.

## Benchmarks y rendimiento

Resultados de porcentaje de caracteres erroneos (CER, menor es mejor) a 560 ms de latencia:

| Conjunto de prueba | CER (%) |
|---|---|
| FLEURS | 8,23 |
| GigaSpeech2 | 15,42 |
| TVSpeech | 12,36 |
| LOTUSDIS | 20,56 |
| Isan | 34,64 |
| Media | 18,24 |

Recuperacion de palabras inglesas en alfabeto latino con `th-mix` (TVSpeech, 560 ms; recall / precision / F1):

| Modelo | Recall | Precision | F1 |
|---|---|---|---|
| OpenThai2.1 | 22,5% | 28,1% | 25,0 |
| OpenThai2.0 | 13,7% | 22,6% | 17,0 |
| Typhoon | 16,1% | 30,6% | 21,1 |

Rendimiento de velocidad:

| Entorno | Archivos | Flujo en vivo |
|---|---|---|
| NVIDIA H100 | ~257x tiempo real | ~24 flujos por proceso a 560 ms |
| CPU de servidor (8 hilos) | ~4x tiempo real | Mantiene el ritmo a 560 y 320 ms |
| Apple M3 Max (1 hilo) | ~3x tiempo real | Mantiene el ritmo a 560 y 320 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan unos 2,6 GB y en CPU el consumo total de RAM es de unos 6,5 GB.
- GPU recomendadas: NVIDIA H100 para maximo throughput (unas 257 veces la velocidad real en archivos y 24 flujos en vivo por proceso); GPU de Apple (MPS) soportadas por el servidor de referencia.
- Cabe en GPU de consumo: si, dado el tamano de 0,64B y 2,6 GB de pesos, es viable en GPU consumer con suficiente memoria, aunque no se publican cifras especificas de VRAM.
- Opciones de despliegue: NeMo (libreria nativa), servidor de referencia incluido (con variables como `CHINDA_WORKERS` y `CHINDA_DEVICE`), exportacion ONNX para la version 2.0; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo NeMo de ASR).
- Latencia y throughput: latencia configurable de 80 a 1120 ms; throughput de ~257x tiempo real en H100 para archivos y ~4x en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/latencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Streaming | 0,64B | Streaming, 80-1120 ms | th, en | OpenThai Community 1.0 | Hugging Face (iapp) |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B (modelo base) | 0,6B | Streaming | multilingue | OpenMDW 1.1 | Hugging Face (nvidia) |
| OpenThai2.0-ASR-Streaming | 0,64B | Streaming, 80-1120 ms | th, en | OpenThai Community 1.0 | Hugging Face (tag `v2.0`) |

No se dispone de datos de benchmarks comparativos con otros modelos ASR tailandeses en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tailandes e ingles; no se documenta soporte de otros idiomas.
- La precision en el conjunto Isan es notablemente inferior (CER 34,64%) que en el resto, lo que indica dificultades con variedades dialectales o acentos regionales.
- Riesgo de alucinacion y errores de transcripcion, especialmente en audio ruidoso: con ruido blanco a 0 dB SNR el error de caracteres sube al 35,8% incluso tras las correcciones de la version 2.1.
- La licencia OpenThai Community 1.0 permite uso gratuito para investigacion, docencia, uso personal y pruebas, y uso comercial solo a organizaciones con ingresos (o presupuesto) de hasta 10 millones de USD anuales; las organizaciones mayores necesitan una licencia Enterprise.
- El modelo base NVIDIA esta bajo OpenMDW 1.1, cuyos terminos se mantienen sin cambios en el repositorio.
- La version 2.1 no tiene exportacion ONNX propia (la disponible corresponde a la 2.0), lo que puede limitar el despliegue en entornos que dependan de ONNX.
- El servicio alojado de iApp (OpenThai ASR Realtime) sigue ejecutando la version 2.0, no la 2.1.
- No se documentan pruebas en reuniones online reales para la deteccion de pausas; las pruebas de ruido se hicieron con ruido blanco anadido, no con ruido real de sala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Exportacion ONNX (version 2.0): https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming-ONNX
- Servicio alojado OpenThai ASR Realtime: https://iapp.co.th/docs/speech/speech-to-text/realtime
- Paper de referencia: arxiv:2509.18722
- Licencia OpenThai Community 1.0: fichero `LICENSE` del repositorio
- Licencia OpenMDW 1.1: fichero `LICENSE-OpenMDW-1.1` del repositorio
