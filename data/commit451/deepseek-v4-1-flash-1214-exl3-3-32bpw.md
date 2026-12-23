# Commit451/DeepSeek-V4.1-Flash-1214-EXL3-3.32bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.32bpw es una cuantizacion comunitaria en formato EXL3 (ExLlamaV3) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Commit451. El objetivo es reducir el peso de los pesos del decodificador a unos 3,32 bits por peso (bpw) para facilitar su despliegue en hardware con memoria unificada o GPU de gran capacidad, manteniendo las tablas Engram externas sin cuantizar. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (texto e imagen) y conversacional.

La relevancia de esta ficha radica en que muestra un caso real de cuantizacion agresiva de un modelo de gran escala: el repositorio ocupa 240,4 GB solo para los shards EXL3, a los que hay que sumar 203,07 GB de las dos tablas Engram del modelo original, lo que eleva el presupuesto total a unos 443,3 GB para una copia completa. No se dispone de datos verificados de parametros, contexto ni benchmarks en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa una arquitectura con expertos enrutados y tablas Engram externas, segun la receta de cuantizacion) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una asignacion de contexto de 524.288 tokens en pruebas, sin garantia de fiabilidad) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 3,32 bpw de media en el decodificador; expertos enrutados a 4 y 3 bits, expertos compartidos a 5 bits, atencion mayoritariamente a 5 bits, cabeza de salida a 6 bits, MTP a 4 bits, vision encoder en BF16 y proyecciones wkv/wk de Engram e indexer en FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 44 shards EXL3 mas 2 shards Engram del modelo original |

## Arquitectura y entrenamiento

El modelo base, deepseek-ai/DeepSeek-V4.1-Flash-1214, no tiene ficha tecnica detallada en la informacion proporcionada. La receta de cuantizacion indica que emplea expertos enrutados (routed experts) y expertos compartidos (shared experts), lo que apunta a una arquitectura de mezcla de expertos (MoE), ademas de un modulo de vision (vision encoder en BF16) y un mecanismo Engram con tablas de lookup externas. Tambien se menciona un objetivo MTP (multi-token prediction) con pesos suplementarios.

La cuantizacion se realizo con ExLlamaV3 1.7.4 usando el codebook `mul1`, escalas de salida activadas y 250 filas de calibracion de 2.048 tokens cada una. Las asignaciones de bits son heterogeneas: los expertos enrutados usan 4 bits en las capas 0-6, 8-10, 12 y 13 (indexacion desde cero) y 3 bits en las otras 28 capas; los expertos compartidos usan 5 bits; la mayoria de proyecciones de atencion cuantizadas usan 5 bits, salvo `wq_a` y `wkv` de la capa 0, que usan 6; las proyecciones `wkv` de Engram en las capas 1 y 14 y las `wk` del indexer de atencion en las capas 2, 8, 14 y 20 permanecen en FP16. La cabeza de salida usa 6 bits, el objetivo MTP 4 bits y el vision encoder se mantiene en BF16. El autor advierte que los 3,32 bpw describen solo la receta del decodificador y excluyen las tablas Engram externas.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (conversational).
- Procesamiento de imagen y texto (image-text-to-text), con vision encoder conservado en BF16.
- Razonamiento y codigo: el autor realizo pruebas cortas de programacion y de capturas de pantalla, aunque no publica resultados cuantitativos.
- Reutilizacion de cache de prompt confirmada en las pruebas del autor.
- Decodificacion especulativa: soportada por el runtime (StrixFold), aunque desactivada en las pruebas realizadas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Despliegue en estaciones con memoria unificada de gran capacidad: el modelo esta pensado para sistemas como AMD Strix Halo con 128 GB de memoria unificada, donde la cuantizacion EXL3 reduce el peso del decodificador y permite cargar el modelo junto con las tablas Engram externas.
- Inferencia multimodal en local: al conservar el vision encoder en BF16, puede usarse para tareas de descripcion de imagenes, lectura de capturas de pantalla y preguntas sobre imagenes en entornos sin acceso a la nube.
- Asistentes de programacion con contexto muy largo: el modelo admite asignaciones de contexto de hasta 524.288 tokens, aunque el propio autor advierte que la fiabilidad en prompts de codigo de 400.000 tokens no esta garantizada.
- Experimentacion con decodificacion especulativa: el runtime StrixFold y los pesos MTP suplementarios permiten probar tecnicas de decodificacion especulativa para reducir latencia, si bien el autor la desactivo en sus pruebas.
- Evaluacion de cuantizacion agresiva: util para investigadores que quieran medir el impacto de 3,32 bpw en un modelo MoE de gran escala frente a los pesos originales en BF16.
- Integracion en pipelines de investigacion con licencia permisiva: la licencia MIT del modelo base facilita su uso en proyectos academicos y comerciales, siempre que se respete el aviso de copyright.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas cualitativas: verificaciones cortas de codigo y de capturas de pantalla superadas, reutilizacion de cache de prompt confirmada y decodificacion especulativa desactivada. En una prueba de texto con un prompt de codigo de 400.000 tokens, la generacion se volvio repetitiva y alcanzo el limite de 100.000 tokens de salida sin que el parche llegara a aplicarse.

## Requisitos de hardware

- VRAM o memoria unificada: unos 443,3 GB para una copia completa de los shards EXL3 (240,22 GB) mas las dos tablas Engram (203,07 GB), segun el autor. Hay que anadir espacio de trabajo para el runtime y las caches de rango.
- GPU recomendadas: no se especifican modelos concretos; el autor probo el checkpoint en dos sistemas AMD Strix Halo con 128 GB de memoria unificada cada uno, lo que implica reparto entre nodos o ranks.
- GPU de consumo: no cabe en GPU de consumo convencionales por el volumen total de pesos; se requiere hardware con memoria unificada o multi-GPU de gran capacidad.
- Opciones de despliegue: ExLlamaV3 1.7.4 como libreria de cuantizacion y StrixFold como runtime probado por el autor (con dos ranks y `--no-dspark`). El autor no ha verificado la carga directa del checkpoint en otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.32bpw (esta ficha) | no disponible | no disponible (asignacion de 524.288 tokens en pruebas) | sin benchmarks publicados | MIT | Hugging Face, formato EXL3, 240,4 GB de repo |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | sin datos en la informacion proporcionada | MIT | Hugging Face, pesos originales en safetensors |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | MIT (heredada) | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base original.

## Limitaciones y advertencias

- La cuantizacion a 3,32 bpw es agresiva y puede degradar la calidad respecto a los pesos originales; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Limitacion de contexto largo documentada por el autor: con un prompt de codigo de 400.000 tokens la generacion se volvio repetitiva y no aplico el parche; una asignacion de 524.288 tokens no implica fiabilidad a esa longitud.
- Los archivos EXL3 sin preparar no son caches de rango StrixFold preconstruidas; el script `strixfold/prepare.py` convierte cuatro tensores de normalizacion de Engram a FP32, anade tensores MTP suplementarios y requiere unos 5,46 GiB adicionales.
- El autor no ha verificado la carga directa del checkpoint en motores distintos de StrixFold.
- El presupuesto de almacenamiento y memoria es muy elevado (unos 443,3 GB mas espacio de trabajo), lo que restringe el despliegue a infraestructura especializada.
- No hay datos sobre sesgos, alucinacion, idiomas soportados ni rendimiento en tool calling.
- La licencia MIT del modelo base permite uso comercial, pero debe conservarse el aviso de copyright y permiso incluido en `LICENSE`.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Commit451/DeepSeek-V4.1-Flash-1214-EXL3-3.32bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del modelo base usada: 8108c1f477ea07125394e8be834696f6f9b13cfe
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
