# nchapman/Qwen4-35B-A3B-W4A16-HGPTQ

## Resumen

Qwen4-35B-A3B-W4A16-HGPTQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, un Mixture-of-Experts (MoE) de tipo vision-lenguaje. La cuantizacion la firma nchapman y se distribuye bajo licencia Apache 2.0. El modelo base combina 40 capas hibridas de GatedDeltaNet y atencion indexada QSA, 256 expertos enrutados y una tabla PLE (Parameter-Level Embedding) de n-gramas de nivel 1 de 20,5 mil millones de parametros, ademas de una torre de vision y un drafter especulativo Multi-Token Prediction integrado.

El objetivo de esta version es reducir el peso del modelo de 105,84 GiB en BF16 a 30,24 GiB en safetensors (3,5 veces menor), manteniendo una fidelidad casi identica a BF16 en las salidas del asistente: la perplejidad pasa de 2,6251 a 2,6385 (+0,51%) con un acuerdo top-1 del 93,50% en el conjunto de prueba probe-v4. Esto permite ejecutar un MoE multimodal de 57.331.823.251 parametros totales en entornos de 24 GB de VRAM mediante la herramienta warp34, o en vLLM con la imagen oficial de Qwen4.

La relevancia actual radica en que demuestra que es posible servir un modelo multimodal MoE de gran tamano con tool calling, razonamiento y vision en hardware de consumo o en una unica GPU con memoria unificada como la NVIDIA DGX Spark (GB10), gracias a la combinacion de cuantizacion W4A16 con transformada de Hadamard, compresion de la tabla PLE y decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas GatedDeltaNet + atencion indexada QSA, 256 expertos enrutados, hyper-conexiones de 4 flujos, torre de vision, drafter MTP |
| Parametros totales | 57.331.823.251 |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con Hadamard; PLE en Custom-LUT4 g32; lm_head en W8_g64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas que alternan GatedDeltaNet (atencion lineal con estado recurrente) y atencion indexada QSA. Contiene 256 expertos enrutados por capa, hyper-conexiones de 4 flujos y una tabla PLE de n-gramas de nivel 1 de 20,5B parametros que actua como memoria de lookup. Incorpora ademas una torre de vision para entrada image-text-to-text y un drafter Multi-Token Prediction (MTP) para decodificacion especulativa.

Esta version cuantizada aplica GPTQ W4A16 con transformada de Hadamard a todos los componentes: los 256 expertos enrutados por capa, los expertos compartidos, las capas de atencion y GDN, la torre de vision, el drafter MTP y la tabla PLE (que pasa de 41 GB a 10,73 GiB mediante Custom-LUT4 g32). El proceso de calibracion se realizo sobre el checkpoint `e45bb952` del modelo base, con el drafter MTP recuantizado contra los pesos actualizados. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento nativo (etiquetas think) y parser dedicado en vLLM.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision cuantizada incluida.
- Tool calling y function calling, con parser `qwen4` y soporte de eleccion automatica de herramienta en vLLM.
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa mediante el drafter MTP integrado (3 tokens especulativos por iteracion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Despliegue de un asistente multimodal en una unica GPU de 24 GB: gracias a warp34 y a la compresion de la tabla PLE via mmap, el modelo cabe en 1x24 GB con cache de expertos calientes, lo que permite servir texto, razonamiento y vision en hardware de consumo.
- Atencion al cliente con soporte de imagenes: el modelo procesa entradas image-text-to-text y mantiene tool calling, adecuado para tickets que incluyen capturas o documentos escaneados.
- Agentes autonomos con function calling: el soporte nativo de tool calling y el parser `qwen4` en vLLM permiten integrar el modelo en pipelines de agentes que consultan APIs externas y ejecutan acciones multi-paso.
- Razonamiento con modo thinking en produccion: el parser de razonamiento de vLLM separa la cadena de pensamiento de la respuesta final, util para tareas de analisis que requieren trazabilidad.
- Inferencia de alto throughput en servidores con vLLM: la imagen oficial `vllm/vllm-openai:qwen4` carga el modelo sin plugins adicionales y con decodificacion especulativa MTP, lo que reduce la latencia por token en cargas concurrentes.
- Evaluacion e investigacion en hardware limitado: la fidelidad casi BF16 (93,50% de acuerdo top-1) permite usar esta cuantizacion para experimentos de investigacion sin acceso a GPUs de 80 GB.
- Despliegue en AMD ROCm: la imagen `vllm/vllm-openai-rocm:qwen4` ofrece una ruta de servicio en GPUs AMD con el mismo soporte de tool calling y razonamiento.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantizacion, no de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Metrica | BF16 | W4A16 | Diferencia |
|---|---|---|---|
| Perplejidad (probe-v4, 591k tokens) | 2,6251 | 2,6385 | +0,51% |
| KL media | no disponible | 0,0600 | no disponible |
| Acuerdo top-1 asistente | referencia | 93,50% | no disponible |
| Top-1 vision aislado (vision-probe-v2) | referencia | 95,36% | no disponible |
| Top-1 vision E2E | referencia | 94,70% | no disponible |
| Top-1 MTP aislado | referencia | 95,01% | no disponible |
| Top-1 MTP asistente aislado | referencia | 98,28% | no disponible |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 30,24 GiB de safetensors totales, de los cuales 19,51 GiB son el modelo activo (17,39 GiB tronco MoE de 40 capas, 1,44 GiB embed y lm_head W8_g64, 0,46 GiB MTP nativo, 0,22 GiB vision) y 10,73 GiB la tabla PLE comprimida que se transmite via mmap.
- GPU recomendadas: 1x24 GB con warp34 (cache de expertos calientes por niveles y PLE en mmap) o 2x24 GB; verificado en NVIDIA DGX Spark (GB10, memoria unificada, 29,33 GiB de huella).
- Cabe en GPU de consumo: si, en GPUs de 24 GB (por ejemplo RTX 4090) mediante warp34 con la tabla PLE paginada desde CPU.
- Opciones de despliegue: warp34 (`warp34 serve`), vLLM con la imagen oficial `vllm/vllm-openai:qwen4` o `vllm/vllm-openai-rocm:qwen4` en AMD, con `--trust-remote-code` para cargar los hooks `vllm_warp_quant.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo incorpora decodificacion especulativa MTP con 3 tokens especulativos para reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-HGPTQ | 57,3B (3B activos) | no disponible | Apache 2.0 | Hugging Face, warp34, vLLM | Cuantizacion 4 bits multimodal con MTP |
| Qwen/Qwen4-35B-A3B (BF16) | 57,3B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 105,84 GiB |
| nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ | 57,3B (3B activos) | no disponible | Apache 2.0 | Hugging Face, warp34 | Variante con drafter de difusion por bloques (Dflash2) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible aunque pequena: +0,51% de perplejidad y 93,50% de acuerdo top-1 frente a BF16, lo que puede acumular errores en tareas de alta precision.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas con contexto largo.
- El despliegue en vLLM requiere `--trust-remote-code` y la imagen oficial de Qwen4; otras versiones de vLLM pueden no cargar los hooks de cuantizacion.
- El soporte de DFlash en vLLM para Qwen4 esta pendiente de integracion upstream segun la model card.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento del modelo cuantizado en el dominio de produccion antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter Dflash2 cuantizado: https://huggingface.co/nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ
- Repositorio warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (incluido en el repositorio del modelo)
