# mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF es la cuantizacion en formato GGUF, generada con imatrix, del modelo multimodal Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six. Se trata de un modelo denso de aproximadamente 27.320 millones de parametros (27,32B) con capacidades de vision y lenguaje (VLM), derivado de la familia Qwen3 y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, dando lugar a una variante "uncensored" con comportamiento de "zero-refusal".

El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, que ofrece una bateria completa de cuantizaciones i1 (imatrix) desde IQ1_S (8,3 GB) hasta Q5_K_S (19,3 GB), ademas de cuantizaciones estaticas en un repositorio separado. El modelo esta pensado para su uso con llama.cpp y herramientas compatibles, y esta etiquetado como "endpoints_compatible", lo que facilita su despliegue en infraestructuras de inferencia estandar.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: tamano medio-grande (27B), caracter multimodal y una licencia Apache 2.0 permisiva. No obstante, conviene advertir que la informacion publicada por el autor es muy escasa: no se detallan datos de entrenamiento, longitud de contexto ni resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag: dense), multimodal (VLM/omni) |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S (y superiores en el repo estatico) |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors en el modelo base |
| Tamano del repositorio | 316,2 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de las etiquetas "dense", "multimodal", "vlm" y "qwen3_5"/"qwen3.8-27b", que sugieren una base derivada de la familia Qwen3 con capacidad de procesamiento de imagenes (el autor indica que los ficheros mmproj, necesarios para la parte visual, se encuentran en el repositorio estatico). El modelo es de tipo denso, no MoE, con 27,32B parametros totales.

El proceso de entrenamiento no esta documentado en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. Las etiquetas "abliterated", "abliteration", "zero-refusal", "dual-mode-uncensored" y "post-trained" indican que el modelo base fue modificado mediante tecnicas de abliteration para suprimir el comportamiento de rechazo, y que posteriormente recibio un post-entrenamiento. No se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes (modelo multimodal/VLM), requiriendo los ficheros mmproj del repositorio estatico.
- Comportamiento "uncensored" con modo dual y zero-refusal: el modelo esta disenado para no rechazar peticiones que otros modelos alineados rechazarian.
- Soporte de conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints estandar de inferencia (tag "endpoints_compatible").
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de sistemas sin mecanismos de rechazo, comparando respuestas frente a variantes alineadas del mismo modelo base en entornos controlados de laboratorio.
- Procesamiento de documentos con imagenes: al ser un VLM, puede extraer y describir contenido de capturas, diagramas o formularios, siempre que se carguen los ficheros mmproj correspondientes.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo adulto donde los filtros de rechazo resultan un obstaculo, en el marco legal aplicable.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (17,3 GB) e IQ4_XS (15,9 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM mediante llama.cpp.
- Analisis de contenido multimodal en pipelines internos: clasificacion y descripcion de imagenes en flujos de trabajo cerrados donde no se requiere alineacion estricta.
- Experimentacion con cuantizaciones imatrix: el repositorio incluye el fichero imatrix, util para que otros autores generen sus propias cuantizaciones con calibracion.
- Traduccion y conversacion bilingue ingles-chino en entornos de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero, sin contar overhead de contexto ni mmproj): IQ1_S 8,3 GB; IQ2_M 11,0 GB; IQ3_S 13,2 GB; IQ4_XS 15,9 GB; Q4_K_M 17,3 GB; Q5_K_S 19,3 GB.
- GPU recomendadas: para Q4_K_M o superiores se recomienda una RTX 4090 (24 GB) o A100/H100 para mayor contexto y concurrencia; las cuantizaciones IQ2 e IQ3 pueden caber en GPUs de 12-16 GB con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 12 GB solo con cuantizaciones IQ1/IQ2 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama.cpp server); el tag "endpoints_compatible" sugiere compatibilidad con APIs de inferencia estandar. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored (este) | 27,32B | no disponible | Si (VLM) | Apache 2.0 | GGUF + safetensors |
| Qwen2.5-VL-32B (referencia de familia) | ~32B | no disponible en esta ficha | Si | Apache 2.0 | safetensors, GGUF de terceros |
| Gemma 3 27B (referencia de tamano) | ~27B | no disponible en esta ficha | Si | Gemma license | safetensors, GGUF de terceros |

Nota: los datos de los modelos comparativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o fidelidad multimodal.
- Modelo "uncensored"/abliterated: puede generar contenido danino, ilegal o inapropiado; no es apto para produccion orientada al publico sin capas de filtrado externas.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de documentacion sobre el entrenamiento.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- La parte visual requiere ficheros mmproj alojados en el repositorio estatico, no en este; un despliegue incompleto rompe la funcionalidad multimodal.
- Licencia Apache 2.0 permisiva, pero el autor no ofrece garantias; la responsabilidad legal del uso recae en el desplegador.
- El modelo base es de un autor no verificado ("master-is-six") y la model card es minima; conviene auditar los pesos antes de usos criticos.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
