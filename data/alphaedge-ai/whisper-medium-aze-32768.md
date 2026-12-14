# alphaedge-ai/whisper-medium-aze-32768

## Resumen

`whisper-medium-aze-32768` es una versión podada (trimmed) del modelo de reconocimiento automático del habla `openai/whisper-medium` de OpenAI, publicada por `alphaedge-ai` y optimizada específicamente para el idioma azerbaiyano (código `az`). La poda se ha realizado mediante reducción del vocabulario: se ha pasado de 51.865 tokens a 32.768 tokens, lo que elimina un 36,82% de la tabla de embeddings y reduce el total de parámetros en un 2,56%, pasando de 763.857.920 a 744.302.592 parámetros.

El modelo mantiene la arquitectura original de Whisper (encoder-decoder transformer con atención, entrenado con supervisión débil a gran escala según el paper arXiv:2212.04356) y la licencia Apache 2.0 del modelo base. Su interés práctico es que ofrece un footprint de memoria algo menor y un vocabulario más compacto para despliegues centrados en azerbaiyano, a cambio de perder cobertura en otros idiomas cuyos tokens fueron eliminados durante la poda.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay datos publicados de benchmarks ni de evaluación comparativa en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atención, ASR seq2seq) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones específicas) |
| Idiomas soportados | azerbaiyano (`az`); el resto de idiomas del modelo base quedan degradados por la poda de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repo 1,5 GB) |
| Vocabulario | 32.768 tokens (frente a 51.865 del original, reducción del 36,82%) |
| Relación con el modelo base | `openai/whisper-medium`, relación `quantized` (podado) |
| Dataset de poda | `lbourdois/fineweb-2-trimming` (200.000 textos usados para el mining) |
| Pipeline | `automatic-speech-recognition` |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder diseñado para transcripción y traducción de voz, con entrada de audio a 16 kHz y ventana de 30 segundos. No se ha reentrenado desde cero: la operación aplicada es *trimming* de vocabulario, una técnica documentada en el blog de Hugging Face que consiste en identificar los tokens realmente relevantes para un idioma o conjunto de idiomas y eliminar el resto de la tabla de embeddings y de la capa de salida.

Para el mining de tokens se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados a determinar qué tokens del vocabulario original son necesarios para azerbaiyano. El resultado es un vocabulario de 32.768 tokens, un tamaño idéntico a la potencia de dos habitual en modelos compactos, y una reducción del 2,56% en parámetros totales. No se documentan en la información disponible datos sobre fases de RLHF, DPO ni sobre el volumen exacto de tokens de audio empleados en el entrenamiento original de Whisper.

## Capacidades

- Reconocimiento automático del habla (ASR) en azerbaiyano, con salida de texto transcrito.
- Transcripción de audio a 16 kHz mediante `AutoProcessor` y `pipeline("automatic-speech-recognition")` de `transformers`.
- Soporte de la tarea `transcribe` y parámetros de generación (`generate_kwargs` con `language` y `task`), tal como se muestra en la model card.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidad multilingüe residual: el modelo base soporta muchos idiomas, pero tras la poda solo el azerbaiyano está garantizado; el resto puede degradarse.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en azerbaiyano: el modelo puede procesar audio de 16 kHz y devolver texto plano, integrándose en pipelines de actas automáticas para equipos que operan en ese idioma.
- Subtitulado de vídeo y audio en azerbaiyano: al ser un modelo ASR seq2seq, se puede encadenar con un segmentador de audio para generar transcripciones con marcas temporales.
- Atención al cliente por voz en azerbaiyano: el modelo sirve como capa de ASR previa a un sistema de NLU o a un LLM, aprovechando su tamaño reducido para despliegues con recursos limitados.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones en azerbaiyano para indexación y búsqueda textual posterior.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de azerbaiyano con un modelo de 744 M de parámetros, más ligero que el original.
- Despliegue en entornos con memoria restringida: al reducir el vocabulario y el tamaño del repo a 1,5 GB, es adecuado para servidores modestos o instancias con GPU consumer donde el `whisper-medium` original resulta más pesado.
- Evaluación de técnicas de trimming: útil como caso de estudio reproducible para medir el impacto de la poda de vocabulario en ASR de un idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, CER ni comparativas numéricas frente al modelo base; solo indica que el modelo podado "debería comportarse de forma similar al original" para el idioma objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB solo para pesos (744 M de parámetros), más overhead de activaciones y buffers de audio; en fp16/bf16 el peso ronda 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 para inferencia básica; A100, H100 o L4 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más; también en GPUs integradas con suficiente memoria compartida para uso puntual.
- Opciones de despliegue: `transformers` (documentado en la model card), endpoints de Hugging Face (tag `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-aze-32768` | 744.302.592 | 32.768 tokens | Ventana Whisper de 30 s (no detallada en la card) | Apache 2.0 | Hugging Face, 29 descargas |
| `openai/whisper-medium` | 763.857.920 | 51.865 tokens | Ventana Whisper de 30 s | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la información | no disponible | Ventana Whisper de 30 s | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada otros modelos podados para azerbaiyano con los que contrastar métricas de rendimiento.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en azerbaiyano; el modelo puede degradarse en otros idiomas del modelo base, tal como advierte la propia model card.
- No hay evaluación publicada de WER/CER que confirme el rendimiento real frente al `whisper-medium` original en azerbaiyano.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido, silencios o habla no azerbaiyana.
- La model card no documenta sesgos específicos; al derivar de Whisper, hereda los sesgos del modelo base en cuanto a acentos, dialectos y calidad de audio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de poda (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- El modelo tiene solo 29 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, etc.) para despliegue en CPU o en herramientas como llama.cpp.
- El repositorio ocupa 1,5 GB, coherente con pesos en safetensors; verificar el formato exacto de los ficheros antes de integrarlo en pipelines propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-aze-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
