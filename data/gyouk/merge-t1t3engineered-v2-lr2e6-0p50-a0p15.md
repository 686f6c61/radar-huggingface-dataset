# gyouk/Merge-T1T3Engineered-v2-lr2e6-0p50-a0p15

## Resumen

`gyouk/Merge-T1T3Engineered-v2-lr2e6-0p50-a0p15` es un checkpoint publicado en Hugging Face por el usuario `gyouk`, derivado mediante ajuste fino del modelo base `meta-llama/Llama-3.1-8B-Instruct`. Segun los metadatos del Hub, sus 7.504.928.768 parametros corresponden a los de Llama 3.1 8B, y la model card incluida referencia la serie Skywork-Reward-V2, un conjunto de modelos de recompensa (reward models) de tipo Bradley-Terry entrenados sobre 26 millones de pares de preferencias.

El pipeline declarado es `text-classification`, lo que encaja con el uso previsto de un reward model: puntuar respuestas o pares de respuestas. El nombre del repositorio sugiere una fusion (merge) de checkpoints de las tareas T1 y T3 con hiperparametros de learning rate 2e-6 y pesos 0,50 y 0,15, aunque no se documenta el procedimiento. La relevancia actual radica en que los reward models abiertos de 8B se emplean tanto para RLHF/DPO como para reranking en produccion, y esta variante se apoya en la base de Llama 3.1-Instruct, con 128K tokens de contexto nominal.

El repositorio tiene 0 descargas y 0 likes, ocupa 15,0 GB y no incluye datos de evaluacion propios ni descripcion de los datos de entrenamiento empleados en este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1; detalles no disponibles en la model card de este checkpoint) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens nominales de Llama 3.1-Instruct (no verificado para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el formato safetensors admite cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | No disponible (la model card de Llama 3.1 declara 8 idiomas, no confirmado para este checkpoint) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros en su version original (el Hub reporta 7.504.928.768, diferencia probablemente debida al recuento de parametros en safetensors) con normalizacion RMSNorm, atencion por grupos (GQA) y tokenizador BPE de 128.256 entradas. El identificador del repositorio indica un proceso de merge de dos checkpoints denominados T1 y T3 con coeficientes 0,50 y 0,15 y un learning rate de 2e-6, pero no se aporta ni el metodo de fusion (SLERP, linear, TIES, DARE) ni las recetas de entrenamiento originales.

La model card del repositorio reproduce la documentacion de Skywork-Reward-V2, que describe un conjunto de ocho modelos de recompensa de tipo Bradley-Terry entrenados sobre una mezcla de 26 millones de pares de preferencias curados mediante un pipeline combinado humano-LLM. Segun esa documentacion, la serie se evaluo en siete benchmarks (RewardBench v1, RewardBench v2, PPE Preference, PPE Correctness, RMB, RM-Bench y JudgeBench) y la variante de 8B sobre Llama 3.1-Instruct "supera a todos los reward models existentes en todos los benchmarks de media". No hay evidencia en la informacion disponible de que esas cifras correspondan a este checkpoint mergeado en concreto.

## Capacidades

- Puntuacion de respuestas y pares de respuestas (pipeline `text-classification`), orientada a reward modeling de tipo Bradley-Terry.
- Generacion de texto subyacente heredada de Llama 3.1-Instruct, aunque el uso declarado es de clasificacion/regresion de puntuacion, no de generacion.
- Razonamiento y seguimiento de instrucciones derivados del modelo base Instruct.
- Soporte de tool calling y function calling en el modelo base (no verificado tras el merge).
- Capacidad multilingue en el modelo base (8 idiomas oficiales de Llama 3.1: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes); no confirmada para este checkpoint.
- No se documentan capacidades de vision, audio, modo thinking ni decodificacion especulativa.

## Casos de uso

- Anotacion automatica de pares de preferencias para pipelines de RLHF o DPO: el modelo puntua respuestas candidatas y sustituye o complementa la revision humana previa al entrenamiento.
- Reranking en asistentes conversacionales: se generan varias respuestas candidatas y el reward model elige la de mayor puntuacion, aprovechando que hereda el formato de chat de Llama 3.1-Instruct.
- Filtrado de datos sinteticos: puntuar generaciones masivas de modelos generadores para descartar las de baja calidad antes de construir datasets de instrucciones.
- Evaluacion continua de asistentes LLM: servir como juez proxy en un panel de evaluacion interno, complementando metricas de referencia escasas o caras.
- Control de calidad en produccion de contenido: clasificar borradores y detectar respuestas con baja preferencia antes de su publicacion.
- Investigacion en fusiones de modelos: servir como punto de comparacion frente a Skywork-Reward-V2-Llama-3.1-8B y otros reward models al evaluar recetas de merge.
- Deteccion de anomalias en trazas de agentes: puntuar cada paso intermedio de un agente y marcar trayectorias con puntuaciones bajas para revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint en la informacion disponible. La model card adjunta incluye, en cambio, una tabla comparativa correspondiente a la serie Skywork-Reward-V2 (de la que forma parte el modelo base de referencia), reproducida a continuacion tal cual aparece en la documentacion del autor:

| Categoria | Modelo | RewardBench v1 | RewardBench v2 | PPE Preference | PPE Correctness | RMB | RM-Bench | JudgeBench | Media |
|---|---|---|---|---|---|---|---|---|---|
| Bradley-Terry | Llama-3-OffsetBias-RM-8B | 89,0 | 64,8 | 59,2 | 64,1 | 57,8 | 71,3 | 63,5 | 67,1 |
| Bradley-Terry | ArmoRM-Llama3-8B-v0.1 | 90,4 | 66,5 | 60,6 | 60,6 | 64,6 | 69,3 | 59,7 | 67,4 |
| Bradley-Terry | Internlm2-20b-reward | 90,2 | 56,3 | 61,0 | 63,0 | 62,9 | 68,3 | 64,3 | 66,6 |
| Bradley-Terry | Skywork-Reward-Llama-3.1-8B-v0.2 | 93,1 | 71,8 | 62,2 | 62,5 | 66,6 | 72,1 | 62,9 | 70,2 |
| Bradley-Terry | LDL-Reward-Gemma-2-27B-v0.1 | 95,0 | 72,5 | 62,4 | 63,9 | 67,9 | 71,1 | 64,2 | 71,0 |
| Bradley-Terry | Skywork-Reward-Gemma-2-27B-v0.2 | 94,3 | 75,3 | 63,6 | 61,9 | 69,4 | 70,0 | 66,5 | 71,6 |
| Bradley-Terry | INF-ORM-Llama3.1-70B | 95,1 | 76,5 | 64,2 | 64,4 | 70,5 | 73,8 | 70,2 | 73,5 |
| Generativo | GPT-4o | 86,7 | 64,9 | 67,7 | - | 73,8 | - | 59,8 | - |
| Generativo | Claude-3.5-Sonnet | 84,2 | 64,7 | 67,3 | - | 70,6 | - | 64,8 | - |
| Generativo | DeepSeek-GRM-27B | 88,5 | - | 65,3 | 60,4 | 69,0 | - | - | - |
| Generativo | DeepSeek-GRM-27B (con MetaRM) | 90,4 | - | 67,2 | 63,2 | 70,3 | - | - | - |
| Generativo | RM-R1-Qwen-Instruct-32B | 92,9 | - | - | - | 73,0 | 79,1 | - | - |
| Generativo | RM-R1-DeepSeek-Distill-Qwen-32B | 90,9 | - | - | - | 69,8 | 83,9 | - | - |

El resto de la tabla queda truncado en la informacion proporcionada y no se reproduce.

## Requisitos de hardware

- Peso en disco del repositorio: 15,0 GB, lo que implica dos copias de parametros en safetensors (probablemente pesos en fp32 o archivos duplicados) y no un 8B en bf16 estandar (16,1 GB en fp16/bf16 con cabecera), por lo que conviene revisar el contenido del repo antes de desplegar.
- VRAM en bf16/fp16: en torno a 16-17 GB de pesos mas activaciones; aproximadamente 20-24 GB totales para secuencias largas.
- VRAM en cuantizacion INT8: unos 8-9 GB; en INT4 (GGUF Q4_K_M): unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 con lotes grandes; A10G, L4 o RTX 4090 (24 GB) para bf16 con lotes pequenos; RTX 4070 Ti / 4080 (16 GB) solo con cuantizacion INT8 o INT4.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con margen y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: `transformers` (declarado como libreria), vLLM, TGI y `text-embeddings-inference` (etiquetado `text-embeddings-inference` y `endpoints_compatible`); llama.cpp/Ollama requieren convertir previamente los pesos safetensors a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gyouk/Merge-...`) | 7,50B | No verificado (128K nominales por base) | Llama 3.1 Community License | Sin datos | Hugging Face, 0 descargas |
| Skywork-Reward-V2-Llama-3.1-8B | 8,03B | 128K nominales | Llama 3.1 Community License | Documentado en la model card de la serie (cifras incluidas en la tabla anterior) | Hugging Face, coleccion oficial Skywork |
| Skywork-Reward-Llama-3.1-8B-v0.2 | 8,03B | 128K nominales | Llama 3.1 Community License | Media 70,2 en los siete benchmarks de la tabla | Hugging Face |
| INF-ORM-Llama3.1-70B | 70B | 128K nominales | No disponible en la informacion | Media 73,5 en la misma tabla | Hugging Face |
| ArmoRM-Llama3-8B-v0.1 | 8B | No disponible | No disponible | Media 67,4 en la misma tabla | Hugging Face |

La comparacion con el checkpoint de este repositorio queda limitada porque no existen cifras propias publicadas.

## Limitaciones y advertencias

- No hay datos de evaluacion del checkpoint en si: las metricas de la model card pertenecen a la serie Skywork-Reward-V2, no necesariamente a esta fusion.
- La model card no documenta el metodo de merge, los datos empleados en los pasos T1/T3 ni el criterio de seleccion de hiperparametros, lo que dificulta reproducibilidad.
- El pipeline declarado (`text-classification`) y la cabecera de clasificacion pueden no coincidir con la salida esperada de un reward model (un escalar por par de messages); conviene verificar `config.json` y la head antes de integrarlo.
- Tamano atipico del repo (15,0 GB para 7,5B parametros): existe riesgo de pesos duplicados o precision fp32; comprobar la memoria real necesaria al cargar.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (notificacion a Meta, atribucion del modelo base, restricciones de uso aceptable); no es una licencia open source estandar y requiere revision legal antes de produccion.
- Riesgo de alucinacion y sesgo: al derivar de un modelo Instruct, las puntuaciones pueden reflejar sesgos de longitud, formato y estilo del modelo base y del dataset de preferencias.
- El repositorio tiene 0 descargas y 0 likes y fue actualizado a los dos minutos de su creacion; no hay historial ni validacion comunitaria.
- Idiomas y capacidades multilingues del checkpoint no estan verificados.
- No se han publicado datos de latencia, throughput ni requisitos de despliegue de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Merge-T1T3Engineered-v2-lr2e6-0p50-a0p15
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper referenciado (arXiv:2507.01352): https://arxiv.org/abs/2507.01352
- Coleccion Skywork-Reward-V2 en Hugging Face: https://huggingface.co/collections/Skywork/skywork-reward-v2-685cc86ce5d9c9e4be500c84
- Repositorio GitHub de Skywork-Reward-V2: https://github.com/SkyworkAI/Skywork-Reward-V2
- Skywork-Reward-V2-Llama-3.1-8B: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Skywork-Reward-V2-Llama-3.1-8B-40M: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B-40M
- Coleccion completa de modelos Skywork-Reward-V2 en Hugging Face (enlace del README, sin URL adicional): https://huggingface.co/collections/Skywork/skywork-reward-v2-685cc86ce5d9c9e4be500c84
