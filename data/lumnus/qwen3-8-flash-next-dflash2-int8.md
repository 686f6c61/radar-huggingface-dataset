# Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8

## Resumen

Qwen3.8-Flash-Next-DFlash2-INT8 es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario Lumnus. No es un modelo generativo autonomo: se acopla a un modelo objetivo, Qwen/Qwen3.8-Flash-Next y sus cuantizaciones, para proponer tokens que el modelo objetivo verifica despues. Su funcion es acelerar la inferencia del modelo grande, no sustituirlo.

Tecnicamente es una cuantizacion INT8 W8A8, de tipo round-to-nearest y sin datos de calibracion (data-free), del modelo incoai/Qwen3.8-Flash-Next-DFlash2. La arquitectura y los codebooks en BF16 se mantienen sin cambios; solo se comprimen los pesos. Con 603.065.600 parametros, el repositorio ocupa 0,7 GB, un 39 % menos que los 1,21 GB de la version BF16 (731 MB), lo que libera espacio para cache KV.

Su relevancia es practica y acotada: esta pensado para usuarios de Intel Arc Pro B70 con el kit de Lumnus y el modelo objetivo Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound, aunque tambien puede usarse en otras GPU con soporte INT8 (Intel, AMD, NVIDIA Ampere o posteriores) a traves de cualquier motor que soporte DFlash2. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con block diffusion (DFlash2), cuantizado W8A8 en compressed-tensors |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (round-to-nearest, data-free, via llm-compressor); codebooks en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un draft model de decodificacion especulativa basado en el metodo DFlash2, descrito por Inco AI en "DFlash 2: Keep Drafting Parallel" (2026) y en el paper "DFlash: Block Diffusion for Flash Speculative Decoding" (Chen, Liang y Liu, ICML 2026). La innovacion del metodo es el uso de block diffusion para generar propuestas de tokens en paralelo, que el modelo objetivo verifica despues. Se trata de un modelo auxiliar: nunca emite la respuesta final por si mismo.

Esta version concreta no ha sido reentrenada. Es una cuantizacion INT8 W8A8 del modelo BF16 original de Inco AI, realizada con llm-compressor mediante round-to-nearest sin datos de calibracion. La arquitectura y los codebooks en BF16 permanecen intactos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: propone hasta 7 tokens por paso que el modelo objetivo verifica.
- Aceleracion de inferencia en cargas de codigo: en la prueba publicada con 4 x Arc Pro B70 alcanza 294,1 tok/s en decodificacion de una sola secuencia, con 4,47 tokens aceptados de 7 por paso.
- Aceleracion moderada en prosa: 126,6 tok/s y 1,34 tokens aceptados de 7 por paso; la aceptacion depende del texto, siendo alta en codigo y baja en prosa libre.
- Compatibilidad con motores que soportan DFlash2, en particular vLLM con `--speculative-config` y metodo `dflash`.
- Soporte de tensor parallel para el borrador, independiente del del modelo objetivo (`draft_tensor_parallel_size`).
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento propios: esas capacidades pertenecen al modelo objetivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de servidores de codigo en produccion: desplegado junto a Qwen3.8-Flash-Next en vLLM con 7 tokens especulativos, reduce la latencia de decodificacion en tareas de generacion de codigo, donde la tasa de aceptacion es la mas alta (4,47 de 7).
- Despliegue en Intel Arc Pro B70: combinado con el kit b70-flash-next (rama b70.8-rc2) y el objetivo W4A8-AutoRound, es la configuracion recomendada por el autor para estos aceleradores.
- Ahorro de memoria en GPU con VRAM ajustada: al ocupar 731 MB frente a 1,21 GB del BF16, libera aproximadamente 480 MB que pueden dedicarse a cache KV o a un contexto mayor del objetivo.
- Servicio de chat interactivo con latencia baja: en prosa la mejora es menor (1,34 tokens aceptados), pero sigue reduciendo el numero de pasos de decodificacion del modelo grande.
- Inferencia por lotes en GPU INT8 (Intel, AMD, NVIDIA Ampere o posteriores): cualquier motor compatible con DFlash2 puede usar este borrador sin cambios en el modelo objetivo.
- Evaluacion y desarrollo de tecnicas de decodificacion especulativa: sirve como referencia de un drafter cuantizado en compressed-tensors para comparar aceptacion y throughput frente a la version BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card: 4 x Arc Pro B70, motor del kit `l35`, objetivo Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound, thinking desactivado.

| Forma | Decodificacion, 1 secuencia | Tokens aceptados por paso (de 7) |
|---|---|---|
| Codigo | 294,1 tok/s | 4,47 |
| Prosa | 126,6 tok/s | 1,34 |

El autor indica que en el drafter hermano para Qwen4 la comparacion emparejada muestra aceptacion equivalente a BF16, con +3,8 % en decodificacion de codigo y +1,0 % en KV; para este modelo no existe comparacion emparejada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para los pesos INT8 (731 MB), mas la memoria del modelo objetivo y la cache KV.
- GPU objetivo del autor: Intel Arc Pro B70 (probado con 4 tarjetas).
- Compatible con otras GPU con soporte INT8: Intel, AMD y NVIDIA Ampere o posteriores.
- Cabe en GPU de consumo con suficiente VRAM libre tras cargar el modelo objetivo; no se especifican modelos concretos.
- Despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8","num_speculative_tokens":7,"draft_tensor_parallel_size":<tarjetas>}'`; tambien text-generation-inference segun los tags.
- Throughput y latencia: 294,1 tok/s en codigo y 126,6 tok/s en prosa con la configuracion de 4 x Arc Pro B70 indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8 | 603 M | INT8 W8A8, safetensors | 731 MB | Apache 2.0 | Este modelo; aceptacion 4,47/7 en codigo |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | BF16 | 1,21 GB | Apache 2.0 (segun el modelo fuente) | Version original sin cuantizar; aceptacion equivalente segun el autor |
| Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound | no disponible | W4A8 | no disponible | Apache 2.0 (segun el autor) | Modelo objetivo recomendado, no un borrador |

No se dispone de informacion sobre otros draft models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es exclusivamente un modelo borrador: no genera respuestas finales y requiere un modelo objetivo que verifique cada token.
- La ganancia depende del dominio: la aceptacion en prosa libre es de solo 1,34 de 7 tokens, por lo que la aceleracion es mucho menor que en codigo.
- No existe comparacion emparejada frente a la version BF16 para este modelo concreto; las cifras de mejora citadas (+3,8 % en codigo, +1,0 % en KV) corresponden al drafter hermano de Qwen4.
- La cuantizacion es round-to-nearest sin calibracion, lo que puede degradar ligeramente la tasa de aceptacion frente al BF16 en algunos dominios.
- Depende de motores con soporte DFlash2; fuera de ellos no es utilizable.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina cualquier afiliacion con Inco AI, Qwen, Intel o el proyecto vLLM; conviene revisar las condiciones del modelo objetivo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8
- Modelo base: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion objetivo recomendada: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next/tree/b70.8-rc2
- Paper DFlash 2: Inco AI, "DFlash 2: Keep Drafting Parallel" (2026), referencia citada en la model card sin enlace directo
- Paper DFlash: Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding" (ICML 2026), referencia citada en la model card sin enlace directo
