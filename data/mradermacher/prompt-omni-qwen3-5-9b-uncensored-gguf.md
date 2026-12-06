# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, derivado del modelo base Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF elaborada por mradermacher, un conocido generador de cuantizaciones estaticas para la comunidad de inferencia local. El modelo se presenta como una variante "uncensored" (sin censura) orientada a ingenieria de prompts, construida presumiblemente sobre la familia Qwen 3.5 segun indican sus etiquetas.

La relevancia de esta publicacion es fundamentalmente practica: ofrece un conjunto de cuantizaciones GGUF (desde Q2_K hasta f16, ademas de dos variantes mmproj para entrada multimodal) que permiten ejecutar un modelo de casi 9.000 millones de parametros en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 83,5 GB en total, aunque cada fichero individual pesa entre 4 y 18 GB.

No obstante, la informacion disponible es muy limitada: no se publican detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. La model card original del modelo base no se incluye en la informacion proporcionada, por lo que muchos datos tecnicos deben indicarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (presumiblemente familia Qwen 3.5; no confirmado en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, IQ4_XS (mencionado en metadatos), mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio incluyen "qwen3.5", lo que sugiere que se construye sobre la familia Qwen 3.5 de Alibaba, aunque no se confirma de forma explicita. Tambien aparecen etiquetas como "nsp-moe", "simpo" y "whitened-rank3", que podrian indicar el uso de mezcla de expertos, optimizacion por preferencias SIMPO y alguna tecnica de fusion o rango reducido, pero no hay documentacion que lo verifique.

El modelo base se describe como "uncensored" y orientado a "prompt-engineering", con etiquetas que referencian herramientas y estilos de generacion como moss-image, novelai-v5, anima y krea-2, lo que sugiere un enfasis en generacion de prompts para modelos de imagen. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion la realiza mradermacher mediante cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas por imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y refinamiento de prompts para modelos de imagen (moss-image, novelai-v5, anima, krea-2 segun las etiquetas).
- Entrada multimodal: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de vision, presumiblemente para analizar imagenes y generar prompts a partir de ellas.
- Comportamiento "uncensored": menor rechazo a contenidos que otros modelos filtran, segun la denominacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de prompts para modelos de imagen: el modelo puede transformar descripciones en lenguaje natural en prompts estructurados para herramientas como NovelAI, Anima o Krea, aprovechando las etiquetas declaradas por el autor. Es adecuado porque el modelo base se entrena explicitamente para esta tarea.
- Analisis de imagenes y descripcion automatica: gracias a los ficheros mmproj, puede procesar una imagen de entrada y generar una descripcion o un prompt derivado, util para catalogar bancos de imagenes o crear metadatos.
- Asistencia creativa para ilustracion: redactar variaciones de estilo, composicion e iluminacion para artistas que trabajan con generadores de imagen, con la ventaja de un modelo local sin dependencia de API.
- Prototipado de chatbots sin censura en local: para investigacion sobre comportamiento de modelos, pruebas de robustez o experimentacion con prompts que otros modelos rechazan, ejecutando el GGUF en llama.cpp u Ollama.
- Educacion e investigacion sobre cuantizacion: comparar la calidad de distintos niveles de cuantizacion (Q2_K frente a Q8_0) sobre un mismo modelo de 9B, usando los ficheros publicados como banco de pruebas.
- Desarrollo de herramientas de escritura creativa: generar ficcion o narrativa sin las restricciones habituales de los modelos alineados, en un entorno de escritorio con GPU de consumo.
- Integracion en pipelines de generacion de assets: automatizar la creacion de prompts para lotes de imagenes en un flujo de trabajo de diseno grafico o videojuegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB.
- Para vision, anadir el mmproj: ~0,7 GB (Q8_0) o ~1,0 GB (f16).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8 con contexto moderado; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB (con contexto reducido) hasta Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren soporte multimodal del runtime (por ejemplo, llama.cpp con llava/mtmd).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | ~8,95B | no disponible | apache-2.0 | GGUF, safetensors | Variante uncensored orientada a prompts de imagen |
| Qwen2.5-7B-Instruct | ~7,6B | 32K (tipico) | apache-2.0 | safetensors, GGUF | Modelo generalista de referencia de Alibaba |
| Llama-3.1-8B-Instruct | ~8,0B | 128K | Llama 3.1 Community | safetensors, GGUF | Modelo generalista de Meta con contexto largo |
| Mistral-7B-Instruct-v0.3 | ~7,2B | 32K | apache-2.0 | safetensors, GGUF | Alternativa europea de tamano similar |

La comparacion con Qwen2.5-7B, Llama-3.1-8B y Mistral-7B es orientativa por tamano y categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas. Los datos de contexto de los modelos alternativos son los tipicos publicados por sus autores.

## Limitaciones y advertencias

- La informacion tecnica publicada es minima: no hay datos de contexto, entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma objetiva.
- El modelo solo declara soporte de ingles; el rendimiento en castellano es incierto y probablemente degradado.
- Al ser una variante "uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de 9B, agravado por la falta de datos de alineacion verificables.
- La licencia apache-2.0 permite uso comercial, pero el origen y la procedencia de los datos de entrenamiento del modelo base no estan documentados, lo que introduce riesgo legal en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- No hay cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion, lo que puede afectar a la calidad de las cuantizaciones pequenas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- La fecha de creacion indicada (2026) y la referencia a "Qwen3.5" deben tratarse con cautela; verificar la procedencia antes de confiar en el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
