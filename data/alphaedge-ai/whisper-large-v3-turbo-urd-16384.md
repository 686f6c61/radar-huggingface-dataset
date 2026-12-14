# alphaedge-ai/whisper-large-v3-turbo-urd-16384

## Resumen

`whisper-large-v3-turbo-urd-16384` es una variante podada (trimmed) de `openai/whisper-large-v3-turbo` desarrollada por el usuario alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en urdu. El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens mediante la técnica de trimming descrita en el blog de Hugging Face, lo que recorta el número total de parámetros un 5,61% (de 808.878.080 a 763.461.120) y disminuye la huella de memoria del checkpoint.

La ficha del modelo indica que el rendimiento esperado es similar al del modelo original para urdu, con un tamaño de repositorio de 1,5 GB en formato safetensors. La poda del vocabulario se realizó con 119.354 textos extraídos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens poco frecuentes en el idioma objetivo. Al tratarse de una versión podada, el modelo pierde capacidad para otros idiomas cuyos tokens hayan sido eliminados del vocabulario.

El modelo se distribuye bajo licencia Apache 2.0, es compatible con la librería `transformers` y con endpoints, y está etiquetado con la región `eu`. Por su tamaño reducido y su foco en un único idioma, resulta relevante para despliegues de transcripción de urdu con requisitos de memoria más ajustados que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ventana de audio de 30 s típica de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no documentadas) |
| Idiomas soportados | ur (urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder entrenado para transcripción y traducción de voz, descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). Sobre esa base, alphaedge-ai aplica una reducción de vocabulario (trimming) que pasa de 51.865 a 16.384 tokens, eliminando el 68,41% de las entradas del vocabulario original.

La selección de tokens se realizó minando 119.354 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en urdu. No se documenta en la información proporcionada un reentrenamiento adicional, ajuste fino ni proceso de RLHF/DPO; se trata de una poda del vocabulario del modelo base `openai/whisper-large-v3-turbo`, con la relación `base_model_relation: quantized`.

## Capacidades

- Reconocimiento automático del habla (ASR) en urdu, con la tarea `transcribe` configurada en el pipeline.
- Transcripción de audio a texto mediante `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `pipeline`).
- Entrada de audio a 16 kHz, frecuencia de muestreo requerida por Whisper.
- Compatible con endpoints de Hugging Face.
- Capacidad multilingüe limitada al urdu: el modelo advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en urdu: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, adecuado para generar actas o subtítulos en entornos donde el urdu es el idioma principal.
- Subtitulado de vídeo en urdu: integración en un pipeline de procesamiento de audio que segmenta el vídeo en fragmentos y llama al modelo para producir transcripciones, aprovechando su menor huella de memoria frente al modelo base.
- Atención al cliente en urdu: transcripción de grabaciones de llamadas para análisis de calidad o generación de resúmenes posteriores, con un despliegue más ligero que el modelo original.
- Archivado y búsqueda de contenido hablado: indexación de audio en urdu para permitir búsquedas por texto sobre grabaciones históricas, usando el modelo como paso de ASR en un pipeline de ingesta.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en urdu, con un checkpoint de 1,5 GB desplegable en infraestructura modesta.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de poda de vocabulario y evaluación de impacto en idiomas específicos, dado que el modelo documenta la metodología de trimming y el dataset de minado.
- Despliegue en el borde o en contenedores con memoria limitada: al reducir parámetros un 5,61% y el vocabulario un 68,41%, el modelo es candidato para entornos con restricciones de RAM/VRAM donde el modelo base no cabe con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 1,5 GB en safetensors, por lo que en precisión completa se sitúa en torno a esa cifra más el overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información disponible; por el tamaño del checkpoint (1,5 GB) es plausible en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`) y endpoints de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-urd-16384 | 763.461.120 | no disponible | ur | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | no disponible | multilingüe | apache-2.0 | Hugging Face |
| whisper-large-v3-turbo (otras variantes trimmed) | no disponible | no disponible | según variante | apache-2.0 | Hugging Face (no verificado) |

El modelo comparado directamente es el base `openai/whisper-large-v3-turbo`, del que deriva: reduce el vocabulario un 68,41% y los parámetros un 5,61%, a cambio de perder cobertura multilingüe fuera del urdu. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está podado para urdu: puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- No se han publicado benchmarks que confirmen el rendimiento frente al modelo base; la afirmación de rendimiento similar es una expectativa del autor, no un dato verificado.
- Riesgo de alucinación en transcripciones de audio con ruido, acentos no representados o vocabulario fuera del dominio de minado; no se documenta evaluación específica.
- Sesgos: no se documenta análisis de sesgos; al derivar de Whisper, hereda los sesgos del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- Requiere audio a 16 kHz; no se documenta soporte para otras frecuencias sin remuestreo.
- La información disponible no detalla cuantizaciones, latencia ni requisitos de hardware verificados, por lo que deben validarse antes de llevar a producción.
- El modelo tiene 47 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-urd-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
