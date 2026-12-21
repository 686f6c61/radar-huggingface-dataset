# lerovel/Muse-Glimmer-1.5-30B-exl3-3.0bpw-hq

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.0bpw-hq es una cuantizacion EXL3 de 3,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario lerovel en Hugging Face. El modelo base es un modelo de tipo image-text-to-text (entrada de imagen y texto, salida de texto) orientado a conversacion, y esta cuantizacion reduce su huella de memoria para permitir su despliegue en GPUs de gama consumer.

La cuantizacion se ha generado con ExLlamaV3 v1.7.0 e incluye promocion HQ (`-hq`), codebook `mul1`, escalas de salida automaticas y calibracion con 250 filas por 2048 columnas. La torre de vision y la cabeza de salida (`lm_head`) se mantienen a 6 bits, mientras que el resto de pesos se comprime a 3,0 bits por peso. El repositorio ocupa 14,6 GB y los metadatos del Hub indican 7.300.864.384 parametros en los pesos publicados.

Es relevante porque el modelo base anuncia una ventana de contexto nativa de 1.048.576 tokens y capacidades multimodales, y esta version cuantizada permite servirlo con TabbyAPI (backend ExLlamaV3) en una GPU de 16 GB con una longitud de secuencia practica de 262.144 tokens. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el autor no detalla la arquitectura interna) |
| Parametros totales | 7.300.864.384 segun metadatos del Hub para los pesos cuantizados; el nombre del modelo base indica 30B (parametros del base no confirmados en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos segun la model card; 262.144 tokens como ajuste practico recomendado con esta cuantizacion |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (HQ), torre de vision y `lm_head` a 6 bits, codebook `mul1`, escalas de salida automaticas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion EXL3, requiere ExLlamaV3 / TabbyAPI) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con pipeline `image-text-to-text` y tag `muse_glimmer`, lo que implica soporte de entrada de imagen y texto. El modelo base se identifica como meta-models/Muse-Glimmer-1.5-30B, pero no se detallan el tipo de transformer, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la cuantizacion EXL3 a 3,0 bits por peso con promocion HQ, generada con ExLlamaV3 v1.7.0. La calibracion se realizo con 250 filas y 2048 columnas, y se mantienen a 6 bits las partes mas sensibles (torre de vision y `lm_head`). El resultado es un repositorio de 14,6 GB que, segun el autor, puede servirse en una GPU de 16 GB con `cache_mode` Q4 y `embed_stream_from_disk` activado.

## Capacidades

- Generacion de texto conversacional en formato multimodal (image-text-to-text).
- Procesamiento de imagenes combinadas con texto como entrada.
- Contexto largo: el modelo base anuncia 1.048.576 tokens nativos; con esta cuantizacion se recomienda un ajuste practico de 262.144 tokens.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados con contexto extenso: el modelo puede recibir imagenes de paginas junto con texto y mantener conversaciones sobre documentos largos gracias a la ventana de 262.144 tokens configurable en 16 GB de VRAM.
- Asistencia visual en entornos con recursos limitados: al caber en una GPU de 16 GB, permite desplegar un modelo multimodal en estaciones de trabajo consumer para tareas de descripcion de imagenes y respuesta a preguntas visuales.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas o imagenes, con contexto largo para historiales extensos.
- Procesamiento por lotes de imagenes con instrucciones textuales: generacion de descripciones, etiquetado o extraccion de informacion de imagenes en pipelines internos, con `max_batch_size` 1 recomendado por el autor.
- Prototipado e investigacion en vision-lenguaje: evaluacion de un modelo multimodal cuantizado a 3 bits en un unico GPU consumer antes de escalar a versiones de mayor precision.
- Despliegue en servidores con TabbyAPI: integracion como backend ExLlamaV3 en una infraestructura existente con GPUs de 16 GB para servir un endpoint conversacional multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB segun el autor de la cuantizacion; el repositorio ocupa 14,6 GB en disco.
- GPU recomendadas: el autor indica una GPU de 16 GB como objetivo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: si, en GPUs de 16 GB segun la model card (modelo concreto no indicado).
- Opciones de despliegue: TabbyAPI con backend ExLlamaV3 (recomendado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Ajustes de carga sugeridos: `max_seq_len` / `cache_size` 262144, `cache_mode` Q4, `max_batch_size` 1, `embed_stream_from_disk` true.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base meta-models/Muse-Glimmer-1.5-30B, del que esta publicacion es una cuantizacion EXL3 a 3,0 bits por peso.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lerovel/Muse-Glimmer-1.5-30B-exl3-3.0bpw-hq | 7.300.864.384 (pesos cuantizados; base indicado como 30B) | 1.048.576 nativos; 262.144 practico | Apache 2.0 | safetensors EXL3 | Cuantizacion 3,0 bpw HQ, 14,6 GB |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache 2.0 (segun la model card de la cuantizacion) | no disponible | Modelo base multimodal image-text-to-text |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion a 3,0 bits por peso puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas en la informacion disponible.
- El formato EXL3 requiere ExLlamaV3 o TabbyAPI; no es compatible directamente con otros runners habituales como llama.cpp, Ollama o vLLM segun la informacion disponible.
- El ajuste practico de contexto es de 262.144 tokens en 16 GB, muy inferior a los 1.048.576 tokens nativos anunciados por el modelo base.
- El autor recomienda `max_batch_size` 1, lo que limita el throughput en cargas concurrentes.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de produccion.
- Los parametros totales del modelo base (30B segun el nombre) no coinciden con los 7.300.864.384 parametros de los pesos publicados; esta discrepancia no se explica en la informacion disponible.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/lerovel/Muse-Glimmer-1.5-30B-exl3-3.0bpw-hq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
