# chinayin/sherpa-onnx-qwen3-asr-0.6B-int8

## Resumen

sherpa-onnx-qwen3-asr-0.6B-int8 es una exportacion a ONNX del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, publicado por el desarrollador chinayin y empaquetado especificamente para el runtime sherpa-onnx (proyecto k2-fsa). No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Qwen (commit 5eb1441, licencia Apache-2.0) a un grafo ONNX en tres etapas (frontend convolucional, encoder y decoder) con cuantizacion int8 dinamica. El objetivo es permitir la inferencia de ASR en CPU sin dependencias de PyTorch, algo relevante para despliegues en produccion, dispositivos embebidos y pipelines de transcripcion de bajo coste.

El modelo base Qwen3-ASR-0.6B pertenece a la familia Qwen3 y esta orientado exclusivamente a transcripcion de voz a texto. Con aproximadamente 0,6 mil millones de parametros, se situa en el rango de los modelos ASR ligeros, lo que permite ejecutarlo en hardware modesto. La exportacion int8 reduce el peso del repositorio a 1,0 GB, con el decoder como componente dominante (721 MiB), seguido del encoder (174 MiB) y el frontend convolucional (42 MiB).

La relevancia de esta ficha radica en que es una pieza de infraestructura mas que un modelo de investigacion: su valor esta en la receta de exportacion reproducible (con build log en GitHub Actions, checksums SHA256 y versionado v26.12.5) y en la integracion directa con la API OfflineRecognizer de sherpa-onnx. Para desarrolladores que necesitan ASR local, determinista y sin GPU, este paquete es un punto de partida concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR, exportado como grafo ONNX en tres etapas (conv_frontend, encoder, decoder) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_total_len=1024 (limite configurado en la exportacion) |
| Tipos de cuantizacion | int8_dynamic (encoder y decoder en int8; frontend convolucional sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx) + tokenizer en formato BPE (vocab.json, merges.txt) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR-0.6B, un sistema de reconocimiento del habla de tipo encoder-decoder. La exportacion separa el pipeline en tres grafos ONNX: un frontend convolucional que transforma la senal de audio en caracteristicas acusticas, un encoder que procesa esas caracteristicas y un decoder autorregresivo que genera la secuencia de tokens de texto. La cuantizacion aplicada es int8 dinamica, con opset 17 y sin datos externos (external_data=False), lo que mantiene los pesos embebidos en los ficheros .onnx. El limite max_total_len=1024 acota la longitud total de la secuencia procesada.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de horas de audio, composicion linguistica, uso de RLHF o fine-tuning supervisado) en la documentacion proporcionada. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en el proceso de exportacion reproducible: el repositorio incluye meta.json con metadatos de build, checksums.sha256 para verificacion de integridad y un build log publico en GitHub Actions (run 47497543375), lo que permite auditar la conversion. La receta de exportacion vive en el repositorio chinayin/sherpa-onnx-models (commit 0711450).

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) offline: transcribe audio a texto sin conexion ni servicios externos.
- Inferencia en CPU: el runtime sherpa-onnx con provider="cpu" esta soportado de forma nativa, sin requerir CUDA.
- Procesamiento por lotes offline: la clase OfflineRecognizer esta disenada para transcripcion no streaming (fichero completo, no tiempo real).
- Integracion con el ecosistema sherpa-onnx: API Python (sherpa_onnx.OfflineRecognizer.from_qwen3_asr) y, por extension del runtime, bindings en C++, C, Java, Kotlin, Go y otros lenguajes que ofrece el proyecto.
- Verificacion de integridad: checksums SHA256 publicados para cada fichero.
- Capacidades multilingues: no disponible (la model card no especifica idiomas).
- Tool calling, agentes, vision, audio generation o modo thinking: no disponibles; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo procesa ficheros de audio completos en modo offline y devuelve texto, adecuado para generar actas automaticas en entornos donde no se permite enviar audio a la nube por motivos de privacidad.
- Subtitulado de video en local: integrado en un pipeline de extraccion de audio (ffmpeg) y posterior llamada a OfflineRecognizer, permite generar subtitulos sin depender de APIs de terceros; el limite de 1024 tokens obliga a segmentar audios largos en fragmentos.
- Asistentes de voz en dispositivos embebidos: al ejecutarse en CPU con pesos int8 y un repositorio de 1,0 GB, es viable en mini-PC, Raspberry Pi de gama alta o portatiles sin GPU, para dictado o comandos de voz.
- Cumplimiento y analisis de llamadas: transcripcion de grabaciones de atencion al cliente en servidores on-premise, con trazabilidad gracias a los checksums y al build log publico que permiten auditar la cadena de suministro del modelo.
- Investigacion en ASR: base reproducible para experimentar con cuantizacion int8, comparar latencia CPU frente al modelo original en PyTorch o evaluar el impacto de max_total_len en la calidad de transcripcion.
- Pipelines de accesibilidad: conversion de contenido hablado (podcasts, clases grabadas) a texto indexable, ejecutada en lotes nocturnos en un servidor CPU para reducir costes frente a GPU.
- Prototipado rapido de aplicaciones de voz: la API de una sola llamada de sherpa-onnx reduce el tiempo de integracion; util para validar una idea de producto de transcripcion antes de invertir en infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones con otros sistemas ASR.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta pensado para inferencia en CPU (provider="cpu" en el ejemplo oficial).
- RAM estimada: el conjunto de pesos int8 ocupa aproximadamente 937 MiB (42,1 + 721,0 + 174,1 MiB); se recomienda al menos 2-4 GB de RAM libre para el runtime, el tokenizer y los buffers de audio.
- GPU recomendadas: no aplica para el flujo documentado; el runtime sherpa-onnx soporta otros providers, pero esta exportacion se valida con CPU.
- Cabe en hardware consumer: si, en cualquier portatil o mini-PC moderno; tambien en dispositivos ARM de gama alta.
- Opciones de despliegue: sherpa-onnx (Python, C++, C, Java, Kotlin, Go y otros bindings del proyecto k2-fsa). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio. El modo offline implica que la latencia crece con la longitud del fichero, acotada por max_total_len=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sherpa-onnx-qwen3-asr-0.6B-int8 (este) | 0,6 B | max_total_len=1024 | ONNX int8 | Apache-2.0 | Exportacion para sherpa-onnx, inferencia en CPU |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6 B | no disponible | safetensors (PyTorch) | Apache-2.0 | Modelo original; requiere PyTorch y posiblemente GPU |
| Whisper large-v3 (referencia de categoria) | ~1,55 B | 30 s de audio por ventana | safetensors, GGUF, ONNX | MIT | ASR multilingue ampliamente adoptado; datos de esta ficha no verificados en la fuente proporcionada |
| Whisper small (referencia de tamano) | ~244 M | 30 s de audio por ventana | safetensors, GGUF, ONNX | MIT | Alternativa ligera; datos no verificados en la fuente proporcionada |

La comparacion con Whisper se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes. No debe evaluarse como un LLM.
- Idiomas no documentados: la model card no especifica que lenguas soporta; es imprescindible validar el idioma objetivo antes de produccion.
- Limite de longitud: max_total_len=1024 acota la secuencia total; audios largos deben segmentarse, con el riesgo de cortes en palabras y perdida de contexto entre fragmentos.
- Cuantizacion int8: puede degradar el WER frente al modelo original en dominios ruidosos o con acentos marcados; se recomienda medir el impacto en el corpus propio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER) en la informacion disponible; cualquier afirmacion de rendimiento seria especulativa.
- Riesgo de alucinacion en ASR: como todo sistema encoder-decoder, puede generar texto plausible en segmentos de silencio o ruido; conviene aplicar deteccion de actividad de voz (VAD) previa.
- Sesgos: no documentados; dependen del corpus de entrenamiento del modelo base, desconocido en esta ficha.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero exige conservar el aviso de licencia y el aviso de cambios; al ser una obra derivada, deben mantenerse las atribuciones a Qwen y a chinayin.
- Cadena de suministro: aunque se publican checksums y build log, conviene verificar los SHA256 antes de desplegar y fijar la revision v26.12.5 en produccion para evitar cambios inesperados.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/chinayin/sherpa-onnx-qwen3-asr-0.6B-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Revision concreta del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Repositorio de exportacion: https://github.com/chinayin/sherpa-onnx-models
- Build log (GitHub Actions): https://github.com/chinayin/sherpa-onnx-models/actions/runs/47497543375
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
