# kjarni-ai/Qwen3-ForcedAligner-0.6B

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineamiento forzado (*forced alignment*) de audio y texto desarrollado originalmente por Qwen (Alibaba) y redistribuido sin cambios por kjarni-ai para su uso desde la librería Kjarni. Dado un audio y su transcripción, el modelo devuelve las marcas temporales de inicio y fin de cada palabra con una resolución de 80 ms, lo que permite sincronizar transcripciones con la señal de voz.

El modelo se basa en la familia Qwen3 y cuenta con 917.728.896 parámetros de pesos completos según los metadatos del Hub, con un repositorio de 1,8 GB. Se integra en Kjarni (a partir de la versión 0.9.3) como paso posterior a la transcripción de Qwen3-ASR: cuando se solicitan marcas temporales por palabra o identificación de hablantes, Kjarni descarga y carga este modelo automáticamente y lo ejecuta en CPU.

Su relevancia actual radica en que cubre una necesidad concreta de los pipelines de ASR en abierto: obtener alineamientos a nivel de palabra en local, sin depender de servicios en la nube, con soporte para once idiomas y una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (familia Qwen3-ASR), tarea de token-classification para alineamiento forzado |
| Parametros totales | 917.728.896 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de la familia Qwen3-ASR y se emplea como cabecera de clasificación de tokens para alinear una transcripción con su audio. La salida son marcas temporales de inicio y fin por palabra con una granularidad de 80 ms. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO.

El repositorio de kjarni-ai es una réplica sin modificaciones del modelo original de Qwen (`Qwen/Qwen3-ForcedAligner-0.6B-hf`), empaquetada para que Kjarni la cargue localmente. Según la model card, los tiempos producidos por Kjarni coinciden con los del aligner de transformers en los clips de prueba del autor. La integración con Kjarni permite solicitar marcas temporales por palabra o identificación de hablantes a partir de un transcriber Qwen3-ASR, ejecutando la inferencia en CPU.

## Capacidades

- Alineamiento forzado de audio y transcripción con marcas de inicio y fin por palabra.
- Resolución temporal de 80 ms.
- Soporte de once idiomas: chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español (coreano a partir de Kjarni 0.9.6; en otros idiomas los segmentos no tienen palabras).
- Integración con Qwen3-ASR para obtener marcas temporales por palabra y detección de hablantes.
- Ejecución en local y sin conexión (offline), con descarga de aproximadamente 1,8 GB en el primer uso.
- API disponible en línea de comandos, Python, Rust, C#, C++23 y Go a través de Kjarni.
- No es un modelo generativo: su tarea es la clasificación de tokens para alineamiento, no la generación de texto ni el razonamiento.

## Casos de uso

- Subtitulado y karaoke: sincronizar cada palabra de una transcripción con su instante exacto de pronunciación para generar subtítulos resaltados palabra a palabra.
- Edición de vídeo y podcast: localizar con precisión el inicio y fin de cada palabra para cortar, censurar o resegmentar audio en función del contenido hablado.
- Análisis forense y de cumplimiento: verificar que una transcripción corresponde realmente al audio y localizar pasajes concretos dentro de grabaciones largas.
- Pipelines de ASR en producción: añadir marcas temporales por palabra a las salidas de Qwen3-ASR sin salir del entorno local ni enviar audio a servicios externos.
- Búsqueda sobre audio: indexar palabras con sus instantes para permitir búsquedas de texto que devuelvan el momento exacto en el que se pronunció un término.
- Investigación lingüística y fonética: obtener alineamientos a nivel de palabra en once idiomas para estudios de duración, pausas y ritmo del habla.
- Diarización asistida: combinado con la detección de hablantes de Kjarni, asignar palabras a segmentos de hablante con marcas temporales consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que los tiempos producidos por Kjarni coinciden con los del aligner de transformers en los clips de prueba del autor, sin cifras comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo se ejecuta en CPU según la model card.
- GPU recomendadas: no disponible; la integración documentada de Kjarni utiliza CPU.
- Cabe en GPU de consumo: no disponible (no se documentan requisitos de GPU).
- Despliegue: a través de la librería Kjarni (CLI, Python, Rust, C#, C++23 y Go); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño en disco: aproximadamente 1,8 GB, descargado en el primer uso.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo se apoya en la familia Qwen3-ASR de Qwen (mismo autor original, licencia Apache 2.0) y se distribuye empaquetado para Kjarni.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (kjarni-ai) | 917.728.896 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas de alineamiento forzado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de clasificación de tokens para alineamiento, no un modelo generativo; no debe usarse para generar texto, responder preguntas ni razonar.
- En idiomas distintos de chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso, español y coreano, los segmentos resultantes no incluyen palabras.
- El soporte de coreano en Kjarni requiere la versión 0.9.6 o superior.
- La resolución temporal es de 80 ms; no se documenta precisión subpalabra.
- No se documentan sesgos, tasas de error por idioma ni comportamiento ante audio ruidoso o solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero al ser una réplica del modelo original conviene revisar también las condiciones del repositorio base de Qwen.
- La integración documentada se realiza a través de Kjarni; no se documentan formatos de despliegue alternativos (por ejemplo, GGUF o servidores de inferencia estándar).
- El número de descargas (55) y de likes (0) es bajo, por lo que la validación comunitaria del paquete es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- README de instalación de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
