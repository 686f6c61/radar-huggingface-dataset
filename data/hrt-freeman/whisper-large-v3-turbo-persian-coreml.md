# Hrt-freeman/whisper-large-v3-turbo-persian-coreml

## Resumen

Whisper large-v3 turbo Persian Core ML es una conversión del modelo de reconocimiento automático del habla (ASR) `givia/whisper-large-v3-turbo-persian` al formato Core ML de Apple, empaquetada para su uso con la librería WhisperKit. El objetivo es permitir la transcripción de audio en persa (farsi) directamente en un iPhone, sin depender de servidores externos ni de conexión a internet. La conversión la firma el usuario Hrt-freeman, mientras que el entrenamiento del modelo original en persa corresponde al autor de `givia/whisper-large-v3-turbo-persian`.

El modelo parte de la arquitectura Whisper large-v3 turbo de OpenAI, un transformer encoder-decoder especializado en ASR, y hereda su ventana de contexto de audio de 30 segundos por segmento, con capacidad de procesar audio más largo mediante fragmentación. La conversión no reentrena pesos: únicamente transforma el grafo y aplica compresión por cuantización de paleta (palettization) de precisión mixta, con aproximadamente 6,0 bits en el encoder de audio y 6,6 bits en el decoder de texto, reduciendo el tamaño a unos 680 MB frente a los 1,5 GB de la variante fp16.

Su relevancia es práctica: cubre un nicho concreto (ASR en persa sobre hardware Apple) y ofrece dos variantes de peso para sortear problemas de carga en la GPU de algunos iPhone. No obstante, es un artefacto de despliegue, no un modelo nuevo, y su validación pública es mínima (40 descargas, sin benchmarks formales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo), convertido a Core ML |
| Parametros totales | no disponible (el modelo base Whisper large-v3 turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (heredado de Whisper); audio largo por fragmentacion |
| Tipos de cuantizacion | Palettization de precision mixta: ~6,0 bits (audio encoder) y ~6,6 bits (text decoder); variante fp16 sin comprimir |
| Idiomas soportados | Persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (`MelSpectrogram.mlmodelc`, `AudioEncoder.mlmodelc`, `TextDecoder.mlmodelc`) + `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 turbo: un transformer encoder-decoder con un encoder que procesa espectrogramas mel y un decoder autorregresivo que genera tokens de texto. El modelo original fue afinado para persa por el autor de `givia/whisper-large-v3-turbo-persian`; esta conversión no modifica los pesos ni realiza entrenamiento adicional, sino que reescribe el grafo en el formato Core ML de WhisperKit mediante las herramientas `whisperkittools` de Argmax y aplica compresión por palettization.

La innovación técnica aquí es de despliegue, no de modelado: la compresión de precisión mixta reduce el peso a ~680 MB manteniendo el encoder a ~6,0 bits y el decoder a ~6,6 bits, lo que hace viable la inferencia en un iPhone. El repositorio incluye además una variante `fp16/` sin comprimir (~1,5 GB) pensada para dispositivos donde la versión palettizada no carga o lo hace con lentitud. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa/farsi, con salida de texto transcrito.
- Ejecución local en iPhone mediante WhisperKit, sin necesidad de servidor.
- Procesamiento de audio por ventanas de 30 segundos, con posibilidad de transcribir grabaciones más largas mediante fragmentación.
- Dos variantes de peso (6 bits y fp16) para adaptarse a distintas capacidades y problemas de carga en la GPU del dispositivo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de ASR ni modo thinking.
- Capacidad multilingüe limitada al persa según la model card.

## Casos de uso

- Transcripción de notas de voz en persa en el propio iPhone: el modelo convierte grabaciones de hasta 30 segundos por segmento en texto sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeos o pódcasts en persa: se fragmenta el audio en ventanas de 30 segundos y se transcribe cada una, generando subtítulos en local.
- Aplicaciones de accesibilidad para hablantes de persa: dictado por voz integrado en apps iOS que necesiten entrada de texto sin conexión.
- Asistentes de voz offline: transcripción de comandos o consultas en persa dentro de una app, usando el modelo como primer paso del pipeline de comprensión.
- Documentación clínica o de campo: transcripción de entrevistas o notas dictadas en persa en dispositivos móviles, con los datos permaneciendo en el terminal.
- Prototipado rápido en iOS: desarrolladores que quieran validar una experiencia de ASR en persa con WhisperKit sin montar infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente una comprobación cualitativa sobre tres grabaciones limpias en persa, en las que el texto reproducido coincidió casi palabra por palabra con la referencia (con una confusión de «رو» por «را» en una frase), y advierte explícitamente que no se trata de un benchmark.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en iPhone (memoria unificada). El tamaño en disco es de ~680 MB (6 bits) o ~1,5 GB (fp16).
- GPU recomendadas: hardware Apple con GPU/Neural Engine compatible con Core ML; la model card indica que en algunos iPhone la GPU (`cpuAndGPU`) carga mucho más rápido que el Neural Engine.
- ¿Cabe en consumer GPU? El objetivo es móvil; no se documenta despliegue en GPU de escritorio.
- Opciones de despliegue: WhisperKit (librería `whisperkit`), con los ficheros `.mlmodelc` y los tokenizers del modelo original. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Whisper large-v3 turbo Persian Core ML) | no disponible | 30 s por ventana | fa | CC-BY-4.0 | Core ML |
| givia/whisper-large-v3-turbo-persian (base) | no disponible | 30 s por ventana | fa | CC-BY-4.0 | safetensors (presumible, no confirmado) |
| Whisper large-v3 turbo original (OpenAI) | no disponible en la informacion | 30 s por ventana | multilingue | licencia OpenAI (no confirmada aqui) | varios |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de despliegue, no un modelo nuevo: hereda los sesgos y errores del modelo base persa.
- Riesgo de alucinación y de transcripciones incorrectas, especialmente en audio con ruido, acentos o solapamientos; la única validación reportada son tres grabaciones limpias.
- La variante de 6 bits puede cargar muy lentamente o no cargar en la GPU de algunos iPhone; se recomienda probar `fp16/` en esos casos.
- El soporte lingüístico se limita al persa; no se garantiza calidad en otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse las condiciones de la licencia y la atribución al autor del modelo original.
- Sin benchmarks públicos ni métricas de latencia/throughput; conviene validar en el dispositivo objetivo antes de producción.
- El repositorio tiene muy poca tracción (40 descargas, 0 likes), lo que reduce la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hrt-freeman/whisper-large-v3-turbo-persian-coreml
- Variante fp16: https://huggingface.co/Hrt-freeman/whisper-large-v3-turbo-persian-coreml/tree/main/fp16
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- whisperkittools (Argmax): https://github.com/argmaxinc/whisperkittools
