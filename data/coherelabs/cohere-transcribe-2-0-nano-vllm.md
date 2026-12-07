# CohereLabs/cohere-transcribe-2.0-nano-vllm

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. Esta ficha corresponde a la variante empaquetada especificamente para su despliegue con vLLM, con los mismos pesos que el modelo base CohereLabs/cohere-transcribe-2.0-nano pero reorganizados en el formato que lee el motor de inferencia vLLM. El modelo resuelve la transcripcion de audio a texto en 14 idiomas, con soporte opcional de marcas de tiempo a nivel de palabra, y esta pensado para servir cargas de trabajo de transcripcion concurrentes de alta capacidad.

Con aproximadamente 456 millones de parametros totales, se trata de un modelo compacto orientado a eficiencia en produccion. Su relevancia actual radica en su integracion nativa con vLLM mediante la imagen Docker oficial `vllm/vllm-openai:cohere-asr-v2`, que expone un endpoint compatible con la API OpenAI (`/v1/audio/transcriptions`). Esto permite desplegar transcripcion a escala con batching dinamico, CUDA graphs y kernels optimizados, sin necesidad de adaptar infraestructura propia.

La licencia Apache 2.0 facilita su adopcion tanto en proyectos comerciales como de investigacion. El repositorio ocupa 0,9 GB e incluye pesos en formato safetensors, con la etiqueta de modelo cuantizado respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; detalles en la model card del modelo base) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio maximo por peticion configurable; por defecto se admiten decodificaciones de hasta 4.000 s y clips de hasta 700 MB) |
| Tipos de cuantizacion | no disponible (el repositorio se etiqueta como `quantized` respecto al base, pero no se especifica el esquema) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout vLLM) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, atencion, etc.); la model card remite al modelo base CohereLabs/cohere-transcribe-2.0-nano para la descripcion tecnica completa. Se sabe que es un modelo de reconocimiento automatico del habla con capacidad de generar transcripciones y marcas de tiempo a nivel de palabra, y que la variante aqui descrita es un reempaquetado de pesos para vLLM, no un modelo reentrenado.

El despliegue en vLLM incorpora optimizaciones de inferencia: kernels en C para RMSNorm, RoPE y SiLU-and-mul, CUDA graphs con captura hasta tamano de lote 1.024, y un presupuesto de 16.384 tokens por paso con hasta 1.024 secuencias concurrentes. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Transcripcion de audio a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Generacion de marcas de tiempo a nivel de palabra mediante `response_format=verbose_json` y `timestamp_granularities[]=word`.
- Servicio via API compatible con OpenAI (`/v1/audio/transcriptions`), lo que facilita integracion con clientes existentes.
- Procesamiento concurrente de hasta 1.024 secuencias con batching dinamico.
- Preprocesamiento de audio paralelo con multiples workers (configurable, por defecto 3).
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo procesa audios largos (hasta 4.000 s por defecto) y devuelve marcas de tiempo por palabra, utiles para generar subtitulos sincronizados y actas.
- Subtitulado automatico de video: la salida `verbose_json` con timestamps por palabra permite construir ficheros SRT/VTT de forma directa.
- Atencion al cliente con analitica de voz: transcripcion masiva de grabaciones de llamadas para busqueda, clasificacion y control de calidad, aprovechando el batching de hasta 1.024 secuencias.
- Generacion de actas y busqueda en archivos de audio: indexacion de podcasts o archivos corporativos multilingues en los 14 idiomas soportados.
- Pipelines de accesibilidad: conversion de contenido hablado a texto para personas con discapacidad auditiva, con despliegue self-hosted sobre GPU.
- Investigacion en linguistica y analisis de corpus orales: transcripcion por lotes de datasets multilingues con marcas temporales para alineacion forzada.
- Integracion en plataformas de notas: backend ASR detras de una API OpenAI-compatible, sustituible por otros proveedores sin cambiar el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al modelo base CohereLabs/cohere-transcribe-2.0-nano para resultados de evaluacion e informe tecnico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 456 M de parametros, los pesos en precision completa ocupan del orden de 1-2 GB, por lo que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria; para maximizar throughput con 1.024 secuencias concurrentes se recomiendan aceleradores de datacenter (A100, H100). En GPUs de consumo (RTX 4090, 3090, etc.) es viable reducir `--max-num-seqs`.
- Cabe en GPU de consumo: si, dado el tamano del modelo; el limite practico lo marca el numero de secuencias concurrentes y el tamano de audio.
- Opciones de despliegue: imagen Docker oficial `vllm/vllm-openai:cohere-asr-v2` con los flags documentados (`--max-num-seqs 1024`, `--max-num-batched-tokens 16384`, `--gpu-memory-utilization 0.9`, kernels C para RMSNorm/RoPE/SiLU, CUDA graphs hasta lote 1.024). Tambien puede usarse con `transformers` segun el modelo base.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la duracion del audio y la concurrencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas ASR.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo ASR multilingue, es previsible un rendimiento desigual entre idiomas, sin datos publicados al respecto.
- Riesgo de alucinacion en audio ruidoso, con acentos marcados o con solapamiento de hablantes; no hay evaluaciones publicadas en la informacion disponible.
- Limite de audio por peticion configurable (por defecto 4.000 s de decodificacion y 700 MB por fichero); audios mas largos requieren ajustar variables de entorno o dividir el fichero.
- El repositorio solo contiene los pesos en formato vLLM; para uso con `transformers` debe acudirse al modelo base.
- La etiqueta `quantized` respecto al base sugiere una posible perdida de precision frente al original, sin que se especifique el esquema de cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la imagen Docker de vLLM.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto del repositorio.

## Enlaces

- Repositorio Hugging Face (variante vLLM): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano-vllm
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Contacto: labs@cohere.com
