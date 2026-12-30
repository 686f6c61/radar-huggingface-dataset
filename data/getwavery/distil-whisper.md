# getwavery/distil-whisper

## Resumen

Distil-Whisper en formato GGUF es una conversión cuantizada del modelo distil-whisper/distil-large-v3, un modelo de reconocimiento automático del habla (ASR) derivado de Whisper large-v3 y destilado por el equipo de Distil-Whisper. La versión publicada por getwavery ofrece los pesos en un único archivo Q6_K preparado para transcribe.cpp, una implementación en C++ del pipeline de Whisper.

El modelo cuenta con 756.431.888 parámetros y un repositorio de 0,6 GB, lo que lo sitúa en la categoría de modelos ASR de tamaño medio con una huella de memoria reducida respecto al Whisper large-v3 original (aproximadamente 1.550 millones de parámetros). Su propósito es la transcripción de audio a texto con un coste computacional menor, manteniendo la arquitectura encoder-decoder de Whisper.

Es relevante ahora porque la cuantización a 6 bits (Q6_K) y el formato GGUF permiten ejecutar transcripción en hardware modesto, incluidas CPU y GPU de consumo, dentro de herramientas nativas como transcribe.cpp. El autor advierte explícitamente de que los pesos no se reentrenaron tras la conversión, por lo que la transcripción puede diferir de la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (Whisper, destilado) |
| Parametros totales | 756.431.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (6 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es distil-whisper/distil-large-v3, una versión destilada de Whisper large-v3. Whisper emplea una arquitectura encoder-decoder transformer que procesa espectrogramas de audio en el encoder y genera tokens de texto en el decoder. La destilación reduce el número de capas del decoder respecto al large-v3 original, lo que rebaja el número de parámetros a 756 millones y acelera la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión a GGUF y la cuantización Q6_K fueron realizadas por getwavery sin reentrenamiento posterior, según indica la model card. El único archivo publicado es distil-large-v3-Q6_K.gguf, orientado a transcribe.cpp.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), tarea principal del pipeline automatic-speech-recognition.
- Compatibilidad con el formato GGUF y con la implementación transcribe.cpp.
- No se documentan en la información disponible capacidades de traducción, diarización, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se especifican idiomas soportados en los metadatos del repositorio.

## Casos de uso

- Transcripción local en escritorio: el archivo GGUF Q6_K puede cargarse con transcribe.cpp para convertir grabaciones en texto sin depender de servicios en la nube, gracias a su tamaño de 0,6 GB.
- Subtitulado de vídeos y pódcasts: integración en pipelines de procesado de medios que generan transcripciones para subtítulos, aprovechando la arquitectura Whisper subyacente.
- Dictado por voz en aplicaciones: ejecución en equipos de consumo con CPU o GPU modesta al estar cuantizado a 6 bits, reduciendo la huella de memoria frente al large-v3.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones para indexar contenido y habilitar búsqueda textual.
- Prototipado de investigación en ASR: punto de partida ligero para experimentos de transcripción con Whisper sin cargar los pesos completos de large-v3.
- Integración en herramientas C++ nativas: transcribe.cpp permite incrustar la transcripción en aplicaciones de escritorio o sistemas embebidos donde no se dispone de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 0,6 GB en disco; la memoria en tiempo de ejecución es del orden de 1 GB o algo superior según el tamaño del audio y el backend.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es apto para GPU de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, dado el tamaño de 756 millones de parámetros en Q6_K.
- Opciones de despliegue: transcribe.cpp (mencionado explícitamente), y cualquier runtime compatible con GGUF para Whisper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/distil-whisper (Q6_K) | 756.431.888 | No disponible | GGUF | MIT | Hugging Face |
| distil-whisper/distil-large-v3 | No disponible en la informacion | No disponible | Safetensors (original) | MIT | Hugging Face |
| openai/whisper-large-v3 | No disponible en la informacion | No disponible | Safetensors | MIT | Hugging Face |

## Limitaciones y advertencias

- La model card advierte de que los pesos se convirtieron y cuantizaron sin reentrenamiento, por lo que la transcripción puede diferir de la del modelo original.
- La cuantización a 6 bits puede introducir degradación en la precisión de la transcripción frente a los pesos en coma flotante.
- No se especifican idiomas soportados en los metadatos; no se puede confirmar el alcance multilingüe.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio ambiguos o con ruido.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base distil-whisper/distil-large-v3.
- El repositorio tiene 333 descargas y 0 likes; es una conversión de terceros, no una publicación oficial del equipo de Distil-Whisper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/distil-whisper
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia MIT: https://opensource.org/license/mit
