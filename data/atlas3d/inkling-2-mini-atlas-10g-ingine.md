# Atlas3D/Inkling-2-Mini-atlas-10g-ingine

## Resumen

Inkling-2-Mini-atlas-10g-ingine es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con bucles de razonamiento desarrollado por Thinking Machines. Esta version, publicada por Atlas3D, aplica una cuantizacion elastica por niveles ("loop-tiered Elastic quantization") que reduce el peso del modelo a 12,01 GB manteniendo intactas las capacidades de vision y el borrador especulativo DSpark MTP. El objetivo es hacer viable la inferencia de un modelo de 26.070 millones de parametros en GPUs de consumo de 12-16 GB, e incluso en tarjetas antiguas como la Tesla P100 de 2016 (sm_60) o la T4 de 2018 (sm_75).

La innovacion principal reside en la asignacion diferenciada de precision por bloques: las capas de preludio y el nucleo de razonamiento triple-bucle reciben cuantizacion ATLAS2 (2,5 bits por peso), mientras que la cola de salida usa ATLAS3 (3,5 bits por peso) para preservar la calidad de generacion. El checkpoint requiere el motor propietario atlas-ingine, disponible en GitHub, y no es compatible con llama.cpp ni con vLLM de forma directa. Existe una variante GGUF separada para usuarios de llama.cpp.

Este modelo es relevante porque demuestra que es posible ejecutar un MoE de gran tamano con vision y decodificacion especulativa en hardware que de otro modo quedaria excluido, incluyendo un modo de 5,90 GB de VRAM mediante offloading con `--atlas-6g`. Sin embargo, su ecosistema cerrado y la falta de benchmarks estandar publicados limitan su adopcion fuera de entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles de razonamiento (looped Mixture-of-Experts), transformer con vision integrada y cabecera especulativa DSpark MTP |
| Parametros totales | 15.177.278.976 (segun safetensors); la model card del modelo base declara 26,07B en el MoE original |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K en configuracion de 16 GB; 16K en GPUs de 12 GB; 1M en la variante exl3-9g (no en este checkpoint) |
| Tipos de cuantizacion | Elastic sub-4-bit: ATLAS2 (2,5 b/w) en tiers A y B, ATLAS3 (3,5 b/w) en tier C; pesos en 8-bit segun tag modelopt; KV cache en FP8 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,7 GB), mas `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con un nucleo de razonamiento que se ejecuta tres veces en bucle (capas L06-L17), flanqueado por un preludio de seis capas (L00-L05) y dos capas adicionales (L18-L19) en el tier A, y una cola de salida de cuatro capas (L20-L23) en el tier C. Esta estructura de bucle permite reutilizar parametros para profundizar el razonamiento sin aumentar el numero de pesos. El checkpoint incorpora ademas un modulo de vision y una cabecera DSpark MTP (multi-token prediction) para decodificacion especulativa, ambos preservados intactos en esta cuantizacion.

La cuantizacion elastica por niveles es la innovacion tecnica central de esta ficha: en lugar de aplicar una precision uniforme, el autor asigna 2,5 bits por peso a las capas de preludio y al nucleo bucleado, y 3,5 bits por peso a la cola de salida, donde la precision tiene mayor impacto en la calidad del texto generado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El autor menciona una "verified ledger" como mecanismo de control de calidad de la cuantizacion, pero no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso gracias al nucleo bucleado de tres pasadas.
- Generacion de codigo, con throughput medido superior al de chat en todas las GPUs probadas (por ejemplo, 196,1 tok/s en RTX 3090 frente a 145,6 tok/s en chat).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con vision integrada que puede desactivarse con `--no-vision`.
- Decodificacion especulativa mediante la cabecera DSpark MTP, activable con `--spec` y umbral configurable (`--spec-threshold`).
- Soporte de contexto largo: hasta 64K tokens en GPUs de 16 GB y 16K en GPUs de 12 GB.
- Compatibilidad con hardware legacy: Pascal (sm_60), Volta (sm_70) y Turing (sm_75) ademas de arquitecturas modernas.
- Modo de bajo consumo de VRAM (`--atlas-6g`) con offloading a RAM, manteniendo exactitud de tokens del 100 % frente a UVA segun el autor.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPUs de 12-16 GB: el checkpoint cabe en 14,33 GB de VRAM a 64K de contexto en una RTX 3090, lo que permite ejecutar un MoE de gran tamano en hardware de consumo sin recurrir a APIs externas.
- Reutilizacion de hardware legacy en laboratorios: la compatibilidad con Tesla P100 (2016) y T4 (2018) permite aprovechar servidores antiguos para inferencia conversacional a 20-25 tok/s, adecuado para prototipado y docencia.
- Procesamiento de documentos con imagen y texto: al mantener el modulo de vision, el modelo puede responder preguntas sobre capturas, diagramas o formularios combinados con instrucciones textuales, usando 64K de contexto para documentos largos.
- Generacion de codigo en pipelines internos: el throughput de 196 tok/s en RTX 3090 y 554 tok/s en RTX PRO 6000 lo hace viable para autocompletado y generacion de tests en entornos de desarrollo con GPU dedicada.
- Modo de 6 GB para portatiles o GPUs de gama baja: con la rama `feat/atlas-6g-homology` y `--atlas-6g`, el modelo ocupa 5,90 GB de VRAM y 6,89 GB de RAM, lo que permite inferencia local en equipos con 8 GB de VRAM.
- Experimentacion con decodificacion especulativa: la cabecera MTP intacta permite medir el impacto de `--spec` y `--spec-threshold` en latencia y calidad, util para investigacion sobre tecnicas de aceleracion.
- Servicio de chat con contexto largo en una sola GPU: 64K tokens residentes en 14,34 GB permiten gestionar conversaciones multi-turno extensas o analisis de codigo de repositorios medianos sin fragmentar el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta mediciones de throughput y VRAM por hardware:

| Hardware | Modo | Chat (tok/s) | Codigo (tok/s) | Prefill 64K (tok/s) | VRAM |
|---|---|---|---|---|---|
| Tesla P100 16 GB (sm_60) | 16K, --spec | 20,2 | 22,9 | no disponible | 13,33 GB |
| Tesla P100 16 GB (sm_60) | 64K | 11,9 | 10,2 | no disponible | 14,34 GB |
| Tesla T4 16 GB (sm_75) | 16K, --spec | 23,5 | 25,2 | no disponible | 13,33 GB |
| Tesla T4 16 GB (sm_75) | 64K | 22,1 | 23,9 | no disponible | 14,34 GB |
| RTX 3090 24 GB (sm_86) | 64K | 145,6 | 196,1 | 3.012 | 14,33 GB |
| RTX 3090 24 GB (sm_86) | 6 GB, --atlas-6g | 34,7 | 31,5 | no disponible | 5,90 GB (+6,89 GB RAM) |
| RTX PRO 6000 Blackwell (sm_120a) | 64K | 410,7 | 554,3 | 11.806 | 14,18 GB |

## Requisitos de hardware

- VRAM estimada: 14,33 GB para 64K de contexto con vision y MTP en GPUs de 16 GB o mas; 12,98 GiB a 16K con `--spec --no-vision`; 5,90 GB en modo `--atlas-6g` con offloading a RAM.
- GPUs recomendadas: RTX 3090, RTX 4090, RTX PRO 6000 Blackwell, A100, H100 para maximo rendimiento; Tesla P100, V100 y T4 para compatibilidad legacy.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) a 64K, y en GPUs de 12 GB a 16K en modo texto sin especulacion.
- Despliegue: exclusivamente mediante el motor atlas-ingine (binarios `ingine-serve` e `ingine-bench`); no compatible con vLLM, TGI ni Ollama. Para llama.cpp existe la variante separada Atlas-Elastic-GGUF.
- Latencia y throughput: 145,6 tok/s chat y 196,1 tok/s codigo en RTX 3090; 410,7 y 554,3 tok/s en RTX PRO 6000; 20-25 tok/s en P100 y T4. Prefill de 64K a 3.012 tok/s en RTX 3090 y 11.806 tok/s en RTX PRO 6000.
- Compilacion: requiere CUDA 12.9 para arquitecturas legacy y CMake con `-DCMAKE_CUDA_ARCHITECTURES` ajustado al hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-atlas-10g-ingine (este) | 15,18B en safetensors (26,07B MoE original) | 64K (16K en 12 GB) | safetensors + atlas-ingine | Apache 2.0 | Hugging Face, 55 descargas |
| Inkling-2-Mini-atlas-exl3-9g-ingine | mismo base | 262K y 1M residente | safetensors + atlas-ingine | Apache 2.0 | Hugging Face, misma coleccion |
| Inkling-2-Mini-atlas-12g-ingine | mismo base | 64K-128K | safetensors + atlas-ingine | Apache 2.0 | Hugging Face, misma coleccion |
| Inkling-2-Mini-Atlas-Elastic-GGUF | mismo base | 64K | GGUF + llama.cpp | Apache 2.0 | Hugging Face, misma coleccion |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B MoE | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad frente a modelos de otros autores con parametros similares, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Ecosistema cerrado: requiere compilar el motor atlas-ingine desde GitHub; no funciona con vLLM, TGI, Ollama ni llama.cpp directamente.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni GSM8K que permitan evaluar la degradacion introducida por la cuantizacion sub-4-bit.
- Idiomas no documentados: la model card no especifica que lenguas soporta el modelo base, lo que impide garantizar calidad en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado en la informacion disponible; la cuantizacion agresiva a 2,5 bits puede incrementarlo.
- Contexto limitado a 16K en GPUs de 12 GB y a 64K en el resto; la ventana de 1M solo esta disponible en la variante exl3-9g, no en este checkpoint.
- El modo `--atlas-6g` depende de offloading a RAM (6,89 GB), por lo que el rendimiento depende del ancho de banda de memoria del sistema.
- El autor reporta exactitud de tokens del 100 % frente a UVA en modo 6 GB, pero esta afirmacion no ha sido verificada de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el motor atlas-ingine tiene su propia licencia que debe revisarse por separado.
- Repositorio con 0 likes y 55 descargas: comunidad muy reducida, lo que limita el soporte y la validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion completa Atlas 3D: https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Variante exl3-9g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Variante 12g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- Variante GGUF: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
