# dad-vibes/DeepSeek-V4.1-Flash-1017-UD-IQ1_S-rad

## Resumen

DeepSeek-V4.1-Flash-1017-UD-IQ1_S-rad es un contenedor de cuantizacion del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario dad-vibes. No se trata de un modelo nuevo ni de una variante editada: los pesos corresponden a una conversion estandar del lanzamiento oficial de DeepSeek, empaquetados en un unico fichero `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm.

El paquete aplica la mezcla de cuantizacion UD-IQ1_S de Unsloth (con su imatrix) sobre una arquitectura MoE, combinando tipos `iq1_s` e `iq2_xxs` en los expertos enrutados con `q6_K`, `q5_K` y `q8_0` en atencion y expertos compartidos. Ademas incorpora el cabezal de decodificacion especulativa DSpark del propio lanzamiento, con sus expertos enrutados reconvertidos de MXFP4 a `q8_0` para que radiance 2.4.1 pueda servirlo.

Su relevancia es practica: permite ejecutar un modelo de gran tamano en cuatro tarjetas Radeon AI PRO R9700 de 32 GB mediante tensor parallelism 4, con un throughput medido de 79,6 tok/s en un solo flujo y 208,4 tok/s agregados con ocho flujos. Es el modelo base del "Baseline 2" del proyecto Radiance Looper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun modelo base DeepSeek-V4.1-Flash-1017) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: iq1_s, iq2_xxs (expertos enrutados), q6_K, q5_K, q8_0 (atencion y expertos compartidos), iq4_nl (tabla Engram), f32/bf16 (normas y otros) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (radiance), 257,85 GiB en 26 partes, mas sidecar `.rad` de 602 MB |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1017, un transformer con mezcla de expertos (MoE) publicado por DeepSeek bajo licencia MIT. El lanzamiento original emplea pesos en fp8 con expertos enrutados en fp4 (MXFP4). Incluye una tabla Engram (`per_layer_token_embd`) de gran tamano (103 GiB en esta cuantizacion) y un cabezal de decodificacion especulativa denominado DSpark, situado en los bloques `blk.40-42`.

Esta ficha no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable del paquete es la reconversion de los expertos enrutados del drafter DSpark de MXFP4 a `q8_0` (error relativo 5,8e-3, escala amax/127 de llama.cpp), lo que permite servirlo con radiance 2.4.1. La cuantizacion UD-IQ1_S de Unsloth usa busquedas GGML ponderadas por imatrix. La tabla Engram se lee desde disco (NVMe) durante la inferencia, lo que condiciona el despliegue.

## Capacidades

- Generacion de texto (pipeline declarado: text-generation).
- Razonamiento y codigo heredados del modelo base DeepSeek-V4.1-Flash-1017 (no se detallan capacidades especificas en la informacion disponible).
- Decodificacion especulativa mediante el drafter DSpark, que acelera la generacion (79,6 frente a 70,0 tok/s en la maquina de prueba).
- Plantilla de chat de DeepSeek-V4.1 embebida (18.177 bytes).
- Solo texto: no incluye vision (los metadatos conservan `vision_config` sin `patch_size`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD: desplegar un modelo MoE de gran tamano en cuatro Radeon AI PRO R9700 (32 GB, gfx1201) mediante TP4 con radiance, sin depender de GPUs NVIDIA.
- Servicio de generacion de texto de alto throughput: con ocho flujos concurrentes se alcanzan 208,4 tok/s agregados, adecuado para endpoints de chat con varias sesiones simultaneas.
- Reproduccion de experimentos: sirve como modelo base del "Baseline 2" del proyecto Radiance Looper, util para comparar configuraciones de inferencia.
- Evaluacion de cuantizacion extrema: permite estudiar el impacto de la mezcla UD-IQ1_S (expertos en `iq1_s`/`iq2_xxs`) en la calidad frente a cuantizaciones mayores.
- Pruebas de decodificacion especulativa: el drafter DSpark en `q8_0` permite medir la ganancia de velocidad frente a la generacion sin drafter en el mismo hardware.
- Automatizacion de texto por lotes en un entorno controlado con ROCm, aprovechando la licencia MIT para integrar el modelo en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia, medidos por el autor en su maquina:

| Metrica | Valor |
|---|---|
| Decodificacion, un flujo, con DSpark | 79,6 tok/s |
| Decodificacion, un flujo, sin DSpark | 70,0 tok/s |
| Throughput agregado, ocho flujos | 208,4 tok/s |
| Hardware de medida | 4x Radeon AI PRO R9700 (32 GB), TP4, gfx1201 |

## Requisitos de hardware

- Cuatro GPUs RDNA4 de 32 GB (probado en Radeon AI PRO R9700, gfx1201) con tensor parallelism 4.
- Aproximadamente 32 GiB de RAM de host libre para el pool de expertos fijado en memoria.
- Almacenamiento NVMe obligatorio: la tabla Engram de 103 GiB se lee desde disco durante la inferencia.
- Espacio en disco: 257,85 GiB para el contenedor y unos 260 GiB adicionales libres durante el reensamblado de las partes (o borrarlas a medida que se unen).
- Motor de inferencia: radiance 2.4.1 (commit `fe12b49a`), sin parches; el sidecar debe mantenerse junto al contenedor con su nombre exacto.
- No cabe en GPUs de consumo convencionales; requiere el conjunto de cuatro tarjetas profesionales AMD indicado.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible para este contenedor `.rad`; el formato es especifico de radiance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este contenedor (UD-IQ1_S + DSpark q8_0) | no disponible | no disponible | 79,6 tok/s (1 flujo, 4x R9700) | MIT | `.rad` (radiance) |
| bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad | no disponible | no disponible | no disponible | no disponible | `.rad` (radiance) |
| Unsloth/DeepSeek-V4.1-Flash-1017-GGUF (UD-IQ1_S) | no disponible | no disponible | no disponible | MIT (base) | GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | no disponible | MIT | fp8 / fp4 |

La diferencia principal frente a la version de bakon3 es el drafter: aqui los expertos enrutados de DSpark estan en `q8_0` (servibles por radiance 2.4.1), mientras que alli conservan el MXFP4 del lanzamiento. Frente a la version GGUF de Unsloth, el cambio es el formato de contenedor y el motor de inferencia (radiance sobre ROCm frente a llama.cpp).

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision en este paquete.
- La cuantizacion extrema de los expertos enrutados (`iq1_s`/`iq2_xxs`, en torno a 2 bits por peso) puede degradar la calidad frente al modelo original en fp8/fp4; no se aportan evaluaciones de calidad.
- Requiere NVMe para la tabla Engram (103 GiB leidos desde disco), lo que limita el despliegue a equipos con almacenamiento rapido y suficiente.
- Dependencia estricta de radiance 2.4.1 y del hardware RDNA4; el sidecar solo carga con este contenedor exacto.
- El reensamblado de 26 partes exige verificar sha256 y disponer de espacio temporal considerable.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia MIT, que permite uso comercial, pero conviene revisar el fichero LICENSE del lanzamiento original de DeepSeek para condiciones adicionales del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dad-vibes/DeepSeek-V4.1-Flash-1017-UD-IQ1_S-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Contenedor de bakon3: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Proyecto Radiance Looper: https://github.com/adamczhang/Radiance-Looper
