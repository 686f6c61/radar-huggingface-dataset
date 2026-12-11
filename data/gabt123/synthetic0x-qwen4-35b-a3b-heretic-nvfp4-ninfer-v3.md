# Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3

## Resumen

Este repositorio empaqueta el modelo **synthetic0x/Qwen4-35B-A3B-Heretic** como un artefacto nativo del motor de inferencia NInfer v3 en formato `.ninfer`. Se trata de una variante abliterada (sin mecanismos de rechazo) de Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen y modificado por synthetic0x para eliminar las direcciones de rechazo mediante una implementacion propia del algoritmo Heretic de busqueda multiobjetivo Pareto.

El artefacto incluye el text model cuantizado en NVFP4 para los expertos enrutados y FP8 para el resto de lineales, junto con la torre de vision de Qwen4 (ViT de 27 bloques, anchura 1152, fusionada a 2048 en BF16) y el drafter DFlash2 para decodificacion especulativa. El modelo base es multimodal (image-text-to-text) y soporta contextos de hasta 1.048.576 tokens nativos.

Es relevante porque demuestra un pipeline completo de cuantizacion agresiva (NVFP4 + FP8 + NF4) para un MoE multimodal de gran contexto sobre una GPU de consumo de 32 GB (RTX 5090, `sm_120a`), combinando decodificacion especulativa y gestion de KV en `k8v4` para sostener ventanas de un millon de tokens. No obstante, la propia model card advierte que esta version V1 esta superada por la V2 para uso en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM) con vision tower ViT y drafter DFlash2 |
| Parametros totales | 35B (aproximado por nombre; no confirmado en la card) |
| Parametros activos | 3B (aproximado por nombre; top-8 de 256 expertos por capa) |
| Longitud de contexto | 1.048.576 tokens nativos (`max_position_embeddings`); 786.432 con KV `fp8`, 1.048.576 con KV `k8v4` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 row-scaled (lineales GDN/QSA/HC/shared/final, embeddings y head), NF4 (tabla PLE), Q4 (proposal head), BF16 (vision tower y drafter) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3, dividido en dos ficheros: 32.000.000.000 bytes + 1.698.574.340 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 40 capas y 256 expertos por capa, top-8 por token. Emplea lineales de tipo GDN, QSA y HC, ademas de un modulo compartido y un head final. La torre de vision es un ViT de 27 bloques con anchura 1152 y proyeccion a 2048. El artefacto incluye un drafter DFlash2 de `RadixArk/Qwen4-35B-A3B-Dflash2` en BF16 para decodificacion especulativa con 7 tokens de borrador.

El proceso de abliteracion desciende de Heretic (proyecto de p-e-w, archivado), del que synthetic0x construyo una implementacion `qwen4_moe` especifica del algoritmo de busqueda multiobjetivo Pareto, minimizando simultaneamente rechazos y divergencia KL. El checkpoint empaquetado corresponde a la version V1 (revision `8eaf42bdb95da44be1b5bbb58d32ccb73fdd3385`, 17 shards safetensors verificados contra `SHA256SUMS`). La cuantizacion NVFP4 usa el perfil `batched_block_scale_k16_m128x4_v1`; el FP8 usa `fp8_e4m3fn_row_bf16`; la tabla PLE usa `row_paged_g16_4k_v1` con 10,9 GiB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagenes (image-text-to-text) mediante la torre ViT incluida.
- Modo thinking (etiquetas think) con direccion de rechazo parcialmente eliminada en V1 (tasa de rechazo del 50,0 % en `en_off` y 37,5 % en `ru_off` segun evaluacion con LLM juez).
- Decodificacion especulativa mediante drafter DFlash2 con 7 tokens de borrador y proposal head Q4 de vocabulario completo.
- Contexto largo de hasta 1.048.576 tokens con KV en `k8v4`.
- Capacidades de agente y razonamiento multi-paso no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto y KV en `k8v4`, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin recuperacion externa.
- Procesamiento de imagenes con contexto textual largo: la torre ViT permite ingerir graficos, diagramas o capturas junto a instrucciones extensas, util para auditoria de informes financieros o tecnicos.
- Investigacion sobre abliteracion y alineacion: el checkpoint sirve como referencia reproducible (hashes publicados) para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos MoE multimodales.
- Despliegue en estacion de trabajo con GPU de consumo: al caber en 32 GB (RTX 5090, `sm_120a`) con 20,2 GiB de pesos en GPU, permite inferencia local de un MoE de 35B sin infraestructura de centro de datos.
- Generacion de texto sin censura para dominios creativos o de ficcion: la abliteracion reduce rechazos, adecuado para escritura narrativa que aborde temas sensibles.
- Evaluacion comparativa de tecnicas de cuantizacion: los dos artefactos (`A16Only` y `AllowA4`) permiten medir el impacto de la politica de activacion A16 frente a AllowA4 con 120 divisores offline.
- Prototipado de pipelines multimodales con decodificacion especulativa: el drafter DFlash2 integrado facilita medir aceleraciones en entornos NInfer sin montar infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tasas de rechazo evaluadas con LLM juez para la version V1 (50,0 % en `en_off`, 37,5 % en `ru_off`), que no constituyen benchmarks de capacidad.

## Requisitos de hardware

- VRAM: 20,2 GiB de pesos en GPU y 9,9 GiB de estado KV/contexto en FP8 a 4k de contexto; el artefacto ocupa 20,5 GiB de los 32 GB disponibles.
- GPU: clase de 32 GB, probado con RTX 5090 (`sm_120a`). No se confirma soporte en A100, H100 ni otras arquitecturas en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB (unica confirmada).
- RAM de host: 10,9 GiB para la tabla PLE, o ninguna con `--ple-placement disk`.
- Despliegue: motor NInfer (`https://github.com/Neroued/ninfer`) en commit `7475be95` o posterior, compilado para el target `rtx5090`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- KV: `fp8` permite hasta 786.432 tokens de contexto; `k8v4` permite 1.048.576 pero trunca valores KV a 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic (este, V1) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | NInfer `.ninfer` |
| Qwen4-35B-A3B-Heretic V2 (`Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3`) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | NInfer `.ninfer` (A16 y AllowA4) |
| Qwen4-35B-A3B base (synthetic0x) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: la propia model card indica que V2 corrige la direccion de rechazo en modo thinking y que los nuevos despliegues deben usar V2; V1 se mantiene solo por reproducibilidad.
- Abliteracion parcial en V1: la tasa de rechazo en modo thinking sigue siendo del 50,0 % (`en_off`) y 37,5 % (`ru_off`), por lo que la eliminacion de rechazos no es completa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la abliteracion puede afectar a la calibracion de negativas y a la fiabilidad factual.
- Idiomas: solo ingles y chino declarados; el castellano no esta soportado oficialmente.
- Contexto: con KV `k8v4` los valores se truncan a 4 bits y la card advierte de posible degradacion en contextos largos; se recomienda `fp8` con 786.432 tokens si aparece.
- Hardware restringido: requiere un build de NInfer compilado para `rtx5090` (`sm_120a`); no hay soporte documentado para otras GPU ni para motores alternativos.
- Limitacion de planificacion: con KV `fp8` a 1.048.576 tokens el planificador agota el presupuesto de dispositivo y cae a expertos en CPU, perfil que este build rechaza (`routed_swiglu CPU: unsupported profile`).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base procede de Qwen4 y conviene verificar las condiciones del modelo original.
- Contenido sin filtro: al estar abliterado, no aplica rechazo ante solicitudes daninas; requiere moderacion externa en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Version V2: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Proyecto Heretic: https://github.com/p-e-w/heretic
