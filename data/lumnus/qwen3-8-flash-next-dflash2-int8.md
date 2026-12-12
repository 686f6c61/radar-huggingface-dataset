# Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8

## Resumen

Qwen3.8-Flash-Next-DFlash2-INT8 es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario Lumnus como cuantizacion INT8 (W8A8) en formato compressed-tensors del modelo original de Inco AI `incoai/Qwen3.8-Flash-Next-DFlash2`, que a su vez actua como drafter para `Qwen/Qwen3.8-Flash-Next` y sus cuantizaciones. Su funcion es proponer tokens candidatos que el modelo objetivo (target) verifica, acelerando la decodificacion sin alterar la distribucion de salida final.

La arquitectura emplea block diffusion, una variante de decodificacion especulativa presentada en el paper DFlash (ICML 2026) y su continuacion DFlash 2 (2026), que permite generar varios tokens en paralelo dentro de un bloque. El modelo tiene 603.065.600 parametros totales (unos 603 millones) y el repositorio ocupa 0,7 GB. La cuantizacion es data-free round-to-nearest con llm-compressor, manteniendo intactos la arquitectura y los codebooks en BF16 del original.

La relevancia practica es el ahorro de memoria: el drafter INT8 es un 39 % mas pequeno que el BF16 (731 MB frente a 1,21 GB), lo que libera espacio para la cache KV del modelo objetivo. Esta pensado para despliegues con vLLM sobre GPUs con soporte INT8 (Intel, AMD, NVIDIA Ampere o superior), y en concreto se integra en los presets del kit para Intel Arc Pro B70 del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (DFlash2), modelo borrador para decodificacion especulativa |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (compressed-tensors); el original del que deriva existe en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de `incoai/Qwen3.8-Flash-Next-DFlash2` y aplica cuantizacion round-to-nearest data-free con llm-compressor en esquema W8A8 (pesos y activaciones en INT8). La model card indica explicitamente que la arquitectura y los codebooks en BF16 no cambian respecto al original. La arquitectura subyacente es block diffusion aplicada a decodificacion especulativa: el drafter genera bloques de tokens candidatos que el modelo objetivo verifica en paralelo, siguiendo el metodo DFlash descrito en el paper de ICML 2026 y su version 2.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) para este drafter ni para su base. La innovacion tecnica relevante es el mecanismo de block diffusion para drafting paralelo y la captura de estados ocultos del target al estilo SGLang, configurada en `config.json`. El modelo no es autonomo: requiere siempre un modelo objetivo que valide cada token propuesto.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone hasta 7 tokens por paso (configurable con `num_speculative_tokens`).
- Aceleracion de decodificacion sobre el modelo objetivo `Qwen/Qwen3.8-Flash-Next` y sus cuantizaciones, incluida `Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound`.
- Mayor aceptacion en codigo que en prosa: 4,47 de 7 tokens aceptados por paso en codigo frente a 1,34 en prosa libre.
- Compatibilidad con vLLM mediante `--speculative-config` con metodo `dflash`.
- Soporte de tensor paralelo del drafter alineado con el del target (`draft_tensor_parallel_size`).
- Ejecucion en cualquier GPU con capacidad INT8 (Intel, AMD, NVIDIA Ampere o superior) con un motor que soporte DFlash2 y capture los estados ocultos del target.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: se configura como drafter del target con `--speculative-config` y reduce la latencia de decodificacion manteniendo la calidad del modelo objetivo, que verifica cada token.
- Generacion de codigo de alta velocidad: es el escenario donde el drafter rinde mejor (294,1 tok/s en un stream con 4 x Arc Pro B70), adecuado para asistentes de codigo o autocompletado en IDE.
- Despliegue en Intel Arc Pro B70: el kit `Lumnus/b70-flash-next` lo integra en sus presets `qfn*-l35d8d-8`, pensados para hardware Intel con soporte INT8.
- Servicios con memoria limitada: al ocupar 731 MB frente a 1,21 GB del BF16, deja mas espacio para cache KV, lo que permite contextos mas largos o mayor concurrencia en la misma GPU.
- Inferencia combinada con target cuantizado: emparejado con `Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound` forma una pila completa cuantizada (target W4A8 + drafter INT8) para maximizar throughput por GPU.
- Experimentacion con decodificacion especulativa: sirve para medir tasas de aceptacion por dominio (codigo frente a prosa) y ajustar el numero de tokens especulativos en pipelines de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card: 4 x Arc Pro B70, motor del kit `l35`, target `Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound`, thinking desactivado.

| Forma | Decodificacion, 1 stream | Tokens aceptados por paso (de 7) |
|---|---|---|
| Codigo | 294,1 tok/s | 4,47 |
| Prosa | 126,6 tok/s | 1,34 |

La model card menciona ademas, para el drafter hermano de Qwen4, una comparacion pareada frente a BF16 con nivel de aceptacion equivalente, +3,8 % en decodificacion de codigo y +1,0 % en KV; no existe ejecucion pareada para este modelo concreto. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,73 GB para los pesos INT8 del drafter, mas la memoria de la cache KV y de los estados ocultos del target.
- GPU compatibles: cualquier GPU con soporte INT8, es decir, Intel, AMD y NVIDIA Ampere o superior.
- Configuracion de referencia del autor: 4 x Intel Arc Pro B70 con el kit `b70-flash-next`.
- Cabe en GPU de consumo con soporte INT8; no se especifican modelos concretos en la informacion disponible.
- Despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8","num_speculative_tokens":7,"draft_tensor_parallel_size":<tarjetas>}'`. La libreria declarada es transformers; no se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: 294,1 tok/s en codigo y 126,6 tok/s en prosa con 1 stream en la configuracion de 4 x Arc Pro B70.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2-INT8 (este) | 603 M | INT8 W8A8, compressed-tensors | 731 MB | Apache 2.0 | Drafter DFlash2 cuantizado |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | BF16 | 1,21 GB | Apache 2.0 (segun la fuente) | Drafter original; misma arquitectura y codebooks |
| Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound | no disponible | W4A8 | no disponible | no disponible | Modelo objetivo cuantizado, no drafter |

La comparacion directa con otros drafters de la misma categoria (por ejemplo, drafters de Qwen4) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter y requiere un target que verifique cada token; no puede usarse para generacion directa.
- Rendimiento muy dependiente del dominio: en prosa libre la aceptacion cae a 1,34 de 7 tokens, lo que reduce la ganancia de velocidad.
- No hay ejecucion pareada INT8 frente a BF16 para este modelo concreto; las cifras de mejora citadas corresponden al drafter hermano de Qwen4.
- Cuantizacion data-free round-to-nearest: no hay calibracion con datos, por lo que pueden existir perdidas de precision no medidas en esta ficha.
- Dependencia de un motor que soporte DFlash2 y capture los estados ocultos del target al estilo SGLang; otros motores o versiones de vLLM pueden no ser compatibles.
- Idiomas soportados no documentados; las capacidades linguisticas dependen del target.
- Riesgo de alucinacion: el drafter propone tokens, pero la verificacion del target los corrige; el riesgo final es el del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Inco AI, Qwen, Intel ni al proyecto vLLM; conviene revisar la atribucion requerida en la model card.
- Modelo con muy poca traccion (41 descargas, 1 like) y publicado recientemente; no hay validacion independiente de sus cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8
- Modelo base: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Target cuantizado: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
- Paper DFlash: Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding" (ICML 2026)
- Paper DFlash 2: Inco AI, "DFlash 2: Keep Drafting Parallel" (2026)
