# hanzoai/zen-asr

## Resumen

Zen ASR (repositorio `hanzoai/zen-asr`, derivado por finetuning de `zenlm/zen-asr`) es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Hanzo AI, Inc. junto con Zoo Labs Foundation dentro de la suite Zen LM. Su funcion es transcribir audio a texto en ingles y chino, tanto en modo fichero como en streaming, y esta pensado para integrarse en agentes de voz y pipelines de transcripcion.

El modelo se distribuye en formato `safetensors` y se ejecuta con la libreria `transformers` bajo el pipeline `automatic-speech-recognition`. Los metadatos del Hub indican 2.349.217.408 parametros totales (aproximadamente 2,35 mil millones) y un tamano de repositorio de 4,7 GB. La arquitectura declarada en los tags es `qwen3_asr`, lo que lo situa en la familia de modelos de audio construidos sobre la arquitectura de Qwen3.

Su relevancia actual radica en ser una alternativa con licencia Apache-2.0 para transcripcion bilingue (ingles-chino) con soporte de streaming, lo que reduce las restricciones de uso comercial respecto a otros modelos ASR de pesos cerrados o con licencias mas restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (tag declarado en el Hub) |
| Parametros totales | 2.349.217.408 (aprox. 2,35 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo con el tag de arquitectura `qwen3_asr` y el pipeline `automatic-speech-recognition`, ademas de las etiquetas `streaming`, `transcription` y `speech-recognition`. El repositorio se presenta como una edicion empresarial ("Hanzo AI Edition") obtenida mediante finetuning del modelo canonico `zenlm/zen-asr`, segun los metadatos `base_model: zenlm/zen-asr` y `base_model_relation: finetune`.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas mas alla del soporte de streaming y la transcripcion multilingue. Tampoco se detalla la arquitectura interna del codificador de audio ni la del decodificador.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Transcripcion en streaming, segun los tags del modelo.
- Soporte bilingue: ingles (en) y chino (zh).
- Integracion con la libreria `transformers` y con endpoints compatibles (`endpoints_compatible` en los tags).
- Distribucion orientada a entornos empresariales y agenticos (Hanzo Cloud, `api.hanzo.ai`, `hanzo-engine`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y videollamadas en ingles y chino: el modelo convierte el audio grabado en texto para generar actas o buscar contenido por palabras clave, aprovechando el pipeline estandar de `transformers`.
- Agentes de voz en atencion al cliente: al soportar streaming, el modelo puede alimentar transcripciones parciales a un sistema de respuesta en tiempo real para interacciones telefonica o por chat de voz.
- Subtitulado y generacion de transcripciones para contenido multimedia bilingue: util en plataformas que publican contenido en ingles y chino y necesitan transcripciones automatizadas con licencia permisiva.
- Pipeline de accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en aplicaciones internas, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Analisis de llamadas y cumplimiento normativo: transcripcion de grabaciones para auditoria y extraccion de entidades, desplegable en infraestructura propia gracias a la disponibilidad de pesos `safetensors`.
- Integracion en flujos agenticos de Hanzo: el modelo esta preparado para Hanzo Cloud y `api.hanzo.ai`, lo que facilita su uso como componente de entrada de voz en agentes desplegados en esa plataforma.
- Sistemas de busqueda sobre audio: indexacion de grabaciones transcritas para busqueda semantica o por palabras clave en archivos historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,35 B de parametros en `safetensors` a precision completa, el peso del modelo ocupa aproximadamente 4,7 GB; en FP16 rondaria los 4,7 GB de pesos y en cuantizacion de 8 bits unos 2,35 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como la RTX 4090 (24 GB) a precision completa o FP16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y tarjetas con 8 GB o mas en cuantizacion, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (libreria declarada), descarga mediante `hf download hanzoai/zen-asr --local-dir ./zen-asr`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| hanzoai/zen-asr | 2,35 B | no disponible | en, zh | Apache-2.0 | no disponible |
| zenlm/zen-asr (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| zenlm/zen-asr-0.6b | aprox. 0,6 B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo menciona los modelos de la propia familia Zen (modelo base y variante 0.6B); no hay datos de rendimiento ni de otros modelos ASR comparables.

## Limitaciones y advertencias

- Solo se declaran soporte para ingles y chino; el rendimiento en otros idiomas no esta documentado y no deberia asumirse.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en audio ruidoso o con acentos marcados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Al ser un finetuning del modelo canonico `zenlm/zen-asr` orientado a Hanzo Cloud, puede haber diferencias de comportamiento respecto al modelo base no documentadas.
- No se especifican longitudes maximas de audio ni de contexto, por lo que los limites practicos para audios largos no son conocidos.
- La licencia Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; conviene revisar `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen-asr
- Modelo base: https://huggingface.co/zenlm/zen-asr
- Variante 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
