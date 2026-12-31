# litert-community/Irodori-TTS-v5-Small

## Resumen

Irodori-TTS-v5-Small es un modelo de síntesis de voz (text-to-speech) en japonés que genera audio WAV a 48 kHz mediante descripción textual del timbre y del estilo de locución, o bien mediante clonación de voz a partir de grabaciones de referencia. El modelo original lo desarrolla Aratako; esta versión es una conversión comunitaria de litert-community a LiteRT/TFLite, orientada a ejecución on-device en Android y en CPU de escritorio.

La relevancia de esta conversión está en el formato: los 11 grafos `.tflite` suman aproximadamente 2,43 GB y permiten ejecutar el pipeline completo de inferencia (codificación de texto, codificación de captions, predicción de duración, extracción de hablante y decodificación de audio) sin necesidad de GPU dedicada, con soporte de cuantización mediante la herramienta de conversión de LiteRT.

El modelo se distribuye bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales y prototipos, aunque su cobertura lingüística se limita al japonés y el consumo de memoria en inferencia es elevado (pico de 7,0 GiB en CPU con cuatro hilos según la documentación del repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de grafos TFLite: codificadores de texto y captions, predictor de duración, encoder de hablante, modelo de velocidad y decoder de audio) |
| Parametros totales | no disponible (11 grafos `.tflite` con un total de 2.430.030.976 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto y 128 tokens por caption (voz y estilo) |
| Tipos de cuantizacion | no disponible (el repo es una conversión cuantizada de LiteRT, sin detalle de esquemas en la model card) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`) más `duration_layout.npz` y `tokenizer/tokenizer.json` |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de la red, el volumen de datos de entrenamiento ni si hubo fases de RLHF o DPO. Lo que sí se documenta es la descomposición práctica del modelo en 11 grafos independientes ejecutables en LiteRT: `tokens.tflite` (codificación de texto a 32, 64, 128 o 256 tokens), `duration.tflite` (predicción de duración con cuatro tamaños de entrada), `caption_encoder.tflite` (codificación de captions de voz y estilo), `dacvae_encoder.tflite` (codificación de audio de referencia de hasta 30 segundos) y `speaker_encoder.tflite` (extracción del hablante). Los grafos `kv_text`, `kv_voice`, `kv_style` y `kv_speaker` preparan las condiciones de atención, mientras que `velocity.tflite` refina la señal de ruido a 64, 128, 250, 750 o 1.500 frames y `decoder.tflite` convierte 64, 96, 128, 176 o 250 frames en audio a 48 kHz.

Un frame representa 40 milisegundos de habla, por lo que el tamaño máximo de un grafo de velocidad (1.500 frames) cubre 60 segundos de audio. El runner de Python selecciona automáticamente la firma de tamaño más pequeña que encaja con la petición y mantiene una única firma abierta por archivo; para locuciones largas, el decoder procesa ventanas solapadas.

## Capacidades

- Síntesis de voz en japonés con salida en WAV de 48 kHz, 32 bits float y un solo canal.
- Control del timbre mediante `voice_caption` en lenguaje natural (por ejemplo, "落ち着いた低めの声の大人の男性").
- Control del estilo de locución de la frase completa mediante `style_caption` (por ejemplo, "落ち着いた、ゆっくりした話し方").
- Clonación de voz mediante `ref_wav`: admite una o varias grabaciones, hasta 30 segundos por archivo y 30 segundos en total.
- Etiquetas de control dentro del texto de entrada, como `<whisper>`, para matices de pronunciación.
- Predicción automática de duración, o duración forzada mediante `--seconds` en un rango de 0,5 a 60 segundos.
- Control reproducible mediante semilla (`--seed`), número de pasos de muestreo configurable (por defecto 40) y número de hilos de CPU (por defecto 2).
- Ejecución en CPU de escritorio vía script Python y conversión a aplicación Android mediante LiteRT.
- No soporta continuación de una grabación existente, ni capacidades de visión, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Lectura de artículos y documentos largos en japonés: el modelo procesa textos de hasta 256 tokens por petición y el runner selecciona firmas de hasta 1.500 frames (60 segundos); para documentos más extensos se trocea el texto y se reutiliza la instancia `Runner`, lo que evita recargar los grafos en cada frase.
- Aplicaciones Android de accesibilidad con sínteis on-device: la conversión LiteRT permite ejecutar los grafos en el dispositivo sin conexión, y el control por `voice_caption` permite ofrecer perfiles de voz ajustados a las preferencias del usuario sin depender de servicios en la nube.
- Audiolibros y contenidos educativos con narrador configurable: combinando `voice_caption` y `style_caption` se pueden generar capítulos completos con voces diferenciadas por personaje o por tipo de contenido, manteniendo la coherencia mediante semilla fija.
- Doblaje y locución de videojuegos o animación con clonación de voz: con `ref_wav` se extrae el timbre de un actor a partir de hasta 30 segundos de grabación y se generan nuevas líneas de diálogo en japonés con la misma identidad sonora, siempre con consentimiento explícito del hablante.
- Generación de avisos y notificaciones de voz en aplicaciones de movilidad o comercio: el ajuste por duración (`--seconds`) permite encajar un mensaje en un hueco de tiempo determinado, por ejemplo, un aviso de 3,5 segundos antes de una llegada estimada.
- Prototipado e investigación en síntesis de voz: los grafos separados (encoder de texto, encoder de captions, decoder) permiten sustituir o medir componentes individuales y experimentar con el número de pasos (`--num-steps`) para estudiar el compromiso entre calidad y latencia.
- Sistemas de altavoz inteligente o kioscos con privacidad de datos: al ejecutarse en local, el texto y las grabaciones de referencia no salen del dispositivo, lo que encaja con requisitos de privacidad de entornos sanitarios o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria pico en inferencia: 7,0 GiB en CPU Linux con cuatro hilos para una locución de 3,64 segundos, según la model card. Un runner Python anterior alcanzó 5,9 GiB.
- Memoria pico en Android: 6,5 GiB en la prueba con GPU del Galaxy S26 citada en la documentación.
- Memoria en disco: 4,1 GB de tamaño de repositorio y 2.430.030.976 bytes para los 11 grafos `.tflite`.
- GPU recomendadas: no disponible; el pipeline se ejecuta en CPU de escritorio (Linux o macOS con Apple silicon) y en Android, sin requisito de GPU dedicada documentado.
- Compatibilidad con GPU de consumo: no disponible. El pico de 7 GiB de memoria indica que la inferencia completa no cabe en tarjetas con menos de 8 GB si se reservara todo el proceso en VRAM, pero el modelo no está pensado para ejecutarse en CUDA.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`), script `irodori_tts_litert.py` para CPU, aplicación Android con LiteRT. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo TTS en formato TFLite.
- Latencia y throughput: no disponible en la información proporcionada, más allá del número de hilos configurable y de los 40 pasos de muestreo por defecto.
- Dependencias del entorno Python: Python 3.12, `numpy`, `soundfile`, `tokenizers<1`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Formato | Idioma | Contexto | Licencia | Ejecución | Nota |
|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (LiteRT) | TFLite | Japonés | 256 tokens de texto y 128 por caption | MIT | On-device (Android y CPU) | Objeto de esta ficha |
| Irodori-TTS-v5-Small (original) | No disponible | Japonés | No disponible | No disponible | No disponible | Modelo base de Aratako, del que proviene esta conversión cuantizada |
| Otras alternativas japonesas de TTS | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Idioma: solo japonés; no se documenta soporte multilingüe ni detección de idioma.
- Límite de tokens: 256 tokens de texto y 128 tokens por caption, contando el token de inicio y el prefijo `Voice: ` o `Style: `. Los textos más largos deben recortarse.
- Clonación de voz: cada archivo de referencia admite hasta 30 segundos y el total también está limitado a 30 segundos; no es posible continuar una grabación existente. Es obligatorio contar con el consentimiento explícito del hablante.
- Memoria: el pico de 7 GiB en CPU limita el despliegue en dispositivos con poca RAM; la model card advierte de que si el proceso se detiene o la aplicación se cierra en el móvil, se compruebe la memoria libre.
- Duración: `--seconds` acepta valores entre 0,5 y 60 segundos y los valores fuera de rango se ajustan al límite más cercano; el script puede recortar finales silenciosos.
- Salida: los archivos `.wav` existentes se sobrescriben sin aviso, y se recomienda guardarlos en una carpeta distinta de las grabaciones y de los archivos del modelo.
- Reproducibilidad: la semilla es aleatoria por defecto en la CLI, mientras que el método `synthesize` de Python usa semilla 0; si se requiere reproducibilidad hay que fijar `--seed` explícitamente.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la model card; al tratarse de una conversión cuantizada del modelo original, no se documentan degradaciones de calidad respecto al original.
- Estado del repositorio: 850 descargas y 0 likes en el momento de la consulta, lo que indica un ecosistema de usuarios todavía pequeño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Irodori-TTS-v5-Small
- Modelo original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Guía de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Repositorio de Irodori-TTS: https://github.com/Aratako/Irodori-TTS
