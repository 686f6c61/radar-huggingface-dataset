# mradermacher/xll-statutes-qwen3.5-9b-GGUF

## Resumen

`mradermacher/xll-statutes-qwen3.5-9b-GGUF` es la version cuantizada en formato GGUF del modelo `thurstonpowers/xll-statutes-qwen3.5-9b`, un ajuste fino completo (full fine-tune) de la familia Qwen3.5 de 9B orientado a la representacion y manipulacion de estatutos legales en formato USLM (United States Legislative Markup). El modelo base tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y esta especializado en estructura legal jerarquica: divisiones, secciones, incisos y referencias cruzadas dentro de textos normativos.

La relevancia de este lanzamiento es practica: el autor original publica pesos en safetensors para `transformers`, y mradermacher genera las cuantizaciones GGUF estaticas (desde Q2_K hasta f16) para poder ejecutar el modelo en `llama.cpp`, Ollama u otros motores locales sin GPU de gran memoria. El repo pesa 81,9 GB en total porque agrupa todas las variantes de cuantizacion en un unico repositorio.

Se trata de un modelo de nicho, en ingles, con licencia Apache 2.0 y sin resultados de benchmarks publicados en la informacion disponible. Su interes radica en la especializacion en dominio legal estructurado, no en capacidades generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; detalles de capas y atencion no publicados en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors para transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint `thurstonpowers/xll-statutes-qwen3.5-9b`, que a su vez deriva de la familia Qwen3.5 de 9B. La informacion disponible no detalla el numero de capas, la configuracion de atencion ni si se emplean tecnicas como atencion lineal o decodificacion especulativa. Los tags del repositorio indican `full-fine-tune`, es decir, se actualizaron todos los parametros del modelo base y no solo adaptadores LoRA.

El entrenamiento se realizo sobre el dataset `thurstonpowers/xll-statutes-dataset`, orientado a estatutos legales codificados en USLM (un esquema XML para legislacion de EE. UU.). Los tags `xll`, `statutes`, `uslm` y `legal-structure` confirman que el objetivo del ajuste es que el modelo comprenda y genere estructura legal jerarquica y referencias normativas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con especializacion en dominio legal y normativo.
- Comprension y produccion de estructura legal en formato USLM (jerarquia de divisiones, secciones, subsecciones e incisos).
- Manejo de referencias cruzadas y citas entre disposiciones legales.
- Conversacion multi-turno (el repositorio incluye el tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad de ejecucion local mediante GGUF en `llama.cpp` y motores compatibles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Extraccion estructurada de estatutos: el modelo puede recibir texto legal en bruto y devolver la jerarquia USLM correspondiente (divisiones, secciones, incisos), aprovechando su ajuste especifico sobre el dataset de estatutos.
- Normalizacion de legislacion existente: conversion de documentos legales con formatos inconsistentes a una representacion USLM coherente para su posterior indexacion o publicacion.
- Asistencia en redaccion normativa: generacion de borradores de secciones y subsecciones con la estructura jerarquica correcta y referencias cruzadas entre articulos.
- Analisis de referencias cruzadas: identificacion de que disposiciones citan a cuales dentro de un corpus normativo, util en tareas de mantenimiento legislativo.
- Busqueda semantica sobre corpus legales: generacion de descripciones y resumenes de secciones para alimentar indices de recuperacion en sistemas de consulta juridica.
- Prototipado de asistentes legales internos: despliegue local en estaciones de trabajo de despachos o equipos juridicos que no pueden enviar textos normativos a APIs en la nube, gracias a las cuantizaciones GGUF de bajo peso.
- Validacion de esquemas USLM: comprobacion de que un documento legal cumple la estructura esperada y generacion de correcciones sugeridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos, sin contar KV cache):
  - Q2_K: aproximadamente 4,0 GB
  - Q3_K_S: aproximadamente 4,4 GB
  - Q3_K_M: aproximadamente 4,8 GB
  - Q3_K_L: aproximadamente 5,1 GB
  - IQ4_XS: aproximadamente 5,4 GB
  - Q4_K_S: aproximadamente 5,5 GB
  - Q4_K_M: aproximadamente 5,8 GB
  - Q5_K_S: aproximadamente 6,4 GB
  - Q5_K_M: aproximadamente 6,6 GB
  - Q6_K: aproximadamente 7,5 GB
  - Q8_0: aproximadamente 9,6 GB
  - f16: aproximadamente 18,0 GB
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4 y Q5 caben en GPUs consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080); Q8_0 requiere 12 GB o mas; f16 requiere GPUs de 24 GB o superiores (RTX 4090, A5000) o GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, con cuantizaciones Q2_K a Q5_K_M en tarjetas de 6-12 GB; Q6_K y Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: `llama.cpp`, Ollama y cualquier runtime compatible con GGUF; el modelo base puede servirse con `transformers`, vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas equivalentes de dominio legal en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, las alternativas mas cercanas serian otros modelos de 7-9B cuantizados en GGUF (por ejemplo, la familia base Qwen3.5 de 9B sin ajuste legal), pero no se aportan cifras para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xll-statutes-qwen3.5-9b-GGUF | 8,95B | no disponible | apache-2.0 | Hugging Face (GGUF) |
| thurstonpowers/xll-statutes-qwen3.5-9b | 8,95B | no disponible | apache-2.0 | Hugging Face (safetensors) |
| Qwen3.5-9B base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en ingles y en dominio legal estadounidense (USLM); su rendimiento fuera de ese dominio no esta documentado y previsiblemente sera inferior al de un modelo generalista.
- Al estar ajustado sobre un dataset muy especifico, puede presentar sesgo hacia formatos y terminologia legal de EE. UU., con riesgo de alucinacion cuando se le pide contenido legal fuera de su distribucion de entrenamiento.
- Riesgo de alucinacion en citas, numeros de seccion y referencias cruzadas: cualquier salida legal debe verificarse contra la fuente normativa original antes de su uso.
- No se documentan evaluaciones de seguridad, sesgos sociales ni filtros de contenido en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las salidas legales.
- El repositorio GGUF no incluye cuantizaciones ponderadas con imatrix en el momento de la publicacion; solo cuantizaciones estaticas.
- Las cuantizaciones Q2_K y Q3_K sacrifican calidad de forma notable; para tareas legales sensibles se recomienda Q4_K_M o superior.
- El modelo base tiene 8,95B parametros; el contexto maximo no esta publicado, por lo que no se debe asumir una ventana larga sin verificarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/xll-statutes-qwen3.5-9b-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset
- Pagina de conveniencia del autor: https://hf.tst.eu/model#xll-statutes-qwen3.5-9b-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
