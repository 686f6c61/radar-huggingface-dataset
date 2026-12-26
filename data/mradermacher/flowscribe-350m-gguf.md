# mradermacher/FlowScribe-350M-GGUF

## Resumen

FlowScribe-350M-GGUF es la distribucion en formato GGUF de FlowScribe-350M, un modelo de lenguaje de 340.332.224 parametros (aproximadamente 350M) orientado a tareas de dictado y limpieza de texto (speech-to-text y text-cleanup, segun las etiquetas de la model card). Esta version concreta ha sido cuantizada y publicada por mradermacher a partir del modelo base Abdullahu5mani/FlowScribe-350M, con licencia Apache 2.0.

El modelo esta etiquetado como perteneciente a la familia "granite" y con el tag "taurscribe", y su model card lo declara como modelo conversacional para ingles (`language: en`). Su interes practico radica en que, al tratarse de un modelo de 350M de parametros en GGUF, puede ejecutarse en hardware de consumo muy modesto, incluso en CPU, lo que lo hace adecuado para pipelines de posprocesado de transcripciones o limpieza de texto dictado en local.

La publicacion es reciente (creada el 23 de diciembre de 2026) y cuenta con 506 descargas y 0 likes en el momento de redactar esta ficha. La informacion publica disponible es escasa: no se detallan arquitectura concreta, longitud de contexto ni datos de entrenamiento, por lo que varios campos de la ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como familia "granite", libreria transformers) |
| Parametros totales | 340.332.224 (~350M) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (cuantizaciones estaticas, sin imatrix/weighted) |
| Idiomas soportados | Ingles (segun la model card; el campo "languages" del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con pesos originales de tipo transformer disponibles en el modelo base |

## Arquitectura y entrenamiento

La model card no ofrece detalles sobre la arquitectura interna mas alla del tag "granite" y la referencia a la libreria `transformers`. Por convencion, "granite" remite a arquitecturas transformer de tipo decoder-only, pero esta ficha no puede confirmar dimensiones, numero de capas, atencion ni estrategia de entrenamiento porque no aparecen en la informacion proporcionada.

Tampoco se documenta el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de ajuste por refuerzo (RLHF/DPO). Lo unico verificable es que la publicacion es una cuantizacion estatica del modelo base Abdullahu5mani/FlowScribe-350M realizada con el flujo habitual de mradermacher (convert_type: hf, quantize_version: 2), sin cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles orientada a dictado y limpieza de texto (text-cleanup): correccion, puntuacion y normalizacion de transcripciones.
- Perfil conversacional, segun el tag "conversational" del Hub.
- Uso previsto en pipelines de speech-to-text como etapa de posprocesado del texto reconocido.
- No consta soporte explicito de tool calling, function calling ni razonamiento en varios pasos.
- No consta soporte multimodal (vision, audio) ni modo de razonamiento extendido: el modelo es de texto y el procesamiento de audio se delega en un sistema externo de transcripcion.
- Capacidades multilingues no confirmadas: la model card declara solo ingles.

## Casos de uso

- Posprocesado de transcripciones automaticas: tras un motor ASR, el modelo recibe el texto bruto y aplica puntuacion, mayusculas y correccion de muletillas, aprovechando su caracter de limpieza de texto y su bajo coste computacional.
- Limpieza de dictado en aplicaciones de escritorio: al caber en GPU de consumo y en CPU, puede integrarse en herramientas locales de dictado sin depender de la nube, manteniendo los datos del usuario en el dispositivo.
- Notas de voz a texto estructurado: conversion de dictados en apuntes con formato elemental (listas, separacion de frases) para aplicaciones de notas y productividad.
- Subtitulado y actas de reuniones: refinado de salida ASR en tiempo casi real mediante cuantizaciones Q4_K_S o Q8_0, con latencia baja por el tamano reducido del modelo.
- Sistemas embebidos y edge: despliegue en dispositivos con pocos recursos (Raspberry Pi, portatiles sin GPU) gracias a los ficheros de 0,3 GB en Q2_K-Q4_K.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a f16) para medir el compromiso calidad/tamano en una tarea concreta de limpieza de texto antes de adoptar una cuantizacion en produccion.
- Filtro previo en pipelines de datos: normalizacion de texto dictado en lotes para conjuntos de datos de habla antes de su anotacion o indexado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K-Q4_K) y 0,5 GB (Q8_0) segun la tabla de cuantizaciones del repositorio; la variante f16 ocupa 0,8 GB. El repositorio completo ocupa 3,2 GB, pero solo se descarga el fichero de la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM; no requiere A100, H100 ni RTX 4090. Encaja en GTX 1050/1650, RTX 3060 y superiores, y tambien en iGPU modernas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de la ultima decada; tambien es viable en CPU por su tamano.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, kobold.cpp) son los caminos naturales para GGUF; el modelo base puede usarse con transformers; vLLM y TGI no se mencionan en la informacion disponible para esta variante GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano (350M) y las cuantizaciones Q4, se espera una generacion muy rapida en hardware de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FlowScribe-350M-GGUF | ~350M | no disponible | GGUF | Apache 2.0 | Cuantizacion de Abdullahu5mani/FlowScribe-350M; orientado a dictado y limpieza de texto en ingles |
| Abdullahu5mani/FlowScribe-350M | ~350M | no disponible | transformers | Apache 2.0 (segun el Hub) | Modelo base sin cuantizar |
| no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para comparar con alternativas concretas |

## Limitaciones y advertencias

- La model card no documenta sesgos; al desconocerse el corpus de entrenamiento, no es posible evaluar sesgos de genero, etnicos o culturales.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje de 350M; en tareas de limpieza de texto conviene validar la salida frente al texto original para evitar alteraciones de contenido.
- El modelo declara estar orientado al ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- No se documenta la longitud de contexto, lo que impide planificar usos con entradas largas.
- Las cuantizaciones Q2_K y Q3_K_S/Q3_K_M degradan la calidad; la propia tabla del repositorio anota "lower quality" en Q3_K_M. Se recomienda Q4_K_S, Q4_K_M o Q8_0 para uso real.
- No hay cuantizaciones imatrix/ponderadas publicadas por el autor de la cuantizacion, lo que puede penalizar la calidad frente a alternativas equivalentes del ecosistema.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene conservar los avisos de licencia del modelo base y de la cuantizacion.
- La publicacion es muy reciente (23 de diciembre de 2026) y cuenta con 0 likes y pocas descargas: no hay validacion independiente de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FlowScribe-350M-GGUF
- Modelo base: https://huggingface.co/Abdullahu5mani/FlowScribe-350M
- Tabla resumen de cuantizaciones (enlace de la model card): https://hf.tst.eu/model#FlowScribe-350M-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de la cuantizacion: https://www.nethype.de/
