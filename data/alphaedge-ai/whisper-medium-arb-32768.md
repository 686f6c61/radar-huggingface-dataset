# alphaedge-ai/whisper-medium-arb-32768

## Resumen

`alphaedge-ai/whisper-medium-arb-32768` es una versión podada (trimmed) del modelo de reconocimiento automático del habla `openai/whisper-medium` de OpenAI, especializada en árabe (`arb`). El autor, `alphaedge-ai`, ha aplicado la técnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, eliminando los tokens poco relevantes para el árabe. El resultado es un modelo con 744.302.592 parámetros frente a los 763.857.920 del original, lo que supone una reducción del 2,56 % en el número de parámetros y del 36,82 % en el tamaño del vocabulario.

La relevancia de esta ficha radica en que muestra una estrategia de compresión ligera y de bajo coste computacional para adaptar Whisper a un idioma concreto sin reentrenar los pesos del encoder ni del decoder. El modelo mantiene la arquitectura transformer encoder-decoder original de Whisper (Radford et al., 2022) y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para la librería `transformers` y el pipeline `automatic-speech-recognition`. El repositorio ocupa 1,5 GB y está etiquetado como compatible con endpoints y con región EU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 744.302.592 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | Árabe (`arb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI mediante supervisión débil a gran escala sobre 680.000 horas de audio etiquetado (Radford et al., 2022). Sobre esa base, `alphaedge-ai` ha aplicado trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario original más relevantes para el árabe, y se recortó el vocabulario de 51.865 a 32.768 tokens. El proceso reduce el tamaño de la matriz de embeddings y de la capa de salida del decoder, manteniendo el resto de los pesos del modelo.

No se especifica en la información disponible si hubo un paso de fine-tuning adicional tras el trimming, ni datos sobre el número de tokens de audio empleados en el ajuste. La model card indica que el modelo debería comportarse de forma similar al original para árabe, pero advierte de que el rendimiento puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en la selección. La relación con el modelo base se declara como `quantized`, aunque la operación descrita es de poda de vocabulario y no de cuantización numérica.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe estándar moderno (`arb`).
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Entrada de audio a 16 kHz, tal como exige Whisper (la model card muestra resampleado con `librosa` a `sr=16000`).
- Soporte de la tarea `transcribe` y del parámetro `language="arabic"` en `generate_kwargs`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de traducción, diarización, timestamps, tool calling ni agentes; Whisper medium original soporta traducción y timestamps, pero la model card no las menciona para esta versión podada.

## Casos de uso

- Transcripción de reuniones y llamadas en árabe: el modelo convierte audio de 16 kHz en texto para actas automáticas, aprovechando que la poda de vocabulario reduce el coste de memoria en despliegues con muchos usuarios concurrentes.
- Subtitulado de vídeo en árabe: integrado en un pipeline que extrae audio, lo resamplea a 16 kHz y genera subtítulos; el menor tamaño del vocabulario acelera la decodificación frente a `whisper-medium` completo.
- Atención al cliente en árabe: transcripción de grabaciones de call center para análisis de calidad y búsqueda en texto, con un modelo de 744 M de parámetros que cabe en GPU de gama media.
- Indexación de archivos de audio en árabe: conversión masiva de podcasts o emisiones de radio a texto para motores de búsqueda, donde la reducción del 36,82 % del vocabulario disminuye el coste de almacenamiento de embeddings y de la capa de salida.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en árabe, desplegando el modelo en infraestructura propia bajo licencia Apache 2.0.
- Investigación en ASR de bajo recurso: punto de partida para estudiar el efecto del trimming de vocabulario en árabe, comparando métricas frente a `openai/whisper-medium` con el mismo pipeline.
- Prototipado en entornos con recursos limitados: el modelo ocupa 1,5 GB en el Hub y puede ejecutarse en GPU consumer con cuantización adicional, útil para pruebas locales antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de tamaño (vocabulario y parámetros) y no incluye métricas de WER, MMLU ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB solo para pesos (744 M de parámetros), más overhead de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: alrededor de 1,5 GB para pesos, más overhead; el repo ocupa 1,5 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; A100, H100, L4 o RTX 4090 ofrecen margen sobrado y permiten mayor batch.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o más de VRAM en fp16.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, endpoints de Hugging Face (etiqueta `endpoints_compatible`), y en general servidores compatibles con modelos Whisper como TGI o vLLM si soportan la arquitectura; la model card solo documenta el uso con `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-arb-32768` | 744.302.592 | 32.768 | Ventana de 30 s (Whisper) | Apache 2.0 | Hugging Face, safetensors |
| `openai/whisper-medium` | 763.857.920 | 51.865 | Ventana de 30 s (Whisper) | Apache 2.0 | Hugging Face, safetensors |
| `openai/whisper-small` | No disponible en la información | No disponible en la información | Ventana de 30 s (Whisper) | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3` | No disponible en la información | No disponible en la información | Ventana de 30 s (Whisper) | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo podado reduce un 2,56 % los parámetros y un 36,82 % el vocabulario respecto a `openai/whisper-medium`, manteniendo la misma arquitectura y licencia. No hay datos de rendimiento comparado con `whisper-small` o `whisper-large-v3` en la información proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en árabe; el modelo puede degradarse en otros idiomas distintos de `arb` y en variedades dialectales del árabe no representadas en el corpus de minado.
- No se han publicado métricas de WER ni evaluaciones formales; el rendimiento real frente a `openai/whisper-medium` no está verificado en la información disponible.
- Riesgo de alucinación propio de Whisper en segmentos de silencio, ruido o audio de baja calidad; conviene aplicar detección de voz (VAD) antes de la transcripción.
- La ventana de audio es de 30 s por segmento (característica de Whisper); audios más largos requieren segmentación externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-medium` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene 4 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validación comunitaria.
- La model card no documenta cuantizaciones oficiales (GGUF, int8, etc.); para despliegues en CPU habría que generar cuantizaciones propias.
- El campo `base_model_relation: quantized` puede inducir a confusión: la operación aplicada es trimming de vocabulario, no cuantización numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-arb-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
