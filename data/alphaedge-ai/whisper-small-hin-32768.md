# alphaedge-ai/whisper-small-hin-32768

## Resumen

`whisper-small-hin-32768` es una variante podada (trimmed) de `openai/whisper-small` optimizada especificamente para hindi, publicada por el usuario `alphaedge-ai`. La poda se ha realizado mediante reduccion del vocabulario del tokenizer, pasando de 51.865 a 32.768 tokens (una reduccion del 36,82 %), lo que se traduce en un modelo un 6,07 % mas pequeno en numero de parametros: 227.068.416 frente a 241.734.912 del original.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper y la tarea de reconocimiento automatico del habla (ASR), pero elimina los tokens del vocabulario poco frecuentes en hindi, minados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El objetivo es reducir huella de memoria y coste de inferencia manteniendo un rendimiento similar al original en hindi, a costa de degradar el rendimiento en otros idiomas.

Es relevante para despliegues de ASR en hindi con recursos limitados (edge, CPU, GPUs de gama baja) donde el ahorro de memoria y el vocabulario reducido simplifican el pipeline. El repo ocupa 0,5 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer con atencion estandar, disenado para ASR sobre ventanas de audio de 30 segundos muestreadas a 16 kHz. No se ha reentrenado desde cero; la unica modificacion es la reduccion del vocabulario del tokenizer de 51.865 a 32.768 tokens, lo que elimina las filas y columnas correspondientes en la capa de embeddings y en la proyeccion de salida del decoder.

La seleccion de tokens a conservar se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en hindi. El metodo de trimming esta documentado en el blog de Hugging Face "Introduction to Trimming". No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas mas alla de la propia poda del vocabulario.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hindi.
- Traduccion de audio a texto (tarea `translate` de Whisper), aunque el modelo esta optimizado para transcripcion en hindi.
- Procesamiento de audio de hasta 30 segundos por ventana, con segmentacion para audios mas largos.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- No soporta tool calling, agentes, vision, audio generativo ni modos de razonamiento extendido.
- Capacidad multilingue muy limitada: al haberse eliminado tokens no frecuentes en hindi, el rendimiento en otros idiomas puede degradarse notablemente.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en hindi: el modelo puede procesar audio de 30 s por ventana y encadenar segmentos para conversaciones completas, con una huella de memoria reducida respecto al Whisper-small original.
- Subtitulado de contenido audiovisual en hindi: integrable en pipelines de post-procesado que segmentan el audio y generan subtitulos con marcas temporales.
- Dictado y entrada de voz en aplicaciones moviles o de escritorio: el menor tamano del vocabulario y de los parametros facilita el despliegue en dispositivos con recursos limitados.
- Analisis de grabaciones de reuniones o entrevistas en hindi: transcripcion por lotes en servidores con GPU de gama media, aprovechando el ahorro de memoria.
- Sistemas de accesibilidad para hablantes de hindi: conversion de voz a texto en tiempo casi real en entornos con CPU o GPU consumer.
- Generacion de datasets etiquetados en hindi: transcripcion masiva de audio para construir corpus de texto para otros modelos o para evaluacion.
- Integracion en pipelines de CI/CD de procesamiento de audio: el modelo cabe en 0,5 GB de repo y puede servirse con `transformers` o servidores compatibles con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en hindi, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB (227 M parametros x 4 bytes), mas overhead de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB, mas overhead.
- VRAM estimada en int8: aproximadamente 0,23 GB, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son validas, aunque el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), servidores compatibles con endpoints de Hugging Face, y en general cualquier runtime que cargue safetensors de Whisper (por ejemplo, `faster-whisper` si se convierte a su formato, aunque no esta documentado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hin-32768` | 227.068.416 | 32.768 | 30 s por ventana | hindi | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | 51.865 | 30 s por ventana | multilingue | apache-2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la informacion | no disponible | 30 s por ventana | multilingue | apache-2.0 | Hugging Face |

El modelo podado ofrece un 6,07 % menos de parametros y un 36,82 % menos de vocabulario que `openai/whisper-small`, a cambio de perder cobertura multilingue. Frente a `whisper-base`, el podado conserva la capacidad del modelo small pero restringida a hindi.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del hindi puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en hindi del vocabulario.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o dominios alejados del entrenamiento.
- No se han publicado metricas de WER ni evaluaciones cuantitativas; la afirmacion de rendimiento "similar al original" no esta respaldada por datos en la model card.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion manual o mediante el pipeline.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo tiene muy pocas descargas (29) y 0 likes en el momento de la consulta, lo que reduce la evidencia empirica de su calidad en produccion.
- No se documenta soporte para cuantizacion especifica ni formatos GGUF; el despliegue en `llama.cpp` u `Ollama` no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hin-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
