# GivAlz/cohere-transcribe-2.0-cohere-metal-q8q4

## Resumen

`GivAlz/cohere-transcribe-2.0-cohere-metal-q8q4` es una conversión no oficial de Cohere Transcribe 2.0, el modelo de reconocimiento automático del habla (ASR) de Cohere, empaquetada específicamente para el motor cohere-metal, una implementación orientada a Apple Silicon. No es un modelo nuevo ni un fine-tuning: es una cuantización mixta (encoder en 8 bits, decoder en 4 bits) del modelo original, pensada para ejecutarse localmente en Macs con chip de Apple.

La relevancia de esta ficha radica en que permite desplegar ASR multilingüe con marcas de tiempo a nivel de palabra sin depender de la nube ni de GPUs dedicadas. El repositorio ocupa 2,2 GB, lo que refleja la reducción de peso respecto al modelo base en precisión completa. Al ser una conversión de terceros, no cuenta con respaldo de Cohere y su uso está restringido al motor cohere-metal: no es un checkpoint genérico para transformers, vLLM ni llama.cpp.

Los detalles sobre arquitectura, datos de entrenamiento y benchmarks deben consultarse en la model card del modelo original `CohereLabs/cohere-transcribe-2.0`, ya que esta conversión no los reproduce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder del modelo base Cohere Transcribe 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta: encoder 8 bits, decoder 4 bits (q8q4) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de cohere-metal (no safetensors ni GGUF); repo de 2,2 GB con SHA256SUMS |
| Pipeline | automatic-speech-recognition |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |
| Motor compatible | cohere-metal (exclusivamente) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. La model card de esta conversión indica únicamente que se trata de un modelo de reconocimiento de voz con soporte de marcas de tiempo a nivel de palabra, y que la conversión se realizó con `tools/export.py` del repositorio cohere-metal, aplicando un parche para reducir el consumo de memoria. La cuantización asigna 8 bits al encoder y 4 bits al decoder, lo que sugiere una topología encoder-decoder típica en ASR, aunque no se confirma explícitamente.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada. Para cualquier dato de entrenamiento debe consultarse la model card del modelo original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra (word timestamps), útil para subtitulado y alineación.
- Ejecución local en Apple Silicon mediante el motor cohere-metal.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia tarea de transcripción.
- No se documenta modo de pensamiento (thinking mode) ni capacidades multimodales adicionales.

## Casos de uso

- Transcripción local de reuniones en Mac: el modelo permite convertir grabaciones (por ejemplo, ficheros `.m4a`) a texto sin enviar audio a servicios externos, usando el comando `cohere-metal transcribe recording.m4a`, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado y generación de archivos SRT: las marcas de tiempo a nivel de palabra facilitan la creación de subtítulos alineados temporalmente, un caso típico en edición de vídeo y accesibilidad.
- Actas y notas de voz en movilidad: al ejecutarse en Apple Silicon sin GPU dedicada, encaja en flujos de trabajo de portátiles para transcribir notas de voz o entrevistas sobre la marcha.
- Búsqueda y archivado de audio: la transcripción con timestamps permite indexar grabaciones y localizar fragmentos concretos por palabra o frase en archivos de audio largos.
- Investigación lingüística multilingüe: con 14 idiomas soportados, es útil para corpus de habla en árabe, griego, coreano o vietnamita, idiomas menos cubiertos por otros motores locales.
- Prototipado de asistentes de voz en local: sirve como componente ASR en pipelines de voz experimentales que corren íntegramente en un Mac, siempre que el resto del pipeline no requiera el checkpoint en otro formato.
- Evaluación comparativa de cuantización: al ser una conversión q8q4, permite medir la pérdida de precisión frente al modelo original en tareas de transcripción y timestamps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo original para datos de precisión, idiomas y limitaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 2,2 GB en disco, por lo que el consumo de memoria unificada debería ser del orden de unos pocos GB, aunque no se confirma.
- GPU recomendadas: exclusivamente Apple Silicon (Macs con chip M). No hay soporte documentado para GPUs NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en consumer GPU: sí, en el sentido de que está pensado para Apple Silicon con memoria unificada; no aplica a GPUs de consumo convencionales porque el motor no las soporta.
- Opciones de despliegue: únicamente el motor cohere-metal (compilación desde el repositorio con `.build/release/cohere-metal`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GivAlz/cohere-transcribe-2.0-cohere-metal-q8q4 | no disponible | no disponible | no disponible | Apache 2.0 | Solo motor cohere-metal en Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, formato estándar |
| Whisper (OpenAI) | no disponible | no disponible | no disponible en esta ficha | MIT (variantes) | Amplia, múltiples motores (llama.cpp, faster-whisper) |

La comparación es limitada porque la información proporcionada no incluye datos de parámetros, contexto ni benchmarks de ninguno de los modelos. La diferencia clave de esta conversión frente al original es el formato y el motor de ejecución: pierde portabilidad a cambio de ejecución local en Apple Silicon.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Cohere y no cuenta con su respaldo ni mantenimiento garantizado.
- Restricción de motor: solo funciona con cohere-metal; no es utilizable con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Cuantización agresiva en el decoder (4 bits): puede degradar la precisión de la transcripción y de las marcas de tiempo respecto al modelo original; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación en ASR: como cualquier modelo de transcripción, puede generar texto plausible en segmentos con ruido, silencios o audio de baja calidad.
- Idiomas: soporta 14 idiomas; no se documenta cobertura fuera de esa lista.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión de terceros conviene verificar los términos del modelo base y del motor cohere-metal.
- Sesgos: no se documentan sesgos conocidos en la información disponible; deben consultarse en la model card del modelo original.
- Dependencia de compilación: requiere descargar el repositorio de cohere-metal y compilarlo, además de verificar la integridad con `shasum -a 256 -c SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/GivAlz/cohere-transcribe-2.0-cohere-metal-q8q4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Script de exportación: https://github.com/BradleyFarquharson/cohere-metal/blob/main/tools/export.py
- Revisión del motor usada: https://github.com/BradleyFarquharson/cohere-metal/tree/6a63cfa0d53b4153ec0430e861e3fc058f007e48
- Revisión del modelo original usada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
