# alphaedge-ai/whisper-small-guj-32768

## Resumen
`whisper-small-guj-32768` es una variante podada (*trimmed*) de `openai/whisper-small`, desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en guyaratí. La poda se ha realizado mediante reducción del vocabulario: se eliminan los tokens poco frecuentes en guyaratí y se fija el vocabulario en 32.768 tokens, frente a los 51.865 del modelo original. El resultado es un modelo un 6,07 % más pequeno en parámetros (227.068.416 frente a 241.734.912) y con menor huella de memoria, manteniendo la arquitectura y el comportamiento esperado del Whisper original.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper-small (aproximadamente 244 M de parámetros en el original) y la licencia Apache 2.0. Su relevancia radica en que permite desplegar ASR en guyaratí con menos memoria y un vocabulario más compacto, lo que reduce el coste de inferencia en entornos con recursos limitados. La contrapartida es que el vocabulario recortado degrada el rendimiento en idiomas distintos del guyaratí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | guyaratí (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con atención multi-cabeza, entrenado originalmente por OpenAI sobre datos de audio supervisados a gran escala (paper arXiv:2212.04356). La modificación introducida por alphaedge-ai no consiste en un reentrenamiento completo, sino en una poda del vocabulario (*trimming*): se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en guyaratí y se eliminaron los tokens no utilizados, reduciendo el vocabulario de 51.865 a 32.768 tokens (una reducción del 36,82 %).

Esta reducción afecta principalmente a la matriz de embeddings y a la capa de salida del decoder, lo que explica la disminución del 6,07 % en parámetros totales. No se especifica en la información disponible si hubo un ajuste fino posterior ni qué datos de audio se emplearon para validar el modelo podado.

## Capacidades
- Reconocimiento automático del habla (ASR) en guyaratí, con transcripción de audio a texto.
- Procesamiento de audio a 16 kHz, tal como requiere la arquitectura Whisper.
- Generación de transcripciones mediante el pipeline `automatic-speech-recognition` de transformers.
- Soporte de la tarea de transcripción (`task: transcribe`) y, por herencia de Whisper, potencialmente traducción, aunque no se documenta en la información disponible.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR estándar.

## Casos de uso
- Transcripción de reuniones y entrevistas en guyaratí: el modelo puede convertir grabaciones de audio a 16 kHz en texto plano, adecuado para actas y resúmenes posteriores, con menor consumo de memoria que el Whisper-small original.
- Subtitulado automático de contenido audiovisual en guyaratí: integrado en un pipeline de ASR, permite generar subtítulos para vídeos y podcasts en este idioma.
- Atención al cliente en guyaratí: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando la reducción de memoria para despliegues en servidores modestos.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenidos en guyaratí.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones para indexar y buscar contenido por texto.
- Investigación lingüística: obtención de corpus transcritos en guyaratí para estudios de fonética o análisis de discurso, con un modelo más ligero que el original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 227 M de parámetros; en precisión float32 ocupa aproximadamente 0,9 GB de pesos, y en float16 aproximadamente 0,45 GB. La VRAM total depende del batch y del pipeline, pero cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para producción a gran escala se recomiendan A100 o H100, aunque el modelo es lo bastante pequeno para GPUs de gama media.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y potencialmente llama.cpp/Ollama no aplican por ser un modelo de audio; TGI y vLLM no están documentados para este modelo en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-guj-32768 | 227.068.416 | no disponible | guyaratí | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| whisper-small (otras podas) | no disponible | no disponible | variable | Apache 2.0 | Hugging Face |

El modelo comparado más directo es `openai/whisper-small`, del que deriva: es un 6,07 % más pequeno y tiene un vocabulario un 36,82 % menor, pero pierde cobertura multilingüe. No se dispone de datos de benchmarks para comparar el rendimiento en guyaratí frente al original.

## Limitaciones y advertencias
- El vocabulario recortado elimina tokens poco frecuentes en guyaratí, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinación en transcripciones: como cualquier modelo Whisper, puede generar texto plausible en segmentos de audio ambiguos o con ruido.
- Limitación de contexto: Whisper procesa ventanas de audio de 30 segundos; no se documenta en la información disponible si se mantiene esta restricción exacta tras la poda.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minería.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.
- El modelo tiene muy pocas descargas (35) y 0 likes, lo que sugiere poca validación comunitaria; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-guj-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
