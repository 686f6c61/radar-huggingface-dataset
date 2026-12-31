# eole-nlp/wav2vec2-base-960h-eole

## Resumen

`eole-nlp/wav2vec2-base-960h-eole` es una conversión de formato del modelo de reconocimiento automático del habla `facebook/wav2vec2-base-960h` de Facebook AI para el toolkit EOLE. El modelo original tiene 94 millones de parámetros, está entrenado en inglés y resuelve la transcripción de audio en inglés y la alineación forzada de transcripciones mediante la cabeza CTC. EOLE preserva los pesos originales en FP32, incluida la cabeza CTC, sin reentrenamiento, fine-tuning ni cuantización durante la conversión.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión de formato, no de un modelo nuevo. Su utilidad es permitir inferencia de Wav2Vec2 sin dependencias de Transformers ni TorchAudio, y habilitar el uso del modelo como alineador de palabras para transcripciones generadas por otros modelos, como Whisper. El repositorio ocupa 0,4 GB y se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2: extractor convolucional de características y 12 capas Transformer con 768 unidades ocultas (arquitectura EOLE `wav2vec2`) |
| Parametros totales | 94 M |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz mono; la model card no especifica ventana máxima) |
| Tipos de cuantizacion | El checkpoint se distribuye en FP32; no se documenta cuantizacion propia del autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.00.safetensors` en FP32, mas `config.json`, `vocab.json` y `vocab.txt` (formato EOLE) |

## Arquitectura y entrenamiento

Wav2Vec2 combina un extractor de características convolucional con 12 capas de Transformer de 768 unidades ocultas y una cabeza CTC de 32 etiquetas, incluida la etiqueta blank. La entrada es audio decodificado a 16 kHz mono y la salida son transcripciones en inglés en mayúsculas, con marcas temporales opcionales de segmentos y palabras sobre una rejilla de 20 ms.

El modelo original (Facebook AI) se preentrenó y fine-tuneó sobre 960 horas de LibriSpeech en inglés. En esta conversión no hubo entrenamiento adicional: el conversor verificó que los 212 tensores convertidos coincidían con los valores de origen. La paridad se comprobó frente al modelo original en Hugging Face Transformers sobre 64 grabaciones de FLEURS en inglés, con decodificación greedy en CPU y FP32: 30.464 de 30.464 etiquetas CTC top coincidentes por fotograma, 64 de 64 transcripciones idénticas tras normalizar espacios y una diferencia máxima absoluta de logits de 0,00515.

## Capacidades

- Transcripción de audio en inglés mediante decodificación greedy CTC, sin modelo de lenguaje externo.
- Generación de marcas temporales de segmentos y palabras en formato JSONL (`text`, `segments`, `words`, `meta`).
- Alineación forzada de una transcripción en inglés ya existente sobre audio, mediante `align_audio`, con estimación de tiempos por palabra en una rejilla de 20 ms.
- Uso como alineador externo para refinar las marcas temporales de palabras de Whisper manteniendo el texto y los segmentos de Whisper.
- Extracción de características contextuales del habla mediante la receta Wav2Vec2 de EOLE.
- Inferencia sin Transformers ni TorchAudio (requiere `eole[audio]` y FFmpeg); soporte de ejecución en CPU y CUDA (`--gpu_ranks 0`).

## Casos de uso

- Subtitulado de audio en inglés: generar subtítulos con marcas temporales por palabra en JSONL para un reproductor o editor de vídeo, aprovechando la salida `--timestamps both` y la rejilla de 20 ms.
- Sincronización de transcripciones revisadas: si un humano corrige un texto en inglés, `align_audio` recalcula los tiempos por palabra sobre el audio original sin volver a transcribir.
- Mejora de marcas temporales de Whisper: usar el checkpoint como alineador (`--alignment`) para obtener tiempos de palabra más precisos que los de Whisper, conservando su texto y segmentos.
- Análisis de llamadas o entrevistas en inglés: anotar audios con texto y tiempos por palabra para posterior indexación y búsqueda por fragmentos concretos.
- Generación de datos etiquetados para entrenamiento en ASR: alinear transcripciones existentes con audio para producir pares texto-tiempo que sirvan de supervisión.
- Pipelines de transcripción sin dependencias de PyTorch en entornos de despliegue ligeros: EOLE permite ejecutar la inferencia con FFmpeg y `eole[audio]`, lo que reduce la superficie de dependencias en contenedores.
- Evaluación reproducible de sistemas ASR: el FP32 y la decodificación greedy, documentados y verificados con paridad frente a Transformers, facilitan comparaciones deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una prueba de paridad frente al modelo original:

| Comparacion | Resultado |
|---|---:|
| Etiquetas CTC top coincidentes por fotograma | 30.464/30.464 |
| Transcripciones idénticas tras normalizar espacios | 64/64 |
| Diferencia absoluta máxima de logits | 0,00515 |

Prueba realizada sobre 64 grabaciones en inglés de FLEURS (610,56 s en total), con decodificación greedy en CPU y computación FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-1 GB en FP32 para 94 M de parámetros; no se publican cifras medidas por el autor.
- GPU recomendadas: no se especifica un perfil concreto; al tratarse de un modelo pequeño, cualquier GPU con soporte CUDA es suficiente, desde una RTX 4090 hasta A100 o H100. También funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con CUDA; el autor no indica una lista concreta.
- Opciones de despliegue: `eole predict` (interfaz CLI) y `InferenceEnginePY` (API Python) de EOLE 0.7.5 o posterior, con `eole[audio]` y FFmpeg. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles. La única referencia es que la comparación de paridad procesó 610,56 s de audio en CPU, FP32 y una grabación cada vez, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| eole-nlp/wav2vec2-base-960h-eole | 94 M | No disponible | Apache 2.0 | Safetensors (EOLE, FP32) | Conversion de formato para EOLE; inferencia con `eole` |
| facebook/wav2vec2-base-960h | 94 M | No disponible | Apache 2.0 | Safetensors (Transformers) | Modelo original; requiere Transformers |
| Wav2Vec2-Base (variantes de Hugging Face) | 95 M en el caso base | No disponible | Apache 2.0 (las variantes base) | Safetensors | Disponibles para otros idiomas y datasets; no se detalla en la informacion disponible |
| Whisper (small, base) | 244 M / 74 M | No publica ventana en tokens de texto; 30 s por segmento de audio | MIT | Safetensors (Transformers) | Modelo generativo de ASR multilingue; no es un modelo comparable de paridad directa |

Los modelos comparables no son necesariamente equivalentes en tarea (Wav2Vec2 CTC frente a Whisper generativo) y los datos de contexto de Wav2Vec2 no se publican en la model card.

## Limitaciones y advertencias

- Solo ingles: `--language en` etiqueta la salida, no activa traduccion ni deteccion de idioma. No se soportan otros idiomas.
- Decodificacion greedy sin modelo de lenguaje externo, lo que limita la correccion de errores frente a sistemas con LM.
- El vocabulario no contiene digitos: es necesario deletrear los numeros al alinear una transcripcion.
- `align_audio` no verifica que la transcripcion coincida con el audio; las palabras no alineables se reportan en `unaligned_words` con indices basados en cero.
- Los tiempos de palabra cubren las emisiones CTC y pueden ser mas cortos que los sonidos hablados.
- Usar FP32 para reproducibilidad: precisiones menores pueden cambiar la transcripcion, ya que no hay garantia de paridad.
- La licencia Apache 2.0 se conserva de Facebook AI; se permite uso comercial con las obligaciones estandar de atribucion y aviso de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del artefacto.
- La informacion sobre sesgos y riesgo de alucinacion no esta documentada en la model card; al ser un modelo CTC discriminativo, no genera texto libre como un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eole-nlp/wav2vec2-base-960h-eole
- Modelo base: https://huggingface.co/facebook/wav2vec2-base-960h
- EOLE (GitHub): https://github.com/eole-nlp/eole
- Receta Wav2Vec2 de EOLE: https://github.com/eole-nlp/eole/tree/main/recipes/wav2vec2
- Articulo Wav2Vec2 (arXiv:2006.11477): https://arxiv.org/abs/2006.11477
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Revision original del checkpoint: https://huggingface.co/facebook/wav2vec2-base-960h/tree/22aad52d435eb6dbaf354bdad9b0da84ce7d6156
