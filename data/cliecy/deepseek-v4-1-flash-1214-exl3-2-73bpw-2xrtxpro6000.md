# cliecy/DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000 es una cuantizacion de precision mixta del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicada por el usuario cliecy. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 209.490.253.282 parametros totales segun los metadatos del Hub, disenado para ejecutarse con contexto completo de 1 millon de tokens sobre dos GPUs RTX PRO 6000 Blackwell Max-Q de 96 GB cada una.

El problema que resuelve es el de hacer viable la inferencia de un modelo MoE de gran tamano en hardware de estacion de trabajo de doble GPU consumer/prosumer, mediante una asignacion equilibrada de tasa-distorsion (Smart-YAQA Balanced-RD) a 2,729 bits por peso (bpw). La estrategia combina 11.200 expertos "calientes" en EXL3 de 3 bits residentes en VRAM de GPU con 4.160 expertos "frios" en EXL3 de 2 bits en RAM del host fijada, mas un drafter DSpark K=5 en 3 bits para decodificacion especulativa.

Es relevante ahora porque demuestra que un modelo de 209.000 millones de parametros con ventana de 1M tokens puede servirse a velocidades de decodificacion de 80-143 tokens por segundo en un solo nodo de dos GPUs, sin Docker ni compilacion, con una API compatible con OpenAI y soporte de tool calling, parser de razonamiento y entrada de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion MLA, expertos compartidos, normas, Embed/LM Head en BF16/FP8 nativo; 384 expertos por capa MoE |
| Parametros totales | 209.490.253.282 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3 3 bits (expertos calientes en VRAM), EXL3 2 bits (expertos frios en RAM del host), INT4 Engram, 3 bits EXL3 para el drafter DSpark K=5; 2,729 bpw globales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 190.549 tensores, 313,4 GB / 291,9 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura Mixture-of-Experts con 384 expertos por capa MoE, atencion MLA (Multi-head Latent Attention) y expertos compartidos. Esta version cuantizada aplica una asignacion por capa de tasa-distorsion equilibrada (`plan-rd-cold2.json`): cada capa MoE conserva un minimo estricto de 240 expertos calientes en 3 bits en VRAM (al menos 320/384 en las capas estructurales ancla L00-L03 y L36-L39), y asigna el resto del presupuesto hasta un total de 11.200 expertos calientes en 3 bits segun el criterio normalizado de salida SwiGLU `ΔMSE / E_y`. Los 4.160 expertos frios restantes residen en RAM del host fijada en EXL3 2 bits (unos 34,5 GiB), servidos mediante una cache LRU de GPU de 512 slots.

Segun la model card, el 88,0% de todas las activaciones de expertos enrutados impactan directamente en VRAM de 3 bits (peor capa individual: 76,8%), cerrando el 97,5% de la brecha de tasa-distorsion 2→3 bits (100,0% en L36-L39). Las capas no enrutadas (atencion MLA, expertos compartidos, normas, Embed/LM Head) permanecen en BF16/FP8 nativo. Se incluye decodificacion especulativa DSpark con K=5, con una tasa medida de 7,22 tokens por paso.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con contexto de hasta 1 millon de tokens.
- Razonamiento con parser dedicado (`deepseek_v41`) y modo de pensamiento controlable mediante `chat_template_kwargs` (`thinking`).
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI.
- Entrada de vision (vision input) segun la descripcion del quickstart.
- Decodificacion especulativa DSpark K=5 integrada en el servidor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo, matematicas y agentes: no detalladas explicitamente en la informacion proporcionada, aunque los benchmarks de KL incluyen dominios "Agentic", "Code" y "Neutral".

## Casos de uso

- Analisis de repositorios completos y documentos extensos: con 1M tokens de contexto, el modelo puede ingerir bases de codigo o contratos completos en una sola pasada sin troceado, algo adecuado para revision de codigo y auditoria documental.
- Agentes autonomos multi-paso: el soporte de tool calling, el parser de razonamiento y la decodificacion especulativa permiten cadenas de llamadas a herramientas con latencia baja (TTFT de 0,14 s en cadenas cortas).
- Generacion de codigo asistida en produccion: la API compatible con OpenAI facilita integrarlo en pipelines de CI/CD y en asistentes de IDE, con 143,4 tok/s en decodificacion de un solo flujo.
- Atencion al cliente automatizada: el contexto de 1M tokens permite mantener historiales largos y documentacion de producto en la misma ventana, con concurrencia agregada de hasta 280,3 tok/s a c=16.
- Procesamiento de documentos con vision: la entrada de vision habilita extraccion de informacion de capturas, PDF escaneados o diagramas dentro de flujos de razonamiento.
- Inferencia por lotes en estacion de trabajo: el preset `throughput` (256K de contexto, 32 secuencias) y la concurrencia medida a c=4/c=8/c=16 lo hacen apto para procesamiento offline de lotes en un nodo de dos GPUs.
- Evaluacion de calidad de cuantizacion: util como referencia para investigadores que comparan estrategias de cuantizacion mixta frente al FP8 oficial, con metricas KL publicadas por dominio.

## Benchmarks y rendimiento

Metricas medidas por el autor sobre 2x RTX PRO 6000 Blackwell con 245 GiB de RAM:

| Metrica | Resultado |
|---|---|
| Decodificacion un flujo (c=1) | 143,4 tok/s (corto, TTFT 0,14 s, DSpark 7,22 tok/step); 90,7 tok/s (13K); 80,3 tok/s (46K) |
| Decodificacion concurrente agregada | 194,8 tok/s (c=4); 233,4 tok/s (c=8); 280,3 tok/s (c=16); 152,0 tok/s (13K c=4) |
| Prefill | 10.800-11.039 tok/s (prompts de 13K-52K) |
| KL retenido frente a FP8 oficial (49.152 posiciones/dominio) | Agentic: 0,00882 (Top-1 98,18%, ΔPPL +0,11%); Code: 0,03844 (95,18%); Neutral: 0,05820 (92,41%) |
| Huella de memoria | VRAM 90,8 GiB en reposo / 94,95 GiB pico por GPU; RAM del host 160,4 / 245 GiB pico (84,6 GiB libres) |
| Huella en disco | 291,9 GiB (313,4 GB, 48 shards safetensors, 190.549 tensores) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 90,8 GiB en reposo y 94,95 GiB en pico por GPU, es decir, dos GPUs de 96 GB como minimo.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell Max-Q (96 GB x 2, PCIe, sm_120). No cabe en GPUs consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) por el tamano del modelo.
- RAM del host: 245 GiB recomendados; pico medido de 160,4 GiB con 84,6 GiB libres.
- Almacenamiento: 291,9 GiB en disco para los 48 shards mas el runtime raizless (~30 GB en `~/.cache/dsv41-1214`).
- Despliegue: vLLM (`vllm/vllm-openai` fijado por digest via `crane`) con overlay `sm_120` propio, `vllm-exl3` (AGPL-3.0-only, fuente incluida en `runtime/src/`) y ExLlamaV3 (MIT). El script `run.sh` automatiza la puesta en marcha sin Docker ni root.
- Presets disponibles: `balanced` (1M de contexto, 16 secuencias), `latency` (4 secuencias) y `throughput` (256K de contexto, 32 secuencias).
- Latencia y throughput: TTFT de 0,14 s en cadenas cortas; 143,4 tok/s en decodificacion c=1; hasta 280,3 tok/s agregados a c=16; prefill de 10.800-11.039 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000 (este) | 209,5B | 1M | EXL3 2,729 bpw (mixta 3/2 bits) | MIT | Hugging Face (6 descargas) |
| DeepSeek-V4.1-Flash-1214 (base) | 209,5B | 1M | FP8/BF16 nativo | MIT | Hugging Face |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria; la unica referencia directa es el modelo base DeepSeek-V4.1-Flash-1214, del que esta version deriva por cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la cuantizacion a 2,729 bpw introduce una degradacion medida frente al FP8 oficial (KL de 0,00882 en Agentic, 0,03844 en Code y 0,05820 en Neutral), con Top-1 entre 92,41% y 98,18%.
- Limitaciones de contexto o idioma: el contexto maximo es de 1M tokens solo en el preset `balanced`; el preset `throughput` lo reduce a 256K. Los idiomas soportados no estan documentados.
- Restricciones de licencia: los pesos derivados son MIT, pero el stack de servicio incluye `vllm-exl3` bajo AGPL-3.0-only, lo que puede afectar a despliegues comerciales que redistribuyan el runtime.
- Caveats para produccion: requiere exactamente GPUs sm_120 (Blackwell) y dos unidades de 96 GB; las variables `EXL3_HOST_CACHE_HOT=0` y `EXL3_HOST_THP=0` deben mantenerse en esos valores para evitar fallos con expertos mixtos 3/2 bits y bloqueos de compactacion THP bajo `systemd-oomd`. El modelo tiene solo 6 descargas y 1 like, por lo que el soporte de la comunidad es muy limitado. No se dispone de informacion sobre el numero de parametros activos ni sobre el entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio con scripts, pipeline de cuantizacion y zoo de modelos: https://github.com/cliecy/DeepSeek-V4.1-Flash-2xRTXPRO6000
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
