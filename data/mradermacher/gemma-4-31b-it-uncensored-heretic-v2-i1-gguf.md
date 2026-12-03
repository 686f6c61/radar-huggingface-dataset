# mradermacher/gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF

## Resumen

gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF es una cuantizacion en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v2, una variante "abliterated" y sin censura del modelo Gemma 4 de 31B de Google. La cuantizacion la ha realizado mradermacher, un autor habitual en el ecosistema de publicacion de quants GGUF para llama.cpp. El modelo base deriva de la familia Gemma 4 de Google, con 30.697.345.596 parametros totales (aproximadamente 30,7B), y esta disenado para conversacion y generacion de texto con las capas de rechazo y alineacion de seguridad mayoritariamente eliminadas.

El modelo incorpora la etiqueta de vision en la model card, lo que indica que el modelo base admite entrada multimodal (imagenes), aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico asociado y no en este. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que introduce una ambiguedad relevante para uso comercial.

La relevancia de este modelo reside en su tamano (31B), que lo situa en un rango util para despliegues en servidores con una o varias GPU, y en su caracter "uncensored"/"abliterated", orientado a casos de uso donde los filtros de seguridad del modelo original resultan demasiado restrictivos. La cuantizacion con imatrix (i1) de mradermacher ofrece un abanico amplio de niveles de compresion, desde IQ1_S de 7,3 GB hasta Q5_K_S de 21,4 GB, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles especificos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S (y superiores segun el listado de quants) |
| Idiomas soportados | en (segun metadatos; ara tambien aparece en tags) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizado, con fichero imatrix separado) |

## Arquitectura y entrenamiento

El modelo base es una variante del Gemma 4 de 31B de Google, presumiblemente con arquitectura transformer decoder-only e instruccion afinada (sufijo "it"). La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO). Las etiquetas "heretic", "uncensored", "decensored" y "abliterated" indican que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones o pesos, orientada a eliminar la negativa a responder ante ciertas peticiones.

La cuantizacion realizada por mradermacher emplea el formato i1 con fichero imatrix, que usa una matriz de importancia para preservar mejor los pesos criticos durante la compresion. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propios quants. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas think para razonamiento segun el formato de la familia Gemma.
- Capacidad multimodal de vision segun la model card ("This is a vision model"), con ficheros mmproj en el repositorio estatico asociado.
- Respuestas sin las capas de rechazo habituales del modelo original (comportamiento "uncensored"/"abliterated").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas segun metadatos (ingles principal, ara en tags).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM de 31B tras la ablacion de sus capas de rechazo, comparando respuestas frente al Gemma 4 original en tareas controladas.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin los filtros del modelo base, gracias a su naturaleza decensored.
- Analisis de contenido y red teaming: evaluacion de la robustez de sistemas de moderacion frente a un modelo que no rechaza peticiones, util para calibrar clasificadores de seguridad.
- Despliegue local en servidores con GPU unica: los quants Q4_K_M (18,8 GB) o Q5_K_S (21,4 GB) permiten ejecutar un modelo de 31B en una GPU de 24 GB o en configuraciones multi-GPU, con llama.cpp u Ollama.
- Procesamiento de imagenes y texto en pipelines propios: al ser un modelo de vision, puede emplearse para descripcion de imagenes o extraccion de informacion visual, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Prototipado rapido de asistentes conversacionales: la disponibilidad de multiples niveles de cuantizacion (desde 7,3 GB) permite iterar en hardware modesto antes de escalar a versiones de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~7,3 GB; IQ2_M ~11,0 GB; IQ3_M ~14,5 GB; IQ4_XS ~16,8 GB; Q4_K_M ~18,8 GB; Q5_K_S ~21,4 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: A100 40/80 GB o H100 para los quants de mayor calidad con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en RTX 4090/3090 con quants Q4 y Q5; los quants IQ1/IQ2 caben en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con servicios de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF | ~30,7B | no disponible | apache-2.0 (enlace Gemma 4) | GGUF i1 | Objeto de esta ficha; uncensored |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v2 | ~30,7B | no disponible | apache-2.0 | safetensors | Modelo base del que deriva este quant |
| mradermacher/gemma-4-31B-it-uncensored-heretic-v2-GGUF | ~30,7B | no disponible | apache-2.0 | GGUF estatico | Quants estaticos y ficheros mmproj |
| Gemma 4 31B it (original de Google) | ~31B | no disponible | Gemma license | safetensors | Version alineada con filtros de seguridad |

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, carece de las capas de rechazo del Gemma 4 original; puede generar contenido danino, ofensivo o ilegal sin filtros, lo que exige moderacion externa en produccion.
- Riesgo elevado de alucinacion, agravado por la ablacion de capas de alineacion y por la cuantizacion de baja precision (quants IQ1/IQ2 con perdida notable de calidad).
- Idiomas soportados limitados segun metadatos (ingles principalmente); el rendimiento en castellano no esta garantizado ni documentado.
- Ambiguedad de licencia: se declara apache-2.0 pero el enlace apunta a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial; conviene verificar los terminos antes de desplegar en produccion.
- Los quants de menor tamano (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card los etiqueta como "for the desperate" o "very low quality".
- La funcionalidad de vision requiere descargar ficheros mmproj del repositorio estatico; no estan incluidos en este repositorio i1.
- No hay datos publicados de benchmarks, contexto ni proceso de entrenamiento, lo que dificulta la evaluacion objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- Quants estaticos: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
