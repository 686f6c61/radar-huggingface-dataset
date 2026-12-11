# Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3

## Resumen

Este repositorio empaqueta el modelo `synthetic0x/Qwen4-35B-A3B-Heretic` (una variante "abliterated" de Qwen4-35B-A3B, es decir, con la direccion de rechazo suprimida) como un artefacto nativo del formato NInfer v3 (`.ninfer`), junto con su torre de vision y el drafter DFlash2 para decodificacion especulativa. Lo publica el usuario Gabt123, no el autor original del modelo base, y su interes practico esta en ser un artefacto de despliegue optimizado para GPUs Blackwell (objetivo `rtx5090`, `sm_120a`) con cuantizacion NVFP4 en los expertos enrutados y FP8 por filas en las lineales densas.

La arquitectura subyacente es un transformer MoE multimodal de tipo Qwen4 (`Qwen4MoeForCausalLM`): 40 capas con 256 expertos por capa y top-8 enrutamiento, con 35B de parametros totales y 3B activos. El checkpoint incorpora la ablacion de rechazo V2 (DenseOnly) de synthetic0x fusionada en los pesos, que segun el autor original corrige el fallo de evaluacion de la V1 (la V1 rechazaba un 50 % en `en_off` y un 37,5 % en `ru_off` medido con juez LLM).

Es relevante ahora porque demuestra un pipeline de cuantizacion NVFP4 + FP8 + drafter especulativo para servir un MoE de 35B en una GPU de 32 GB, con contexto nativo de 1.048.576 tokens y capacidad de entrada de imagen. El aviso importante: el propio autor del artefacto declara que no ha vuelto a medir las tasas de rechazo de la V2 y que no ha medido el rendimiento en tool-eval ni la aceptacion del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM), 40 capas, 256 expertos por capa, top-8 |
| Parametros totales | 35B (aproximado por el nombre; no se detalla en la model card) |
| Parametros activos | 3B (aproximado por el nombre; no se detalla en la model card) |
| Longitud de contexto | 1.048.576 tokens nativo (786.432 con KV `fp8`; 1.048.576 con KV `k8v4`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (`batched_block_scale_k16_m128x4_v1`), FP8 `fp8_e4m3fn_row_bf16` en lineales GDN/QSA/HC/shared/final, embedding y cabeza principal, NF4 en tabla PLE (`row_paged_g16_4k_v1`, 10,9 GiB), cabeza de propuesta Q4 de vocabulario completo, vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propietario `.ninfer` (contenedor version 3, arquitectura `Qwen4MoeForCausalLM`, 1335 objetos) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen4 con 40 capas y 256 expertos por capa, enrutamiento top-8, y mecanismos de atencion que la model card identifica como GDN/QSA/HC junto con `self_attn.o_proj`, `linear_attn.out_proj` y `mlp.shared_expert.down_proj`. Incluye una torre de vision de 27 bloques ViT con anchura 1152 fusionada a 2048 en BF16, lo que habilita la tarea `image-text-to-text`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos no estan disponibles.

La innovacion tecnica destacable es el proceso de abliteracion heredado de Heretic (proyecto de Philipp Emanuel Weidmann), reimplementado por synthetic0x para `qwen4_moe` con busqueda multiobjetivo de Pareto que minimiza rechazos y divergencia KL simultaneamente. La V2 aplica un LoRA DenseOnly (rango 3, alpha 3,0, escala 1,0) sobre 52 modulos en las capas 8-33, fusionado con `W ← W + (B^T A^T) · (alpha/r)` en FP32 y almacenado en BF16, con un delta relativo por tensor de aproximadamente el 4 % y verificacion de finitud en cada tensor fusionado. No se tocan los bancos de expertos.

El artefacto anade decodificacion especulativa mediante el drafter DFlash2 `RadixArk/Qwen4-35B-A3B-Dflash2` en BF16 y una cabeza de propuesta Q4 de vocabulario completo. La cuantizacion es mixta: NVFP4 en expertos enrutados, FP8 por filas en lineales densas, NF4 en la tabla PLE y Q4 en la cabeza de propuesta.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y sin thinking (el checkpoint V2 aborda precisamente las direcciones de rechazo de ambos modos).
- Entrada de imagen y texto (`image-text-to-text`) mediante la torre ViT de 27 bloques.
- Codigo y matematicas: la prueba de humo documentada resuelve `17*23` → `391` con thinking desactivado.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa con DFlash2 (K=7) y cabeza de propuesta optimizada para acelerar la generacion.
- Comportamiento sin rechazos (uncensored/abliterated) por diseno, aunque el autor del artefacto no reclama una tasa de rechazo propia.
- No se documenta soporte explicito de tool calling ni de function calling en la model card.

## Casos de uso

- Despliegue de un MoE de 35B en una unica GPU de 32 GB: el artefacto NVFP4 + FP8 ocupa 20,2 GiB de pesos, lo que permite servir el modelo completo en una RTX 5090 o RTX PRO 4500 Blackwell sin repartir entre GPUs.
- Procesamiento de documentos largos e imagenes: con contexto nativo de hasta 1.048.576 tokens y entrada de vision, se puede usar para analisis de informes extensos con figuras, tablas o capturas integradas en una sola pasada.
- Generacion de codigo y asistencia tecnica en produccion: el modelo resuelve tareas de codigo y matematicas basicas, y la decodificacion especulativa con DFlash2 reduce la latencia en cargas interactivas.
- Investigacion sobre abliteracion y alineacion: sirve como caso de estudio reproducible de como un LoRA DenseOnly modifica las direcciones de rechazo en un MoE multimodal, con el adapter y los hashes publicados.
- Evaluacion de cuantizacion NVFP4 en MoE: util para comparar calidad y rendimiento entre NVFP4, FP8 y NF4 en un mismo modelo, con los pesos y la configuracion de servidor documentados.
- Prototipado de pipelines multimodales en ingles y chino: atencion a imagenes con texto en esos idiomas y generacion de descripciones o respuestas, siempre que se acepte la limitacion de idiomas.
- Servicio de inferencia local con `ninfer-serve`: despliegue en contenedor con `io_uring` y `--ple-placement disk` para liberar RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una prueba de humo (`17*23` → `391`), los tiempos de conversion (225,6 s en RTX PRO 4500 Blackwell) y de carga (`engine ready | 25.6 s | weights 20.2 GiB`), y menciona que no se midieron en este artefacto la puntuacion de tool-eval ni la aceptacion de DFlash2. El artefacto V1 hermano midio 88,7 / 89,7 en una metrica no especificada en el texto truncado.

## Requisitos de hardware

- VRAM: pesos de 20,2 GiB (20,5 GiB segun la seccion de contexto); el total del repo es de 67,4 GB, pero el artefacto `.ninfer` son 33,7 GB en disco.
- GPU objetivo: RTX 5090 (`sm_120a`) o RTX PRO 4500 Blackwell (SM120, 32 GiB). Clase de 32 GB.
- Cabe en GPU de consumo Blackwell de 32 GB; no se documenta soporte para GPUs de 24 GB ni para generaciones anteriores sin recompilar.
- Memoria del host: solo necesaria para la tabla PLE (10,9 GiB) salvo que se use `--ple-placement disk`.
- Despliegue: exclusivamente mediante NInfer (`Neroued/ninfer`) en el commit `dc60e8e9` o posterior, compilado para `rtx5090`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- KV cache: `fp8` permite unos 892 K tokens de capacidad; `k8v4` permite 1.048.576 tokens truncando los valores KV a 4 bits.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de carga (25,6 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B-Heretic V2 NVFP4 NInfer V3) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | `.ninfer` con NInfer en Blackwell | Cuantizacion NVFP4 + FP8, vision, drafter DFlash2 |
| `Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3` | 35B totales / 3B activos | no disponible en la informacion | Apache 2.0 | `.ninfer` con NInfer | Empaqueta el checkpoint V1 sin fusionar; rechazo medido del 50 % en `en_off` |
| `synthetic0x/Qwen4-35B-A3B-Heretic` | 35B totales / 3B activos | no disponible en la informacion | Apache 2.0 (segun el artefacto) | Pesos originales | Modelo base abliterated del que deriva este artefacto |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- El autor del artefacto declara explicitamente que no ha vuelto a medir las tasas de rechazo de la V2; las cifras de mejora son mediciones de synthetic0x sobre el adaptador, no sobre este empaquetado.
- La abliteracion suprime la direccion de rechazo, lo que puede aumentar la probabilidad de contenido danino, sesgado o inapropiado; no es apto para aplicaciones que requieran filtros de seguridad integrados.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente.
- Dependencia total del runtime NInfer y de hardware Blackwell (`sm_120a`); no hay portabilidad a otros motores de inferencia.
- La configuracion de contexto maximo depende del tipo de KV: con `fp8` no arranca a 1.048.576 tokens y cae a expertos en CPU, lo que esta compilacion rechaza.
- En contenedores, la ruta de disco requiere `io_uring` con `--security-opt seccomp=unconfined`.
- El repositorio tiene 0 likes y 535 descargas, y el autor del artefacto no es el autor del modelo base; conviene verificar la integridad mediante los SHA-256 publicados.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento sin filtros recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3
- Artefacto V1 hermano: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime NInfer: https://github.com/Neroued/ninfer
- Proyecto Heretic: https://github.com/p-e-w/heretic
