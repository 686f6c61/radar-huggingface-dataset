# loom-ai-org/gigaam-v3-rnnt-loom

## Resumen

GigaAM-v3 RNNT Loom es una exportación del modelo de reconocimiento automático del habla (ASR) GigaAM-v3 de Sber (publicado originalmente en el repositorio `ai-sage/GigaAM-v3`), empaquetado en formato GGUF para el runtime loom.cpp por el proyecto loom-ai-org. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son idénticos a los del modelo base y lo que cambia es el contenedor, que incluye topologías de grafo, tokenizador y script de inferencia autodescriptivos.

El modelo resuelve transcripción de voz a texto en ruso e inglés con una arquitectura Conformer con decodificador RNNT (transducer recurrente), y cuenta con aproximadamente 223 millones de parámetros (222.998.856 según los safetensors). Es relevante para quienes ya trabajan con el ecosistema loom.cpp y necesitan un ASR ligero, ejecutable sin dependencias de PyTorch, con soporte de streaming mediante VAD externo (Silero VAD).

La ficha se basa únicamente en la model card del repositorio y en los metadatos de Hugging Face; no se dispone de información publicada sobre datos de entrenamiento, benchmarks ni detalles internos del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador RNNT (transducer) |
| Parámetros totales | 222.998.856 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye un único GGUF; no se detallan variantes) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`gigaam-v3-rnnt.gguf`), exportado con loom-exporter |
| Biblioteca de inferencia | loom-py-rt (PyPI), runtime loom.cpp |
| Entrada de audio | mono, float, 16 kHz |
| Timestamps | no emite tokens de timestamp; `result.timestamped` es False |
| Tamaño del repositorio | 7,1 GB |

## Arquitectura y entrenamiento

El modelo base es GigaAM-v3 de Sber, un sistema ASR basado en Conformer (bloques de autoatención y convolución) con decodificador RNNT, que combina un encoder acústico con un predictor y una capa de unión para decodificar secuencias de tokens de forma alineada. La exportación a loom.cpp preserva los pesos sin modificarlos y añade al GGUF la topología del grafo, el tokenizador y un driver de inferencia documentado en el propio fichero.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base más allá de la propia arquitectura Conformer-RNNT. El modelo decodifica en el idioma para el que fue entrenado y no acepta un argumento `language=`; si se pasa, se ignora con una advertencia.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en ruso e inglés.
- Decodificación RNNT con alineamiento implícito, sin emisión de tokens de timestamp; los segmentos devueltos cubren el clip completo.
- Streaming en vivo mediante segmentación por líneas de habla con Silero VAD, reejecutando la pasada completa sobre cada línea afectada por un push.
- Entrada de audio mono a 16 kHz en formato lista de floats.
- API de alto nivel `model.speech2text.infer(audio, timestamps=True)` y acceso al driver subyacente mediante `model.infer(...)`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta visión, audio de salida ni modo thinking.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el modelo convierte audio mono a 16 kHz en texto con una sola pasada, adecuado para pipelines batch donde no se requiere diarización ni timestamps por palabra.
- Subtitulado automático de vídeo en ruso e inglés: al no emitir timestamps, se usaría junto con un VAD o un alineador externo para segmentar y sincronizar los subtítulos.
- Atención al cliente con transcripción en tiempo real: el modo streaming con Silero VAD permite procesar audio por segundo y emitir líneas parciales y finales, útil para agentes que muestran la transcripción mientras el cliente habla.
- Búsqueda y archivado de contenido hablado: transcripción de grabaciones para indexación en motores de búsqueda o sistemas de gestión documental, aprovechando el tamaño reducido del modelo (223 M de parámetros) para procesar grandes volúmenes.
- Integración en aplicaciones de escritorio o embebidas: al ejecutarse sobre loom.cpp con un único GGUF, puede desplegarse sin PyTorch ni CUDA obligatorios, lo que facilita su inclusión en herramientas locales.
- Preprocesado para pipelines de NLP: transcripción de audio como paso previo a resumen, traducción o análisis de sentimiento en entornos bilingües ruso-inglés.
- Evaluación y prototipado de ASR en el ecosistema loom: sirve como referencia para comparar el rendimiento del runtime loom.cpp frente a implementaciones PyTorch del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 223 M de parámetros, el peso en FP32 ronda los 0,9 GB y en FP16 unos 0,45 GB, aunque el repositorio ocupa 7,1 GB por incluir artefactos adicionales del export.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2 GB de VRAM libre debería poder alojar el modelo.
- GPU de consumo: previsiblemente cabe en GTX 1060, RTX 2060, RTX 3060 y superiores, aunque no hay confirmación oficial.
- Opciones de despliegue: loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el runtime loom.cpp; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaAM-v3 RNNT Loom (este) | 223 M | ru, en | no disponible | MIT | GGUF (loom.cpp) | Hugging Face |
| GigaAM-v3 (ai-sage, base) | no disponible | ru, en | no disponible | MIT | safetensors/PyTorch | Hugging Face |
| Whisper (OpenAI) | 39 M – 1,55 B según variante | multilingüe | 30 s por ventana | MIT | múltiples | Hugging Face, OpenAI |
| Vosk | 40 M – 1,5 B según modelo | multilingüe | no aplica (streaming) | Apache 2.0 | Kaldi | GitHub, PyPI |

La comparación con Whisper y Vosk es orientativa: no se dispone de datos de benchmarks que permitan contrastar precisión o velocidad con este modelo.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no es multilingüe general.
- No emite timestamps: `result.timestamped` es False y los segmentos devueltos son un único intervalo que cubre todo el clip.
- El argumento `language=` se ignora con una advertencia; el modelo decodifica en el idioma para el que fue entrenado.
- El streaming no es nativo: se implementa segmentando con Silero VAD y reejecutando la pasada completa sobre cada línea, lo que puede introducir latencia adicional.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- Licencia MIT, que permite uso comercial, aunque conviene verificar las condiciones del modelo base `ai-sage/GigaAM-v3` por si hubiera restricciones adicionales no reflejadas en esta exportación.
- El repositorio ocupa 7,1 GB, muy por encima del tamaño esperado del modelo, lo que puede afectar al almacenamiento y a la descarga.
- Depende del runtime loom.cpp y de la biblioteca loom-py-rt; no es compatible con ecosistemas estándar como transformers o faster-whisper.

## Enlaces

- [Hugging Face: loom-ai-org/gigaam-v3-rnnt-loom](https://huggingface.co/loom-ai-org/gigaam-v3-rnnt-loom)
- [Modelo base: ai-sage/GigaAM-v3](https://huggingface.co/ai-sage/GigaAM-v3)
- [Repositorio loom.cpp](https://github.com/loom-ai-org/loom.cpp)
- [Repositorio loom-exporter](https://github.com/loom-ai-org/loom-exporter)
- [Repositorio loom-py](https://github.com/loom-ai-org/loom-py)
- [Silero VAD para loom](https://huggingface.co/loom-ai-org/silero-vad-loom)
