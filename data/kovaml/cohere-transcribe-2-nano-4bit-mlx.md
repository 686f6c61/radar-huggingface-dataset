# KovaML/Cohere-Transcribe-2-Nano-4bit-MLX

## Resumen

Cohere-Transcribe-2-Nano-4bit-MLX es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Cohere Transcribe 2 Nano (450 millones de parametros), desarrollada por KovaML y empaquetada en formato MLX para su ejecucion local en Macs con Apple Silicon. El modelo original procede de CohereLabs y esta pensado para dictado y transcripcion en ingles, aunque conserva el soporte multilingue de 14 idiomas, la seleccion automatica de idioma, los modos de transcripcion literal o limpia y las marcas de tiempo por palabra.

La relevancia de esta ficha radica en que demuestra que una cuantizacion de 4 bits con tamano de grupo 64 sobre un modelo ASR pequeno mantiene la precision (WER de 7,27 % frente a 7,47 % del BF16 original en su conjunto de prueba) mientras reduce el peso de 912 MB a 365 MB y la memoria pico de proceso de 1.079 MB a 555 MB. Esto permite transcripcion local de audio en portatiles Apple sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer de reconocimiento del habla), cuantizado en MLX |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa audio en tramos; la implementacion de referencia divide audios de mas de 20 s) |
| Tipos de cuantizacion | 4 bits afina, tamano de grupo 64 (existen builds de 8, 6 y 4 bits con grupo 32 en la misma familia) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada del checkpoint BF16 original de Cohere Transcribe 2 Nano, un modelo de reconocimiento automatico del habla de 450 millones de parametros de la familia Cohere ASR v2. La conversion se realizo con `mlx_audio.convert` de mlx-audio 0.6.11 sobre MLX 0.32.5, aplicando cuantizacion afina a 4 bits con tamano de grupo 64 sin modificar ningun otro componente del modelo.

El modelo conserva todas las capacidades del original: 14 idiomas, seleccion automatica de idioma, transcripcion literal o limpia y marcas de tiempo por palabra, para lo cual se incluye el directorio `alignment_tokenizer/`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Seleccion automatica de idioma, sin necesidad de indicarlo explicitamente.
- Dos modos de transcripcion: literal (verbatim) y limpia (clean).
- Marcas de tiempo por palabra mediante el tokenizador de alineacion incluido.
- Procesamiento local en Apple Silicon con la libreria mlx-audio.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado local en Mac: el modelo se integra en aplicaciones de escritura por voz en Apple Silicon con un peso de 365 MB y 555 MB de memoria pico, lo que permite mantenerlo cargado en segundo plano sin penalizar el rendimiento del sistema.
- Transcripcion de reuniones y entrevistas: con marcas de tiempo por palabra y modo limpio, se pueden generar actas o subtitulos a partir de grabaciones, dividiendo audios largos en tramos de menos de 20 segundos para controlar la memoria.
- Subtitulado de video en multiples idiomas: el soporte de 14 idiomas y la seleccion automatica de idioma facilitan generar subtitulos para contenido en espanol, ingles, frances, aleman, etc., sin configuracion manual.
- Procesamiento por lotes de audio en servidores Apple: el rendimiento medido de 113x (segundos de audio por segundo de computo) permite transcribir grandes volumenes de grabaciones en un Mac con chip M5 Pro.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, ejecutandose integramente en el dispositivo sin enviar audio a la nube.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones telefonicas en varios idiomas para extraer texto y alimentar sistemas de analisis de calidad o busqueda.
- Archivado y busqueda de contenido audiovisual: convertir grabaciones historicas a texto indexable con marcas de tiempo para localizar fragmentos concretos.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 200 clips en ingles (40 filas consecutivas de un desplazamiento aleatorio en cada uno de cinco conjuntos del Open ASR Leaderboard, 11,5 minutos y 2.049 palabras de referencia), con normalizador simple (minusculas, sin puntuacion ni muletillas, numeros sin expandir), idioma `en`, modo `clean` y decodificacion greedy. Las cifras absolutas no son comparables con el leaderboard; solo la comparacion relativa es significativa.

| Build | Pesos | WER todas las palabras | WER media de 5 conjuntos | RAM pico | RAM en reposo | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | 912 MB | 7,47 % | 9,58 % | 1.079 MB | 1.064 MB | 88x |
| 8 bits, grupo 64 | 565 MB | 7,47 % | 9,58 % | 746 MB | 733 MB | 104x |
| 6 bits, grupo 64 | 465 MB | 7,27 % | 9,20 % | 660 MB | 638 MB | 108x |
| 4 bits, grupo 64 (este repo) | 365 MB | 7,27 % | 9,29 % | 555 MB | 543 MB | 113x |
| 4 bits, grupo 32 | 390 MB | 7,47 % | 9,57 % | 580 MB | 567 MB | 111x |

WER por conjunto, BF16 a 4 bits: AMI 8,00 % a 7,06 %, Earnings-22 19,42 % a 18,71 %, LibriSpeech test-clean 1,25 % a 1,25 %, test-other 3,43 % a 3,64 %, GigaSpeech 15,81 % a 15,81 %. La diferencia entre builds es de 4 palabras (153 frente a 149 errores), dentro del ruido para un conjunto de este tamano.

Medido en un MacBook Pro con M5 Pro (64 GB de memoria unificada, macOS 27.3), una ejecucion por build y bajo carga variable de fondo. La velocidad se expresa en segundos de audio por segundo de computo. La memoria es el footprint fisico del proceso muestreado cada 0,3 s, incluyendo carga del modelo y una llamada de calentamiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 555 MB de RAM pico de proceso para el build de 4 bits (543 MB en reposo), segun las mediciones del autor en Apple Silicon.
- GPU compatibles: exclusivamente Apple Silicon (chips de la familia M de Apple); el formato MLX no se ejecuta en GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con Apple Silicon; el autor lo midio en un MacBook Pro con M5 Pro y 64 GB de memoria unificada.
- Despliegue: libreria mlx-audio 0.6.11 con MLX 0.32.5; carga mediante `mlx_audio.stt.load` y generacion con `mlx_audio.stt.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 113x en segundos de audio por segundo de computo en M5 Pro, es decir, mas de 100 segundos de audio transcritos por segundo de computo.
- Ajustes recomendados por el autor: limitar la cache de buffers de MLX con `mx.set_cache_limit(256 MB)`, llamar a `mx.clear_cache()` tras cada peticion y dividir audios de mas de 20 s en puntos de silencio. Sin estos ajustes, la memoria crece con la duracion de la grabacion (en una serie de diez grabaciones de 10 a 120 s, el BF16 alcanzo 1.762 MB sin ajustes frente a 1.183 MB con ellos; el build de 4 bits llego a 650 MB en la misma serie).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (ingles, conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Nano-4bit-MLX (este) | 450 M | no disponible | 7,27 % | Apache 2.0 | Hugging Face, formato MLX |
| Cohere Transcribe 2 Nano BF16 (original) | 450 M | no disponible | 7,47 % | Apache 2.0 | Hugging Face |
| Cohere-Transcribe-2-Nano 8bit-MLX | 450 M | no disponible | 7,47 % | Apache 2.0 | Hugging Face, formato MLX |
| Cohere-Transcribe-2-Nano 6bit-MLX | 450 M | no disponible | 7,27 % | Apache 2.0 | Hugging Face, formato MLX |

La comparativa se limita a los builds de la misma familia publicados por el autor; no se dispone de datos de modelos ASR de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks del autor usan un normalizador simple y un conjunto de 200 clips; las cifras absolutas no son comparables con el Open ASR Leaderboard y la diferencia de 4 palabras entre builds esta dentro del ruido estadistico.
- Las mediciones se realizaron en una unica ejecucion por build y bajo carga variable de fondo, por lo que la velocidad y la memoria son estimaciones, no valores garantizados.
- El formato MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA, AMD ni en CPU convencional.
- Sin los ajustes de cache y division de audio recomendados por el autor, la memoria crece con la duracion de la grabacion.
- El modelo esta orientado al dictado en ingles segun la model card, aunque conserva los 14 idiomas del original; no se aportan metricas de WER para idiomas distintos del ingles.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en audio con ruido o acentos no representados en el conjunto de prueba.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KovaML/Cohere-Transcribe-2-Nano-4bit-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision concreta del modelo base citada en la model card: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Libreria mlx-audio: https://github.com/Neywa-Labs/mlx-audio
- Conjunto de datos Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Perfil del autor: https://huggingface.co/KovaML
