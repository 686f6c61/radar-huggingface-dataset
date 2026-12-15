# AEmotionStudio/voice-isolator-models

## Resumen

Voice Isolator es un modelo de separación de voz y supresión de ruido desarrollado por Inworld AI, distribuido en este repositorio como espejo byte a byte (mirror) por Æmotion Studio para el descargador de la aplicación MAESTRO. El modelo toma una grabación mono a 48 kHz y aísla la voz en primer plano eliminando ruido, música, otras voces y la cola de reverberación de la sala; restando la voz de la señal de entrada se obtiene el fondo.

El repositorio incluye dos variantes: una offline de 64,0 M de parámetros que procesa en bloques de 8 s con solapamiento de 2 s, y una variante en tiempo real causal de 58,2 M de parámetros entrenada con look-ahead de 0, 20 y 40 ms. Ambas se distribuyen en fp32 dentro de ficheros safetensors y bajo licencia Apache 2.0.

Es relevante porque ofrece una solución de separación de voz de alta fidelidad (48 kHz) con opción de streaming de baja latencia, publicada con pesos abiertos y procedencia verificable mediante hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de separacion/denoising de audio, no se detalla la topologia interna) |
| Parametros totales | 64,0 M (denoiser.safetensors, offline) / 58,2 M (denoiser_realtime.safetensors, tiempo real) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (audio); bloques de 8 s con solapamiento de 2 s en modo offline |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponibles (procesamiento de voz independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Frecuencia de muestreo | 48 kHz, mono |
| Pipeline | audio-to-audio |
| Tamano del repositorio | 0,5 GB |
| Modelo base | inworld/voice-isolator (revision 9b0285b3fe8403aa8e2f1dbb2165a80a4294c970) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red neuronal, solo el formato de entrada/salida y los dos modos de inferencia. La variante offline es de dos lados (bidireccional) y procesa la señal en fragmentos de 8 segundos con 2 segundos de solapamiento; la variante en tiempo real es causal y está entrenada con look-ahead de 0, 20 y 40 ms, lo que permite su uso en streaming con latencia controlada.

Los datos de entrenamiento citados en el fichero NOTICE incluyen VocalSet (CC BY 4.0), IndicVoices-R (CC BY 4.0) y VCTK (ODC-By 1.0). No se especifica el número de horas de audio, la composición detallada del dataset ni si se emplearon técnicas de refinamiento como RLHF o DPO (no aplicables habitualmente en separación de audio). Los pesos se publican sin conversión, en fp32, con hashes SHA-256 que coinciden con los del registro oficial de Inworld.

## Capacidades

- Separación de voz en primer plano frente a fondo (ruido, música, otras voces y cola de reverberación).
- Obtención de la señal de fondo por sustracción de la voz estimada de la señal de entrada.
- Procesamiento de audio mono a 48 kHz.
- Modo offline de alta calidad (bidireccional, bloques de 8 s con solapamiento de 2 s).
- Modo en tiempo real causal con look-ahead configurable (0, 20 o 40 ms) para streaming.
- Independiente del idioma (procesa señal de voz, no texto).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto/visión.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modo offline procesa bloques de 8 s con solapamiento de 2 s para eliminar ruido de fondo, música y reverberación de sala antes de la publicación.
- Streaming de voz en tiempo real: la variante causal con look-ahead de 0/20/40 ms permite suprimir ruido en llamadas VoIP, videoconferencias o transmisiones en directo con latencia acotada.
- Preprocesado para reconocimiento automático del habla (ASR): aislar la voz antes de alimentar un sistema ASR reduce errores en entornos ruidosos.
- Producción musical y postproducción: separar la voz principal y obtener la pista de fondo por sustracción para remezclas o karaoke.
- Telefonía y atención al cliente: mejora de la calidad de audio en grabaciones de centros de contacto donde hay ruido ambiental o voces superpuestas.
- Creación de datasets de voz limpia: generar corpus de habla sin ruido a partir de grabaciones de campo para entrenar otros modelos de voz.
- Edición de contenido audiovisual: limpiar pistas de voz en vídeos grabados en exteriores o salas con mala acústica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub de Inworld (github.com/inworld-ai/voice-isolator) para benchmarks y demo, pero no incluye cifras en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada: los modelos son pequeños (64,0 M y 58,2 M de parámetros en fp32), por lo que ocupan del orden de 250-260 MB de pesos cada uno; la VRAM total depende del búfer de audio y del framework, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100, etc. También es viable en CPU para el modo offline.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en equipos sin GPU dedicada para procesamiento por lotes.
- Opciones de despliegue: al distribuirse en safetensors fp32, requiere cargar los pesos con el código de referencia de Inworld (github.com/inworld-ai/voice-isolator) o integrarlos en el pipeline de MAESTRO; no se indica soporte nativo en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles; la variante en tiempo real está diseñada para look-ahead de 0/20/40 ms, lo que sugiere latencia baja, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base es inworld/voice-isolator, del que este repositorio es un espejo byte a byte; no se han encontrado en la información disponible alternativas con parámetros y contexto comparables para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| AEmotionStudio/voice-isolator-models (este) | 64,0 M / 58,2 M | bloques de 8 s (offline) | Apache 2.0 | Hugging Face (mirror) |
| inworld/voice-isolator (base) | 64,0 M / 58,2 M | bloques de 8 s (offline) | Apache 2.0 | Hugging Face (upstream) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no oficial de inworld/voice-isolator; no está afiliado a Inworld AI y la procedencia debe verificarse con los hashes SHA-256 incluidos.
- El fichero NOTICE con las atribuciones de los datos de entrenamiento (VocalSet, IndicVoices-R, VCTK) debe acompañar a los pesos según los términos de la licencia.
- No se documenta la arquitectura interna ni el número de horas de entrenamiento, lo que dificulta evaluar su robustez fuera de las condiciones de entrenamiento.
- Riesgo de artefactos o supresión excesiva de voz en grabaciones con voces solapadas o música muy presente; no se publican métricas objetivas (SDR, SI-SDR, etc.) en la información disponible.
- El modo en tiempo real es causal, por lo que su calidad será inferior a la del modo offline bidireccional.
- No se especifican sesgos conocidos ni limitaciones por idioma; el procesamiento es independiente del idioma, pero la calidad puede variar según el tipo de voz y acento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y las licencias de los datasets de entrenamiento citados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un mirror reciente (creado el 2026-12-15) sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/voice-isolator-models
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Código, demo y benchmark: https://github.com/inworld-ai/voice-isolator
