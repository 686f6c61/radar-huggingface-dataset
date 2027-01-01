# mlboydaisuke/Pocket-TTS-LiteRT

## Resumen

Pocket TTS LiteRT es una conversión optimizada para LiteRT (TFLite) del modelo de síntesis de voz a texto de Kyutai, `kyutai/pocket-tts`, en su versión inglesa de octubre de 2026. El modelo permite convertir texto en audio en streaming sobre CPU de dispositivos móviles o portátiles, sin necesidad de GPU, generando fragmentos de 80 ms de audio mientras todavía se está procesando la frase.

La relevancia de esta variante radica en su despliegue en el borde (edge): en un Snapdragon Galaxy S26, el primer fragmento de 80 ms de "Good morning." está listo en 19 ms y 8,2 segundos de habla se generan en 1,3 segundos, con un pico de memoria de 0,9 GB en la aplicación de muestra. El repositorio ocupa 1,3 GB e incluye scripts de Python (`pocket_speak.py`) y una clase Kotlin (`PocketTts.kt`) para integrar la síntesis en aplicaciones Android desde API 24.

Está pensado para desarrolladores que necesitan voces predefinidas en inglés con baja latencia en dispositivos, no para clonación de voz ni para idiomas distintos del inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz de Kyutai convertido a grafos LiteRT/TFLite (arquitectura interna del modelo base no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el texto se trocea en segmentos de como máximo 50 piezas de palabra por frase |
| Tipos de cuantización | Cuantización del modelo base (`base_model_relation: quantized`); tipos concretos no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Grafos LiteRT/TFLite (carpeta `english_2026-10`) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base de Kyutai ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se detalla es la conversión: los pesos de `kyutai/pocket-tts` (edición inglesa de octubre de 2026, por defecto en `pocket-tts` 4.0.1) se han empaquetado como grafos LiteRT que se ejecutan sobre CPU mediante `ai-edge-litert==2.5.0` y `litert:2.5.0` en Android.

La innovación destacable es la generación en streaming: el modelo produce audio en bloques de 80 ms (1.920 muestras float a 24 kHz, mono) mientras sigue procesando la frase, con una opción `overlap` que procesa el siguiente bloque mientras se reproduce el actual usando 2 hilos por tarea. El primer arranque reorganiza los pesos para el procesador destino y los guarda en caché (`~/.cache/pocket-tts`, 0,3 GB solo para el modelo de lenguaje). Sin esa caché, o con menos de 0,5 GB libres, la memoria necesaria aumenta en unos 2 GB.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida PCM de 16 bits, 24 kHz, mono.
- Streaming de audio en bloques de 80 ms, con reproducción posible antes de terminar la frase.
- Siete voces predefinidas: `alba`, `marius`, `javert`, `charles`, `mary`, `eve` y `caro_davy`.
- Control de la lectura mediante `--seed`, número de hilos (`--threads`, por defecto 4) y salida a `stdout` con `--out -`.
- API Python (`Speaker.stream`) y API Kotlin/Android (`PocketTts.speak`), con callback que puede detener la lectura devolviendo `false`.
- No soporta clonación de voz (el componente que escucha grabaciones está en el repositorio con acceso restringido `kyutai/pocket-tts`).
- No soporta idiomas distintos del inglés.
- No se documentan capacidades de tool calling ni de agentes.

## Casos de uso

- Lectura en voz alta dentro de una aplicación Android: integrar `PocketTts.kt` con `litert:2.5.0` y llamar a `speak` fuera del hilo principal para leer notificaciones, mensajes o textos de interfaz con latencia de primer sonido de decenas de milisegundos.
- Asistentes de voz en el dispositivo: el streaming en bloques de 80 ms permite empezar a reproducir antes de completar la frase, lo que reduce la espera percibida en respuestas cortas.
- Accesibilidad: narración de contenido para usuarios con discapacidad visual en Android 7 (API 24) o superior, sin depender de servicios en la nube ni de conectividad.
- Lectura de textos largos troceados: el modelo parte el texto por finales de frase en segmentos de hasta 50 piezas de palabra (máximo 16 segundos de audio por segmento), adecuado para artículos o correos con pausas naturales.
- Integración en escritorio Linux, Windows o macOS con Apple silicon mediante `pocket_speak.py`, con Python 3.11 a 3.14, para generar archivos WAV o canalizar muestras PCM a otro programa mediante `--out -`.
- Pruebas de producto y demos sin GPU: el paquete descargable es de 221 MB y funciona íntegramente en CPU, lo que simplifica la distribución en entornos de CI o equipos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones de latencia y throughput en un Snapdragon Galaxy S26 (CPU, LiteRT 2.5.0, mediana de 5 ejecuciones):

| Texto | Duración del habla | Primer sonido | Tiempo total | Total con `overlap = true` |
|---|---:|---:|---:|---:|
| Good morning. | 1,1 s | 19 ms | 151 ms | 128 ms |
| The train to the coast leaves at nine, so we have time for coffee. | 3,4 s | 39 ms | 446 ms | 372 ms |
| Last summer we walked along the river every evening. The water was low, … (`marius`) | 8,2 s | 39 ms | 1,33 s | 1,33 s |

Con `overlap` activado, el primer sonido llega a 20, 55 y 44 ms respectivamente. La apertura de archivos tardó 1,3 s en el primer arranque y 0,8 s en arranques posteriores con 2 hilos. La aplicación alcanzó 0,9 GB de pico de memoria. Los archivos antiguos del directorio principal generaban el audio completo antes de reproducir: 8,2 s de habla tardaron 1,63 s en el mismo teléfono.

## Requisitos de hardware

- Inferencia en CPU, sin GPU: el modelo está pensado para ejecutarse con LiteRT sobre CPU de ordenador o teléfono.
- Memoria: unos 0,9 GB de pico en la aplicación de muestra en Android; la caché de pesos reorganizados ocupa 0,3 GB (solo el modelo de lenguaje). Sin caché o con menos de 0,5 GB libres se necesitan unos 2 GB adicionales de memoria.
- Almacenamiento: descarga de 221 MB para `pocket_speak.py` y la carpeta `english_2026-10`; el repositorio completo ocupa 1,3 GB.
- Compatibilidad Android: Android 7 (API 24) y Kotlin 2.4 o posterior (con Kotlin más antiguo, como 2.2.21, hay que añadir `-Xskip-metadata-version-check`).
- Compatibilidad de escritorio: Python 3.11 a 3.14 en Linux, Windows o macOS con Apple silicon.
- Despliegue: `ai-edge-litert==2.5.0` en Python; `com.google.ai.edge.litert:litert:2.5.0` en Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 8,2 s de habla en 1,33 s de cómputo en Snapdragon Galaxy S26 (CPU, 4 hilos o 2+2 con `overlap`).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de otros modelos TTS de despliegue en el borde comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo admite inglés; el resto de idiomas no funcionan.
- No permite clonación de voz: las siete voces son fijas y el componente de audio de referencia está en el repositorio con acceso restringido `kyutai/pocket-tts`.
- El texto largo se corta por finales de frase en segmentos de hasta 50 piezas de palabra; una frase de más de 50 se corta por la mitad y cada segmento reinicia desde el principio de la voz. Cada segmento termina como máximo a los 16 segundos de audio.
- Números y abreviaturas requieren escritura explícita (la model card se interrumpe en ese punto).
- Una lectura cada vez por instancia de `Speaker`, siempre desde un solo hilo; si empieza una nueva lectura, el bucle anterior termina con `RuntimeError`.
- En Android, `speak` se ejecuta en el hilo que lo llama: debe invocarse fuera del hilo principal y de uno en uno.
- La caché de pesos es necesaria para evitar un aumento de unos 2 GB de memoria; sin ella Android puede cerrar la aplicación.
- El script de Python no se ha probado en Windows según la propia model card; el comportamiento descrito se leyó en Linux.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que cumplir los términos de atribución del modelo base de Kyutai.
- Riesgo de alucinación no aplicable en el sentido habitual de generación de texto, pero la fidelidad de la lectura de números y abreviaturas depende de cómo se escriba la entrada.

## Enlaces

- [Hugging Face: mlboydaisuke/Pocket-TTS-LiteRT](https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT)
- [Modelo base: kyutai/pocket-tts](https://huggingface.co/kyutai/pocket-tts)
- [PocketTts.kt](https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/blob/main/PocketTts.kt)
- [Aplicación de ejemplo LiteRT-Models/pockettts](https://github.com/john-rocky/LiteRT-Models/tree/main/pockettts)
- [LiteRT (Google AI Edge)](https://ai.google.dev/edge/litert)
- Muestras de audio: [alba_2026-10.wav](https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/alba_2026-10.wav) y [marius_2026-10.wav](https://huggingface.co/mlboydaisuke/Pocket-TTS-LiteRT/resolve/main/samples/marius_2026-10.wav)
