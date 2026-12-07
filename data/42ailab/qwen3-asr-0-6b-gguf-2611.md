# 42ailab/Qwen3-ASR-0.6B-GGUF-2611

## Resumen

Qwen3-ASR-0.6B es el escalon pequeno de la familia de modelos de reconocimiento automatico del habla (ASR) de Qwen, desarrollada por el equipo Qwen de Alibaba y publicada bajo licencia Apache-2.0. El modelo convierte grabaciones de audio en texto y esta disenado para entornos con recursos limitados, lo que lo hace apto para despliegue en equipos de consumo y en el borde. Esta ficha cubre la version GGUF preparada por 42ailab para el cliente 42model.

El repositorio analizado no contiene pesos originales, sino una conversion a formato GGUF realizada por ggml-org y republicada byte a byte por 42ailab. Se trata de la release 2611: el 25 de noviembre de 2026 ggml-org sustituyo en el repositorio original los dos ficheros con los mismos nombres pero contenido distinto, y este repositorio aloja los bytes nuevos. La version anterior permanece en el repositorio `42ailab/Qwen3-ASR-0.6B-GGUF`.

La relevancia practica del modelo esta en su tamano: 751.632.384 parametros totales y un repositorio de 1,0 GB, con pesos cuantizados en Q8_0 (767,5 MiB) mas un proyector de audio tambien en Q8_0 (204,5 MiB). El modelo se distribuye como pareja de ficheros: los pesos del modelo y el proyector multimodal que procesa el audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con proyector de audio multimodal; detalles de la arquitectura no publicados en la informacion disponible) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: `Qwen3-ASR-0.6B-Q8_0.gguf` y `mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la estructura de ficheros se deduce un diseno de dos componentes: un modelo principal de 0,6B parametros y un proyector multimodal (`mmproj`) que adapta las representaciones del audio al espacio del modelo. El tag `conversational` y el pipeline `automatic-speech-recognition` confirman que el uso previsto es la transcripcion de voz, presumiblemente con capacidad de interaccion conversacional. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio no esta en el modelo, sino en el empaquetado: los ficheros GGUF estan fijados a digests sha256 concretos (`05c9e10c...` para los pesos y `3b5e371a...` para el proyector), de modo que el contenido no cambia aunque el repositorio original se renombre, se elimine o se reemplacen sus ficheros in situ. Esta es precisamente la razon de ser de la release 2611.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto.
- Procesamiento de audio mediante proyector multimodal dedicado.
- Modo conversacional segun los tags del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion en servicios de inferencia.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, matematicas ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo de 0,6B cabe en un portatil y permite transcribir grabaciones localmente sin enviar audio a terceros, lo que simplifica el cumplimiento de privacidad.
- Subtitulado de contenido audiovisual: al ser un modelo ligero, puede ejecutarse en paralelo con otras tareas del pipeline de edicion y generar subtitulos en lote.
- Dictado en aplicaciones de escritorio: la integracion en el cliente 42model mediante `42model download qwen3-asr-plus:0.6b` facilita el despliegue de dictado en la propia maquina del usuario.
- Atencion al cliente con transcripcion de llamadas: el modelo puede convertir grabaciones de llamadas en texto para su analisis posterior o para alimentar un sistema de resumenes.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo de podcasts o grabaciones para construir un indice de texto consultable.
- Prototipado e investigacion en ASR: su tamano reducido y su licencia Apache-2.0 lo hacen util como linea base para experimentos de ajuste fino o para comparar con modelos mayores.
- Despliegue en el borde o en dispositivos con poca memoria: con unos 972 MiB de pesos en Q8_0, es viable en entornos donde un modelo ASR de mayor tamano no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 972 MiB (767,5 MiB del modelo mas 204,5 MiB del proyector) en Q8_0; con overhead de contexto y buffers de audio, un presupuesto de 1,5 a 2 GB de memoria es razonable, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna deberia ser suficiente.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano de los pesos.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, entre otros); el repositorio declara compatibilidad con endpoints. No se confirma soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (esta ficha) | 751.632.384 | no disponible | Apache-2.0 | GGUF Q8_0 | Version 2611 con digests fijados |
| Qwen3-ASR-0.6B (release anterior) | 751.632.384 | no disponible | Apache-2.0 | GGUF Q8_0 | Bytes anteriores al reemplazo del 25-11-2026 |
| Otros modelos ASR de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion consultada.

## Limitaciones y advertencias

- El repositorio no contiene pesos originales: es una republicacion de la conversion GGUF de ggml-org, por lo que cualquier problema de la conversion es atribuible al conversor, no a 42ailab.
- La release 2611 sustituye ficheros con los mismos nombres que la release anterior; quien haya descargado antes del 25 de noviembre de 2026 debe verificar los digests sha256 para saber que version tiene.
- Solo se publica cuantizacion Q8_0; no hay variantes Q4, Q5 ni de menor precision en este repositorio.
- No se documentan los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas sin evaluacion propia.
- No hay datos publicados de benchmarks, tasas de error de transcripcion ni comportamiento en audio con ruido, acentos o solapamiento de hablantes.
- Riesgo de alucinacion en pasajes de audio ambiguos o silencios: es un comportamiento conocido en modelos ASR y no se ha cuantificado para este modelo.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de un fichero LICENSE en el repositorio oficial de Qwen (segun la propia model card) obliga a revisar la procedencia de la licencia antes de un despliegue en produccion.
- El modelo esta pensado para transcripcion; no debe usarse como sustituto de un LLM general para tareas de razonamiento o generacion de codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/42ailab/Qwen3-ASR-0.6B-GGUF-2611
- Release anterior: https://huggingface.co/42ailab/Qwen3-ASR-0.6B-GGUF
- Conversion original de ggml-org (ModelScope): https://www.modelscope.cn/models/ggml-org/Qwen3-ASR-0.6B-GGUF
- Mismo repositorio en ModelScope: https://modelscope.cn/models/42ailab/Qwen3-ASR-0.6B-GGUF-2611
- Sitio del mantenedor: https://42ailab.com
- Cliente 42model: https://42model.com
- Repositorio oficial de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
