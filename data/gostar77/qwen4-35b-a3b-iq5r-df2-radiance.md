# gostar77/qwen4-35b-a3b-iq5r-df2-radiance

## Resumen

Qwen4-35B-A3B IQ5R + DFlash2 es una cuantizacion del modelo Qwen4-35B-A3B de Qwen, empaquetada en el formato `.rad` del motor de inferencia radiance, orientado a GPUs AMD con arquitectura RDNA4 y ROCm. El autor, gostar77, combina una cuantizacion de 5 bits de los expertos enrutados (mediante GPTQ y codigos trellis TCQ-16) con el drafter DFlash2 de RadixArk para decodificacion especulativa, y mantiene la tabla PLE en BF16 completo. El resultado es un unico fichero de 63,31 GiB que, segun la model card, se acerca mas a BF16 que la variante IQ8R en KL media y p99, y esta a su nivel en acuerdo top-1.

El modelo base es un transformer con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura A3B) con ventana de contexto entrenada de 1M de tokens y capacidad multimodal image-text-to-text. Esta cuantizacion esta pensada para desplegar el modelo en hardware AMD de consumo o profesional bajo ROCm, un nicho donde las opciones de cuantizacion de calidad son mas escasas que en el ecosistema CUDA.

La relevancia de esta ficha radica en que documenta un formato de pesos no estandar (`.rad`) y un motor especifico (radiance), con un analisis de calidad frente a BF16 inusualmente detallado en la model card, incluyendo controles que aíslan la sensibilidad del propio modelo frente al error de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y vision tower (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | Expertos enrutados a ~5 bits (TCQ-16, codebook `mad`, FWHT-128, escalas f32 por fila, GPTQ); trunk en int8 rotado con GPTQ/RTN; router, normas, gates GDN, embedding, tabla PLE y vision tower en BF16; drafter DFlash2 en int8 RTN; sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (motor radiance, AMD RDNA4 / ROCm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que solo una fraccion de los parametros (3B de 35B) se activa por token. Incorpora componentes especificos como GatedDeltaNet (una capa de atencion lineal/estado recurrente), hyper-connections en la ruta residual y un vision tower para entrada image-text-to-text. La cuantizacion IQ5R preserva estos componentes estructurales en BF16 (router, hyper-connections `hc_down/up/inject/norm`, todas las normas, gates y convoluciones GDN, token embedding, tabla PLE n-gram y vision tower) y solo cuantiza los expertos enrutados y el trunk.

El proceso de cuantizacion de esta variante usa GPTQ contra Hessianas por experto para los expertos enrutados (20,16 GiB, 5,375 bits por peso con escalas) y una combinacion de GPTQ y RTN con busqueda de escala para el trunk (atencion, GatedDeltaNet, experto compartido y lm_head) en int8 rotado con FWHT-128. La tabla PLE se mantiene en BF16 completo (38,15 GiB) y se lee desde RAM del host, lo que reduce la huella en GPU a 25,2 GiB frente a los 35,1 GiB de la variante IQ8R. El drafter DFlash2 se integra como int8 RTN con FWHT-128 y `block_size=8` (7 tokens por pasada) para decodificacion especulativa. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (262.144+ tokens, entrenado hasta 1M).
- Procesamiento image-text-to-text gracias al vision tower conservado en BF16.
- Generacion de codigo (la model card incluye evaluacion sobre prompts de magicoder y json-mode).
- Decodificacion especulativa mediante el drafter DFlash2 integrado, con 7 tokens por pasada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible (la evaluacion incluye una fuente llamada "aya", de naturaleza multilingue, pero no se detalla cobertura de idiomas).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs AMD RDNA4 bajo ROCm: el formato `.rad` y el motor radiance estan disenados especificamente para este hardware, lo que permite ejecutar un MoE de 35B en un entorno donde las alternativas CUDA no estan disponibles.
- Inferencia con contexto largo: con 262.144+ tokens de ventana, el modelo sirve para analisis de documentos extensos, resumen de repositorios de codigo o conversaciones de atencion al cliente con historial prolongado.
- Generacion de codigo asistida: la evaluacion sobre prompts de magicoder (96,5 % de acuerdo top-1 con BF16) sugiere que la cuantizacion preserva bien el comportamiento en tareas de codigo, adecuado para asistentes de programacion.
- Salida estructurada JSON: la fuente json-mode muestra un comportamiento estable (91,6 % top-1), util para pipelines que requieren respuestas en formato JSON validado.
- Procesamiento multimodal de documentos: el vision tower en BF16 permite tareas image-text-to-text como extraccion de informacion de capturas o imagenes combinadas con texto.
- Experimentacion e investigacion en cuantizacion: el detallado analisis KL de la model card convierte este repositorio en una referencia para estudiar el impacto de la cuantizacion en modelos MoE sensibles.
- Decodificacion especulativa en produccion: el drafter DFlash2 integrado acelera la generacion sin necesidad de configurar un modelo borrador separado.

## Benchmarks y rendimiento

La model card reporta calidad de cuantizacion medida como divergencia KL frente a BF16 sobre 223 documentos retenidos (651.762 posiciones), con top-128 + cola.

| Ejecucion | KL media | KL mediana | p99 | p99.9 | Acuerdo top-1 | KL en posiciones estables | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000x |
| IQ5R (esta variante, 63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002x |
| IQ8R de StillDeadcode (54,2 GiB) | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986x |
| keptn KTQ-v1 m523 (43,8 GiB) | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997x |
| rkcth IQ4.3R-RCO (41,6 GiB) | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010x |
| Control: BF16 + KV int8 | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | - |
| Control: BF16, prefill batch 4096 | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | - |
| Control: BF16 rerun | 0,0000 | 0 | 0 | 0 | 100 % | 0 | - |

La model card advierte que la KL media esta dominada por la cascada de errores: el control BF16 con solo KV en int8 ya alcanza 0,137, por lo que la columna de posiciones estables (61 % de posiciones) es la mas limpia para comparar cuantizaciones. No se reportan resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,2 GiB en GPU para esta variante (el resto, la tabla PLE de 38,15 GiB, se lee desde RAM del host), frente a 35,1 GiB de la IQ8R.
- GPU recomendadas: GPUs AMD con arquitectura RDNA4 bajo ROCm (el motor radiance esta orientado a este hardware). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs AMD RDNA4 con al menos ~25 GiB de VRAM utilizable, dado que la tabla PLE reside en RAM del host.
- Opciones de despliegue: motor radiance 2.5.0/2.6.0 (formato `.rad`). No compatible directamente con vLLM, llama.cpp, Ollama o TGI segun el formato indicado.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 (7 tokens por pasada) esta pensada para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tamano fichero | VRAM GPU | Contexto | KL media vs BF16 | Licencia | Motor |
|---|---|---|---|---|---|---|
| IQ5R + DFlash2 (esta variante) | 63,3 GiB | 25,2 GiB | 262.144+ | 0,1648 | Apache 2.0 | radiance |
| IQ6R + DFlash2 (gostar77) | 67,2 GiB | no disponible | 262.144+ | 0,1566 | Apache 2.0 | radiance |
| IQ8R (StillDeadcode) | 54,2 GiB | 35,1 GiB | 262.144+ | 0,1689 | Apache 2.0 | radiance |
| keptn KTQ-v1 m523 | 43,8 GiB | no disponible | 262.144+ | 0,1726 | Apache 2.0 | radiance + plugins KTQ |
| rkcth IQ4.3R-RCO | 41,6 GiB | no disponible | 262.144+ | 0,1848 | Apache 2.0 | radiance |

Todas las variantes comparten el modelo base Qwen4-35B-A3B y licencia Apache 2.0. La IQ5R ofrece mejor KL media que IQ8R y KTQ, con menor huella en GPU que IQ8R, a costa de un fichero mayor por la tabla PLE en BF16.

## Limitaciones y advertencias

- El modelo base es inusualmente sensible a cualquier cambio: el control BF16 con solo KV en int8 ya produce KL media de 0,137, lo que dificulta aislar el error de cuantizacion y sugiere que pequenos errores tempranos amplifican la divergencia posterior.
- El formato `.rad` requiere el motor radiance y hardware AMD RDNA4 con ROCm; no es portable a otros ecosistemas sin conversion.
- La tabla PLE en BF16 (38,15 GiB) debe residir en RAM del host, lo que exige memoria del sistema suficiente y anade dependencia de la latencia de acceso a RAM.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos generativos de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura de idiomas: no disponible; la evaluacion incluye una fuente multilingue ("aya") pero no se detalla el soporte.
- Tool calling y capacidades de agente no confirmadas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del drafter DFlash2 y del modelo base deben verificarse por separado.
- Las cifras de KL de otras variantes (keptn, rkcth) provienen de corpus distintos en sus model cards y no son directamente comparables; la tabla comparativa usa la evaluacion unificada de esta model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2-radiance
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2-radiance
- Variante IQ8R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Variante KTQ de keptn: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Variante IQ4.3R-RCO de rkcth: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
