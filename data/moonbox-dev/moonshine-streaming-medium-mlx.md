# moonbox-dev/moonshine-streaming-medium-MLX

## Resumen

Moonshine v2 Streaming Medium MLX es una conversión al framework MLX del modelo de reconocimiento automático del habla Moonshine v2 Streaming Medium, desarrollado originalmente por Moonshine AI y portado por moonbox-dev para su ejecución nativa en Apple Silicon. El modelo realiza transcripción de voz en inglés con puntuación y mayúsculas, y su rasgo distintivo es un encoder de ventana deslizante que solo mira 240 ms hacia delante, lo que permite transcribir mientras la persona habla con una latencia muy baja.

El modelo original cuenta con 245 millones de parámetros y está pensado para aplicaciones de ASR en tiempo real en dispositivos con recursos limitados. Esta versión MLX ofrece cuatro precisiones (bf16, fp16, 8bit, 6bit y 4bit) empaquetadas como carpetas independientes, cada una con su propio runtime de un solo archivo (`mlx_model.py`), ya que mlx-audio todavía no da soporte a esta arquitectura.

La relevancia actual radica en que permite ejecutar un modelo de streaming ASR de calidad casi idéntica al original en Macs con Apple Silicon, con pesos que van desde 201,6 MB en 4bit hasta 531,8 MB en bf16/fp16, y con una degradación de WER mínima en las cuantizaciones más agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de ventana deslizante (streaming ASR), basada en transformer |
| Parametros totales | 245 M (según la model card del port) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de anticipación de 240 ms en el encoder) |
| Tipos de cuantizacion | bf16, fp16, 8bit, 6bit, 4bit |
| Idiomas soportados | Inglés (english en los tags) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con runtime Python propio (`mlx_model.py`) |

## Arquitectura y entrenamiento

El modelo original Moonshine v2 Streaming Medium emplea un encoder de ventana deslizante que procesa el audio con una anticipación de solo 240 ms, lo que habilita la transcripción incremental mientras el hablante continúa hablando. Está diseñado específicamente para inglés y produce salidas con puntuación y mayúsculas. El tamaño de 245 M de parámetros lo sitúa en la gama media de los modelos ASR, con un equilibrio entre calidad y coste computacional.

Esta versión MLX es una conversión de precisión del modelo original de PyTorch, no un reentrenamiento. El autor del port verificó cada build contra el modelo original sobre las mismas entradas: bf16, fp16 y 8bit producen transcripciones idénticas al original con un WER del 1,15 %; 6bit mantiene el mismo WER y ninguna palabra se lee de forma distinta (solo 2 de 24 transcripciones difieren en puntuación o mayúsculas); 4bit sube el WER al 1,92 %, con un 0,8 % de palabras leídas de forma distinta (4 palabras) y 18 de 24 transcripciones idénticas. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens de audio ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés con puntuación y mayúsculas.
- Transcripción en streaming con latencia de anticipación de 240 ms, apta para dictado en vivo.
- Ejecución nativa en Apple Silicon mediante MLX, con runtime de un solo archivo por carpeta de precisión.
- Cuantizaciones ligeras (4bit y 6bit) que mantienen una calidad de transcripción prácticamente idéntica al modelo original.
- No se ha documentado soporte de tool calling, agentes, visión, audio de entrada más allá del propio ASR ni capacidades multilingües adicionales.

## Casos de uso

- Dictado en vivo en aplicaciones de Mac: el modelo transcribe mientras el usuario habla gracias a su ventana de anticipación de 240 ms, integrándose en editores de texto o notas mediante el runtime MLX incluido.
- Subtitulado en tiempo real de reuniones y videollamadas: la baja latencia permite generar subtítulos en inglés con puntuación y mayúsculas durante la conversación.
- Transcripción de notas de voz en local: con pesos de 201,6 MB en 4bit, cabe en cualquier Mac con Apple Silicon y procesa archivos de audio sin conexión a la nube.
- Asistentes de voz para macOS: el modelo puede alimentar pipelines de comandos por voz donde la respuesta debe llegar antes de que el usuario termine la frase.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en aplicaciones de escritorio, ejecutándose íntegramente en el dispositivo.
- Prototipado e investigación en ASR: las cinco precisiones permiten medir el impacto de la cuantización en el WER (1,15 % en 8bit frente a 1,92 % en 4bit) sobre un mismo conjunto de 24 transcripciones de referencia.
- Procesamiento por lotes de audio en Mac: uso del build bf16 o fp16 para transcripciones de máxima fidelidad, con pesos de 531,8 MB.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las verificaciones de WER del port frente al modelo original de PyTorch:

| Precision | Tamano de pesos | WER | Coincidencia con el original |
|---|---|---|---|
| bf16 | 531,8 MB | 1,15 % | Transcripciones idénticas |
| fp16 | 531,8 MB | 1,15 % | Transcripciones idénticas |
| 8bit | 316,5 MB | 1,15 % | Transcripciones idénticas |
| 6bit | 259,1 MB | 1,15 % | Sin palabras distintas; 2 de 24 transcripciones difieren en puntuación o mayúsculas |
| 4bit | 201,6 MB | 1,92 % | 0,8 % de palabras distintas (4 palabras); 18 de 24 transcripciones idénticas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de ASR como LibriSpeech) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser pesos de 201,6 MB (4bit) a 531,8 MB (bf16/fp16), el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon; el consumo total dependerá del runtime y del búfer de audio.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante) con MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; para otras plataformas habría que usar el modelo original de PyTorch.
- Opciones de despliegue: MLX con el runtime `mlx_model.py` incluido en cada carpeta (requiere mlx, numpy y soundfile para leer archivos); mlx-audio no da soporte a este modelo todavía. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput en la información disponible; la arquitectura de streaming con anticipación de 240 ms está diseñada para baja latencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine v2 Streaming Medium MLX (este) | 245 M | Ventana de anticipación de 240 ms | Inglés | MIT | MLX en Hugging Face |
| Moonshine v2 Streaming Medium (original) | 245 M | Ventana de anticipación de 240 ms | Inglés | MIT | PyTorch en Hugging Face |
| Whisper (variantes pequeñas) | No disponible en la información | No disponible | Multilingüe | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- El WER de referencia (1,15 %) se midió sobre un conjunto de solo 24 transcripciones, por lo que la verificación estadística es limitada.
- La cuantización 4bit degrada el WER al 1,92 % y cambia un 0,8 % de las palabras; para producción con requisitos estrictos de fidelidad conviene usar 8bit o superior.
- Riesgo de alucinación y errores en audio con ruido, acentos no ingleses o solapamiento de hablantes: no se documenta ningún análisis al respecto.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de redistribuir.
- El runtime `mlx_model.py` es propio del port y no está integrado en mlx-audio, lo que implica mantenimiento manual y ausencia de soporte de la comunidad.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en dominios especializados (médico, legal, técnico).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/moonbox-dev/moonshine-streaming-medium-MLX)
- [Modelo base original](https://huggingface.co/moonshine-ai/moonshine-streaming-medium)
- [MLX (repositorio oficial)](https://github.com/ml-explore/mlx)
