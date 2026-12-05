# KittenML/kitten-asr-small-enhanced

## Resumen

Kitten ASR Small Enhanced es un modelo de reconocimiento automático del habla (ASR) de 782 millones de parámetros desarrollado por KittenML. Su particularidad es que no se limita a transcribir el contenido léxico: genera una transcripción enriquecida con marcas en línea que describen *cómo* se pronunció el audio, incluyendo emoción, modo de elocución, énfasis, pausas, sonidos no verbales y acento del hablante. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors con variantes cuantizadas int8 e int4.

El modelo se integra mediante el paquete Python `kittenml`, que expone una API de alto nivel (`KittenASR`) con métodos como `transcribe` y `transcribe_detailed`. Este último devuelve un objeto estructurado con el texto plano, el texto enriquecido con marcas, las emociones detectadas por segmento, el modo de elocución, las anotaciones a nivel de palabra y el acento identificado. La misma API está disponible en el modelo hermano `kitten-asr-medium-enhanced` (2.0B), lo que facilita la sustitución según los requisitos de precisión.

Se trata de un checkpoint de vista previa orientado a inglés, con soporte funcional para español, alemán, italiano, francés y ruso. La relevancia actual radica en que combina ASR con análisis paralingüístico en un único modelo y una única pasada, lo que simplifica arquitecturas que hasta ahora requerían pipelines separados de transcripción, clasificación emocional y detección de acento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con salida de marcas enriquecidas; familia `kitten_asr`) |
| Parametros totales | 782.426.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio de 16 kHz mono; segmentación en puntos de silencio para grabaciones largas) |
| Tipos de cuantizacion | bf16 (por defecto), int8, int4 (carpetas `int8/` e `int4/`; solo backend PyTorch) |
| Idiomas soportados | en, es, de, it, fr, ru (inglés con mejor calidad; otros alfabetos no utilizables) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con builds cuantizados int8 e int4) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. El modelo pertenece a la familia `kitten_asr` y se distribuye con 782 millones de parámetros en safetensors. La salida no es texto plano, sino una secuencia con marcas en línea que codifican intervalos de emoción (`[Sad]...[/Sad]`), modo de elocución (`[Whispering]...[/Whispering]`), énfasis mediante paréntesis anidados (niveles 1 a 3), pausas (`[Pause_medium]`, `[Pause_long]`), eventos no verbales (`Sigh`, `Breath`, `Chuckle`, etc.) y una etiqueta final de acento (`[Accent='american-english']`).

El modelo admite un parámetro `context` que recibe una transcripción de referencia para condicionar la decodificación y reducir errores, sin forzar la copia del texto. El preprocesado incluye remuestreo a 16 kHz mono y segmentación de grabaciones largas en puntos de baja energía. La inferencia puede ejecutarse en CUDA o CPU, y existe soporte para batching en GPU mediante vLLM en Linux. No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla con salida de texto plano (marcas eliminadas) o enriquecida con marcas en línea.
- Detección de emoción por intervalo: `Angry`, `Annoyed`, `Disgusted`, `Excitement`, `Fearful`, `Happy`, `Sad`, `Surprised`.
- Detección de modo de elocución: `Calm`, `Laughing`, `Rushed`, `Shouting`, `Slow`, `Whispering`.
- Marcado de énfasis por palabra en tres niveles mediante paréntesis anidados.
- Detección de pausas (`Pause_medium`, `Pause_long`) y de eventos no verbales (`Sigh`, `Breath`, `Chuckle`, `Gasp`, `Inhale`, `Pant`, `Laugh`, `Exhale`, `Hmm`, `Clear_throat`).
- Identificación de acento del hablante, con 14 etiquetas para inglés (american, british, indian, african, australian, russian, chinese, french, arabic, spanish, japanese, portuguese, korean y other) y etiquetas de idioma para habla no inglesa.
- Anotaciones a nivel de palabra con emoción, modo de elocución, nivel de énfasis y evento no verbal asociado.
- Soporte multilingüe para inglés, español, alemán, italiano, francés y ruso.
- Condicionamiento mediante transcripción de referencia (`context`) para reducir errores de transcripción.
- Entrada flexible: rutas de fichero, URLs, tuplas `(waveform, sample_rate)` o listas para batching.
- Integración con vLLM para batching en GPU en Linux.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo está especializado en ASR.

## Casos de uso

- Subtitulado enriquecido para accesibilidad: generar subtítulos que incluyan emoción y sonidos no verbales, útiles para personas con discapacidad auditiva que necesitan contexto paralingüístico además del texto.
- Análisis de llamadas de atención al cliente: transcribir conversaciones y extraer automáticamente emociones y modo de elocución por segmento para detectar clientes insatisfechos o agentes con tono inadecuado, sin necesidad de un clasificador separado.
- Moderación de contenido en audio: detectar gritos, risas o estados emocionales negativos en grabaciones subidas por usuarios, aprovechando las etiquetas de modo de elocución y emoción del propio transcriptor.
- Investigación en lingüística y análisis del discurso: obtener anotaciones a nivel de palabra con énfasis y pausas para estudios de prosodia, sin anotación manual previa.
- Generación de audiolibros o doblaje expresivo: usar la transcripción enriquecida como guion para un modelo TTS que reproduzca la emoción y el énfasis originales, cerrando el ciclo ASR-TTS dentro del ecosistema KittenML.
- Transcripción de entrevistas y focus groups: combinar el texto plano con las anotaciones de emoción y acento para enriquecer el análisis cualitativo, identificando momentos de duda, risas o tensión.
- Sistemas de verificación de identidad o análisis forense de voz: emplear la etiqueta de acento como señal auxiliar en tareas de perfilado del hablante, siempre como componente complementario y no como prueba biométrica.
- Preprocesado para pipelines de datos de voz: usar `context` con transcripciones de referencia existentes para mejorar la precisión y generar datasets anotados con emoción y énfasis a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 782 millones de parámetros; en bf16 ocupa aproximadamente 1,5 GB de pesos, a los que hay que sumar la memoria del runtime (activaciones, buffers de audio). En la práctica, entre 2 y 4 GB de VRAM son suficientes para inferencia en GPU.
- Las builds cuantizadas int8 e int4 reducen la descarga y el espacio en disco (417 MB en int4 frente a 1,5 GB), pero no reducen el uso de memoria, ya que los pesos se expanden a bf16 (o float32 en CPU) al cargarse.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente. Para batching de alta concurrencia con vLLM se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de las GPU modernas con 4 GB o más de VRAM.
- Opciones de despliegue: paquete `kittenml` con backend PyTorch (CPU y CUDA) y backend vLLM (Linux con CUDA). Las builds cuantizadas solo funcionan en el backend PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida enriquecida | Idiomas | Licencia |
|---|---|---|---|---|---|
| Kitten ASR Small Enhanced | 782 M | no disponible | Sí (emoción, elocución, énfasis, pausas, eventos, acento) | en, es, de, it, fr, ru | Apache 2.0 |
| Kitten ASR Medium Enhanced | 2.0 B | no disponible | Sí (misma API y marcas) | no disponible | Apache 2.0 |
| Kitten ASR Tiny | no disponible | no disponible | No (solo texto plano; el modelo small es reemplazo directo) | no disponible | no disponible |
| Whisper (variantes small/medium de OpenAI) | 244 M / 769 M | 30 s por ventana | No (solo transcripción) | multilingüe amplio | MIT |

La comparativa con Whisper se ofrece como referencia de categoría (ASR de tamaño similar), pero no se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de vista previa: la calidad de transcripción es mejor en inglés y decae en español, alemán, italiano, francés y ruso. La calidad de las anotaciones varía según el idioma y las condiciones de grabación.
- Idiomas con alfabetos no latinos (chino, árabe, hindi, japonés, coreano) no son utilizables en esta versión.
- Riesgo de alucinación en la transcripción, especialmente con audio ruidoso o con acentos alejados de las etiquetas contempladas; el uso de `context` con una transcripción de referencia puede mitigarlo.
- Las etiquetas de emoción y modo de elocución son clasificaciones discretas y pueden ser imprecisas en habla ambigua o con mezcla de estados; no deben usarse como única señal en aplicaciones sensibles (por ejemplo, evaluación clínica o moderación automática sin revisión humana).
- La etiqueta de acento es una estimación del modelo y no una verificación biométrica; no es adecuada para identificación de personas ni para decisiones con consecuencias legales.
- Las builds cuantizadas int8 e int4 solo funcionan en el backend PyTorch y no reducen el consumo de memoria en tiempo de ejecución, solo el tamaño de descarga y disco.
- El batching con vLLM requiere Linux con GPU CUDA y el uso del guard `if __name__ == "__main__":`, ya que vLLM lanza un proceso worker.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones de los modelos derivados y mantener la atribución correspondiente.
- No se documentan sesgos específicos del modelo en la información disponible; al ser un modelo de audio, puede heredar sesgos de sus datos de entrenamiento en la detección de acento y emoción entre distintos grupos demográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Modelo hermano (2.0B): https://huggingface.co/KittenML/kitten-asr-medium-enhanced
- Modelo tiny: https://huggingface.co/KittenML/kitten-asr-tiny
- Repositorio de código: https://github.com/KittenML/KittenTTS
- Guía de ASR: https://github.com/KittenML/KittenTTS/blob/main/docs/kittenasr.md
- Guía de salida enriquecida: https://github.com/KittenML/KittenTTS/blob/main/docs/enriched-output.md
- Discord: https://discord.com/invite/VJ86W4SURW
- Sitio web: https://kittenml.com
- Soporte comercial: https://docs.google.com/forms/d/e/1FAIpQLSc49erSr7jmh3H2yeqH4oZyRRuXm0ROuQdOgWguTzx6SMdUnQ/viewform?usp=preview
- Correo de contacto comercial: info@stellonlabs.com
