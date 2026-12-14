# alphaedge-ai/whisper-small-ben-16384

## Resumen

`whisper-small-ben-16384` es una versión recortada (trimmed) de `openai/whisper-small`, publicada por `alphaedge-ai` y optimizada específicamente para bengalí (bn) mediante reducción del vocabulario. El modelo conserva la arquitectura encoder-decoder transformer de Whisper y el pipeline de reconocimiento automático del habla (ASR), pero reduce el vocabulario de 51.865 a 16.384 tokens, lo que se traduce en un 68,41 % menos de entradas en la matriz de embeddings y un 11,27 % menos de parámetros totales (214.485.504 frente a 241.734.912).

La relevancia de esta variante radica en su menor huella de memoria y en su compatibilidad directa con `transformers` y con endpoints de inferencia, manteniendo un rendimiento esperado cercano al del modelo original para bengalí. El recorte se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica `base_model:quantized`) |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder entrenado por OpenAI para ASR con supervisión débil a gran escala (paper arXiv:2212.04356). Sobre esa base, `alphaedge-ai` aplica trimming de vocabulario: se analizan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens son relevantes en bengalí y se eliminan del vocabulario los tokens poco usados en ese idioma. El vocabulario resultante pasa de 51.865 a 16.384 tokens, lo que reduce el tamaño del modelo un 11,27 % y su huella de memoria asociada a embeddings y capa de salida.

No se documenta en la model card un reentrenamiento completo ni ajuste fino adicional tras el recorte: el modelo se presenta como una versión trimmed del original, por lo que se espera un comportamiento similar al de `whisper-small` en bengalí. El modelo base fue entrenado originalmente con datos de audio multilingües y tareas de transcripción y traducción; esta variante hereda esa arquitectura y pesos, con el vocabulario reducido.

## Capacidades

- Reconocimiento automático del habla (transcripción) en bengalí.
- Pipeline `automatic-speech-recognition` compatible con `transformers`.
- Entrada de audio a 16 kHz (requisito de Whisper, según el ejemplo de uso de la model card).
- Generación de transcripciones mediante `generate_kwargs` con `language="bengali"` y `task="transcribe"`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR estándar de Whisper.

## Casos de uso

- Transcripción de audio en bengalí para servicios de subtitulado: el modelo convierte grabaciones de 16 kHz en texto, aprovechando la ventana de 30 s típica de Whisper para procesar segmentos de audio en lotes.
- Atención al cliente por voz en bengalí: integrado en un pipeline ASR previo a un sistema de respuesta, permite transcribir llamadas o mensajes de voz con una huella de memoria menor que la del modelo original.
- Archivado y búsqueda de contenido hablado: transcripción masiva de grabaciones (podcasts, reuniones, medios) en bengalí para indexación y búsqueda textual.
- Accesibilidad: generación de subtítulos automáticos para vídeo en bengalí, con despliegue en infraestructura modesta gracias al 11,27 % de reducción de parámetros.
- Investigación en ASR de bajos recursos: punto de partida ligero para experimentos de ajuste fino o comparación de técnicas de trimming en bengalí.
- Despliegue en entornos con memoria limitada: al reducir el vocabulario a 16.384 tokens, el modelo ocupa menos memoria en embeddings y capa de salida, lo que facilita su ejecución en GPUs de gama media o en servidores con presupuesto ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,4 GB en safetensors, por lo que la inferencia en precisión completa requiere del orden de 1 GB o menos de VRAM, y menos aún con cuantización.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamaño (214 M de parámetros) es apto para GPUs consumer.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,4 GB de pesos), aunque no se detallan modelos concretos en la información.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia (tag `endpoints_compatible`); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-ben-16384` | 214.485.504 | 16.384 | bn | Apache 2.0 | ventanas de 30 s (Whisper) |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe | Apache 2.0 | ventanas de 30 s (Whisper) |
| Otras variantes trimmed de Whisper | no disponible | no disponible | según idioma | no disponible | no disponible |

La comparación directa es con `openai/whisper-small`: esta variante reduce parámetros un 11,27 % y vocabulario un 68,41 %, a cambio de perder cobertura multilingüe fuera del bengalí.

## Limitaciones y advertencias

- El modelo está optimizado solo para bengalí; los tokens de otros idiomas se eliminaron del vocabulario, por lo que el rendimiento en otros idiomas puede degradarse.
- No se han publicado benchmarks que confirmen el rendimiento real frente al modelo original; la model card solo afirma que "debería" comportarse de forma similar.
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente en audio con ruido o acentos no representados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El tag `base_model:quantized` sugiere una relación de cuantización con el modelo base, pero no se detallan los detalles de cuantización en la información disponible.
- Requiere audio remuestreado a 16 kHz para un funcionamiento correcto según el ejemplo de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ben-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
