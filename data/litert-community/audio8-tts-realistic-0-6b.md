# litert-community/Audio8-TTS-Realistic-0.6b

## Resumen

Audio8-TTS-Realistic-0.6b es la conversión a LiteRT del modelo de síntesis de voz Edge0/Audio8-TTS-Realistic-Air, publicada por la comunidad litert-community para ejecución completamente en dispositivo (on-device), incluyendo Android. Resuelve la generación de voz realista con clonación de voz a partir de una grabación de hasta 10 segundos y su transcripción exacta, o con selección de voz sin referencia. El modelo soporta 23 idiomas (chino, inglés, japonés, coreano, alemán, francés, español, italiano, ruso, árabe, finés, hindi, indonesio, malayo, neerlandés, noruego, polaco, portugués, sueco, tailandés, turco, vietnamita y cantonés).

La relevancia técnica está en su despliegue: se distribuye en formato TFLite (LiteRT) con pesos cuantizados y un tamaño de descarga de 1,36 GB (repositorio de 3,1 GB). En un Apple M4 Max, el ejemplo en inglés tarda 1,97 segundos con los ficheros `_v2.tflite` y 3,12 segundos con los antiguos, para unos 3,6–3,8 segundos de habla generada. La app de Android usa LiteRT 2.2.0 y evalúa automáticamente el uso de GPU mediante una correlación de señal de al menos 0,99 frente al resultado en CPU.

El modelo es un sistema de dos transformers (uno lento que predice un token semántico por frame y uno rápido que completa los nueve códigos de audio restantes) más un decodificador de audio, con salida WAV mono de 16 bits a 44,1 kHz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech de dos transformers (predictor de token semántico y completador de códigos de audio) más decodificador de audio a muestras; formato LiteRT/TFLite |
| Parametros totales | 0,6b (según el nombre del modelo; desglose detallado no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 posiciones compartidas entre prompt y habla (caché); límite de 512 frames de habla por defecto, aprox. 23,8 segundos |
| Tipos de cuantizacion | Pesos cuantizados en TFLite; el modelo base se etiqueta como `quantized`; incluye códec `codec_encoder_fp16_10s.tflite` en FP16 |
| Idiomas soportados | 23: zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`*_v2.tflite` y ficheros antiguos), tokenizer.json |

## Arquitectura y entrenamiento

El sistema se articula en dos redes transformer y un decodificador. Una red lenta predice por frame un token semántico (el primero de los diez códigos de audio); una red rápida completa los otros nueve códigos; el decodificador transforma esos códigos en muestras de audio. Cada frame contiene 2.048 muestras (aproximadamente 46 ms), y el parámetro `--max-new-tokens` cuenta frames de habla (512 por defecto). El muestreo es estocástico con temperatura, top-k y top-p (por defecto 0,7 / 50 / 0,9) y semilla configurable (42 por defecto).

La conversión a LiteRT mantiene el pipeline de clonación: se registra una voz a partir de un audio de hasta 10 segundos junto con su transcripción exacta, que se almacena para usos posteriores. El prompt combina instrucciones, texto, transcripción de referencia y códigos de referencia, y comparte una caché de 1.024 posiciones con el habla generada. Por encima de esa longitud el prompt falla. Seab (señala el texto) que la captura del modelo base es `Edge0/Audio8-TTS-Realistic-Air`, y no se publican detalles de composición del dataset ni de etapas de RLHF/DPO en la información disponible.

## Capacidades

- Generación de voz realista en 23 idiomas, con salida WAV mono de 16 bits a 44,1 kHz.
- Clonación de voz a partir de una grabación de hasta 10 segundos y su transcripción exacta, con registro de la voz para reutilizarla.
- Modo sin referencia: el modelo elige una voz cuando no se proporciona `--voice`.
- Control de la generación estocástica mediante temperatura, top-k, top-p y semilla.
- Ejecución completamente en dispositivo con LiteRT (Python en ordenador y app Android).
- Aceleración condicional por GPU en Android: se valida con una correlación mínima de 0,99 entre los 128 frames decodificados en GPU y una referencia en CPU; en caso contrario, usa CPU.
- Control de la duración mediante el límite de frames de habla (`--max-new-tokens`, 512 por defecto, unos 23,8 s).
- Voces de demostración incluidas en inglés (`en_librispeech_1272`) y japonés (`ja_funasr_example`).

## Casos de uso

- Lectura de textos en aplicaciones móviles sin conexión: la conversión a TFLite y la app de Android permiten integrar TTS on-device en apps donde la latencia y la privacidad impiden usar servicios en la nube; basta con el texto y, opcionalmente, una voz registrada.
- Accesibilidad y lectura en voz alta: el modelo genera ~3,6–3,8 segundos de habla en ~2 segundos en un M4 Max, adecuado para interfaces de lectura rápida en dispositivos de sobremesa o móviles compatibles.
- Clonación de voz personal con consentimiento: un usuario registra su voz con 10 segundos de audio y su transcripción exacta, y puede generar locuciones en su propia voz sin salir del dispositivo.
- Localización multilingüe de contenido: con 23 idiomas cubiertos, se pueden generar locuciones de audiolibros, avisos o tutoriales en distintos idiomas usando las voces de ejemplo o voces registradas por hablantes nativos.
- Prototipado de asistentes conversacionales: para pruebas de concepto de asistentes de voz, la API en Python permite generar e iterar locuciones manteniendo el modelo abierto y variando texto, voz y semilla sin recargar pesos.
- Investigación en síntesis de voz: el sistema de dos transformers con códigos de audio discretos (uno semántico + nueve acústicos) y decodificación con validación GPU sirve como base para experimentos de cuantización, decodificación especulativa o evaluación de adherencia a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única medida objetiva en la model card es de latencia: en un Apple M4 Max, el ejemplo en inglés tarda 1,97 s con `_v2.tflite` y 3,12 s con los ficheros antiguos, para una salida de 3,6–3,8 s de habla. En Linux x86 los ficheros nuevos requieren también menos memoria que los antiguos.

## Requisitos de hardware

- VRAM/RAM: la descarga de inferencia es de 1,36 GB (repositorio completo de 3,1 GB). En x86 Linux las versiones `_v2.tflite` consumen menos memoria que las antiguas; el detalle numérico no está disponible.
- Ejecución: CPU con 4 hilos por defecto en Python; la app Android usa 4 hilos de CPU para ambos transformers y puede activar GPU para decodificación por lotes de 128 frames tras validación.
- GPU/SoC recomendados: Apple M4 Max (medido); en Android, aceleración GPU condicional si la correlación supera 0,99. GPU concretas de NVIDIA/AMD no están documentadas.
- Cabe en GPU de consumidor: no disponible de forma explícita; por tamaño (~0,6b y 1,36 GB descarga) es apto para equipos de sobremesa, pero no se confirma el listado de GPUs.
- Opciones de despliegue: LiteRT 2.5.0 (Python 3.11–3.14) con `ai-edge-litert==2.5.0`, `tokenizers<1`, `soundfile`, `scipy`, `numpy`, `huggingface_hub`; app Android con LiteRT 2.2.0.
- Latencia: 1,97–3,12 s por 3,6–3,8 s de habla en M4 Max con los ficheros nuevos y antiguos respectivamente. Throughput para otros硬件 no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para modelos TTS on-device comparables (Kokoro, Piper, VITS u otros). La tabla siguiente refleja solo lo que se conoce del modelo y marca como no disponible el resto.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b (LiteRT) | 0,6b | 1.024 posiciones; 512 frames (≈23,8 s) | 23 | Apache-2.0 | TFLite/LiteRT | No disponible (más allá de la latencia en M4 Max) |
| Edge0/Audio8-TTS-Realistic-Air (base) | no disponible | no disponible | 23 (según su model card) | no disponible en la información | no disponible | no disponible |
| Modelos similares de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las últimas palabras pueden perderse si el texto es demasiado largo: hay que dividir en frases más cortas; el script imprime `[cap]` y la app registra `FRAME_CAP` al alcanzar el límite. Un texto en inglés de 80 tokens alcanzó el límite.
- El prompt (instrucciones, texto, transcripción y códigos de referencia) se comparte con el habla en una caché de 1.024 posiciones; si el prompt es demasiado largo, falla.
- Sesgos de voz y acento: no hay información sobre sesgos en los datos de entrenamiento; los resultados dependen de las voces de referencia y de la calidad de la grabación.
- Clonación de voz: requiere permiso del hablante; el uso indebido de la clonación tiene implicaciones legales y éticas.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero puede aplicarse la política de uso del modelo base `Edge0/Audio8-TTS-Realistic-Air`; no se detalla en la información.
- La app Android usa los ficheros antiguos, no los `_v2.tflite`; el rendimiento y memoria difieren.
- Sobrescritura: las salidas existentes se sobrescriben, incluidas voces guardadas; mantener las salidas separadas de los ficheros del modelo y del audio original.
- Solo se incluyen voces de ejemplo en inglés y japonés; para otros idiomas, usar sin referencia o grabar una voz en ese idioma.
- No se documentan benchmarks ni evaluación de calidad objetiva; no asumir rendimiento superior a otros sistemas sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- LiteRT: https://ai.google.dev/edge/litert
- App Android y guía de compilación: [android/README.md](https://huggingface.co/litert-community/Audio8-TTS-Realistic-0.6b/blob/main/android/README.md)
