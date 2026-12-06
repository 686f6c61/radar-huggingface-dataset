# Hrt-freeman/whisper-large-v3-turbo-persian-coreml

## Resumen

Whisper large-v3 turbo Persian Core ML es una conversión del modelo de reconocimiento automático del habla `givia/whisper-large-v3-turbo-persian` al formato Core ML de WhisperKit, empaquetada para su ejecución en dispositivos iOS. El trabajo lo publica el usuario Hrt-freeman y no introduce reentrenamiento: se limita a transformar los pesos originales al layout que espera WhisperKit y a comprimirlos mediante palettización de precisión mixta. El resultado es un paquete de aproximadamente 680 MB que cabe y se ejecuta en un iPhone.

El modelo base es un fine-tuning de Whisper large-v3 turbo sobre persa (farsi), una variante optimizada del conocido sistema de reconocimiento de voz de OpenAI. La conversión conserva la licencia CC-BY-4.0 del original y mantiene el tokenizador y la configuración del modelo de partida. Es relevante para desarrolladores que necesiten transcripción de audio en persa dentro de aplicaciones nativas de Apple sin depender de servicios en la nube.

La ficha se basa únicamente en la información de la model card y en los metadatos del repositorio. No hay benchmarks publicados ni datos de entrenamiento propios, ya que el autor no reentrenó el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la model card) |
| Tipos de cuantizacion | Palettización de precisión mixta: encoder de audio ~6,0 bits, decoder de texto ~6,6 bits |
| Idiomas soportados | Persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (.mlmodelc: MelSpectrogram, AudioEncoder, TextDecoder) + tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 turbo, un transformer encoder-decoder para reconocimiento automático del habla. El modelo original fue afinado sobre persa por el autor de `givia/whisper-large-v3-turbo-persian`; la presente conversión no modifica los pesos ni realiza entrenamiento adicional, tal como indica explícitamente la model card.

La innovación técnica aquí es el proceso de conversión: se emplearon las herramientas `whisperkittools` de Argmax para adaptar el modelo al layout Core ML de WhisperKit y se aplicó compresión por palettización de precisión mixta (aproximadamente 6,0 bits en el encoder de audio y 6,6 bits en el decoder de texto). El paquete resultante ocupa unos 680 MB e incluye los tres submodelos necesarios (MelSpectrogram, AudioEncoder y TextDecoder) más el tokenizador del modelo original. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el dataset empleado en el fine-tuning original.

## Capacidades

- Reconocimiento automático del habla en persa (farsi) a partir de audio.
- Transcripción de voz a texto orientada a aplicaciones iOS mediante WhisperKit.
- Ejecución local en dispositivo, sin necesidad de conexión a un servicio externo.
- Uso del tokenizador y la configuración del modelo base para el postprocesado del texto.
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de notas de voz en persa dentro de una app iOS: el paquete Core ML se integra con WhisperKit y procesa el audio localmente, sin enviar datos a la nube.
- Subtitulado de vídeos en persa en un flujo de edición móvil: el modelo convierte la pista de audio en texto que después se sincroniza como subtítulos.
- Dictado por voz en aplicaciones de productividad para usuarios persófonos: la inferencia en el dispositivo reduce la latencia y preserva la privacidad del contenido dictado.
- Asistentes de voz offline en entornos con conectividad limitada: al ejecutarse en el iPhone no depende de red, lo que resulta útil en movilidad o zonas sin cobertura.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones en persa en el propio dispositivo.
- Archivado y búsqueda de audio en persa: transcripción por lotes de grabaciones para indexarlas y permitir búsquedas por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una comprobación cualitativa sobre tres grabaciones limpias en persa, en las que el modelo reprodujo el texto de referencia casi palabra por palabra (con una confusión entre «رو» y «را» en una frase), y aclara que no constituye un benchmark.

## Requisitos de hardware

- Diseñado para ejecutarse en iPhone mediante WhisperKit; el tamaño del paquete es de aproximadamente 680 MB.
- La model card indica que en algunos iPhones la opción `cpuAndGPU` carga mucho más rápido que el Neural Engine.
- No se especifican requisitos de VRAM ni GPU de escritorio, ya que el formato es Core ML para Apple.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI; el único runtime previsto es WhisperKit.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Formato | Idioma | Tamano | Licencia | Ejecucion en dispositivo |
|---|---|---|---|---|---|
| Hrt-freeman/whisper-large-v3-turbo-persian-coreml | Core ML (WhisperKit) | Persa | ~680 MB | CC-BY-4.0 | Si (iOS) |
| givia/whisper-large-v3-turbo-persian | Pesos originales (formato no indicado) | Persa | no disponible | CC-BY-4.0 | No especificado |
| Whisper large-v3 turbo (OpenAI) | Pesos originales | Multilingue | no disponible | no disponible en esta ficha | No especificado |

La comparación se limita al modelo base y a la variante original de OpenAI, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (fa); no está pensado para otros idiomas.
- La validación es anecdótica (tres grabaciones), por lo que no hay garantías cuantitativas de calidad.
- Riesgo de errores de transcripción y de confusiones entre palabras homófonas o similares, como la observada entre «رو» y «را».
- La compresión por palettización puede degradar ligeramente la precisión respecto al modelo original; no se han publicado mediciones de esa pérdida.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución al autor original y a la conversión.
- El formato Core ML limita su uso a ecosistema Apple; no es portable a otros runtimes sin reconversión.
- No se documentan sesgos específicos del modelo persa ni datos sobre su comportamiento en audio ruidoso o con acentos diversos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hrt-freeman/whisper-large-v3-turbo-persian-coreml
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- Herramientas de conversión whisperkittools: https://github.com/argmaxinc/whisperkittools
