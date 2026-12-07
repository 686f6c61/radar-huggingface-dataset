# 10X-Technologies/lyric-voice-v1-ml

## Resumen

Lyric Voice — Malayalam es un modelo de síntesis de voz (text-to-speech) monolingüe desarrollado por 10X Technologies, un equipo de dos personas, y publicado bajo la Lyric Community License. El modelo convierte texto en malabar escrito en malabar a audio de 24 kHz con una única voz predefinida llamada "Ahana". Está construido sobre Kyutai Pocket TTS, un transformer causal que genera audio fotograma a fotograma (80 ms) mediante una cabeza de muestreo por flujo y el códec Mimi.

El modelo cuenta con 336,1 millones de parámetros totales (316,0 M entrenados más el códec Mimi de 20,1 M) y está diseñado explícitamente para inferencia en dispositivo (on-device), incluyendo CPU. Se trata de un ajuste fino completo del modelo base inglés de 24 capas de Kyutai Pocket TTS, al que se le sustituyó el tokenizador por uno SentencePiece unigram de 4.000 tokens entrenado específicamente para malabar, junto con un nuevo embedding de texto.

Su relevancia actual radica en dos factores: por un lado, cubre una lengua con recursos limitados (malabar) con un modelo abierto y ligero; por otro, su licencia comunitaria permite uso comercial gratuito para organizaciones con ingresos anuales inferiores al millón de dólares, lo que lo hace atractivo para pymes y desarrolladores independientes que despliegan TTS local sin depender de APIs en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de muestreo por flujo y códec Mimi |
| Parámetros totales | 336.068.290 (316,0 M entrenados + 20,1 M códec Mimi) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Malabar (ml) |
| Licencia | Lyric Community License |
| Formato de pesos | Safetensors |
| Backbone | 24 capas, anchura 1024, 16 cabezas de atención (302,1 M parámetros) |
| Cabeza de flujo | 9,8 M parámetros |
| Embedding de texto | 4,1 M parámetros |
| Tokenizador | SentencePiece unigram, 4.000 tokens, entrenado para malabar |
| Códec de audio | Kyutai Mimi, 20,1 M parámetros, incluido sin modificar |
| Frecuencia de salida | 24 kHz |
| Voces | Una voz ("Ahana") |
| Modelo base | kyutai/pocket-tts (24 capas, inglés) |
| Tamaño del repo | 1,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Kyutai Pocket TTS, un transformer causal que genera habla de forma autorregresiva en fotogramas de 80 ms. La salida del backbone pasa por una cabeza de muestreo por flujo (flow sampling head) de 9,8 M de parámetros que produce los tokens de audio, los cuales se decodifican con el códec neuronal Mimi de Kyutai (20,1 M de parámetros, incluido sin modificaciones). El backbone tiene 24 capas, anchura 1024 y 16 cabezas de atención, sumando 302,1 M de parámetros. El embedding de texto aporta 4,1 M adicionales y utiliza un tokenizador SentencePiece unigram de 4.000 tokens entrenado específicamente para malabar por 10X Technologies.

El entrenamiento consistió en un ajuste fino completo (full fine-tuning) sobre el modelo base inglés Kyutai Pocket TTS de 24 capas, reemplazando el tokenizador y el embedding de texto. Los datos de entrenamiento son aproximadamente 988 horas de habla sintética en malabar, generada con Maya 2 Native (Maya Research) en la voz "Ahana". El ajuste se ejecutó en 2 GPUs NVIDIA A100 de 40 GB. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz a partir de texto en malabar, con salida de audio a 24 kHz.
- Generación de habla en dispositivo (on-device), incluyendo ejecución en CPU.
- Estilo de lectura en voz alta (read-aloud), no conversacional.
- Manejo de texto en escritura malabar, incluyendo palabras inglesas transcritas en caracteres malabares.
- Una única voz predefinida ("Ahana"); no soporta clonación de voz ni otros prompts de hablante.
- No soporta dígitos numéricos en la entrada (deben escribirse como palabras).
- No soporta inglés en alfabeto latino.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Lectura de contenido editorial en malabar: el modelo puede narrar artículos, libros o noticias en malabar con una voz natural, adecuado para publicaciones digitales que quieran ofrecer versión audio sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de accesibilidad para usuarios malabarófonos, aprovechando que el modelo corre en CPU y no requiere GPU dedicada.
- Asistentes de voz locales en dispositivos: dado su tamaño contenido (1,3 GB de pesos) y su capacidad de ejecución en CPU, puede embeberse en aplicaciones de escritorio o dispositivos de gama media para respuestas habladas sin conexión.
- Aprendizaje de idiomas: generación de audios de pronunciación para estudiantes de malabar, con la limitación de que solo hay una voz y el estilo es de lectura.
- Sistemas de anuncios y señalización: lectura automatizada de avisos en estaciones, aeropuertos o comercios donde se requiera TTS en malabar con despliegue local y bajo coste operativo.
- Prototipado de productos de voz para el mercado malabar: equipos que necesiten validar experiencias de voz en malabar antes de invertir en modelos propietarios, gracias a la licencia comunitaria gratuita por debajo del umbral de ingresos.
- Investigación en TTS para lenguas de bajos recursos: el modelo sirve como referencia reproducible (ajuste fino sobre Pocket TTS con tokenizador propio) para estudiar adaptación de modelos multilingües a lenguas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica; el modelo corre en CPU y carga aproximadamente 1,3 GB de pesos en el primer arranque.
- GPU recomendadas: el autor indica ejecución en CPU; el entrenamiento se realizó en 2× NVIDIA A100 de 40 GB, pero no se documentan requisitos de GPU para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria, aunque no se confirma oficialmente.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` con la librería Pocket TTS instalada desde GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para Lyric Voice; el autor menciona que Lyric Lite (modelo distinto, 418 MB) corre 3,2 veces más rápido que tiempo real en un smartphone Android de gama baja, pero no se aportan cifras para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Voice — Malayalam | 336,1 M | Malabar | No disponible | Lyric Community License | Hugging Face |
| Lyric Lite — Malayalam | No disponible (418 MB) | Malabar | No disponible | No disponible | Hugging Face |
| Lyric Voice — Telugu | No disponible | Telugu | No disponible | Lyric Community License | Hugging Face |
| Lyric Voice — Hindi | No disponible | Hindi | No disponible | Lyric Community License | Hugging Face |
| Kyutai Pocket TTS (base) | No disponible | Inglés | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estos modelos. La comparación se limita a parámetros, idioma y licencia según la información proporcionada.

## Limitaciones y advertencias

- Una sola voz: no soporta clonación de voz ni otros prompts de hablante; el modelo ignora prompts distintos al de "Ahana".
- No admite dígitos numéricos ni inglés en alfabeto latino; los números deben escribirse como palabras y el inglés debe transcribirse en caracteres malabares.
- Las frases largas sin comas pueden perder palabras; se recomienda dividirlas en pausas naturales.
- Puede producir ocasionalmente un primer sonido suave, una palabra mal pronunciada o una palabra repetida en pasajes largos.
- La prosodia es de estilo lectura en voz alta, no conversacional.
- Riesgo de alucinación no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de pronunciación incorrecta o de omisión de contenido.
- Licencia restrictiva: requiere licencia comercial para empresas con ingresos anuales iguales o superiores a 1 millón de USD, para cualquiera que ofrezca el modelo o una versión modificada como modelo, API o servicio alojado, y para instituciones educativas y empresas de edtech que lo usen en productos o servicios (solo permitido para investigación y pilotos de hasta 90 días y 100 usuarios).
- Prohibida la destilación y el uso del modelo o sus salidas para entrenar otros modelos.
- Obligación de atribución: los productos deben mostrar "Powered by Lyric by 10X Technologies".
- Uso responsable: no debe emplearse para suplantar a personas reales sin consentimiento, engañar, defraudar ni presentar habla sintética como grabación real.
- El resumen de la licencia no es jurídicamente vinculante; el texto completo de la licencia prevalece.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-v1-ml
- Lyric Lite — Malayalam: https://huggingface.co/10X-Technologies/lyric-lite-tts-ml
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Muestras de audio: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Contacto para licencia comercial: manibhavan@10xtechnologies.tech
