# aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-macos

## Resumen

Ultravox v0.5 Llama 3.2 1B — Core ML (macOS) es una conversión a Apple Core ML del modelo multimodal de audio fixie-ai/ultravox-v0_5-llama-3_2-1b, publicada por el usuario aoiandroid y utilizada por la aplicación TranslateBlue para traducción y comprensión de voz en dispositivo. El modelo combina un codificador de audio Whisper large-v3-turbo con un proyector multimodal y un decodificador de lenguaje Llama-3.2-1B-Instruct, lo que permite tareas de audio-a-texto (transcripción, traducción de voz y comprensión de audio) sin salir del Mac.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: pesos comprimidos a 8 bits (w8) exportados como `.mlpackage` y `.mlmodelc`, con cableado de KV-cache con estado. Esto lo hace útil para inferencia local en macOS con el framework de Apple, pero limita su portabilidad a otros entornos (Linux, CUDA, servidores). El repositorio ocupa 5,8 GB y tiene un uso muy bajo (3 descargas, 0 likes), por lo que debe tratarse como un artefacto experimental de terceros y no como una distribución oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto: encoder Whisper large-v3-turbo + proyector multimodal + decoder Llama-3.2-1B-Instruct con KV-cache con estado |
| Parametros totales | No disponible (el backbone de lenguaje es Llama-3.2-1B; el encoder de audio es Whisper large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Compresion de pesos a 8 bits (w8) en ambos artefactos Core ML |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License Agreement), con componentes MIT (Ultravox de Fixie AI y Whisper de OpenAI) |
| Formato de pesos | Core ML: `.mlmodelc` (compilado para macOS) y `.mlpackage`; incluye `tokenizer.json` y manifiestos de formas en tiempo de ejecucion |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento nuevo. Sobre el modelo base fixie-ai/ultravox-v0_5-llama-3_2-1b, el autor ha exportado dos componentes a Core ML: un `AudioEncoder.mlmodelc` que integra Whisper large-v3-turbo junto con el proyector multimodal (comprimido a w8) y un `UltravoxLlamaKVCache.mlpackage` que contiene el decodificador multimodal Llama-3.2-1B-Instruct con KV-cache con estado, también a w8. El pipeline declarado es `automatic-speech-recognition`, con etiquetas de audio-texto y traducción de voz.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que la model card solo documenta el proceso de conversión. La innovación técnica destacable es el uso de KV-cache con estado en Core ML, que evita recalcular el estado de atención en cada paso de decodificación y reduce la latencia en inferencia autorregresiva sobre Apple Silicon.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de audio de entrada.
- Traducción de voz (speech translation) y comprensión de audio en un pipeline audio-texto.
- Generación de texto condicionada por audio mediante el decodificador Llama-3.2-1B-Instruct.
- Conversaciones multi-turno con contexto de audio, gracias al KV-cache con estado.
- Ejecución local en macOS sobre Apple Silicon mediante Core ML.
- No se documenta soporte de tool calling, function calling, agentes, visión ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción en dispositivo en macOS: el `AudioEncoder.mlmodelc` procesa el audio con Whisper large-v3-turbo y el decodificador genera la transcripción sin enviar datos a la nube, adecuado para aplicaciones de privacidad estricta.
- Traducción de voz en tiempo real: el pipeline audio-texto permite transcribir y traducir en una sola pasada, que es el caso de uso declarado por TranslateBlue.
- Subtitulado local de reuniones o grabaciones: al ejecutarse en Apple Silicon con Core ML, se puede integrar en herramientas de escritorio que procesan ficheros de audio sin conexión.
- Asistencia por voz en aplicaciones de escritorio: el KV-cache con estado permite mantener el contexto de la conversación entre turnos, reduciendo el coste de recálculo.
- Prototipado de interfaces de voz en macOS: útil para desarrolladores que quieran validar flujos de voz antes de migrar a un despliegue en servidor con vLLM o TGI.
- Evaluación de cuantización w8 en Core ML: sirve como referencia para medir la pérdida de calidad de la compresión a 8 bits en un modelo multimodal pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 5,8 GB y los pesos están comprimidos a w8, por lo que se espera un consumo de memoria unificado en el rango de varios GB en Apple Silicon.
- GPU recomendadas: Apple Silicon con soporte Core ML (series M1, M2, M3 y M4); no está pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a RTX 4090 ni similares porque el formato es Core ML.
- Opciones de despliegue: Core ML en macOS (`.mlmodelc` / `.mlpackage`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-macos | Backbone Llama-3.2-1B + Whisper large-v3-turbo | No disponible | Core ML (w8) | llama3.2 + MIT | Hugging Face (3 descargas) |
| fixie-ai/ultravox-v0_5-llama-3_2-1b | Backbone Llama-3.2-1B + encoder de audio | No disponible en esta ficha | Safetensors (formato original) | MIT (Ultravox) + Llama 3.2 | Hugging Face, modelo base oficial |
| openai/whisper-large-v3-turbo | No disponible | No disponible | Safetensors / Core ML | MIT | Hugging Face, solo ASR |

El artefacto de aoiandroid es una variante de despliegue del modelo base de Fixie AI; frente a este, pierde portabilidad fuera de macOS pero gana ejecución nativa en Apple Silicon. Frente a Whisper large-v3-turbo, añade un decodificador de lenguaje que permite tareas de comprensión y traducción más allá de la transcripción pura.

## Limitaciones y advertencias

- Es una conversión de terceros con muy baja adopción (3 descargas, 0 likes); no hay garantía de mantenimiento ni de calidad de la cuantización w8.
- El formato Core ML limita el despliegue a macOS y Apple Silicon; no es utilizable en servidores Linux con GPU NVIDIA sin reconversión.
- La licencia llama3.2 impone las restricciones de la Llama 3.2 Community License Agreement y su política de uso aceptable; el uso comercial está sujeto a dichos términos.
- Los componentes tienen licencias distintas (Llama 3.2 para el decodificador, MIT para Ultravox y Whisper), lo que exige cumplir todas ellas al redistribuir.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para casos multilingües o conversaciones largas.
- Riesgo de alucinación inherente a un decodificador de 1B de parámetros, especialmente en transcripciones con ruido o audio ambiguo.
- No se han publicado benchmarks que permitan comparar la calidad tras la compresión a 8 bits frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-macos
- Modelo base: https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Whisper large-v3-turbo (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
