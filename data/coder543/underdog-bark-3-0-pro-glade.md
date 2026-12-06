# coder543/underdog-bark-3.0-pro-glade

## Resumen

Underdog Bark 3.0 Pro para Glade es una conversión del checkpoint de reconocimiento automático del habla (ASR) Underdog-Bark-3.0-Pro de Conway Research, empaquetada por el usuario coder543 como grafos Core AI ejecutables en hardware Apple. El modelo original desciende de Parakeet Ultra y emplea una arquitectura FastConformer/TDT en inglés con 627.008.134 parámetros exactos, pensada para transcripción con marcas de tiempo a nivel de palabra. Esta conversión no es un modelo nuevo: es un artefacto de despliegue que transforma el contenedor BF16 original en grafos FP16 optimizados para el runtime Glade sobre Neural Engine de Apple.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de portabilidad de un modelo ASR de tamaño medio (unos 627 M de parámetros) a un formato propietario de Apple, con requisitos estrictos de sistema operativo (iOS 27 o macOS 27) y silicio físico de Apple. Por otro, ofrece datos de rendimiento medidos en dispositivos concretos: RTFx de 58,4× en audio de 20 segundos y 263,5× en una grabación de 18 minutos en un MacBook Air M3, y 424,4× en un iPhone Duo con A20 Pro. El bundle ocupa 1.329,8 MB y el repo 1,3 GB.

Conviene subrayar que se trata de un modelo solo para inglés, con licencia CC-BY-4.0 y sin cabecera VAD publicada, lo que condiciona su uso en producción. No hay resultados de benchmarks amplios publicados en la información disponible más allá de un WER del 2,25% sobre una única grabación de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer/TDT (encoder Conformer rápido + predictor LSTM TDT) |
| Parámetros totales | 627.008.134 (exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos contiguos de hasta 60 segundos; forma de encoder de 768 posiciones |
| Tipos de cuantización | conversión de BF16 a grafos FP16; sidecar del decodificador de host conserva BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | grafos Core AI (no safetensors ni GGUF); bundle de 1.329,8 MB con metadata.json y runtime.json |

## Arquitectura y entrenamiento

El modelo base es un FastConformer/TDT con 24 capas de encoder, 1.024 canales y ocho cabezas de atención, más un predictor LSTM de dos capas y 640 canales. La conversión mantiene la forma de encoder de 768 posiciones dividida en seis activos de cuatro capas, conservando atención bidireccional completa y la base finita de posiciones relativas dentro de cada fragmento; el staging no parte el contexto de atención. La entrada es mono a 16 kHz con frontend log-mel de 128 bins y 250 ms de silencio inicial por fragmento independiente, que se eliminan de las marcas de tiempo devueltas. La decodificación es TDT voraz con duraciones de 0 a 4 y como máximo diez símbolos por frame acústico, siguiendo los valores por defecto del modelo original.

La conversión aplica reescrituras de grafo verificadas contra una fuente FP32 antes de las pruebas nativas: SiLU con matemática equivalente exp/división, máscaras de convolución antes de la proyección GLU sin sesgo, y convoluciones depthwise de nueve taps con productos desplazados explícitos y sumas balanceadas. El host se encarga del audio en bruto, la planificación de fragmentos, la decodificación TDT voraz, la tokenización y las marcas de tiempo nativas a nivel de palabra (paso de frame de 80 ms, sin alineamiento forzado). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto y marcas de tiempo a nivel de palabra.
- Procesamiento por fragmentos contiguos de hasta 60 segundos en fronteras silenciosas, conservando todas las muestras de audio, incluido el silencio.
- Dos peticiones de encoder concurrentes y decodificador ANE FP16 por lotes con capacidades 16 y 32.
- Frontend log-mel de 128 bins integrado en el pipeline de conversión.
- Sin cabecera VAD publicada: la detección de actividad de voz debe resolverse fuera del modelo.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Sin capacidades de visión, audio generativo ni modo de pensamiento.
- Multilingüismo limitado al inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el modelo procesa grabaciones largas en fragmentos de hasta 60 segundos con marcas de tiempo por palabra, adecuado para generar actas con referencias temporales en un Mac con silicio Apple.
- Subtitulado y alineamiento aproximado de vídeo en inglés: las marcas de tiempo nativas con paso de 80 ms permiten generar subtítulos sincronizados, aunque no sustituyen a un alineamiento forzado.
- Dictado en aplicaciones iOS: con 1,99 GB de huella pico en un iPhone Duo y 424,4× de velocidad en tiempo real, encaja en flujos de dictado en primer plano con procesamiento local.
- Transcripción por lotes en servidores Mac: el RTFx de 263,5× en una grabación de 18 minutos permite procesar archivos de audio en minutos en un MacBook Air M3.
- Indexación y búsqueda de archivos de audio: la salida con timestamps facilita la creación de índices temporales para búsqueda sobre grabaciones de llamadas o podcasts en inglés.
- Preprocesado de datasets de voz para investigación: la conversión verifica la coincidencia de IDs de token con el modelo original en los 21 cortes idénticos de fragmento, lo que permite usarla como paso de transcripción reproducible en pipelines de datos.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir el rendimiento del Neural Engine frente a GPU en tareas ASR, con capturas de Instruments que confirman predicciones ANE sin intervalos de GPU.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad y un único resultado de precisión, no una batería de benchmarks estándar.

| Prueba | Plataforma | Resultado |
|---|---|---|
| Audio de 20 s | MacBook Air M3, 16 GB, macOS 27.0.1 | 0,342 s, RTFx 58,4× |
| Audio de 18 min 15 s | MacBook Air M3, 16 GB, macOS 27.0.1 | 4,157 s, RTFx 263,5× |
| Grabación completa (CLI) | MacBook Pro M5 Max, 64 GB, macOS 27.2.1 | 3,334 s, RTFx 328,6× |
| Grabación completa | iPhone Duo (A20 Pro), iOS 27.1 | 2,581 s, RTFx 424,4× |
| WER normalizado Whisper | MacBook Air M3, grabación JFK | 2,25% (50/2220 errores) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes ASR como LibriSpeech) en la información disponible. El WER de 2,25% corresponde a una única grabación en inglés y no constituye una clasificación amplia de precisión.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; la huella pico muestreada fue de 2,11 GB en Mac (cliente más ANE) y 1,99 GB en iPhone, excluyendo asignaciones de driver no contabilizadas.
- GPU recomendadas: no se usa GPU; el runtime solicita ejecución en Neural Engine. Las capturas de Instruments observaron predicciones ANE en todas las llamadas al encoder y al decodificador por lotes, sin intervalos de GPU.
- Consumer GPU: no compatible con GPU NVIDIA o AMD; requiere silicio Apple físico.
- Sistemas operativos: iOS 27 o macOS 27 como mínimo.
- Opciones de despliegue: exclusivamente el runtime Glade; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Preparación inicial: 84,5 s en el primer `prepare()` observado en M3 y 154,4 s en iPhone; la preparación en caché posterior fue de 0,131 s.
- Throughput: RTFx entre 58,4× y 424,4× según dispositivo y duración del audio, con concurrencia de encoder dos en las pruebas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Underdog Bark 3.0 Pro (Glade) | 627.008.134 | fragmentos de hasta 60 s | en | CC-BY-4.0 | Glade, Apple silicon, iOS/macOS 27 |
| Underdog-Bark-3.0-Pro (original) | no disponible | no disponible | en | CC-BY-4.0 | checkpoint BF16 original |
| Alternativas ASR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos ASR comparables (por ejemplo, variantes de Whisper o Parakeet) con parámetros, contexto y rendimiento verificables, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Sin cabecera VAD: la segmentación por actividad de voz debe implementarse externamente.
- Las marcas de tiempo nativas TDT tienen paso de 80 ms y no son alineamiento forzado; pueden desviarse en habla rápida o solapada.
- El WER de 2,25% procede de una única grabación en inglés; no hay verificación independiente de las afirmaciones de precisión del publicador.
- La conversión no está respaldada por Conway Research, Moondream ni NVIDIA, según la propia model card.
- Requiere hardware Apple físico y versiones de sistema muy recientes (iOS 27 o macOS 27), lo que limita el despliegue en flotas heterogéneas.
- La preparación inicial puede tardar entre 84,5 y 154,4 segundos; no se estableció una estimación limpia de compilación en dispositivo sin caché.
- Las métricas de memoria usan contadores de VM de tareas no solapadas y no demuestran residencia física ni capturan todas las asignaciones compartidas del driver.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero obliga a conservar avisos de licencia y NOTICE.
- Riesgo de alucinación en audio ruidoso o con acentos no representados en el entrenamiento original, aunque no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/underdog-bark-3.0-pro-glade
- Modelo base: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro
- Grabación de referencia JFK y banco de pruebas: https://github.com/coder543/stt-bench-matrix/tree/main/samples
- Repositorio de referencia del modelo base en Hugging Face (LoyalAI/Underdog-Bark-3.0-Pro): https://huggingface.co/LoyalAI/Underdog-Bark-3.0-Pro
