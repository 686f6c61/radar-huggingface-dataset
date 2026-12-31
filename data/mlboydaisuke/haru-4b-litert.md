# mlboydaisuke/Haru-4B-LiteRT

## Resumen

Haru-4B-LiteRT es una conversión a LiteRT (formato TFLite) del modelo de diálogo hablado Haru-4B, desarrollado originalmente por higurashi-ai y empaquetado por el usuario mlboydaisuke. El modelo original es un sistema de audio-a-audio capaz de "escuchar y hablar al mismo tiempo", es decir, mantiene una conversación de voz bidireccional de forma continua, sin turnos estrictos, de manera similar a una llamada telefónica. Esta versión LiteRT traduce el modelo a un conjunto de ficheros y scripts de Python que permiten ejecutarlo en la GPU de un Mac con cuantización de 8 bits (w8), procesando audio en tiempo real con una latencia inferior al tiempo real en un Apple M4 Max.

La relevancia de esta publicación radica en que facilita la ejecución local de un modelo de diálogo hablado de 4.000 millones de parámetros en hardware de consumo Apple, sin necesidad de servidores ni APIs externas. El pipeline es audio-to-audio y soporta nueve idiomas declarados (inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano), aunque el autor solo ha probado inglés con estos ficheros. La licencia es Apache 2.0 y el repositorio ocupa 5,6 GB, que se expanden a unos 20,97 GB en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base Haru-4B no detalla su arquitectura en la informacion proporcionada; el pipeline es audio-to-audio) |
| Parametros totales | 4.000 millones (segun el nombre del modelo base Haru-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.024 posiciones (equivale a 105,5 s de conversacion con las entradas de ejemplo) |
| Tipos de cuantizacion | 8 bits (w8), segun los resultados generados en `talk/results/w8/` |
| Idiomas soportados | Ingles, espanol, portugues, aleman, frances, chino, japones, ruso y coreano (declarados; solo ingles probado con estos ficheros) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Haru-4B en la documentacion proporcionada. Se sabe que es un modelo de diálogo hablado con capacidad de escucha y habla simultánea, orientado a conversaciones de voz continuas sin turnos estrictos. La versión LiteRT es una conversión cuantizada a 8 bits del modelo original, empaquetada con scripts de Python (`runner.py`, `fetch.py`) que gestionan la carga del tokenizador (obtenido del repositorio original) y la inferencia sobre GPU o CPU mediante LiteRT.

Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El modelo base se describe en su model card como "un modelo base preentrenado, publicado para investigación", que "no es una fuente fiable de hechos y no sigue instrucciones como lo haría un asistente". No se mencionan innovaciones técnicas específicas más allá de la propia conversión a LiteRT y la cuantización w8.

## Capacidades

- Diálogo hablado bidireccional en tiempo real (audio-to-audio): el modelo escucha y genera voz de forma simultánea.
- Imitación de voz a partir de un clip de referencia de 3 a 180 segundos (`--voice`).
- Personalización mediante texto de personaje (`--card` o `--character`) que define el rol del modelo.
- Generación de audio de conversación: produce WAV con el otro hablante en el canal izquierdo y el modelo en el derecho, además de un WAV solo con la voz del modelo.
- Soporte multilingüe declarado para nueve idiomas (en, es, pt, de, fr, zh, ja, ru, ko), aunque solo el inglés ha sido probado.
- No se menciona soporte de tool calling, function calling, agentes, visión ni modos de razonamiento.

## Casos de uso

- Agentes de voz para atención al cliente: el modelo mantiene conversaciones de voz continuas con escucha simultánea, adecuado para escenarios donde el usuario puede interrumpir o solapar habla, como en una llamada telefónica real.
- Personajes interactivos con voz personalizada: mediante un texto de personaje y un clip de voz de referencia, se puede crear un personaje con rol y timbre definidos para experiencias de entretenimiento o educación.
- Investigación en diálogo hablado: el modelo base está publicado para investigación, y esta versión LiteRT permite reproducir experimentos en hardware Apple local sin infraestructura de servidor.
- Prototipado de asistentes locales en macOS: los scripts de Python permiten generar conversaciones WAV de prueba sin micrófono ni streaming en vivo, útil para validar guiones de diálogo antes de integrar una app nativa.
- Evaluación de modelos audio-to-audio en hardware de consumo: con 57,7 GiB de RSS en un M4 Max de 128 GiB, sirve para medir latencia (mediana de 0,082 s por frame de 0,1333 s en GPU) en condiciones realistas.
- Generación de audio conversacional para doblaje o contenido: el modelo puede producir la parte de voz del personaje en un WAV separado, aprovechable en pipelines de postproducción de audio.
- Benchmarking de cuantización LiteRT: comparar el rendimiento w8 frente al modelo PyTorch original con las mismas entradas, como hizo el autor con su propio texto de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son de latencia y memoria en un Apple M4 Max:
- GPU: mediana de 0,082 s por frame de 0,1333 s de audio (más rápido que el tiempo real).
- CPU: mediana de 0,192 s por frame de 0,1333 s (más lento que el tiempo real).
- Memoria pico (RSS) en el ejemplo: 57,7 GiB en un Mac de 128 GiB.
- Duración máxima de conversación con las entradas de ejemplo: 105,5 s antes de llenar las 1.024 posiciones de contexto.

## Requisitos de hardware

- VRAM/memoria: el ejemplo alcanzó 57,7 GiB de RSS en un Mac con 128 GiB; no se probó ningún Mac con menos memoria. La ejecución en CPU deja además una caché de 20,97 GB en `scratch/xnn`.
- GPU recomendadas: Apple M4 Max con 128 GiB es el único hardware probado. No hay datos para A100, H100, RTX 4090 ni otras GPU.
- GPU de consumo: no hay información que confirme su funcionamiento en GPU consumer fuera de Apple Silicon; no se probó en ninguna otra Mac, teléfono, Linux ni Windows (`fetch.py` se detiene en cualquier sistema que no sea macOS).
- Opciones de despliegue: LiteRT con los scripts incluidos (`runner.py` con `--device gpu` o `--device cpu`); el modelo original tiene una app nativa de macOS en su repositorio de GitHub, no probada por el autor de esta conversión. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,082 s por frame de 0,1333 s en GPU (M4 Max) y 0,192 s en CPU.
- Almacenamiento: descarga de 5,6 GB y expansión a 20,97 GB adicionales en disco en el primer uso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de diálogo hablado audio-to-audio.

## Limitaciones y advertencias

- El modelo base es "un modelo base preentrenado, publicado para investigación"; no es una fuente fiable de hechos y no sigue instrucciones como un asistente.
- Solo se ha probado en inglés con estos ficheros, pese a declarar nueve idiomas.
- El contexto de 1.024 posiciones limita la conversación a 105,5 s con las entradas de ejemplo; el audio posterior se descarta.
- En conversaciones largas con un texto de personaje propio y solo dos líneas cortas del otro hablante, el modelo dijo poco (menos de 150 caracteres) en 2 de 4 conversaciones y la tasa de error del reconocedor de voz superó 0,08 en las 4.
- No se probó en Mac con menos de 128 GiB de memoria, ni en teléfono, Linux, Windows ni conversación en vivo.
- La imitación de voz requiere derechos sobre la voz de referencia; el autor original advierte de usarla solo con voces que se tenga derecho a usar.
- La ejecución en CPU es más lenta que el tiempo real y genera una caché de 20,97 GB.
- Requiere macOS para `fetch.py`, Python 3.12, `uv` y la herramienta `hf`; no es una aplicación, sino un conjunto de ficheros y scripts.
- Algunos errores de entrada dejan la carpeta `--out` creada, por lo que el siguiente intento necesita otro nombre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Haru-4B-LiteRT
- Modelo base Haru-4B: https://huggingface.co/higurashi-ai/Haru-4B
- Repositorio de código original: https://github.com/higurashi-ai/Haru
- Documentación del system prompt del original: https://github.com/higurashi-ai/Haru#the-system-prompt
