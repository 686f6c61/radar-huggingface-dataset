# mradermacher/Cyberdonia-24B-v16-i1-GGUF

## Resumen

Cyberdonia-24B-v16-i1-GGUF es una recoleccion de cuantizaciones en formato GGUF del modelo Cyberdonia-24B-v16, generadas y publicadas por el usuario mradermacher en Hugging Face. No es un modelo entrenado desde cero, sino una conversion y cuantizacion destinada a reducir el peso original (unos 23.572 millones de parametros) a ficheros manejables para inferencia en local con llama.cpp y derivados.

El repositorio incluye cuantizaciones de tipo imatrix (con matrices de importancia ponderadas), lo que permite conservar calidad relativa en cuantizaciones bajas de 2 a 4 bits. La nomenclatura i1 hace referencia a ese esquema de cuantizacion con imatrix de la familia de scripts de mradermacher.

El modelo original pertenece a la coleccion 24B-Suite/Cyberdonia-24B-v16, con un perfil conversacional segun las etiquetas del repositorio. Su relevancia actual es practica: permite ejecutar un modelo de aproximadamente 24B parametros en hardware de consumo mediante versiones cuantizadas a 2-6 bits, con un repositorio total de 8,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la suite 24B-Suite/Cyberdonia-24B-v16; probable arquitectura transformer densa) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (segun etiquetas del README) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones sobre el modelo original en safetensors, convertido desde HF) |

## Arquitectura y entrenamiento

La model card del repositorio no documenta la arquitectura del modelo base Cyberdonya-24B-v16: no se especifica numero de capas, dimensiones, tipo de atencion ni si incorpora mecanismos tipo GQA o sliding window. Lo que si se indica es que las cuantizaciones se han generado a partir de https://huggingface.co/24B-Suite/Cyberdonia-24B-v16 con metodo i1, es decir, cuantizacion ponderada con imatrix.

Los metadatos internos de la model card muestran `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, `vocab_type` vacio y la lista `quants` con 23 variantes distintas, incluyendo opciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS) y otras casi sin perdida (Q6_K). No hay informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF, DPO) ni sobre innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto en formato conversacional (etiqueta `conversational` en el repositorio).
- Compatible con la infraestructura de inferencia GGUF (llama.cpp, Ollama, etc.) y con el sistema de endpoints compatibles.
- Capacidad multipropósito no documentada: la model card no detalla si cubre razonamiento, codigo, matematicas, vision, tool calling o agentes.
- Multilingue: no disponible.
- No consta soporte de vision, audio ni modo thinking.

## Casos de uso

- Ejecucion local en estaciones de trabajo: con 23,57 mil millones de parametros y un repo de 8,9 GB, las cuantizaciones Q4_K_M o IQ4_XS caben en GPUs consumer (24 GB) y permiten asistencia conversacional sin conexion.
- Servidores de inferencia ligeros: despliegue en llama.cpp o Ollama para atender conjuntos de usuarios con latencia controlada usando Q5_K_M o Q6_K si se dispone de VRAM.
- Experimentacion con cuantizaciones: la lista extensa de variantes IQ1/IQ2/IQ3 permite caracterizar el punto de equilibrio entre calidad y memoria, util para investigacion sobre compresion de pesos.
- Chatbot interno para desarrolladores: modelo conversacional de tamano medio util como asistente de exploracion y redaccion, siempre que se valide su calidad real con evaluaciones propias.
- Prototipado de pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` indica que el formato puede exponerse mediante APIs estandar GGUF.
- Evaluacion comparativa de formatos: interesante para comparar rendimiento de cuantizaciones ponderadas (imatrix) frente a cuantizaciones clasicas K-quant sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP16 superaria los 47 GB; las cuantizaciones reducen aproximadamente a: Q2_K ~9-10 GB, Q3_K_M ~11-12 GB, Q4_K_M ~14-15 GB, Q5_K_M ~16-17 GB, Q6_K ~19-20 GB (estimaciones en funcion de 23,57B parametros y bits por peso, sin incluir KV cache).
- GPU recomendadas: RTX 4090 (24 GB) permite Q5_K_M y Q6_K con contexto moderado; RTX 4080/4070 Ti (16 GB) para Q4_K_S/M; A100 40/80 GB y H100 para cuantizaciones altas con contexto extendido.
- Cabe en GPU consumer: si, en modelos de 16-24 GB para cuantizaciones Q4 y superiores; en Q2 y Q3 tambien en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base en safetensors se puede servir con vLLM o TGI (no aplicable directamente a los GGUF).
- Latencia y throughput: no disponible. Dependen de la cuantizacion elegida y del hardware; no hay mediciones publicadas en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyberdonya-24B-v16-i1-GGUF (esta ficha) | 23,57B | no disponible | no disponible | Hugging Face, cuantizaciones GGUF |
| Cyberdonya-24B-v16 (original) | 23,57B | no disponible | no disponible | Hugging Face, safetensors |
| Modelos de ~24B GGUF de mradermacher (familia i1) | ~20-27B | depende del base | depende del base | Hugging Face |
| Gemma 2 27B (referencia de categoria) | 27B | 8K | Gemma licence | Hugging Face |
| Mistral Small 24B (referencia de categoria) | 24B | 128K | Apache 2.0 | Hugging Face |

Los datos del original Cyberdonya-24B-v16 son los unicos referenciados en la informacion proporcionada; el resto de comparativas se dan a modo de referencia de categoria y sin datos verificados de rendimiento.

## Limitaciones y advertencias

- No hay datos de licencia: antes de usar en produccion o comercialmente es imprescindible verificar la licencia del modelo original 24B-Suite/Cyberdonya-24B-v16.
- No hay informacion sobre sesgos, alineacion ni idiomas soportados.
- Ausencia total de benchmarks: no se puede acreditar calidad de razonamiento, codigo o matematicas frente a alternativas.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2, Q2_K) degradan notablemente la calidad respecto al modelo original; no son recomendables para tareas exigentes.
- La ficha corresponde a una cuantizacion, no a un modelo nuevo: cualquier problema de alucinacion, sesgo o seguridad del base se traslada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria evidente.
- El uso de imatrix no elimina el impacto de la cuantizacion en tareas de codigo o matematicas, donde las perdidas suelen ser mas visibles que en texto general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonya-24B-v16-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonya-24B-v16
