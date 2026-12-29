# mlboydaisuke/Pocket-TTS-LiteRT

## Resumen
Pocket-TTS-LiteRT es una conversión a LiteRT (TFLite) del modelo de síntesis de voz Pocket TTS de Kyutai, publicada por el usuario mlboydaisuke. Su propósito es ejecutar un sistema de texto-a-voz en el propio dispositivo (móvil o CPU de escritorio), sin GPU dedicada ni servicios en la nube, manteniendo una latencia muy baja. La versión empaquetada corresponde al modelo inglés de octubre de 2026 (`english_2026-10`), el valor por defecto del programa `pocket-tts` 4.0.1 de Kyutai.

El modelo genera audio en streaming: el sonido se produce mientras se sintetiza la frase, en bloques de 80 ms, con salida a 24 kHz en mono y 16 bits. En pruebas sobre un Galaxy S26 con Snapdragon (CPU, LiteRT 2.5.0), los primeros 80 ms de "Good morning." están listos en 19 ms y 8,2 segundos de habla se completan en 1,33 s. El repositorio pesa 1,3 GB, pero la descarga mínima funcional es de 218 MB, y la caché de pesos "preparados" para el procesador ocupa 0,3 GB.

Se publica bajo licencia CC-BY-4.0, lo que permite uso comercial con atribución, y soporta exclusivamente inglés con seis voces predefinidas. La ausencia de clonación de voz y de otros idiomas es el principal límite técnico del paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz de Kyutai (arquitectura interna no detallada en la información disponible); empaquetada como grafos LiteRT/TFLite para CPU |
| Parámetros totales | No disponible (el repositorio mide 1,3 GB; la descarga mínima funcional es de 218 MB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: cada segmento se limita a 50 word pieces (una frase de más de 50 se corta por el medio) y a 16 segundos de audio como máximo |
| Tipos de cuantización | Cuantización aplicada respecto a `kyutai/pocket-tts` (la model card la etiqueta como "quantized"); tipos concretos no disponibles |
| Idiomas soportados | Inglés únicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / TFLite (grafos); el código de ejemplo soporta Python y Android (Kotlin) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `kyutai/pocket-tts` de Kyutai. Lo que sí se documenta es el proceso de conversión: los pesos del modelo inglés de octubre de 2026 se transforman en grafos LiteRT ejecutables sobre CPU mediante `ai-edge-litert` 2.5.0 y la librería `com.google.ai.edge.litert:litert:2.5.0` en Android. Al primer arranque, el runtime reorganiza los pesos según el procesador destino y los guarda en `~/.cache/pocket-tts` (0,3 GB para solo el modelo de lenguaje) o en el directorio `cacheDir` de la app; si no hay caché o hay menos de 0,5 GB libres, necesita unos 2 GB adicionales de memoria.

La innovación técnica destacable es la generación en streaming a bloques de 80 ms (1.920 muestras float a 24 kHz, mono). En el ejemplo Android se puede activar `overlap = true`, que procesa el siguiente bloque mientras se produce el actual, con 2 hilos por cada tarea (frente a 4 hilos en modo normal). La salida se limita a 16 segundos por segmento y se corta el texto en límites de frase de hasta 50 word pieces, reiniciando la voz al comienzo de cada parte. La model card no menciona RLHF, DPO ni composición del dataset.

## Capacidades
- Síntesis de voz en inglés a partir de texto, con seis voces predefinidas: `alba`, `marius`, `javert`, `charles`, `mary`, `eve`.
- Streaming de audio: primer bloque de 80 ms disponible antes de terminar la frase (19 a 39 ms medidos en Snapdragon Galaxy S26).
- Salida a 24 kHz, mono, 16 bits; opción `--out -` para escribir muestras crudas a la salida estándar, de modo que otro programa reproduzca el audio mientras se genera.
- Control de reproducibilidad con `--seed` y del paralelismo de CPU con `--threads`.
- API en Python (clase `Speaker` con generación por piezas y un objeto por lectura) y en Android/Kotlin (clase `PocketTts` con callback por bloque y posibilidad de detener la lectura devolviendo `false`).
- Ejecución exclusiva en CPU: no requiere GPU.
- No soporta clonación de voz ni otros idiomas. Tampoco se documenta soporte de tool calling, agentes ni capacidades multimodales, al ser una tarea de TTS.

## Casos de uso
- Lectura de notificaciones y avisos en Android: integrando `PocketTts.kt` en una app con Android 7 (API 24) o superior, el modelo lee el texto en CPU con un primer bloque disponible en menos de 20-40 ms, lo que resulta adecuado para mensajes cortos que deben sonar casi de inmediato.
- Asistentes de voz offline: la generación en streaming de 80 ms permite empezar a reproducir la respuesta mientras el modelo aún sintetiza la frase, reduciendo la sensación de espera en aplicaciones sin conexión o con requisitos de privacidad.
- Lectura de contenidos largos por fragmentos: el modelo corta el texto en límites de frase de hasta 50 word pieces y 16 s de audio por segmento, de modo que un reproductor puede encadenar segmentos para leer artículos o documentos largos.
- Accesibilidad en aplicaciones móviles: lectura en voz alta de textos de interfaz o notificaciones en inglés para usuarios con discapacidad visual, sin depender de servicios TTS en la nube ni de conectividad.
- Integración en la era de la programación en Python: los scripts `pocket_speak.py` y `Speaker.stream()` permiten generar WAV o hacer streaming de muestras en pipelines de procesamiento, por ejemplo para pregenerar audios o locuciones de demostraciones.
- Contenido sonoro para prototipos y demos: seis voces predefinidas y control de `--seed` permiten generar variantes reproducibles de mensajes para maquetas de apps, pruebas A/B o vídeos internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de síntesis de voz y no de texto. La model card sí proporciona mediciones de rendimiento en dispositivo (Galaxy S26 con Snapdragon, CPU, LiteRT 2.5.0, mediana de 5 ejecuciones tras la primera, archivos abiertos):

| Texto | Duración del habla | Primer sonido | Todo el audio | Todo el audio con `overlap = true` |
|---|---:|---:|---:|---:|
| Good morning. | 1,1 s | 19 ms | 151 ms | 128 ms |
| The train to the coast leaves at nine, so we have time for coffee. | 3,4 s | 39 ms | 446 ms | 372 ms |
| Last summer we walked along the river every evening. The water was low, … (`marius`) | 8,2 s | 39 ms | 1,33 s | 1,33 s |

Con `overlap = true`, el primer sonido llega a los 20, 55 y 44 ms respectivamente. La apertura de archivos tarda 1,3 s en el primer arranque y 0,8 s en arranques posteriores con 2 hilos. El pico de memoria de la app fue de 0,9 GB. Los archivos antiguos del directorio principal, que generan todo el audio antes de reproducirlo, tardaban 1,63 s en los mismos 8,2 s de habla (medido con LiteRT 2.1.6 y todos los grafos en GPU).

## Requisitos de hardware
- Ejecución en CPU: no requiere GPU, ni en móvil ni en escritorio.
- Móvil de referencia: Snapdragon Galaxy S26 con LiteRT 2.5.0, con picos de memoria de la app de 0,9 GB.
- Almacenamiento: 218 MB de descarga mínima; 1,3 GB de repositorio completo; 0,3 GB de caché de pesos preparados (borrable). Sin caché o con menos de 0,5 GB libres, se necesitan unos 2 GB adicionales de memoria.
- Sistemas compatibles en Python: Python 3.11 a 3.14 en Linux, Windows o Mac con Apple Silicon (el Python 3.9 que distribuye Apple no es compatible con `ai-edge-litert==2.5.0`). El script no se ha probado en Windows según la model card.
- Sistemas compatibles en Android: Android 7 (API 24) o superior, Kotlin 2.4 o posterior, o Kotlin 2.2.21 con el flag `-Xskip-metadata-version-check`; dependencia `com.google.ai.edge.litert:litert:2.5.0`.
- Despliegue: LiteRT/TFLite; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput medidos: primer bloque en 19-55 ms; 8,2 s de habla completados en 1,33 s; reposo de 0,8-1,3 s al abrir los archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/Pocket-TTS-LiteRT | No disponible | 16 s de audio por segmento (50 word pieces) | Inglés | CC-BY-4.0 | LiteRT/TFLite; Python y Android |
| kyutai/pocket-tts (base) | No disponible | No disponible en la información | Inglés | Acceso restringido (gated) | Repositorio gated; incluye la parte de clonación de voz |
| Archivos antiguos en el directorio principal de este repo | No disponible | Igual que la versión actual | Inglés | CC-BY-4.0 | Genera el audio completo antes de reproducir (1,63 s frente a 1,33 s) |

No se dispone de información suficiente para comparar con otras familias de TTS (por ejemplo, alternativas on-device de otros fabricantes o frameworks); no disponible.

## Limitaciones y advertencias
- Solo inglés: cualquier otro idioma queda fuera de soporte.
- Sin clonación de voz: el componente que procesa grabaciones está en el repositorio gated `kyutai/pocket-tts`; aquí solo hay seis voces predefinidas.
- Texto largo: se corta en límites de frase de hasta 50 word pieces, cada parte reinicia la voz desde el principio y una frase de más de 50 word pieces se corta por el medio; cada parte termina como máximo a los 16 s de audio.
- Números y abreviaturas: la model card indica que deben escribirse como palabras; el resto de la indicación está incompleta en la información disponible.
- Concurrencia: una lectura a la vez por objeto `Speaker`, siempre desde un mismo hilo; si se inicia una lectura nueva, el bucle de la anterior se detiene con `RuntimeError`. En Android, `speak` se ejecuta en el hilo que la llama, por lo que conviene invocarla fuera del hilo principal.
- Gestión de memoria en Android: copiar los archivos una sola vez, no en cada arranque, y conservar `cacheDir`; sin caché o con menos de 0,5 GB libres, el consumo sube unos 2 GB y el sistema puede cerrar la app.
- Compatibilidad: el script en Python no se ha probado en Windows; el flag `-Xskip-metadata-version-check` es necesario con Kotlin anterior a 2.4.
- Sesgos: no hay información publicada sobre sesgos del modelo base ni del empaquetado.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero al ser un modelo de voz no se evalúa exactitud semántica; el texto de entrada se respeta hasta donde la tokenización y el recorte permiten, con la salvedad de números y abreviaturas.
- Licencia CC-BY-4.0: uso comercial permitido con atribución; el componente de clonación de voz y el modelo base `kyutai/pocket-tts` tienen acceso restringido y condiciones propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT
- Modelo base (Kyutai, gated): https://huggingface.co/kyutai/pocket-tts
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- Clase Android `PocketTts.kt`: https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/blob/main/PocketTts.kt
- App de ejemplo completa: https://github.com/john-rocky/LiteRT-Models/tree/main/pockettts
- Muestras de audio: https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/alba_2026-10.wav y https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/marius_2026-10.wav
