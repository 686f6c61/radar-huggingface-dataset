# alphaedge-ai/whisper-small-eng-16384

## Resumen

`whisper-small-eng-16384` es una version recortada (trimming) de `openai/whisper-small`, publicada por alphaedge-ai, optimizada exclusivamente para transcripcion de voz en ingles. El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens (una reduccion del 68,41%) mediante la eliminacion de los tokens poco frecuentes en ingles, lo que se traduce en un modelo un 11,27% mas pequeno en numero de parametros (214,5 millones frente a 241,7 millones) y una huella de memoria notablemente inferior.

La relevancia de esta variante radica en el despliegue en entornos con recursos limitados: al conservar la arquitectura y el comportamiento del Whisper-small original pero con una matriz de embeddings y una capa de salida mas pequenas, permite servir transcripcion en ingles con menos VRAM y menor tamano de artefacto (0,4 GB en el repositorio). Es un modelo de tipo encoder-decoder basado en transformer, con una ventana de audio estandar de Whisper de 30 segundos por segmento, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para casos de uso monolingues en ingles; el propio autor advierte de que el rendimiento puede degradarse en otros idiomas, ya que se eliminaron tokens no habituales en la lengua seleccionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper de 30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder que procesa espectrogramas log-Mel de 80 canales a 16 kHz y un decoder autorregresivo que genera tokens de texto, con atencion encoder-decoder. No se ha reentrenado desde cero: es una derivacion por trimming de `openai/whisper-small`, en la que se recorta el vocabulario del tokenizer y se eliminan las filas y columnas correspondientes de las matrices de embeddings y de la proyeccion de salida.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens poco frecuentes en ingles y descartandolos hasta dejar un vocabulario de 16.384 entradas. El resultado reduce el tamano del modelo un 11,27% y el vocabulario un 68,41%. No se dispone de informacion sobre datos de entrenamiento adicionales, ajuste fino, RLHF ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles a partir de audio muestreado a 16 kHz.
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de transformers.
- Soporte de tareas de transcripcion y traduccion heredadas de Whisper (la model card muestra `task: transcribe`; la traduccion a ingles no esta verificada para este recorte).
- Compatible con inferencia por lotes y con el ecosistema transformers (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `pipeline`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de speech-to-text.
- Capacidad multilingue limitada: solo ingles; el autor advierte de posible degradacion en otros idiomas.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo convierte audio de 16 kHz en texto con una huella de memoria reducida, adecuado para servicios internos que procesan grabaciones en batch sin GPU de gran capacidad.
- Subtitulado automatico de contenido en ingles: integrado en un pipeline que segmenta audio en ventanas de 30 segundos y encadena las transcripciones, aprovechando el menor tamano del modelo para ejecutarse en servidores modestos.
- Asistentes de voz en aplicaciones de atencion al cliente: como componente ASR previo a un LLM, el modelo transcribe la intervencion del usuario en ingles con baja latencia y bajo consumo de VRAM.
- Procesamiento de notas de voz en aplicaciones moviles o de escritorio: el repositorio de 0,4 GB y los 214 millones de parametros permiten despliegue en equipos con GPU consumer o incluso en CPU con cuantizacion.
- Analitica de grabaciones de centros de llamadas: transcripcion masiva en ingles para alimentar busquedas, resumenes y clasificacion posterior, donde el ahorro de memoria por instancia permite mayor densidad de workers.
- Accesibilidad y dictado por voz: transcripcion en tiempo casi real de dictado en ingles en herramientas de productividad, con integracion directa mediante el pipeline de transformers.
- Generacion de datasets etiquetados: conversion de corpus de audio en ingles a texto para entrenar o evaluar otros modelos, aprovechando la compatibilidad con el ecosistema transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" con 16.384 tokens y una huella de memoria menor, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,9 GB para 214,5 millones de parametros, mas el overhead de activaciones y del procesador de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB de pesos.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,25 GB; con 4 bits, aproximadamente 0,15 GB (estimaciones genericas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Tambien es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y en general cualquier runtime que cargue safetensors de Whisper; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-eng-16384 | 214,5 M | 16.384 | en | apache-2.0 | Version trimmed de whisper-small, 11,27% mas pequena |
| openai/whisper-small | 241,7 M | 51.865 | multilingue | apache-2.0 | Modelo base original, mayor vocabulario y soporte multilingue |
| openai/whisper-base | ~74 M | 51.865 | multilingue | apache-2.0 | Alternativa mas ligera pero con menor precision esperada |
| openai/whisper-medium | ~769 M | 51.865 | multilingue | apache-2.0 | Alternativa de mayor calidad con mucho mayor coste de memoria |

La comparativa se basa en datos publicos de los modelos originales de Whisper; no se dispone de cifras de rendimiento especificas del modelo trimmed frente a sus alternativas.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del ingles: el recorte de vocabulario elimina tokens poco frecuentes en ingles, por lo que la transcripcion en otras lenguas puede fallar o producir texto incorrecto.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o audio ruidoso.
- Ventana de audio limitada a 30 segundos por segmento; audios mas largos requieren segmentacion externa.
- No es un modelo de proposito general: no admite tool calling, agentes ni razonamiento; su unica tarea es speech-to-text.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- El modelo tiene un uso muy bajo en el Hub (29 descargas, 0 likes) y no se han publicado evaluaciones independientes; para produccion se recomienda validar el WER en el dominio concreto antes de desplegarlo.
- El proceso de trimming puede introducir diferencias sutiles en la tokenizacion de nombres propios, siglas o terminos tecnicos en ingles que contuvieran tokens eliminados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-eng-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
