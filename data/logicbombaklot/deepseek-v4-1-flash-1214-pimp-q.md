# LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q

## Resumen

DeepSeek-V4.1-Flash-1214-PIMP-Q es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture-of-Experts (MoE) con 748.494.643.824 parametros totales desarrollado por DeepSeek y cuantizado por LogicBombaklot. El modelo combina un backbone MoE de 551,88B parametros con 384 expertos enrutados (activa 16B parametros por token en decode y 8B en prefill) junto con una tabla de lookup Per-Layer Engram de 196,61B parametros que almacena conocimiento estatico de 4-gramas.

La cuantizacion PIMP-Q (Procrustean Isomorphic Manifold Programming - Quantization) reduce la memoria activa a 140,0 GB (130,36 GiB) a 2,03 bits por peso, lo que representa una compresion de 7,89x respecto a BF16 y 3,94x respecto a FP8, manteniendo el 100% de los 384 expertos enrutados. El modelo esta pensado para despliegue en llama.cpp con streaming lazy desde NVMe para la tabla Engram, que se aisla en un shard independiente de 103,01 GiB y no consume VRAM cableada.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion sub-2-bit aplicada a un modelo MoE de frontera de 748,5B parametros, con refinamiento en espacio de pesos (WSP) y calibracion de razonamiento Concept-Country, orientada a despliegues con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Per-Layer Engram y CSA2 Cross-Layer Latent Attention |
| Parametros totales | 748.494.643.824 (551,88B backbone MoE + 196,61B Per-Layer Engram) |
| Parametros activos | 16B por token en decode; 8B en prefill; 6 expertos activos de 384 |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF PIMP-Q: 2,03 bpw medio; trunk activo en F32/Q8_0/Q6_K; expertos en IQ3_XXS, IQ2_XXS, IQ2_XS e IQ1_M; Engram en IQ4_NL (4,50 bpw) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards, 260,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 384 expertos enrutados, de los cuales se activan 6 por token. El backbone MoE concentra 551,88B parametros, mientras que una tabla Per-Layer Engram de 196,61B parametros almacena conocimiento estatico de 4-gramas en `per_layer_token_embd.weight`. La arquitectura incluye CSA2 Cross-Layer Latent Attention, un router gate de 384 vias, un mixer de hiperconexiones mHC Sinkhorn de 4 flujos, RMSNorm, un experto compartido siempre activo, embeddings de token y una cabeza de modelado de lenguaje.

El proceso de cuantizacion PIMP-Q aplica tres principios estructurales: proteccion asimetrica del trunk activo (el ~1,5% de pesos siempre activos se mantiene en F32/Q8_0/Q6_K), banco de expertos con promocion por sensibilidad (24 matrices de 384 expertos promovidas a IQ3_XXS, IQ2_XXS e IQ2_XS, con atencion especial al bloque de transicion de la capa 20, que alcanza 29,68 dB de SQNR y 0,99950 de similitud coseno de salida) y tiering de Engram en NVMe sin VRAM cableada. La calibracion usa alineamiento entre capas en bucle cerrado para conservar la seleccion de coalicion top-6/384 de expertos (83,6% de solapamiento medio en 40 capas, hasta 96,9% en bloques de enrutamiento tempranos). Sobre la cuantizacion se aplicaron refinamientos WSP, GEPA-WSP y Concept-Country en espacio de pesos para reducir bucles de razonamiento redundante. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y calibracion especifica para reducir bucles de auto-duda.
- Soporte de contexto largo (etiqueta "long-context" declarada, sin cifra concreta disponible).
- Capacidad de sintesis de codigo y algebra, segun la model card.
- Conocimiento estatico de mundo mediante la tabla Per-Layer Engram de 4-gramas.
- Plantilla de chat 1214 embebida en el GGUF, sin necesidad de LoRAs externas ni sidecars .jinja.
- Compatible con endpoints (etiqueta "endpoints_compatible") y con llama.cpp.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en servidores con VRAM limitada: el modelo cabe en 140,0 GB de memoria activa a 2,03 bpw, lo que permite ejecutar un MoE de 748,5B en configuraciones de 2x H100 80GB o 4x A100 40GB, con la tabla Engram (103,01 GiB) en streaming lazy desde NVMe sin consumir VRAM cableada.
- Razonamiento en produccion con presupuesto de memoria ajustado: el refinamiento WSP y Concept-Country reduce los tokens think redundantes, lo que disminuye el coste por consulta en tareas de algebra y verificacion logica.
- Atencion al cliente multilingue en ingles y chino: el modelo gestiona conversaciones multi-turno con contexto largo declarado y plantilla de chat embebida, simplificando el despliegue sin sidecars externos.
- Generacion de codigo en pipelines de CI/CD: la model card reporta preservacion de sintesis de codigo tras la cuantizacion, y el formato GGUF permite integrarlo con llama.cpp en entornos sin GPU de gran memoria.
- Investigacion sobre cuantizacion sub-2-bit en MoE: el release documenta metricas de fidelidad (98,60% de acuerdo top-5, 96,88% de fidelidad de perplejidad, KL de 0,1046 nats/token) que sirven como referencia reproducible para estudiar el cliff sub-2-bit en modelos de 384 expertos.
- Evaluacion comparativa de tecnicas de calibracion: el alineamiento en bucle cerrado y la conservacion de coalicion de expertos (83,6% de solapamiento medio) ofrecen un caso de estudio concreto para investigadores que comparan metodos de cuantizacion.
- Despliegue en entornos air-gapped: al ser un GGUF autonomo de 4 shards con licencia MIT y sin dependencias externas de LoRA, puede distribuirse en infraestructura sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia:

| Metrica | BF16 (teacher) | FP8 oficial | GGUF 4-bit estandar | PIMP-Q (140GB) |
|---|---|---|---|---|
| Parametros retenidos | 748,49B (384 expertos) | 748,49B (384 expertos) | 748,49B (384 expertos) | 748,49B (100% de 384 expertos) |
| Memoria activa del backbone MoE | 1.103,8 GB (16,0 bpw) | 551,9 GB (8,00 bpw) | ~334 GB (~4,84 bpw) | 139,97 GB / 130,36 GiB (2,03 bpw) |
| Tabla Engram (196,61B params) | 393,2 GB RAM | ~196,6 GB RAM | ~111 GB RAM/disco | 0 GB VRAM cableada (103,0 GiB NVMe lazy) |
| Compresion de memoria activa | 1,00x | 2,00x | 3,30x | 7,89x vs BF16 (3,94x vs FP8) |
| Acuerdo Top-5 en held-out | 100,0% | ~99,5% | ~98,4% | 98,60% (KL = 0,1046 nats/tok) |
| Coincidencia exacta Top-1 argmax | 100,0% | ~94% | ~89% | 89,75% |
| Perplejidad held-out (PPL) | 3,768 | ~3,79 | ~3,89 | 3,889 (96,88% de fidelidad PPL) |
| Sidecars externos requeridos | - | - | .jinja externo a menudo | 0 (plantilla y ediciones WSP fusionadas) |

## Requisitos de hardware

- VRAM estimada para inferencia: 140,0 GB (130,36 GiB) de memoria activa para el backbone MoE a 2,03 bpw; la tabla Engram de 103,01 GiB se sirve por streaming lazy desde NVMe con `-lzm on` y 0 GB de VRAM cableada.
- GPU recomendadas: configuraciones de 2x H100 80GB o 4x A100 40GB para alojar los 130,36 GiB activos; no cabe en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta; requeriria descarga a RAM del sistema o tiering adicional.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF, sharding y lazy memory-mapped streaming con `-lzm on`); la etiqueta "endpoints_compatible" sugiere compatibilidad con servidores de endpoints, aunque no se detallan integraciones concretas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Memoria activa |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-PIMP-Q | 748,49B (551,88B MoE + 196,61B Engram) | 16B decode / 8B prefill (6 de 384 expertos) | no disponible | MIT | GGUF (4 shards) | 140,0 GB (2,03 bpw) |
| DeepSeek-V4.1-Flash-1214 BF16 | 748,49B | 16B decode / 8B prefill | no disponible | no disponible | BF16 | 1.103,8 GB |
| DeepSeek-V4.1-Flash-1214 FP8 oficial | 748,49B | 16B decode / 8B prefill | no disponible | no disponible | FP8 | 551,9 GB |
| GGUF 4-bit estandar (mismo modelo base) | 748,49B | 16B decode / 8B prefill | no disponible | no disponible | GGUF | ~334 GB (~4,84 bpw) |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion disponible no incluye modelos de otros desarrolladores con caracteristicas equivalentes. No se dispone de datos de rendimiento en benchmarks estandar para establecer comparaciones de calidad frente a alternativas de otros laboratorios.

## Limitaciones y advertencias

- La model card no documenta evaluaciones de sesgo; al soportar solo en y zh, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se aportan datos especificos; el modelo conserva el 98,60% de acuerdo top-5 frente a BF16, por lo que la deriva de cuantizacion es medible pero no nula (KL de 0,1046 nats/token).
- La cuantizacion a 2,03 bpw implica una perdida de fidelidad de perplejidad del 3,12% respecto al teacher BF16 (PPL 3,889 frente a 3,768) y una coincidencia de argmax top-1 del 89,75%, lo que puede afectar a tareas sensibles a la precision.
- La longitud de contexto no esta cuantificada en la informacion disponible, solo declarada como "long-context".
- El despliegue requiere almacenamiento NVMe rapido para el streaming lazy de la tabla Engram (103,01 GiB); sin `-lzm on` o sin disco adecuado, el modelo no cabe en memoria.
- Licencia MIT: permisiva para uso comercial, pero se recomienda verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1214, cuya licencia no se detalla en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria independiente.
- La model card menciona refinamientos WSP y Concept-Country en espacio de pesos sin publicar evaluaciones de benchmarks estandar que respalden su efecto en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
