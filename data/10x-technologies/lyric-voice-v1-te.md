# 10X-Technologies/lyric-voice-v1-te

## Resumen

Lyric Voice — Telugu es un modelo de texto a voz (TTS) monolingüe desarrollado por 10X-Technologies, un equipo de dos personas, y publicado bajo la licencia comunitaria Lyric Community License. El modelo convierte texto en telugu en audio de 24 kHz con una única voz predefinida llamada "Ahana", y está diseñado explícitamente para inferencia en dispositivo (on-device), incluyendo CPU sin GPU dedicada. Se trata de la versión V1 de la familia Lyric Voice, que incluye variantes para hindi, tamil, malayalam y kannada, además de una versión compacta denominada Lyric Lite.

Técnicamente, el modelo parte de la arquitectura Kyutai Pocket TTS: un transformer causal que genera audio fotograma a fotograma (frames de 80 ms) mediante una cabeza de muestreo por flujo (flow sampling head) y el códec de audio Mimi. Cuenta con 336,1 millones de parámetros en total, de los cuales 316,0 millones corresponden al backbone entrenado y 20,1 millones al códec Mimi. El repositorio ocupa 1,3 GB en formato safetensors.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva para uso comunitario y entrenamiento sobre más de 5.000 horas de voz en el conjunto de idiomas Lyric Voice, con revisión humana de calidad. Para desarrolladores que necesitan sintetizar telugu en aplicaciones móviles o entornos sin GPU, ofrece una alternativa ligera frente a modelos TTS multilingües de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con cabeza de muestreo por flujo y codec Mimi; 24 capas, anchura 1024 |
| Parametros totales | 336.068.290 (316,0 M entrenados + 20,1 M del codec Mimi) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | telugu (te) unicamente |
| Licencia | Lyric Community License (licencia personalizada, categoría "other") |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz |
| Voces | una sola voz ("Ahana") |
| Tamano del repositorio | 1,3 GB |
| Modelo base | kyutai/pocket-tts |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Kyutai Pocket TTS: un transformer causal de 24 capas y anchura 1024 que genera la señal de audio de forma autorregresiva en fotogramas de 80 ms. La salida del backbone pasa por una cabeza de muestreo por flujo que produce las unidades acústicas, que después son decodificadas por el codec neuronal Mimi (20,1 M de parámetros) para obtener audio PCM a 24 kHz. Este diseño por fotogramas permite streaming incremental y mantiene el coste computacional bajo, lo que habilita la inferencia en CPU.

El autor indica que el entrenamiento se realizó sobre más de 5.000 horas de datos de habla repartidos entre los idiomas de la familia Lyric Voice, con una fase de revisión por oyentes humanos para control de calidad. No se especifica en la información disponible el número exacto de tokens de audio, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de lo que implica la propia arquitectura Pocket TTS.

## Capacidades

- Síntesis de voz en telugu a partir de texto escrito en escritura telugu, con salida de audio a 24 kHz.
- Generación de habla en streaming por fotogramas de 80 ms, adecuada para reproducción progresiva.
- Lectura de frases cortas (reacciones), discurso cotidiano con préstamos del inglés escritos en escritura telugu y narración de formato largo (se muestran ejemplos de hasta 45 segundos).
- Inferencia en CPU sin GPU, con carga de aproximadamente 1,3 GB de pesos.
- Soporte de palabras inglesas únicamente cuando se transcriben en escritura telugu; el texto en alfabeto latino no está soportado.
- No soporta clonación de voz: el modelo ignora indicaciones de otros hablantes y utiliza siempre la voz Ahana.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente TTS.
- No soporta visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Lectura de noticias y artículos en telugu: el modelo convierte titulares y párrafos en audio de 24 kHz para portales informativos o aplicaciones de accesibilidad, con la ventaja de ejecutarse en el propio dispositivo del usuario.
- Asistentes de voz para dispositivos de bajo coste: al funcionar en CPU y ocupar 1,3 GB, puede integrarse en televisiones inteligentes, altavoces o terminales Android sin GPU dedicada para responder en telugu.
- Accesibilidad para personas con discapacidad visual: lectura de pantallas, mensajes y documentos en telugu con una voz natural revisada por oyentes humanos, sin depender de servicios en la nube.
- Audiolibros y narración de formato largo: los ejemplos del autor incluyen pasajes de 45 segundos, por lo que es apto para narrar cuentos y textos extensos divididos en frases con comas para evitar pérdidas de palabras.
- Aprendizaje de idiomas: generación de pronunciación de referencia en telugu para aplicaciones educativas, con la limitación de una única voz y estilo de lectura.
- Contenido para redes sociales y vídeos: doblaje o locución de guiones cortos en telugu generados localmente, útil para creadores que necesitan voz sin conexión.
- Sistemas de megafonía y avisos automatizados: anuncios en estaciones, comercios o edificios que requieran síntesis en telugu con latencia baja y sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones cualitativas con Lyric Lite (modelo casi 3 veces más pequeño, 418 MB, que según el autor iguala o supera la precisión de Lyric Voice y corre 3,2 veces más rápido que tiempo real en un smartphone Android económico). No se ofrecen cifras de MOS, WER, latencia ni throughput para Lyric Voice.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, los 1,3 GB de pesos en safetensors requerirían aproximadamente 2-3 GB de VRAM en precisión nativa, aunque el autor no documenta requisitos de GPU.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM podría alojar los pesos, aunque no es el escenario previsto por el autor.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, que depende de la librería Pocket TTS instalada desde GitHub; requiere Python 3.10 o superior y `git`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para Lyric Voice; el autor solo indica que Lyric Lite corre 3,2 veces más rápido que tiempo real en un smartphone Android económico, sin dar cifras para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Lyric Voice — Telugu | 336,1 M | telugu | no disponible | Lyric Community License | Voz unica, on-device, 24 kHz |
| Lyric Lite — Telugu | no disponible (418 MB) | telugu | no disponible | no disponible | Casi 3x mas pequeno; segun el autor iguala o supera a Lyric Voice y corre 3,2x mas rapido que tiempo real en smartphone |
| Lyric Voice — Hindi / Tamil / Malayalam / Kannada | no disponible | hindi, tamil, malayalam, kannada | no disponible | Lyric Community License | Misma familia, un modelo por idioma |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Una sola voz: no se soporta clonación ni selección de hablante; el modelo ignora otras indicaciones de voz.
- No admite números en dígitos ni inglés en alfabeto latino; el texto debe escribirse en escritura telugu y los números como palabras.
- Las frases muy largas sin comas pueden perder palabras; se recomienda dividirlas en pausas naturales.
- Puede producir ocasionalmente un primer sonido suave, una palabra mal pronunciada o una palabra repetida en pasajes largos.
- La prosodia es de estilo lectura en voz alta, no conversacional.
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede introducir artefactos o variaciones no presentes en el texto.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre más de 5.000 horas de habla de la familia Lyric Voice, la voz Ahana refleja las características del corpus; no hay información sobre diversidad de acentos o registros.
- Licencia: Lyric Community License es una licencia personalizada; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones de explotación comercial no están detalladas en la información disponible.
- Modelo monolingüe: no cubre code-switching real (solo palabras inglesas transcritas en telugu) ni otros idiomas.
- Para producción en servidores con GPU no hay guías oficiales de despliegue ni métricas de latencia publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-v1-te
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Lyric Lite — Telugu: https://huggingface.co/10X-Technologies/lyric-lite-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Tamil: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Muestras de audio: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Banner del proyecto: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples/resolve/main/lyric-banner.jpg
