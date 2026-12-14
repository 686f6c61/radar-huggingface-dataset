# alphaedge-ai/whisper-small-bos-32768

## Resumen

`alphaedge-ai/whisper-small-bos-32768` es una variante podada (trimmed) de `openai/whisper-small`, un modelo de reconocimiento automático del habla (ASR) tipo encoder-decoder basado en la arquitectura Whisper de OpenAI. El autor, alphaedge-ai, ha aplicado la técnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, eliminando los tokens poco relevantes para el idioma bosnio (`bs`) mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

El resultado es un modelo un 6,07 % más pequeño en parámetros (227.068.416 frente a 241.734.912 del original) y con una reducción del 36,82 % en el tamaño del vocabulario, lo que se traduce en una huella de memoria menor y una decodificación potencialmente más rápida. La contrapartida es que el modelo pierde cobertura multilingüe: los tokens eliminados corresponden a idiomas distintos del bosnio, por lo que su rendimiento fuera de ese idioma puede degradarse.

Es relevante ahora porque ejemplifica una tendencia práctica en despliegue de ASR en producción: especializar modelos multilingües grandes en un único idioma para reducir costes de inferencia y memoria en entornos con recursos limitados, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, seq2seq de speech a texto) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de `openai/whisper-small`: un encoder que procesa espectrogramas log-Mel de audio de 16 kHz (ventana de 30 segundos) y un decoder autorregresivo que genera tokens de texto. El modelo base fue entrenado por OpenAI con supervisión débil a gran escala sobre 680.000 horas de audio (paper arXiv:2212.04356), sin datos de RLHF ni DPO.

La modificación respecto al original es exclusivamente la poda del vocabulario: se eliminaron 19.097 tokens del tokenizador (de 51.865 a 32.768) mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, reteniendo los tokens más frecuentes en bosnio. Esto reduce el tamaño de la matriz de embeddings del decoder y de la capa de salida, lo que explica la reducción del 6,07 % en parámetros totales. No se indica si hubo reentrenamiento posterior a la poda ni ajuste fino adicional; el autor señala que el modelo debería comportarse de forma similar al original en bosnio.

## Capacidades

- Reconocimiento automático del habla (transcripción) en bosnio, con audio de entrada a 16 kHz.
- Tarea de traducción de audio a texto heredada de Whisper (parámetro `task`), aunque el modelo está optimizado para transcripción en bosnio.
- Procesamiento de audio en ventanas de hasta 30 segundos por segmento.
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y llamadas en bosnio: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con una huella de memoria menor que el Whisper-small original, adecuado para servidores con GPU modesta.
- Subtitulado automático de vídeo en bosnio: se puede segmentar el audio en ventanas de 30 segundos y transcribir cada una, aprovechando la reducción de memoria para procesar lotes mayores.
- Atención al cliente con voz en bosnio: integrado en un pipeline de ASR previo a un LLM de texto, el modelo transcribe las consultas de voz del usuario en un centro de contacto.
- Archivado y búsqueda de grabaciones: transcripción masiva de archivos de audio históricos en bosnio para indexación y búsqueda por texto.
- Accesibilidad: generación de transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva en el mercado bosnio.
- Despliegue en el borde (edge): gracias a los 227 millones de parámetros y al vocabulario reducido, es candidato para dispositivos con GPU consumer o incluso CPU, en aplicaciones de dictado o asistentes de voz locales.
- Evaluación comparativa de técnicas de trimming: sirve como referencia para investigadores que quieran medir el impacto de la poda de vocabulario en ASR de un solo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de tamaño (vocabulario y parámetros) y no incluye WER, CER ni comparaciones de precisión frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (227 M parámetros × 4 bytes), más overhead de activaciones y del pipeline; en fp16/bf16 bajaría a unos 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son válidas y sobradas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU con latencia aceptable para uso por lotes.
- Opciones de despliegue: `transformers` (pipeline oficial), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente `whisper.cpp` u `Ollama` si se convierte a GGUF, aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-bos-32768 | 227.068.416 | 32.768 | bs | apache-2.0 | Versión podada para bosnio |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe (99 idiomas) | apache-2.0 | Modelo base original |
| openai/whisper-base | 74 M (aprox.) | 51.865 | multilingüe | apache-2.0 | Más pequeño pero menos preciso |
| openai/whisper-medium | 769 M (aprox.) | 51.865 | multilingüe | apache-2.0 | Mayor precisión, mucho más pesado |

La ventaja del modelo podado frente a `whisper-small` es la reducción de memoria y vocabulario para bosnio; su desventaja es la pérdida de cobertura multilingüe. Frente a `whisper-base` es más preciso pero más grande; frente a `whisper-medium` es mucho más ligero pero menos preciso.

## Limitaciones y advertencias

- El modelo está especializado en bosnio; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens de sus vocabularios.
- No se han publicado métricas de precisión (WER/CER) tras la poda, por lo que no hay garantía cuantitativa de que el rendimiento sea equivalente al original.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido, silencio o habla no bosnia.
- Sesgos heredados del entrenamiento de Whisper (datos web a gran escala, posibles sesgos de género, acento y dominio).
- Restricción de contexto de audio: ventana de 30 segundos por segmento; audios más largos requieren segmentación manual o mediante el pipeline.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minería.
- El modelo tiene muy pocas descargas (32) y ningún like, lo que sugiere que no ha sido validado por la comunidad; úsese con cautela en producción sin evaluación propia.
- No se especifican formatos de cuantización ni soporte en motores de inferencia alternativos a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bos-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Imagen de estadísticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-small-32768.png
