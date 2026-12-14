# Maxkuo/TEA-ASR-1.1-mlx-q8

## Resumen

TEA-ASR-1.1-mlx-q8 es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla TEA-ASR-1.1, adaptado del Qwen3-ASR-1.7B para mandarín de Taiwán y chino tradicional. El autor de esta conversión es Maxkuo, y el modelo base lo desarrollan los contribuyentes de TEA-ASR. Resuelve el problema de transcribir audio en mandarín taiwanés con salida en caracteres tradicionales, algo que el Qwen3-ASR original no cubre de forma nativa.

La relevancia de esta copia concreta es práctica: está empaquetada en formato MLX para ejecutarse en Apple Silicon mediante la librería mlx-qwen3-asr 0.4.4, con cuantización de 8 bits y group size 64 aplicada tanto al codificador de audio como al decodificador de texto. El repositorio ocupa 2,2 GB y el archivo de pesos ronda los 2,17 GB, lo que permite inferencia local en un Mac sin depender de GPU dedicadas.

Arquitectura, tamaño exacto de parámetros y longitud de contexto no se detallan en la información disponible; se sabe que deriva de Qwen3-ASR-1.7B, por lo que la variante original ronda los 1.700 millones de parámetros. La licencia es CC BY-SA 4.0, elegida por el conversor para cubrir la lectura estricta del share-alike del dataset ASCEND empleado en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Qwen3-ASR-1.7B (codificador de audio + decodificador de texto); detalles no disponibles |
| Parametros totales | no disponible con exactitud; el modelo base es Qwen3-ASR-1.7B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, encoder_bits 8 (Linear y Embedding de codificador y decodificador) |
| Idiomas soportados | zh (mandarín de Taiwán, salida en chino tradicional), en |
| Licencia | CC BY-SA 4.0 (copia convertida); upstream TEA-ASR MIT; pesos Qwen3-ASR Apache 2.0 |
| Formato de pesos | safetensors (MLX), con vocab.json y merges.txt |
| Libreria | mlx |
| Tamano del repo | 2,2 GB |
| Revision base fijada | bda08df76d4fd6b487b4a1dd7f0bddf8541696f8 |

## Arquitectura y entrenamiento

El modelo es una adaptación de Qwen3-ASR-1.7B, un sistema de reconocimiento automático del habla compuesto por un codificador de audio y un decodificador de texto de tipo transformer. TEA-ASR-1.1 reescribe 12.379 tokens de caracteres simplificados como chino tradicional y marca 1.161 de ellos con un carácter de uso privado al final; esa marca se elimina en el decodificador del tokenizer.json original mediante un paso Replace, pero mlx-qwen3-asr decodifica desde vocab.json y no aplica esa limpieza, por lo que el usuario debe filtrar el rango U+E000 a U+F8FF.

La conversión no modifica el modelo más allá de la cuantización y del formato del tokenizer. Los pesos se cargan con `load_model(dir, dtype=mx.float16)`, se cuantizan con `quantize_model(model, bits=8, group_size=64, encoder_bits=8)` y se guardan con `mx.save_safetensors`; `lm_head` está atado al embedding de tokens y no se almacena, el cargador lo vuelve a atar. El vocabulario y los merges se generan a partir del tokenizer.json de TEA-ASR, por lo que no deben sustituirse por los de Qwen. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card menciona el split de entrenamiento ASCEND entre los datos usados.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Salida en chino tradicional para mandarín de Taiwán, con reescritura de caracteres simplificados a tradicionales.
- Transcripción en inglés además de chino.
- Ejecución local en Apple Silicon mediante MLX y la librería mlx-qwen3-asr.
- Cuantización de 8 bits que reduce el peso en disco y memoria frente al modelo en punto flotante.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida, modo thinking ni multilingüismo más allá de zh y en.

## Casos de uso

- Transcripción de reuniones y entrevistas en mandarín taiwanés: el modelo convierte audio a texto en chino tradicional, adecuado para actas y subtítulos dirigidos a lectores de Taiwán.
- Subtitulado de vídeo y pódcast: integrado en un flujo local en Mac, genera transcripciones que luego se sincronizan con la pista de audio.
- Aplicaciones de accesibilidad en macOS: dictado en tiempo real o diferido para usuarios que hablan mandarín de Taiwán, ejecutándose en el propio equipo sin enviar audio a la nube.
- Archivado y búsqueda de material audiovisual: transcripción por lotes de grabaciones para indexar contenido y permitir búsqueda por texto.
- Prototipado de asistentes de voz: sirve como capa ASR en un pipeline local de un asistente conversacional en chino tradicional, combinado con un LLM posterior.
- Investigación en lingüística computacional: corpus de audio en mandarín taiwanés transcrito con salida tradicional para estudios de variación léxica y ortográfica.
- Evaluación de cuantización: referencia práctica para medir la pérdida de precisión de un ASR de 8 bits frente a su versión completa en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo upstream para precisión y limitaciones, pero no incluye cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de pesos ocupa unos 2,17 GB, por lo que la inferencia en 8 bits requiere del orden de 2 a 3 GB de memoria, más el sobrecoste de activaciones y del codificador de audio.
- Hardware objetivo: Apple Silicon; la conversión se generó y probó en macOS sobre un Apple M5.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversión MLX; para CUDA habría que usar los pesos originales de TEA-ASR o Qwen3-ASR.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior, aunque no se especifica un mínimo oficial.
- Despliegue: librería mlx-qwen3-asr 0.4.4 con mlx 0.32.4 y Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TEA-ASR-1.1-mlx-q8 (esta ficha) | base 1.7B, cuantizado 8 bits | no disponible | zh (Taiwán), en | CC BY-SA 4.0 | safetensors MLX |
| JacobLinCool/TEA-ASR-1.1 | base 1.7B, punto flotante | no disponible | zh (Taiwán), en | MIT (adaptación) | safetensors |
| Qwen/Qwen3-ASR-1.7B | 1.7B | no disponible | no disponible en esta ficha | Apache 2.0 | safetensors |
| moona3k/mlx-qwen3-asr-1.7b-8bit | 1.7B, 8 bits | no disponible | no disponible | Apache 2.0 (derivada) | safetensors MLX |

La diferencia principal frente a las alternativas es la adaptación al mandarín de Taiwán con salida en tradicional y el empaquetado MLX de 8 bits; el resto de datos comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El texto decodificado puede contener caracteres de uso privado (U+E000 a U+F8FF) que hay que filtrar; si no se limpian, aparecen en la salida.
- No se deben sustituir vocab.json ni merges.txt por los de Qwen, ya que el vocabulario de TEA-ASR difiere y la transcripción se corrompería.
- Solo cubre chino (mandarín de Taiwán) e inglés; otros idiomas no están soportados.
- La cuantización de 8 bits puede degradar la precisión frente al modelo en punto flotante; no hay cifras de WER publicadas para cuantificar la pérdida.
- Riesgo de alucinación y de errores en audio con ruido, acentos no taiwaneses o solapamiento de hablantes; no se detallan en la información disponible.
- Licencia CC BY-SA 4.0 en esta copia: impone atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial.
- La licencia del upstream es MIT y la de los pesos Qwen3-ASR es Apache 2.0; la cadena de licencias debe respetarse en su conjunto.
- Dependencia estricta de MLX y Apple Silicon; no es portable a CUDA sin reconvertir.
- Repositorio con muy pocas descargas y sin likes, lo que sugiere poca validación comunitaria; el autor indica que la copia está fijada por revisión para una app personal de Mac.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/TEA-ASR-1.1-mlx-q8
- Modelo base: https://huggingface.co/JacobLinCool/TEA-ASR-1.1
- Pesos originales Qwen3-ASR: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Librería mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Cuantización de referencia: https://huggingface.co/moona3k/mlx-qwen3-asr-1.7b-8bit
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
