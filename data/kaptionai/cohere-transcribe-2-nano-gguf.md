# kaptionai/cohere-transcribe-2-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere y Cohere Labs, publicado bajo licencia Apache 2.0. La ficha que nos ocupa no es el modelo original, sino el repositorio `kaptionai/cohere-transcribe-2-nano-GGUF`, un espejo (mirror) sin modificaciones de dos ficheros GGUF (Q4_K_M y Q8_0) generados por handy-computer a partir del modelo base, pensado para su uso en runtimes ggml como transcribe.cpp.

El modelo cuenta con 456.018.823 parámetros totales y está orientado a la transcripción de audio multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. Su tamaño compacto (el fichero Q4_K_M ocupa unos 335 MB y el Q8_0 unos 528 MB) lo hace adecuado para inferencia en dispositivos con recursos limitados, incluyendo despliegues en local u on-device.

La relevancia de este repositorio es fundamentalmente de trazabilidad: Kaption mantiene una copia byte a byte de los GGUF originales para que su evaluación de voz en dispositivo apunte a una fuente que no será renombrada ni eliminada. No se trata de una versión nueva del modelo ni de una conversión propia, sino de un anclaje reproducible de artefactos ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura del transformer no detallada en la informacion proporcionada) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para runtimes ggml como transcribe.cpp); modelo base original en formato no especificado |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano (tipo de encoder/decoder, mecanismo de atención, etc.). Se trata de un modelo de reconocimiento automático del habla con 456 millones de parámetros, lo que lo sitúa en la categoría de modelos ASR compactos. El pipeline declarado es `automatic-speech-recognition` y la librería asociada a los ficheros es `transcribe.cpp`.

Respecto al entrenamiento, no se han facilitado datos sobre el número de horas de audio, la composición del dataset, ni si hubo fases de ajuste fino supervisado o preferencias. Tampoco se documentan innovaciones técnicas específicas (decodificación, atención lineal, etc.) en la información disponible. Lo único verificable es la cadena de conversión: handy-computer generó los GGUF a partir del modelo base en la revisión `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`, y Kaption replicó esos ficheros de forma byte a byte en la revisión `e964315c3683c5c767418452ccce0819f455ac11`.

## Capacidades

- Transcripción de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Reconocimiento automático del habla orientado a inferencia en local mediante runtimes ggml (transcribe.cpp).
- Ejecución con cuantizaciones ligeras (Q4_K_M, Q8_0) que reducen el peso del modelo por debajo de 530 MB.
- Capacidad multilingüe amplia para un modelo de su tamaño.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en dispositivo (on-device): el modelo puede ejecutarse localmente con transcribe.cpp en equipos con pocos recursos gracias a sus 456 M de parámetros y ficheros de 335-528 MB, útil para aplicaciones de dictado o notas de voz sin conexión.
- Subtitulado de vídeo multilingüe: con soporte para 14 idiomas, puede generar subtítulos en pipelines de postproducción o plataformas de contenido donde se requiera transcripción en varios idiomas sin depender de servicios en la nube.
- Evaluación reproducible de ASR: el repositorio sirve como fuente anclada para que equipos de investigación (como Kaption) fijen una revisión concreta de los pesos y eviten que un renombrado o borrado del upstream rompa sus comparativas.
- Prototipado de asistentes de voz: al ser un modelo pequeño y con licencia Apache 2.0, encaja en pruebas de concepto de asistentes conversacionales donde la latencia y el coste de infraestructura son críticos.
- Procesamiento por lotes de grabaciones: transcripción de archivos de audio en servidores modestos (CPU o GPU de gama baja) para actas de reuniones, entrevistas o atención al cliente, aprovechando la cuantización Q4_K_M para minimizar memoria.
- Integración en aplicaciones móviles o embebidas: el tamaño del fichero Q4_K_M (unos 335 MB) permite incluirlo en aplicaciones con almacenamiento limitado, siempre que el runtime ggml esté disponible en la plataforma objetivo.
- Investigación comparativa de cuantizaciones: útil para medir la degradación entre Q4_K_M y Q8_0 en tareas ASR, ya que ambos ficheros están disponibles y verificados por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, según las mediciones de Kaption, el fichero Q8_0 evaluado con transcribe.cpp en clips en inglés, español y portugués obtiene resultados dentro del margen de ruido respecto al modelo original; no se aportan cifras concretas (WER, latencia, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por el tamaño de los ficheros, el Q4_K_M (335 MB) y el Q8_0 (528 MB) requieren del orden de 0,5-1 GB de memoria en tiempo de ejecución, dependiendo del runtime y del búfer de audio.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder ejecutarlo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU consumer actuales e incluso en equipos integrados, dado el reducido tamaño de los pesos.
- Opciones de despliegue: transcribe.cpp (runtime ggml) es el destino declarado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR (por ejemplo, Whisper de OpenAI u otros modelos multilingües), por lo que no es posible establecer una comparativa rigurosa con cifras.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este mirror GGUF) | 456 M | no disponible | 14 | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones: no aporta mejoras ni correcciones sobre el modelo base; cualquier limitación del original se hereda íntegramente.
- No está respaldado por Cohere ni por Cohere Labs; el crédito del modelo corresponde a sus autores.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de idioma en la información disponible; en ASR es habitual que el rendimiento varíe entre idiomas, pero no hay datos que lo confirmen aquí.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio para conocer la cadena de modificaciones (en este caso, ninguna).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card indica que ninguna versión de Kaption descarga todavía estos ficheros: es un artefacto de investigación, no un paquete con soporte de producción.
- El uso requiere un runtime compatible con GGUF para ASR (transcribe.cpp); no es un modelo de chat ni sirve para generación de texto general.
- No se dispone de información sobre longitud máxima de audio procesable, manejo de ruido, diarización ni marcas de tiempo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base usada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Conversión GGUF original (handy-computer): https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
