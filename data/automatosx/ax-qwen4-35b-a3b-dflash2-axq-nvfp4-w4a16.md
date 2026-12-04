# AutomatosX/AX-Qwen4-35B-A3B-DFlash2-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-DFlash2-AXQ-NVFP4-W4A16 es una distribucion cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por AutomatosX bajo licencia Apache 2.0. El paquete combina los pesos objetivo completos en formato AXQ NVFP4 (expertos enrutados en 4 bits con activaciones de 16 bits) con un lanzador configurado para decodificacion especulativa DFlash2 sobre GPUs NVIDIA mediante SGLang. El objetivo declarado es ofrecer una ruta de inferencia de bajo coste en memoria para un modelo MoE de gran tamano.

El modelo base es un Mixture-of-Experts de Qwen con 35.000 millones de parametros nominales, aunque el recuento real de tensores en safetensors asciende a 56.823.261.843 parametros totales. La cuantizacion NVFP4 W4A16 reduce el peso del repositorio a 67,4 GB, lo que permite desplegarlo en una unica GPU profesional Blackwell como la RTX PRO 6000 en lugar de requerir un nodo multi-GPU en BF16.

La relevancia de esta ficha es doble: por un lado, muestra el estado del arte en tecnicas de compresion (formato NVFP4 de NVIDIA combinado con compressed-tensors); por otro, integra un drafter especulativo DFlash2 alojado en el repositorio RadixArk, lo que ilustra el patron de empaquetado de inferencia acelerada en el ecosistema SGLang. Conviene senalar que el propio autor advierte de que la validacion realizada es limitada y no establece equivalencia exacta de salidas ni una mejora de velocidad medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (recuento real en safetensors; nominal 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible (el lanzador DFlash2 usa 1.024 tokens de contexto para la decodificacion especulativa, no el contexto del modelo objetivo) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados en 4 bits, activaciones en 16 bits); formato AXQ / compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con SGLang); drafter separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros nominales y unos 3.000 millones activos por token, distribuyendo el computo entre expertos enrutados. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato NVFP4 (4 bits para los pesos de los expertos enrutados) manteniendo las activaciones en 16 bits (W4A16), empaquetada mediante la libreria compressed-tensors. El resultado son 67,4 GB de pesos objetivo.

La innovacion principal del paquete es la integracion de decodificacion especulativa DFlash2: un drafter BF16 de 0,79 GB (RadixArk/Qwen4-35B-A3B-Dflash2) que propone tokens verificados en bloque por el modelo objetivo. El lanzador configura tamano de bloque 8, cache KV del drafter en BF16, verificacion por bloques, contexto de 1.024 tokens y una unica peticion concurrente. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion no esta disponible en esta publicacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (la model card solo documenta prompts de texto general, aritmetica, geografia y continuacion de codigo Python).
- Razonamiento aritmetico basico y respuesta a preguntas factuales, segun los tres prompts de validacion del autor.
- Generacion y continuacion de codigo (el autor valida una continuacion Python; divergio del modelo directo en el token 16 de 32).
- Decodificacion especulativa acelerada mediante DFlash2 con verificacion por bloques.
- Compatibilidad con el endpoint OpenAI `/v1/chat/completions` a traves de SGLang.
- Soporte de tool calling, function calling, agentes multi-paso, vision, audio y modo thinking: no disponible en la informacion proporcionada (el autor indica explicitamente que vision y ejecucion MTP nativa no fueron medidas en esta ruta).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de un MoE de gran tamano en una unica GPU profesional: gracias a los 67,4 GB en NVFP4, cabe en una RTX PRO 6000 Blackwell, evitando nodos multi-GPU para servir el modelo en BF16.
- Servicio de chat de baja concurrencia: el lanzador esta configurado para una unica peticion concurrente con contexto de decodificacion de 1.024 tokens, adecuado para demos, prototipos y entornos de evaluacion internos.
- Pruebas de decodificacion especulativa: util para equipos que quieran medir el impacto de DFlash2 frente a generacion directa sobre el mismo objetivo cuantizado.
- Generacion de codigo asistida en entornos controlados: el modelo puede continuar fragmentos Python; conviene validar la salida porque el autor documenta divergencia respecto al modelo directo.
- Investigacion en cuantizacion NVFP4: sirve como referencia reproducible para estudiar el equilibrio precision/rendimiento de W4A16 en expertos enrutados.
- Pipelines de inferencia SGLang: integrable como backend OpenAI-compatible en infraestructura existente que ya use SGLang y contenedores con NVIDIA Container Toolkit.
- Evaluacion comparativa de drafters: el paquete permite contrastar el drafter RadixArk BF16 frente a otras estrategias de especulacion sobre el mismo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion cualitativa sobre tres prompts: aritmetica y geografia produjeron IDs de token identicos entre generacion directa y asistida, mientras que la continuacion Python divergio en el token 16 de 32. El autor declara explicitamente que esta muestra no establece equivalencia exacta de salidas ni una mejora de velocidad medida, y que no se midieron calidad en contexto largo ni throughput en esta ruta.

## Requisitos de hardware

- VRAM estimada: los pesos objetivo ocupan 67,4 GB en NVFP4, por lo que se necesita una GPU con al menos 80 GB (o 96 GB) para dejar margen a cache KV, activaciones y drafter (0,79 GB adicionales).
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (la usada en la comparacion del autor), NVIDIA H100 80 GB, H200, B200; no se documenta soporte en A100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) por el tamano de los pesos; requiere GPU profesional o de centro de datos.
- Entorno: Linux x86-64, driver NVIDIA compatible, Docker con NVIDIA Container Toolkit y espacio en disco para objetivo y drafter (el repo pesa 67,4 GB).
- Despliegue: SGLang mediante la imagen `lmsysorg/sglang` fijada por digest; endpoint OpenAI-compatible en el puerto 30000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no midio velocidad en esta ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-DFlash2-AXQ-NVFP4-W4A16 | 56,8B totales (3B activos) | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face (SGLang) |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (3B activos) | No disponible | BF16 | Apache 2.0 (segun base) | Hugging Face |
| AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16 (sin DFlash2) | 56,8B totales | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | 0,79 GB | 1.024 tokens (drafter) | BF16 | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La validacion del autor es muy limitada: tres prompts, sin medicion de velocidad ni de calidad en contexto largo; no se puede asumir equivalencia exacta con el modelo sin cuantizar.
- La continuacion Python divergio del modelo directo en el token 16 de 32, lo que sugiere posibles diferencias de salida atribuibles a la cuantizacion NVFP4 o a la decodificacion especulativa.
- El lanzador esta configurado para una unica peticion concurrente y 1.024 tokens de contexto de decodificacion; no es una configuracion de produccion de alta concurrencia sin ajustes.
- Vision, ejecucion MTP nativa y calidad en contexto largo no fueron medidas en esta ruta.
- Idiomas soportados no documentados; la model card solo muestra prompts en ingles.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que conviene verificar por separado.
- El drafter se descarga desde el repositorio upstream RadixArk; en despliegues offline hay que montarlo manualmente con `--draft-dir`.
- Requiere GPU profesional de al menos 80 GB; no es desplegable en GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-DFlash2-AXQ-NVFP4-W4A16
- Pesos objetivo (provenance): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16/tree/62609692d6ce2d0844912a4295d58276d97ff300
- Drafter RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuracion DFlash2 fijada: `./dflash2_sglang.json` (en el repositorio)
- Contadores de verificacion: `./cuda_dflash2_check.json` (en el repositorio)
- Imagen SGLang usada: `lmsysorg/sglang@sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f`
