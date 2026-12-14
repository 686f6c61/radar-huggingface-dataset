# alphaedge-ai/whisper-small-ces-32768

## Resumen

`whisper-small-ces-32768` es una variante podada (trimmed) de `openai/whisper-small` desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en checo. El modelo aplica la técnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, lo que elimina los tokens poco relevantes para el checo y reduce el número de parámetros del modelo un 6,07%, pasando de 241.734.912 a 227.068.416 parámetros.

El objetivo es mantener un rendimiento equivalente al Whisper small original en checo con una huella de memoria menor, algo relevante para despliegues en entornos con recursos limitados o para servir transcripciones en producción con menor coste de VRAM. La arquitectura subyacente es la de Whisper (encoder-decoder transformer con entrada de audio a 16 kHz), y el modelo se distribuye en formato safetensors bajo licencia Apache 2.0.

Es relevante ahora porque el trimming se ha consolidado como una técnica práctica para adaptar modelos multilingües grandes a un idioma concreto sin reentrenar, reduciendo el coste de inferencia y almacenamiento en pipelines de ASR en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con cuantizacion posterior en herramientas externas) |
| Idiomas soportados | checo (cs) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). No se ha reentrenado desde cero; el proceso aplicado es el trimming del vocabulario, que consiste en identificar los tokens más relevantes para el checo mediante el análisis de un corpus de minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y eliminar el resto del vocabulario del tokenizador y las filas/columnas correspondientes de las matrices de embeddings y de la capa de salida.

El resultado es una reducción del 36,82% en el tamaño del vocabulario (de 51.865 a 32.768 tokens) y del 6,07% en parámetros totales. No se documenta en la información disponible si hubo un ajuste fino posterior al trimming, ni detalles sobre RLHF/DPO (Whisper original no emplea RLHF en su entrenamiento base). La innovación técnica destacable es precisamente el método de trimming, que permite especializar un modelo multilingüe a un idioma concreto sin reentrenamiento completo.

## Capacidades

- Reconocimiento automático del habla (ASR) en checo a partir de audio de 16 kHz.
- Transcripción de audio en formato pipeline `automatic-speech-recognition` de transformers.
- Soporte de la tarea `transcribe` (y potencialmente `translate`, aunque el modelo está optimizado para checo).
- Integración con `AutoProcessor`, `AutoModelForSpeechSeq2Seq` y `pipeline` de Hugging Face.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad multilingüe limitada: el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del checo puede degradarse.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones y llamadas en checo: el modelo puede convertir audio de hasta 30 segundos por ventana en texto, integrándose en pipelines de actas automáticas con menor consumo de VRAM que el Whisper small completo.
- Subtitulado automático de vídeo en checo: se usaría como etapa ASR en un pipeline de generación de subtítulos, con la ventaja de un modelo un 6,07% más pequeño y un vocabulario adaptado al idioma.
- Atención al cliente con voz en checo: transcripción de grabaciones de call center para análisis de calidad o generación de resúmenes, aprovechando la reducción de memoria para desplegar en GPUs modestas.
- Búsqueda por voz en aplicaciones checas: integración en interfaces de búsqueda o asistentes donde el ASR debe ejecutarse con baja latencia y recursos limitados.
- Archivado y accesibilidad de contenido audiovisual en checo: transcripción masiva de archivos para indexación y cumplimiento de accesibilidad, con coste reducido por inferencia.
- Investigación en ASR de bajos recursos: el modelo sirve como punto de partida para experimentos de trimming y evaluación de impacto de la poda de vocabulario en checo.
- Despliegue en edge o entornos con GPU consumer: al reducir el tamaño del repo a 0,5 GB, es viable ejecutarlo en GPUs de gama media para prototipos y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 M de parámetros en fp32 el modelo ocupa aproximadamente 0,9 GB de pesos, y en fp16/bf16 alrededor de 0,45 GB, más overhead de activaciones y del feature extractor.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-ces-32768 | 227.068.416 | 32.768 | 30 s (Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 | 30 s (Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | no disponible | 30 s (Whisper) | apache-2.0 | Hugging Face |

El modelo trimmed es un 6,07% más pequeño que `openai/whisper-small` y está especializado en checo, mientras que el original es multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del checo puede degradarse significativamente.
- No se han publicado benchmarks que confirmen que el rendimiento en checo sea equivalente al del Whisper small original; la model card afirma que "debería" comportarse de forma similar, pero es una expectativa, no un dato verificado.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido, silencios o habla no checa.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del Whisper small original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minería.
- El modelo está optimizado para audio a 16 kHz; no se documenta comportamiento con otras frecuencias de muestreo.
- No se documenta soporte de cuantización oficial ni formatos GGUF/ONNX en el repositorio.
- El número de descargas (23) y likes (0) sugiere un modelo poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ces-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
