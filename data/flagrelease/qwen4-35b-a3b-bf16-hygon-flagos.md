# FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen, publicado con pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto, imagen y vídeo, activa aproximadamente 3B parametros por pasada de inferencia y soporta de forma nativa una ventana de contexto de 1M tokens. Su arquitectura hibrida combina atencion lineal y atencion dispersa (sparse attention), disenada especificamente para flujos de trabajo de agentes de largo horizonte.

La ficha que nos ocupa, FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS, no es el modelo original sino una adaptacion de despliegue publicada por la comunidad Zhongzhi FlagOS. Se trata de la variante BF16 empaquetada para las DCU de Hygon (arquitectura gfx938), distribuida como imagen de contenedor con vLLM y el stack FlagOS. El repositorio contiene los pesos en formato safetensors con un total real de 56.823.261.843 parametros y un tamano de 113,7 GB.

Su relevancia actual radica en que demuestra la portabilidad del modelo a hardware no NVIDIA desde el dia cero: la comunidad FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos, cubriendo desde centros de datos hasta endpoints personales. La model card reporta ademas resultados oficiales de Qwen en DeepSWE v1.1 (61,8) y AutomationBench-AA (57,9), por encima de Qwen3.8-Flash-Next.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y atencion dispersa (sparse attention) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | Aproximadamente 3B por inferencia (denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | BF16 (esta variante); el ecosistema FlagOS ofrece variantes W4A16, W8A8 y W4A8 para otros chips |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidades de entrada | Texto, imagen y video |
| Hardware objetivo de esta variante | Hygon DCU gfx938, 144 GiB HBM por tarjeta |
| Stack de inferencia | vLLM 0.32.0 con plugins FlagOS sobre DTK 26.04 (compatible ROCm 6.4.0) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea una arquitectura MoE con un total de 56,8B parametros y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de representacion de un modelo mucho mayor. La innovacion estructural principal es la combinacion de atencion lineal con atencion dispersa, un diseno hibrido orientado a sostener ventanas de contexto de 1M tokens sin que el coste cuadratico de la atencion tradicional resulte prohibitivo. Los scripts de despliegue de la variante Hygon exponen flags especificos para esta maquinaria, como la atencion dispersa QSA y el indexer de decodificacion, lo que confirma que la atencion dispersa forma parte activa del grafo de inferencia.

El modelo es multimodal nativo: procesa texto, imagen y video dentro de la misma pila. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La model card si menciona un parametro de configuracion de esfuerzo de razonamiento (`VLLM_FL_QWEN4_REASONING_EFFORT`) y un parser de razonamiento tipo qwen3, lo que sugiere soporte de modo de pensamiento configurable.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y video como entradas nativas (multimodalidad integrada, no mediante adaptadores externos).
- Razonamiento matematico de alto nivel: 93,4 en Math_500 en la variante Hygon.
- Razonamiento cientifico: 84,2 en GPQA Diamond en la variante Hygon.
- Ingenieria de software: 61,8 en DeepSWE v1.1 segun resultados oficiales de Qwen.
- Automatizacion de tareas y agentes: 57,9 en AutomationBench-AA.
- Soporte de modo de razonamiento configurable mediante parametro de esfuerzo (`REASONING_EFFORT`) y parser de razonamiento qwen3.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del repositorio.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque declarado hacia flujos de agentes lo hace probable.

## Casos de uso

- Analisis de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes anuales completos, expedientes o bases de conocimiento extensas en una sola pasada sin fragmentacion, lo que evita la perdida de informacion entre trozos.
- Bases de conocimiento empresariales: el contexto nativo de 1M tokens y la licencia Apache 2.0 permiten desplegar sistemas RAG o de consulta directa sobre corpus internos sin restricciones comerciales.
- Agentes de automatizacion de tareas: la puntuacion de 57,9 en AutomationBench-AA y el diseno para flujos de largo horizonte lo hacen adecuado para agentes que encadenan decenas de pasos con estado persistente.
- Asistencia en ingenieria de software: con 61,8 en DeepSWE v1.1, puede integrarse en pipelines de revision de codigo, generacion de parches y resolucion de issues sobre repositorios grandes que caben en contexto.
- Analisis de video y documentos visuales: la multimodalidad nativa permite extraer informacion de grabaciones, capturas o PDF escaneados dentro del mismo flujo conversacional.
- Despliegue en infraestructura Hygon: la variante incluye imagen Docker y scripts listos para produccion, lo que permite poner el modelo en servicio en DCU gfx938 en minutos con vLLM y el stack FlagOS.
- Inferencia en el borde y endpoints personales: el ecosistema FlagOS ofrece variantes W4A8 para CPU ARM de Mac y W4A16 para Iluvatar MR100, lo que habilita despliegues fuera de centros de datos.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando la variante Hygon-FlagOS con la variante original sobre NVIDIA:

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Hygon-FlagOS |
|---|---|---|
| Math_500 | 93,8 | 93,4 |
| GPQA_Diamond | 84,85 | 84,2 |
| Mmbench_en | 93,2 | En evaluacion |
| MmStar | 79,93 | En evaluacion |

La model card indica ademas que el modelo supera a Qwen3.8-Flash-Next en DeepSWE v1.1 (61,8) y AutomationBench-AA (57,9), y que vence a Qwen3.8-27B e Inkling2 Mini en la mayoria de benchmarks evaluados. No se proporcionan las cifras concretas de esas comparaciones.

## Requisitos de hardware

- VRAM estimada: la variante BF16 ocupa 113,7 GB en disco y carga aproximadamente 106 GiB de pesos en memoria, segun las notas de arranque del contenedor.
- GPU objetivo de esta variante: Hygon DCU gfx938 con 144 GiB de HBM por tarjeta; el despliegue documentado usa una sola tarjeta.
- Configuracion de servicio: tensor-parallel-size 1, pipeline-parallel-size 1, `--gpu-memory-utilization 0.92`, `--max-num-seqs 64` y `--max-num-batched-tokens 8192` (ampliable a 16384 segun memoria).
- Cabe en GPU de consumo: no en BF16; se requieren variantes cuantizadas. El ecosistema FlagOS publica W4A16 para Iluvatar MR100, W8A8 para AMD y W4A8 para CPU ARM de Mac, pero no se detalla el soporte para GPUs de consumo NVIDIA en la informacion disponible.
- Opciones de despliegue: vLLM 0.32.0 con plugins FlagOS dentro de la imagen Docker oficial; el modelo se distribuye tambien via ModelScope y Hugging Face. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: el primer arranque tarda aproximadamente 2-3 minutos (carga de 106 GiB de pesos y captura de CUDA graphs). No se publican cifras de throughput ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante) | 56,8B totales / ~3B activos | 1M tokens | Apache 2.0 | Multimodal nativo, MoE hibrido con atencion lineal y dispersa |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA segun la model card |
| Qwen3.8-27B | 27B (por denominacion) | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoria de benchmarks evaluados segun la model card |
| Inkling2 Mini | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoria de benchmarks evaluados segun la model card |

No se dispone de especificaciones detalladas de los modelos comparables en la informacion proporcionada; las cifras de parametros y contexto de las alternativas figuran como no disponibles.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran chino e ingles; el rendimiento en castellano u otras lenguas no esta garantizado ni documentado.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad; como todo modelo generativo, requiere verificacion en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del stack FlagOS y de la imagen Docker, que pueden tener terminos propios distintos de los del modelo.
- Esta variante esta atada a hardware Hygon DCU gfx938 y al stack DTK 26.04; no es portable directamente a NVIDIA sin usar la variante correspondiente del ecosistema FlagOS.
- Los benchmarks de multimodalidad (Mmbenc_en y MmStar) figuran como "en evaluacion" para la variante Hygon, por lo que su paridad con la version NVIDIA no esta confirmada.
- El contexto de 1M tokens tiene un coste de memoria KV considerable; el despliegue documentado usa `--max-model-len auto`, lo que puede limitar la ventana efectiva segun la VRAM disponible.
- El soporte de tool calling y function calling no se confirma explicitamente en la model card; conviene validarlo antes de disenar agentes que dependan de ello.
- El repositorio tiene muy poca traccion (56 descargas, 0 likes) y fue creado en diciembre de 2026; es un artefacto de despliegue comunitario, no la publicacion oficial del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS
- Modelo en ModelScope: disponible via `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS`
- Imagen Docker FlagOS-Hygon: `harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-hygon001-gems5.5.0-tree0.7.1-cxnone-plugin0.0.0-gemsvllm0.3.0-vllm0.32.0-cp310-pt210-dtk2604-x64-6.4.0-v1.7.0c:202612041020`
- Repositorio oficial de Qwen: no disponible en la informacion proporcionada
- Paper tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
