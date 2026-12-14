# alphaedge-ai/whisper-small-dan-16384

## Resumen

`alphaedge-ai/whisper-small-dan-16384` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-small`, especializada en danes. El autor, alphaedge-ai, ha aplicado la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizer de 51.865 a 16.384 tokens, eliminando los tokens poco frecuentes en danes. El resultado es un modelo un 11,27% mas pequeno en numero de parametros (214.485.504 frente a 241.734.912 del original) y con una huella de memoria notablemente inferior, manteniendo una arquitectura y un comportamiento esperados similares al modelo base para el idioma objetivo.

La relevancia de este tipo de poda radica en que permite desplegar ASR en entornos con recursos limitados (edge, CPU, GPUs de gama baja) sin renunciar a la calidad del modelo original en el idioma de interes. Al reducir el vocabulario, se disminuyen el tamano de la matriz de embeddings y de la capa de salida, que en Whisper representan una parte significativa de los parametros totales. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con endpoints de inferencia.

Es importante senalar que el modelo esta optimizado exclusivamente para danes: los tokens eliminados durante el trimming eran los no utilizados en ese idioma, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa. El repositorio ocupa aproximadamente 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | danes (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder disenado para reconocimiento automatico del habla, entrenado originalmente con supervision debil a gran escala sobre pares audio-transcripcion. Whisper opera sobre espectrogramas Mel de 80 canales y ventanas de audio de 30 segundos, y genera texto autoregresivamente a traves del decoder.

Sobre ese modelo base, alphaedge-ai aplica la tecnica de trimming de vocabulario. El proceso consiste en analizar un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del tokenizer de Whisper realmente utilizados en danes, y reconstruir el tokenizer y las matrices de embeddings y de salida conservando solo esos 16.384 tokens. Esto reduce el vocabulario un 68,41% y el numero total de parametros un 11,27%. No se documenta en la model card si hubo reentrenamiento adicional tras el trimming ni si se aplicaron tecnicas de RLHF o DPO; el proceso descrito es exclusivamente de poda del vocabulario.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en danes.
- Traduccion de audio a texto en danes (tarea `translate` de Whisper, aunque el modelo esta optimizado para transcripcion).
- Procesamiento de audio en ventanas de 30 segundos, con la capacidad de manejar audio mas largo mediante segmentacion.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal mas alla del ASR estandar de Whisper.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en danes: el modelo puede transcribir audio de 30 segundos por ventana y encadenar segmentos para reuniones largas, con una huella de memoria reducida que facilita el despliegue en servidores modestos.
- Subtitulado automatico de contenido audiovisual danes: integrado en un pipeline de procesamiento de video, el modelo genera transcripciones que se sincronizan con marcas de tiempo para producir subtitulos.
- Atencion al cliente con voz en danes: el modelo puede alimentar un sistema de analitica de llamadas o de transcripcion de conversaciones para su posterior analisis, aprovechando su menor consumo de memoria frente al Whisper-small original.
- Aplicaciones en dispositivos edge o embebidos: al ser un 11,27% mas pequeno y con vocabulario reducido, es adecuado para despliegue en CPU o GPUs de gama baja donde el modelo original no cabria con holgura.
- Generacion de actas y notas a partir de grabaciones: transcripcion de entrevistas o sesiones de trabajo en danes para su posterior resumen con un LLM.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de audio danes en aplicaciones de asistencia, con menor coste computacional.
- Investigacion en ASR de bajo recurso: el modelo sirve como punto de partida para experimentos de trimming y comparacion de eficiencia en idiomas especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "deberia rendir de forma similar al original" en danes, pero no aporta cifras de WER, MMLU ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214.485.504 parametros en fp32 serian aproximadamente 0,86 GB solo de pesos, y en fp16 aproximadamente 0,43 GB, mas el overhead de activaciones y del feature extractor.
- GPU recomendadas: no disponible en la model card; por tamano, cabria en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; no se documentan otras opciones como vLLM, llama.cpp u Ollama (Whisper no es un modelo de texto generativo estandar, por lo que estas herramientas no aplican directamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-dan-16384 | 214.485.504 | 16.384 | danes | Apache 2.0 | Version podada para danes |
| openai/whisper-small | 241.734.912 | 51.865 | multilingue | Apache 2.0 | Modelo base original |
| openai/whisper-base | 74 M (aprox.) | 51.865 | multilingue | Apache 2.0 | Mas pequeno pero menos preciso |
| openai/whisper-medium | 769 M (aprox.) | 51.865 | multilingue | Apache 2.0 | Mayor calidad, mucho mas pesado |

Los datos de parametros de whisper-base y whisper-medium son aproximados y no provienen de la informacion proporcionada; se incluyen solo como referencia de categoria. No se dispone de comparativas de rendimiento (WER) en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para danes; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no usados en danes.
- Riesgo de alucinacion en transcripciones con audio ruidoso o silencios, comportamiento comun en modelos Whisper.
- No se documentan sesgos especificos, pero hereda los sesgos del modelo base `openai/whisper-small` y del corpus de mineria utilizado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base.
- No se documenta si el trimming introduce regresiones en tareas de traduccion o en audio con code-switching.
- El modelo tiene muy pocas descargas (26) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se han publicado benchmarks que respalden la afirmacion de rendimiento similar al original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-dan-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
