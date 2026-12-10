# Koshkasa/FlareRebellion_WeirdCompound-v1.7-24b-IK-GGUF

## Resumen

FlareRebellion_WeirdCompound-v1.7-24b-IK-GGUF es una cuantizacion GGUF del modelo base FlareRebellion/WeirdCompound-v1.7-24b, un modelo de lenguaje de aproximadamente 23.570 millones de parametros (23,57B) construido mediante mergekit a partir de arquitectura Mistral. La cuantizacion la publica el usuario Koshkasa en Hugging Face y esta pensada exclusivamente para el runtime ik_llama.cpp, no para llama.cpp estandar.

El modelo base es un merge orientado a generacion conversacional y roleplay, segun se deduce de los tags del repositorio (conversational, merge, mistral). Esta version cuantizada emplea una receta de precision mixta a 4,57 bits por peso (bpw) con tipos de cuantizacion exclusivos de ik_llama.cpp y una matriz de importancia (imatrix) para decidir que tensores de atencion se mantienen en mayor precision.

La relevancia de esta ficha es acotada: se trata de una cuantizacion de un modelo comunitario sin benchmarks publicados de capacidades generales, con cero descargas y cero likes en el momento de la consulta. Su interes practico reside en el ahorro de espacio (12.858,5 MiB frente a 13.669,9 MiB del Q4_K_M de referencia, un 5,94% menos) sin degradacion estadisticamente significativa en las tareas de sentido comun medidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, segun tags del repo) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta a 4,57 bpw, con tipos exclusivos de ik_llama.cpp (trellis, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 12.858,5 MiB) |

## Arquitectura y entrenamiento

El modelo base WeirdCompound-v1.7-24b es un merge generado con mergekit, segun los tags del repositorio. La arquitectura subyacente es de tipo transformer de la familia Mistral, con 23,57B parametros totales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta ficha concreta esta en la cuantizacion. El autor aplica una receta uniforme por rol de tensor, con upcast a mayor precision de determinados tensores de atencion en aquellas capas donde la imatrix registro las mayores energias de activacion en relacion con las capas vecinas (+-2). El resultado es un archivo de 4,57 bpw que ocupa 12.858,5 MiB. El propio autor advierte que la mejora medida en RACE, aunque estadisticamente significativa, debe interpretarse como "no peor que Q4_K_M" y no como una mejora real para roleplay.

## Capacidades

- Generacion de texto conversacional y de rol, segun la orientacion del modelo base.
- Razonamiento de sentido comun basico (evaluado en CommonsenseQA, CosmosQA, HellaSwag y OpenBookQA).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo base esta orientado a conversacion (tag conversational) y el autor evalua explicitamente el rendimiento en RACE, lo que sugiere uso en dialogos largos y personajes; la cuantizacion a 4,57 bpw reduce el espacio en disco sin perdida significativa en las metricas medidas.
- Despliegue en hardware con VRAM limitada: al ocupar 12,86 GiB en disco, el archivo cabe en GPUs de 16 GB o 24 GB con contexto moderado, lo que permite ejecutar un modelo de 23,57B en equipos de gama alta consumer.
- Experimentacion con cuantizacion de precision mixta: util para investigadores que quieran comparar recetas de imatrix y tipos trellis frente a Q4_K_M sobre el mismo modelo base.
- Generacion de texto en local con ik_llama.cpp: el runtime permite cargar estos tipos exclusivos, de modo que sirve como banco de pruebas para pipelines de inferencia offline.
- Fine-tuning y evaluacion comparativa: al estar bajo Apache 2.0, se puede usar como punto de partida para evaluar el impacto de la cuantizacion en tareas de sentido comun con lm-evaluation-harness.
- Prototipado de asistentes conversacionales: el modelo puede integrarse en un servidor de inferencia local para probar respuestas multi-turno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados medidos por el autor frente a WeirdCompound-v1.7-24b.i1-Q4_K_M.gguf como referencia:

| Metrica | Este archivo | Referencia (Q4_K_M) | Delta | Significacion |
|---|---|---|---|---|
| Tamano en disco | 12.858,5 MiB | 13.669,9 MiB | -5,94% | n/a |
| CommonsenseQA (acc_norm, 1.000 tareas) | 52,50% | 53,20% | -0,70 pp | p=0,337 (n.s.) |
| CosmosQA (acc_norm, 1.000 tareas) | 42,40% | 42,40% | 0,00 pp | p=1,000 (n.s.) |
| HellaSwag (acc_norm, 1.000 tareas) | 82,80% | 82,60% | +0,20 pp | p=0,839 (n.s.) |
| OpenBookQA (acc_norm, 500 tareas) | 47,20% | 46,40% | +0,80 pp | p=0,557 (n.s.) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 12.858,5 MiB (unos 12,86 GiB); con overhead de contexto y cache KV, se recomienda al menos 16 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para contextos largos o lotes mayores.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto reducido, y con holgura en 24 GB.
- Opciones de despliegue: exclusivamente ik_llama.cpp; no es compatible con llama.cpp estandar ni, por tanto, con Ollama o llama.cpp vanilla. El tag text-generation-inference aparece en el repo pero no se confirma soporte de TGI para estos tipos.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (WeirdCompound-v1.7-24b-IK-GGUF, 4,57 bpw) | 23,57B | no disponible | HellaSwag 82,80%, CommonsenseQA 52,50% | Apache 2.0 | GGUF solo para ik_llama.cpp |
| WeirdCompound-v1.7-24b.i1-Q4_K_M.gguf (referencia) | 23,57B | no disponible | HellaSwag 82,60%, CommonsenseQA 53,20% | Apache 2.0 | GGUF para llama.cpp |
| Modelo base FlareRebellion/WeirdCompound-v1.7-24b | 23,57B | no disponible | no disponible | Apache 2.0 | safetensors |
| Mistral Small 24B (referencia de categoria) | 24B | no disponible | no disponible | Apache 2.0 | pesos originales y GGUF de terceros |

No se dispone de datos de benchmarks de terceros para establecer una comparativa de rendimiento con modelos equivalentes.

## Limitaciones y advertencias

- Incompatibilidad de runtime: el archivo contiene tipos de cuantizacion exclusivos de ik_llama.cpp y no se puede cargar con llama.cpp estandar, Ollama ni la mayoria de servidores de inferencia habituales.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un merge comunitario sin model card detallada, no hay evaluacion de sesgos.
- Riesgo de alucinacion: no cuantificado; los benchmarks de sentido comun muestran un rendimiento moderado (CommonsenseQA 52,50%), lo que sugiere limitaciones en conocimiento factual.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto soportada ni los idiomas entrenados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los modelos fusionados en el merge.
- Caveat de produccion: el autor advierte que la mejora en RACE no debe interpretarse como mejora real para roleplay; tratar como "no peor que Q4_K_M".
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Koshkasa/FlareRebellion_WeirdCompound-v1.7-24b-IK-GGUF
- Modelo base: https://huggingface.co/FlareRebellion/WeirdCompound-v1.7-24b
- Runtime ik_llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
