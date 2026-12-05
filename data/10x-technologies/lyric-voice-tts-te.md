# 10X-Technologies/lyric-voice-tts-te

## Resumen

Lyric Voice — Telugu es un modelo de síntesis de voz (text-to-speech) monolingüe desarrollado por 10X Technologies, un equipo de dos personas, orientado específicamente a la inferencia en dispositivo (on-device). Convierte texto en escritura telugu en audio de 24 kHz con una única voz predefinida llamada "Ahana". El modelo forma parte de la familia Lyric Voice, que incluye variantes para hindi, tamil, malayalam y kannada, además de una versión compacta denominada Lyric Lite.

Técnicamente se apoya en la arquitectura Kyutai Pocket TTS: un transformer causal que genera la señal de audio en tramas de 80 ms mediante una cabeza de muestreo por flujo (flow sampling head) y el códec de audio Mimi. El modelo cuenta con 336,1 millones de parámetros en total, de los cuales 316,0 millones corresponden al backbone entrenado y 20,1 millones al códec Mimi. El repositorio ocupa 1,3 GB en formato safetensors.

Su relevancia radica en dos factores: por un lado, está diseñado para ejecutarse en CPU sin necesidad de GPU, lo que facilita el despliegue en dispositivos de gama baja; por otro, el entrenamiento se realizó sobre más de 5.000 horas de voz en el conjunto de idiomas de Lyric Voice, con revisión de calidad por oyentes humanos. La licencia es la Lyric Community License, que no es de código abierto estándar y debe revisarse antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de muestreo por flujo y códec Mimi |
| Parámetros totales | 336.068.290 (316,0 M entrenados + 20,1 M del códec Mimi) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Telugu (te) |
| Licencia | Lyric Community License (license_name: lyric-community-license) |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz |
| Voces disponibles | Una ("Ahana") |
| Backbone | 24 capas, anchura 1024 |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Kyutai Pocket TTS, un transformer causal que genera audio de forma autorregresiva en tramas de 80 ms. La generación se completa con una cabeza de muestreo por flujo y el códec de audio Mimi, que aporta 20,1 millones de parámetros al total y se encarga de la decodificación de la señal a 24 kHz. El backbone consta de 24 capas con una anchura de 1024.

El entrenamiento se realizó sobre más de 5.000 horas de datos de voz correspondientes al conjunto de idiomas de la familia Lyric Voice, aunque el modelo resultante es monolingüe (solo telugu). La model card indica que el sistema pasó por una revisión de calidad con oyentes humanos reales, pero no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El diseño está optimizado para ejecución en CPU, lo que constituye la principal decisión arquitectónica orientada a producción en dispositivos.

## Capacidades

- Síntesis de voz a partir de texto en escritura telugu, con salida de audio a 24 kHz.
- Generación de habla en tramas de 80 ms mediante transformer causal y muestreo por flujo.
- Ejecución en CPU sin GPU, con carga de aproximadamente 1,3 GB de pesos en la primera inferencia.
- Manejo de palabras inglesas cuando se escriben en escritura telugu (code-switching limitado a transliteración).
- Lectura de frases cortas, conversacionales y narraciones largas (la model card incluye muestras de 5, 15 y 45 segundos).
- No soporta clonación de voz: ignora indicaciones de otros hablantes y utiliza siempre la voz "Ahana".
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de pensamiento (thinking), visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y artículos en telugu: el modelo convierte texto periodístico en audio para aplicaciones de accesibilidad o consumo en movilidad, aprovechando su ejecución en CPU y su salida a 24 kHz.
- Asistentes de voz en dispositivos Android de gama baja: al no requerir GPU y cargar 1,3 GB de pesos, puede integrarse en aplicaciones móviles que necesiten respuestas habladas sin conexión.
- Audiolibros y narración de contenido largo: las muestras de 45 segundos de narración indican capacidad para leer pasajes extensos, siempre que se inserten comas para evitar la pérdida de palabras en frases muy largas.
- Sistemas de anuncios y avisos automatizados: locuciones de reacción rápida (muestras de 5 segundos) para notificaciones, alarmas o mensajes de estado en interfaces de usuario.
- Contenido educativo en telugu: lectura de materiales didácticos, ejercicios o definiciones para plataformas de aprendizaje que necesiten voz sintética monolingüe.
- Pruebas de integración TTS en pipelines de desarrollo: el script `inference.py` permite generar archivos WAV desde línea de comandos, útil para validar la calidad antes de integrar el modelo en un producto mayor.
- Accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en telugu con una voz consistente y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que la variante Lyric Lite (418 MB) iguala o supera la precisión de Lyric Voice en las pruebas internas del equipo y se ejecuta 3,2 veces más rápido que el tiempo real en un smartphone Android de gama baja, pero no se aportan cifras objetivas de MOS, WER ni comparaciones numéricas para este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; para ejecución en GPU no se especifica, aunque con 336 M de parámetros en fp32 el modelo ocuparía aproximadamente 1,3 GB.
- GPU recomendadas: no se documentan; el modelo está diseñado para CPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño reducido (1,3 GB de pesos) permitiría su carga en cualquier GPU con más de 2 GB de memoria.
- Opciones de despliegue: el repositorio incluye `inference.py` y un `requirements.txt` con la librería Pocket TTS instalada desde GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para Lyric Voice; la model card solo aporta el dato de Lyric Lite (3,2× más rápido que tiempo real en un Android de gama baja).
- Requisitos de entorno: Python 3.10 o superior y `git` para instalar las dependencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Lyric Voice — Telugu | 336,1 M | Telugu | No disponible | Lyric Community License | CPU, script propio |
| Lyric Lite — Telugu | No disponible (418 MB) | Telugu | No disponible | Lyric Community License | CPU, móvil de gama baja |
| Lyric Voice — Hindi | No disponible | Hindi | No disponible | Lyric Community License | CPU, script propio |
| Lyric Voice — Tamil | No disponible | Tamil | No disponible | Lyric Community License | CPU, script propio |

La comparación más directa es con Lyric Lite — Telugu, del mismo autor: es casi tres veces más pequeño (418 MB frente a 1,3 GB) y, según la model card, iguala o supera su precisión con una velocidad 3,2 veces superior al tiempo real en un smartphone de gama baja. Para otros modelos TTS de código abierto (por ejemplo, familia XTTS o Piper) no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz: no se admite clonación de voz; el modelo ignora indicaciones de otros hablantes.
- No soporta números escritos con dígitos ni inglés en alfabeto latino; solo funciona con escritura telugu.
- Las frases largas sin comas pueden perder palabras; se recomienda segmentar en pausas naturales.
- Puede producir ocasionalmente un primer sonido suave, una palabra mal pronunciada o una palabra repetida en pasajes largos.
- La prosodia es de estilo lectura en voz alta, no conversacional.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede haber errores de pronunciación o omissions en la síntesis.
- La licencia Lyric Community License no es una licencia de código abierto estándar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo es monolingüe y no se documentan sesgos específicos; al estar entrenado con más de 5.000 horas de voz, podría reflejar sesgos prosódicos o dialectales del corpus, aunque no se detallan.
- No se especifican requisitos de atribución ni restricciones de redistribución más allá de la referencia a la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Lite — Telugu: https://huggingface.co/10X-Technologies/lyric-lite-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Muestras de audio: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Licencia: https://huggingface.co/10X-Technologies/lyric-voice-tts-te/blob/main/LICENSE
