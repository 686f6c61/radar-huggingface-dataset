# JW-Hubs/Qwen4-35B-A3B-GPTQ

## Resumen

Qwen4-35B-A3B-GPTQ es una cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario JW-Hubs. Se ha generado con Intel AutoRound en modo RTN (round-to-nearest, `iters=1`), sin el refinamiento iterativo SignRound, y se distribuye en formato GPTQ compatible con `auto_gptq` (group_size=128, simetrico). El modelo base lo desarrolla el equipo Qwen y combina una arquitectura MoE con atencion dispersa (QSA), atencion lineal Gated DeltaNet, un embedding lexico N-gram de 20B parametros (PLE) y una capa de prediccion multi-token (MTP).

El objetivo de esta publicacion es reducir el peso en VRAM de un modelo de 35B totales y 3B activos por token para hacerlo desplegable en una sola GPU, manteniendo en BF16 los componentes sensibles a la precision (encoder visual, atencion lineal, routers y expertos compartidos, indexadores QSA, embedding PLE y cabecera MTP). El resultado son unos 25,84 GiB de pesos y memoria no-torch en GPU, con la tabla N-gram PLE fijada en RAM del host.

Es relevante porque el modelo base es multimodal (image-text-to-text) y soporta razonamiento con modo thinking configurable, tool calling y decodificacion especulativa MTP. La contrapartida es que exige una build especifica de vLLM (`vllm/vllm-openai:qwen4`) que incluya la integracion Qwen4 MoE + QSA + PLE; las versiones estables no soportan aun `Qwen4MoeForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion dispersa QSA, atencion lineal Gated DeltaNet, embedding lexico N-gram (PLE) y capa MTP |
| Parametros totales | 35B nominales (27.873.163.155 en safetensors del repo cuantizado); incluye 20B de embedding PLE y 2B de capa MTP segun la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K verificados en la configuracion de servicio indicada (`--max-model-len 32k`); maximo nativo no disponible |
| Tipos de cuantizacion | W4A16 GPTQ (RTN, group_size=128, sym=True); componentes criticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout `auto_gptq`; libreria transformers; tags vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE y 256 expertos enrutados por capa (`gate_proj`, `up_proj`, `down_proj`), de los cuales se activan 3B parametros por token. Incorpora 10 capas de Qwen Sparse Attention (QSA) con indexadores propios, capas de atencion lineal Gated DeltaNet, conexiones hiperbolicas con restriccion de variedad (Manifold-Constrained Hyper-Connections), un embedding lexico parametrizado de 10M entradas N-gram (PLE) y una cabecera de prediccion multi-token (MTP) para decodificacion especulativa. Dispone ademas de un encoder visual, lo que habilita la entrada image-text-to-text.

Esta publicacion no entrena el modelo: solo cuantiza. El proceso usa Intel AutoRound `0.18.0.dev355` con `iters=1` (RTN puro), calibrado sobre `NeelNanda/pile-10k` con 256 muestras de 2048 tokens. Se cuantizan 30.760 de las 31.434 capas lineales: todos los expertos enrutados de las 40 capas MoE y las proyecciones q/k/v/o de las 10 capas QSA. Se preservan en BF16 el encoder visual, las capas `linear_attn.*`, los expertos compartidos y routers, las hyper-connections, los indexadores QSA, el embedding PLE y la cabecera MTP junto con `lm_head`. No se documentan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`) y preservacion del bloque de razonamiento con `preserve_thinking`.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el encoder visual se mantiene en BF16.
- Tool calling y function calling, con parser dedicado (`--tool-call-parser qwen4`) y eleccion automatica de herramienta en vLLM.
- Razonamiento multi-paso y uso en agentes, apoyado por el parser de razonamiento (`--reasoning-parser qwen4`).
- Decodificacion especulativa con la cabecera MTP integrada (hasta 3 tokens especulativos por paso).
- Generacion de codigo: la model card incluye ejemplos de funciones Python (fusion de listas enlazadas ordenadas).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede generar y completar funciones en Python y otros lenguajes, integrarse en pipelines de CI/CD mediante la API OpenAI-compatible de vLLM y usar tool calling para consultar repositorios o ejecutar tests.
- Agentes autonomos multi-paso: con `reasoning_effort` alto y parser de razonamiento, encaja en orquestadores que requieren planificacion, llamadas a herramientas y verificacion de resultados dentro de una ventana de 32K tokens.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinando el encoder visual con el razonamiento textual.
- Atencion al cliente automatizada: la ventana de 32K y el KV cache en fp8 (1.843.200 tokens, 57,60x de concurrencia a 32K) permiten conversaciones multi-turno con historial largo en un unico servidor.
- Generacion aumentada por recuperacion (RAG): el contexto de 32K admite insertar varios fragmentos recuperados; el modo no-thinking con `temperature=0.7` reduce latencia en respuestas extractivas.
- Despliegue en infraestructura de una sola GPU: con ~25,84 GiB de pesos en GPU y PLE en RAM del host, es viable en GPUs profesionales de 48-96 GB para servir endpoints compatibles con OpenAI.
- Prototipado de investigacion en multimodalidad: la licencia Apache 2.0 y el formato transformers permiten experimentar con el modelo cuantizado sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son de serving:

| Metrica | Valor |
|---|---|
| Pesos + memoria no-torch en GPU | 25,84 GiB |
| Memoria pico de activaciones + CUDA graphs | 5,29 GiB (3,41 + 1,88) |
| KV cache disponible (fp8) | 54,24 GiB (1.843.200 tokens, 57,60x concurrencia a 32K) |
| Longitud media de aceptacion MTP | 2,39 - 2,85 tokens por paso |
| Throughput en un solo stream (RTX PRO 600) | ~300 - 400 tok/s |

## Requisitos de hardware

- VRAM estimada: ~25,84 GiB de pesos en GPU mas ~5,29 GiB de activaciones y CUDA graphs; el embedding PLE (10M entradas N-gram) se fija en RAM del host, por lo que se necesita RAM de sistema suficiente para alojarlo.
- GPU recomendadas: RTX PRO 600 (verificada por el autor para las cifras de throughput), A100 80 GB, H100 80 GB y GPUs profesionales con 48 GB o mas para dejar margen al KV cache.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) con la configuracion documentada; el peso en GPU ya supera los 25 GiB.
- Despliegue: exclusivamente vLLM con la imagen `vllm/vllm-openai:qwen4` (build con soporte Qwen4 MoE + QSA + PLE). Requiere `--dtype bfloat16`, `--trust-remote-code`, `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8` y `--speculative-config` con metodo `mtp`.
- Latencia y throughput: ~300-400 tok/s en un solo stream con MTP de 3 tokens especulativos y aceptacion media de 2,39-2,85 tokens por paso (medido en RTX PRO 600). Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ (esta ficha) | 35B (27,87B en safetensors) | 3B | 32K verificado | W4A16 GPTQ RTN | Apache 2.0 | HF, requiere vLLM `qwen4` |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | BF16 | Apache 2.0 | HF |
| Alternativas de ~30-35B MoE con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Compatibilidad restringida: las versiones estables de vLLM no soportan `Qwen4MoeForConditionalGeneration` ni `Qwen4Exp`; es obligatorio usar la imagen `vllm/vllm-openai:qwen4` o una build equivalente.
- Requiere `--dtype bfloat16` de forma estricta: el kernel QSA lanza `NotImplementedError` si se carga en float16.
- La cuantizacion es RTN pura (`iters=1`) sin refinamiento SignRound, lo que puede degradar mas la calidad que una cuantizacion GPTQ con optimizacion iterativa; no se publican evaluaciones de la perdida de calidad.
- Riesgo de alucinacion inherente al modelo base; no se documentan tasas ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- El contexto maximo nativo no se documenta; las cifras de 32K corresponden a la configuracion de servicio verificada, no al limite del modelo.
- El embedding PLE se descarga en RAM del host: un servidor con poca RAM puede degradar el rendimiento o impedir el arranque.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/Qwen4-35B-A3B-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: https://github.com/intel/auto-round
- Paper de AutoRound (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
