# alphaedge-ai/whisper-medium-afr-32768

## Resumen

`alphaedge-ai/whisper-medium-afr-32768` es una version podada (trimmed) de `openai/whisper-medium` especializada en afrikaans mediante reduccion de vocabulario. Desarrollado por el usuario alphaedge-ai y publicado en Hugging Face, el modelo aplica la tecnica de trimming descrita por Loick Bourdois para recortar el vocabulario del tokenizador de 51.865 a 32.768 tokens, lo que reduce el numero de parametros un 2,56% (de 763.857.920 a 744.302.592) y disminuye la huella de memoria del modelo.

El modelo resuelve el problema del sobredimensionamiento del vocabulario multilingue de Whisper cuando solo se necesita un idioma: al eliminar los tokens poco frecuentes en afrikaans, se obtiene un checkpoint mas ligero (repo de 1,5 GB) con un rendimiento esperado similar al original para ese idioma. Es relevante porque permite desplegar ASR de calidad Whisper-medium en entornos con restricciones de memoria, manteniendo la compatibilidad con la libreria `transformers` y el pipeline `automatic-speech-recognition`.

La arquitectura subyacente es el encoder-decoder transformer de Whisper (Radford et al., 2022), orientado a transcripcion de voz, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 744.302.592 (original: 763.857.920) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via herramientas externas) |
| Idiomas soportados | af (afrikaans) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI con supervision debil a gran escala sobre pares audio-transcripcion. El checkpoint base tiene 763.857.920 parametros y un vocabulario de 51.865 tokens.

La adaptacion consiste en un proceso de trimming sobre el vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en afrikaans y se recorto el vocabulario a 32.768 tokens (reduccion del 36,82%). Esto elimina 19.097 tokens y reduce el numero de parametros en 19.555.328 (2,56%). No se indica que haya habido reentrenamiento adicional, fine-tuning supervisado ni RLHF; el modelo es una version cuantizada/podada del original.

## Capacidades

- Transcripcion de voz (automatic speech recognition) en afrikaans.
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Entrada de audio muestreada a 16 kHz (requisito de Whisper).
- Compatible con `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Soporte de tareas de transcripcion y traduccion propias de Whisper mediante `generate_kwargs`.
- No dispone de tool calling, capacidades de agente ni vision.
- Multilingue limitado: solo afrikaans; el rendimiento en otros idiomas puede degradarse por la eliminacion de tokens.

## Casos de uso

- Transcripcion de reuniones y llamadas en afrikaans: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con una huella de memoria menor que el Whisper-medium original.
- Subtitulado de contenido audiovisual en afrikaans: se procesan segmentos de audio de hasta 30 segundos y se generan transcripciones que pueden sincronizarse como subtitulos.
- Atencion al cliente en afrikaans: integracion en sistemas de call center para transcribir llamadas y alimentar analitica o busqueda sobre las conversaciones.
- Generacion de actas y notas de voz: transcripcion de grabaciones de voz para producir documentos de texto en afrikaans.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenido en afrikaans.
- Investigacion en ASR de bajos recursos: el checkpoint sirve como base ligera para experimentos de transcripcion en afrikaans con menor consumo de memoria.
- Despliegue en entornos con VRAM limitada: al reducir parametros y vocabulario, es adecuado para servidores modestos o GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en afrikaans, sin cifras de WER u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 744 millones de parametros en fp32 se situa en torno a 3 GB de pesos, y en fp16 aproximadamente 1,5 GB, mas overhead de activaciones.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4 GB o mas de VRAM en fp16 (dato no confirmado en la informacion).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), y en general herramientas compatibles con Whisper como vLLM, TGI o llama.cpp, aunque la model card solo documenta `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-afr-32768 | 744.302.592 | 32.768 | 30 s (Whisper) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | 51.865 | 30 s (Whisper) | Apache 2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | 30 s (Whisper) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia Whisper; no hay datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del afrikaans puede degradarse porque se eliminaron tokens del vocabulario.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencioso; no se documenta mitigacion especifica.
- Solo se ha validado (segun la model card) para afrikaans; no hay evaluacion publicada en otros idiomas.
- Requiere audio a 16 kHz; no se documenta soporte para otras frecuencias sin remuestreo.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- El modelo tiene 23 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.
- No se documentan datos de sesgos; al derivar de Whisper, hereda los sesgos del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-afr-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
