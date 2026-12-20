# firelzrd/Qwen4-35B-A3B-HIA-GGUF

## Resumen

Qwen4-35B-A3B-HIA-GGUF es una distribucion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario firelzrd para su uso con HIA (Hierarchical Indexed Attention), un mecanismo de atencion dispersa (sparse attention) sin entrenamiento que acelera la generacion en contextos largos en llama.cpp sobre CUDA. Los pesos no estan modificados: los tres ficheros Q2_K son copias exactas de la revision 3491e7c del repositorio ggml-org/Qwen4-35B-A3B-GGUF, y la innovacion reside en el motor de inferencia (hiattn), no en el modelo.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts (MoE) con 55.518.065.792 parametros totales segun los metadatos del Hub y aproximadamente 3.000 millones de parametros activos (el sufijo A3B indica 3B activos). El repositorio ocupa 27,9 GB y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar generacion con ventanas de contexto de hasta 262.144 tokens (y experimentos documentados hasta 1.038k) en dos GPU de consumo como la RTX 3090, con una mejora de throughput de hasta el 55 % en contextos de un millon de tokens respecto a llama.cpp sin HIA.

La ficha se centra en la distribucion GGUF y en el mecanismo HIA, dado que la informacion disponible sobre el modelo base Qwen4-35B-A3B es limitada y procede de los metadatos y de la propia model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); el modelo base Qwen4-35B-A3B incorpora atencion dispersa propia |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B); no disponible el desglose exacto |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de despliegue; la model card reporta mediciones hasta 1.038k tokens |
| Tipos de cuantizacion | Q2_K (unica publicada en este repo, en 3 shards); el repo fuente ggml-org ofrece otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con cache KV cuantizada q8_0 en el ejemplo de uso |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de 55.518 millones de parametros totales con unos 3.000 millones activos por token. Qwen4-35B-A3B ya incorpora un mecanismo de atencion dispersa propio, lo que condiciona el uso de HIA: en este caso solo se emplea la parte de gestion de memoria de HIA, manteniendo la cache KV en RAM con un pool de copias en VRAM, y se delega la seleccion de tokens en la atencion dispersa nativa del modelo.

HIA (Hierarchical Indexed Attention) es un mecanismo de atencion dispersa training-free implementado en el motor llama.cpp (fork hiattn) que indexa jerarquicamente la cache KV para evitar recalcular o mantener en VRAM toda la ventana de contexto. En el ejemplo de despliegue se configura con HIATTN_OFFLOAD=1, HIATTN_POOL=1024 y GGML_CUDA_P2P=1 para dos GPU con acceso directo entre ellas. Los pesos no se modifican: los tres ficheros Q2_K son copias exactas del repositorio ggml-org/Qwen4-35B-A3B-GGUF. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, tag conversational).
- Razonamiento de contexto largo: el ejemplo de despliegue usa -c 262144 y la model card reporta mediciones hasta 1.038k tokens.
- Atencion dispersa nativa en el modelo base, complementada por la gestion de memoria de HIA.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo via llama-server.
- Ejecucion en llama.cpp sobre CUDA con cache KV cuantizada q8_0 (claves y valores).
- Soporte de dos GPU con comunicacion P2P (GGML_CUDA_P2P=1).
- Capacidades de vision: la model card indica que el proyector de vision y los ficheros MTP estan en el repositorio fuente, pero esta distribucion GGUF es solo de texto.
- No se dispone de informacion sobre tool calling, function calling, modo thinking ni capacidades multilingues especificas.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto configurados y HIA reduciendo el coste de memoria, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin trocear el contenido.
- Resumen y extraccion sobre repositorios de codigo: el contexto de 262k permite cargar varios ficheros y mantener coherencia entre ellos; la cache KV en RAM con pool en VRAM hace viable el despliegue en dos RTX 3090.
- Generacion de texto conversacional de proposito general: el tag conversational y el pipeline text-generation lo orientan a asistentes y chat, servidos mediante llama-server con -np 1 para mantener una unica conversacion en cache.
- Procesamiento de series largas de registros o logs: la mejora de throughput en contextos de 524k y 1.038k (98,5 y 90,2 tokens/s frente a 74,7 y 57,9 sin HIA) lo hace adecuado para tareas de analisis sobre flujos extensos.
- Investigacion en atencion dispersa: el repositorio sirve como banco de pruebas para comparar HIA frente a la atencion dispersa nativa de Qwen4, con salida identica verificada y unos 5,7 GiB menos de VRAM por GPU.
- Despliegue en infraestructura de consumo: la cuantizacion Q2_K en tres shards y la gestion de memoria de HIA permiten ejecutar un MoE de 55.518 millones de parametros totales en dos GPU de 24 GB.
- Evaluacion de cuantizaciones agresivas: Q2_K es una cuantizacion de muy baja precision; el repo permite medir el impacto en calidad frente a cuantizaciones mayores del repositorio fuente.

## Benchmarks y rendimiento

La model card reporta throughput de generacion en tokens/s medido una vez cada configuracion en dos RTX 3090:

| Contexto | Sin HIA (tokens/s) | Con HIA (tokens/s) |
|---|---|---|
| 131k | 98,5 | 107,1 |
| 262k | 88,9 | 104,3 |
| 524k | 74,7 | 98,5 |
| 1.038k | 57,9 | 90,2 |

La salida fue identica con y sin HIA, y el consumo de VRAM se redujo aproximadamente 5,7 GiB por GPU. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica unos 5,7 GiB menos por GPU con HIA respecto a la ejecucion sin HIA; no se especifica el consumo absoluto, pero el ejemplo usa dos GPU con P2P y la cache KV en RAM.
- GPU recomendadas: RTX 3090 (mediciones oficiales con dos unidades); no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en dos RTX 3090 de 24 GB con GGML_CUDA_P2P=1; no se indica si cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp con el fork hiattn y llama-server; el ejemplo usa -c 262144 -fa on -ctk q8_0 -ctv q8_0 -np 1. El tag endpoints_compatible sugiere compatibilidad con endpoints.
- Restriccion de concurrencia: -np 1 es obligatorio porque HIA necesita un unico texto en la cache.
- Latencia y throughput: 90,2 a 107,1 tokens/s segun contexto con HIA en dos RTX 3090; sin HIA, de 57,9 a 98,5 tokens/s.
- Memoria del sistema: la cache KV se mantiene en RAM con un pool de copias en VRAM (HIATTN_OFFLOAD=1, HIATTN_POOL=1024), por lo que se requiere RAM host suficiente para el contexto configurado; no se indica la cantidad exacta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-HIA-GGUF | 55.518.065.792 | ~3.000 millones | Hasta 262.144 en ejemplo; mediciones hasta 1.038k | Apache 2.0 | GGUF Q2_K (3 shards) | Pesos identicos a ggml-org; HIA en el motor |
| ggml-org/Qwen4-35B-A3B-GGUF | 55.518.065.792 | ~3.000 millones | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Repositorio fuente de las cuantizaciones |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 | ~3.000 millones | No disponible | Apache 2.0 | No disponible | Modelo base original |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion Q2_K: es una precision muy baja que puede degradar la calidad de generacion; no se han publicado evaluaciones de calidad en la informacion disponible.
- Solo texto: el proyector de vision y los ficheros MTP estan en el repositorio fuente, no en esta distribucion GGUF.
- Concurrencia limitada: -np 1 es obligatorio con HIA, por lo que no se pueden servir varias conversaciones simultaneas en la misma instancia.
- Dependencia de un fork: requiere compilar hiattn; en un llama.cpp sin HIA los pesos funcionan con la atencion dispersa propia del modelo, pero sin las mejoras de memoria y throughput.
- Requiere dos GPU con P2P para el ejemplo de despliegue; no se documenta el comportamiento con una sola GPU.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de sesgos en la informacion disponible.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano.
- Repositorio con muy poca traccion (42 descargas, 1 like) y creado en diciembre de 2026: la validacion comunitaria es minima.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-HIA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio fuente de las cuantizaciones: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF (revision 3491e7c)
- Codigo de hiattn: https://github.com/firelzrd/hiattn
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
- Documentacion de HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
