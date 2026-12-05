# 10X-Technologies/lyric-voice-tts-hi

## Resumen

Lyric Voice — Hindi es un modelo de síntesis de voz (text-to-speech) monolingüe desarrollado por 10X Technologies, un equipo de dos personas, orientado específicamente a la inferencia en dispositivo (on-device). Convierte texto en hindi escrito en Devanagari en audio de 24 kHz con una única voz predefinida llamada "Ahana". El modelo forma parte de la familia Lyric Voice, que incluye variantes para telugu, tamil, malayalo y kannada, y se distribuye bajo la Lyric Community License.

Técnicamente, el modelo se apoya en la arquitectura Kyutai Pocket TTS: un transformer causal que genera audio fotograma a fotograma (frames de 80 ms) mediante una cabeza de muestreo por flujo (flow sampling) y el códec de audio Mimi. El backbone consta de 24 capas con anchura 1024 y 16 cabezas de atención (302,1 M de parámetros), a los que se suman 9,8 M en la cabeza de flujo, 4,1 M en el embedding de texto y 20,1 M del códec Mimi, hasta un total de 336,1 M de parámetros.

Su relevancia actual radica en dos factores: por un lado, el entrenamiento sobre más de 5.000 horas de audio y su diseño compacto permiten ejecución en CPU sin GPU dedicada; por otro, cubre una laguna importante en el ecosistema TTS open source para lenguas indias, donde la oferta de modelos ligeros y desplegables localmente es escasa. Es la versión V1 del modelo y el autor anuncia futuras iteraciones con mayor expresividad, code-switching y menos parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de muestreo por flujo (flow sampling) y codec Mimi |
| Parametros totales | 336.068.290 (336,1 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; el repo ocupa 1,3 GB) |
| Idiomas soportados | Hindi (monolingüe) |
| Licencia | Lyric Community License (license_name: lyric-community-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kyutai Pocket TTS, un transformer causal que genera la señal de audio de forma autoregresiva en fotogramas de 80 ms. La generación acústica se realiza mediante una cabeza de muestreo por flujo de 9,8 M de parámetros, y la representación del audio corre a cargo del códec neural Mimi (20,1 M de parámetros). El backbone tiene 24 capas, anchura 1024 y 16 cabezas de atención, con 302,1 M de parámetros, y el embedding de texto aporta 4,1 M adicionales. La salida es audio a 24 kHz.

El entrenamiento se realizó sobre más de 5.000 horas de datos de voz repartidos entre los idiomas de la familia Lyric Voice, según indica el autor. No se detalla la composición exacta del dataset, el número de tokens de audio procesados ni si se aplicaron técnicas de alineamiento como RLHF o DPO; tampoco se especifican innovaciones adicionales como decodificación especulativa. La model card sí menciona que el modelo está pensado para uso en dispositivo y que la versión Lite de la familia (418 MB) alcanza 3,2 veces el tiempo real en un smartphone Android de gama baja, lo que da una idea del objetivo de eficiencia de la línea.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura Devanagari, con salida de audio a 24 kHz.
- Voz única predefinida ("Ahana"); no admite clonación de voz ni selección entre múltiples hablantes.
- Manejo de palabras en inglés siempre que estén escritas en Devanagari; el texto en alfabeto latino no está soportado.
- Lectura de frases cortas, conversacionales y narraciones largas (los ejemplos de la model card incluyen fragmentos de 5, 15 y 45 segundos).
- Ejecución en CPU sin GPU, lo que habilita despliegue en dispositivos de bajos recursos.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente de TTS.
- No soporta visión, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- Lectura de contenido en hindi para aplicaciones de accesibilidad: el modelo puede convertir artículos, noticias o documentos en audio de 24 kHz para usuarios con discapacidad visual, ejecutándose localmente en el dispositivo sin enviar texto a la nube.
- Asistentes de voz offline en dispositivos Android de gama baja: al correr en CPU y requerir aproximadamente 1,3 GB de pesos, es viable integrarlo en apps que necesitan TTS sin conexión y sin coste por petición.
- Audiolibros y narración de textos largos: la model card demuestra narraciones de 45 segundos; con segmentación por comas y frases naturales se pueden generar pasajes extensos en hindi para plataformas de contenido.
- Aprendizaje de idiomas: pronunciación de frases en hindi para estudiantes, con la ventaja de que la voz es clara y de estilo lectura, adecuada para repetición y práctica de vocabulario.
- Sistemas de anuncios y notificaciones en comercio electrónico o banca: generación de mensajes de voz en hindi para alertas transaccionales, con la salvedad de que los números deben escribirse como palabras.
- Prototipado e investigación en TTS para lenguas indias: el modelo sirve como base ligera para experimentos de fine-tuning o comparación de arquitecturas Pocket TTS en entornos con recursos limitados.
- Integración en kioscos o terminales de atención al público: reproducción de instrucciones y respuestas pregrabadas dinámicamente en hindi, siempre que el texto de entrada se limite a Devanagari y se eviten dígitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas objetivas como MOS, WER, MCD ni comparaciones numéricas con otros modelos TTS. Solo se menciona cualitativamente que la variante Lyric Lite "iguala o supera la precisión de Lyric Voice en nuestras pruebas" y que se ejecuta 3,2 veces más rápido que el tiempo real en un smartphone Android de gama baja, sin aportar cifras concretas para Lyric Voice.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. En caso de usar GPU, los 336,1 M de parámetros en safetensors ocupan aproximadamente 1,3 GB, por lo que cabría en cualquier GPU con 2 GB o más.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) podría alojar los pesos, aunque el diseño apunta a CPU.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido del modelo.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt`; las dependencias incluyen la librería Pocket TTS instalada desde GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: no se proporcionan cifras para Lyric Voice; para la variante Lite se indica 3,2 veces el tiempo real en un smartphone de gama baja, dato que no es extrapolable directamente a este modelo.
- La primera ejecución carga aproximadamente 1,3 GB de pesos, por lo que el autor recomienda dar tiempo a la inicialización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Voice — Hindi (10X Technologies) | 336,1 M | No disponible | Hindi | Lyric Community License | Hugging Face |
| Lyric Lite — Hindi (10X Technologies) | No disponible (repo de 418 MB) | No disponible | Hindi | Lyric Community License (presumible) | Hugging Face |
| Lyric Voice — Telugu / Tamil / Malayalam / Kannada (10X Technologies) | No disponible | No disponible | Cada uno monolingüe | Lyric Community License | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos competidores en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Una sola voz: no se admite clonación ni selección de hablante; el modelo ignora indicaciones de otros hablantes.
- No soporta dígitos numéricos: los números deben escribirse como palabras en Devanagari.
- No soporta inglés en alfabeto latino; solo funciona si se transcribe a Devanagari.
- Frases largas sin comas pueden perder palabras; se recomienda segmentar en pausas naturales.
- Tasa de error superior en oraciones interrogativas respecto a otros tipos de frase.
- Prosodia de estilo lectura, no conversacional; puede sonar menos natural en diálogos.
- Puede producir ocasionalmente un primer sonido suave, una palabra mal pronunciada o una palabra repetida en pasajes largos.
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede introducir artefactos o variaciones no presentes en el texto.
- Licencia Lyric Community License: es una licencia "other" con términos específicos; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que las restricciones no se detallan en la model card.
- Modelo V1 con equipo de dos personas: el soporte y la evolución futura pueden ser limitados; el autor anuncia futuras versiones pero no hay compromiso formal.
- Solo hindi: no cubre otras lenguas indias ni code-switching real (el inglés debe ir en Devanagari).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Lite — Hindi: https://huggingface.co/10X-Technologies/lyric-lite-tts-hi
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Muestras de audio (dataset): https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Banner del modelo: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples/resolve/main/lyric-banner.jpg
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/10X-Technologies/lyric-voice-tts-hi/blob/main/LICENSE
