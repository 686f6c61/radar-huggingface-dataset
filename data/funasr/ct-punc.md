# funasr/ct-punc

## Resumen

CT-Punc es un modelo de restauracion de puntuacion desarrollado por el equipo de FunASR (perteneciente al ecosistema ModelScope). Su tarea consiste en insertar signos de puntuacion en transcripciones de texto sin puntuar, tipicamente generadas por sistemas de reconocimiento automatico del habla (ASR), en chino o en ingles. Resuelve un problema muy concreto de los pipelines de ASR: las salidas de los reconocedores suelen carecer de puntuacion, lo que dificulta la legibilidad y el procesamiento posterior del texto.

El modelo se distribuye a traves de la libreria `funasr` y la pipeline de Hugging Face es `text-classification`, ya que la tarea se formula como clasificacion por token (predecir si corresponde insertar un signo de puntuacion y cual). El repositorio ocupa aproximadamente 1,1 GB y se publica bajo licencia Apache 2.0, lo que permite uso comercial. Es relevante porque permite post-procesar transcripciones sin necesidad de descargar un reconocedor de audio completo, y se integra como `punc_model` en los pipelines de Paraformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificacion de texto de FunASR; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos gestionados por la libreria `funasr`; el repo ocupa 1,1 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones) ni los datos de entrenamiento empleados (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo unico que se indica es que la pipeline declarada es `text-classification` y que la tarea consiste en restaurar puntuacion en transcripciones en chino o ingles.

El modelo se integra en el ecosistema FunASR como un modulo de post-procesado de texto: recibe una cadena de transcripcion sin puntuar y devuelve la misma cadena con signos de puntuacion insertados. En el ejemplo de la model card, la entrada "我们今天讨论三个议题首先是产品发布其次是市场策略最后是团队建设" se transforma en "我们今天讨论三个议题，首先是产品发布，其次是市场策略，最后是团队建设。", lo que muestra que el modelo inserta comas y punto final de forma contextual.

## Capacidades

- Restauracion de puntuacion en transcripciones de texto en chino y en ingles.
- Clasificacion por token para decidir la insercion de signos de puntuacion.
- Funcionamiento en CPU sin necesidad de descargar un reconocedor de audio.
- Integracion como `punc_model` en pipelines de ASR de FunASR (por ejemplo, Paraformer).
- Procesamiento de texto plano como entrada y devolucion de texto puntuado como salida.
- No se documentan capacidades de generacion libre, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Post-procesado de transcripciones ASR: tras ejecutar un reconocedor como Paraformer, se pasa la salida por CT-Punc para obtener texto legible con comas y puntos, mejorando la calidad del resultado final.
- Subtitulado automatico: las transcripciones de video o audio se puntuan antes de generar subtitulos, lo que facilita la lectura y el ajuste de segmentos.
- Generacion de actas y notas de reunion: transcripciones de reuniones en chino o ingles se convierten en texto estructurado y legible para su posterior resumen o archivado.
- Preprocesado para modelos de lenguaje: antes de alimentar un LLM con una transcripcion, se restaura la puntuacion para mejorar la comprension y la calidad de las respuestas.
- Indexacion y busqueda de contenido hablado: el texto puntuado mejora la segmentacion en frases y la recuperacion de fragmentos relevantes en sistemas de busqueda sobre audio transcrito.
- Atencion al cliente basada en voz: las transcripciones de llamadas se puntuan antes de almacenarlas o analizarlas, facilitando la revision por parte de agentes humanos y el analisis de sentimiento.
- Pipelines de accesibilidad: conversion de audio a texto puntuado para personas con discapacidad auditiva, con una legibilidad superior a la de una transcripcion sin signos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo puede ejecutarse en CPU, segun la propia model card (`device="cpu"`).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles; al ser un modelo de clasificacion de texto, no requiere GPU de gama alta.
- Cabe en GPU consumer: si, aunque no se especifican modelos concretos; el uso documentado es en CPU.
- Opciones de despliegue: libreria `funasr` con `AutoModel`, integracion en pipelines de FunASR (por ejemplo, como `punc_model` junto a Paraformer). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias de ejecucion: PyTorch, TorchAudio, `huggingface_hub`, `soundfile` y `funasr`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, CT-Punc se posiciona como modulo de puntuacion dentro del ecosistema FunASR, mientras que otras alternativas de restauracion de puntuacion para chino e ingles no se han documentado en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CT-Punc (funasr/ct-punc) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, libreria funasr |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documenta soporte para otros idiomas.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinacion: al ser un modelo de clasificacion de puntuacion, no genera contenido nuevo, pero puede insertar signos incorrectos en textos ambiguos o mal transcritos.
- No se documenta la longitud maxima de contexto; las entradas muy largas podrian requerir segmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y distribucion de la licencia.
- Para produccion, es necesario validar la calidad de la puntuacion en el dominio concreto (por ejemplo, jerga tecnica o nombres propios) antes de desplegarlo.
- El modelo esta pensado para texto ya transcrito; no realiza reconocimiento de audio por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/ct-punc
- Repositorio FunASR en GitHub: https://github.com/modelscope/FunASR
- Guia de implementacion (Python API): https://www.funasr.com/en/docs/python-api.html
- Pipeline Paraformer (uso conjunto con `punc_model`): https://huggingface.co/funasr/paraformer-zh#transcribe-with-speaker-labels
