# huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF es la cuantizacion oficial de HUAWEI Computing Systems Lab (Huawei-CSL) del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE). El paquete aplica MACaQ-R, un metodo de refinado de pesos expertos seleccionados tras la cuantizacion inicial, y se distribuye en formato GGUF nativo mixto compatible con llama.cpp estandar.

El objetivo es reducir el coste de memoria e inferencia de un modelo MoE de gran tamano hasta una precision media de decoder de 2,75 bits por peso, manteniendo formatos GGUF nativos en lugar de un unico formato uniforme. El resultado es un unico fichero de 23,85 GB, con un speedup reportado de 4,09x en prefill y 1,50x en decode frente a BF16.

Su relevancia actual radica en que permite ejecutar un modelo con 56.376.690.560 parametros de pesos totales en GPUs de consumo o en nodos con VRAM limitada, usando llama-cli o llama-server sin modificar el stack estandar de llama.cpp. La licencia Apache 2.0 y la disponibilidad publica del metodo (paper arXiv y repositorio GitHub) facilitan su evaluacion y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura del base model sugiere ~3B activos, pero el dato no se proporciona) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | Paquete MACaQ-R de 2,75 bits con formato GGUF nativo mixto; precision media de decoder <= 2,75 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen4-35B-A3B-MACaQ-R-2.75bit.gguf`, 23,85 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas Mixture-of-Experts, heredado de Qwen/Qwen4-35B-A3B, con 56.376.690.560 parametros totales de pesos. El paquete de huawei-csl no es un modelo entrenado desde cero, sino una cuantizacion del modelo base con relacion `quantized`. No se proporciona informacion en la documentacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre las fases de RLHF o DPO del modelo original.

La innovacion tecnica diferencial es MACaQ-R (Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations), presentado en arXiv 2611.10649. MACaQ es un metodo de cuantizacion calibrada y agnostica al modelo, y la variante R refina pesos expertos seleccionados manteniendo los formatos GGUF nativos de los tensores. Gracias a ello el fichero conserva compatibilidad directa con llama-cli y llama-server: las instrucciones oficiales requieren una build reciente de llama.cpp con soporte para Qwen4 y `-ngl 99` para descargar todas las capas en GPU. Segun la model card, el pack de 2,75 bits alcanza un speedup de 4,09x en prefill y 1,50x en decode frente a BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperadas de la familia Qwen4, no detalladas explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Capacidades especiales (vision, audio, modo think): no disponibles en la informacion proporcionada.
- Ejecucion local en un unico fichero GGUF con llama.cpp, incluyendo servidor HTTP via `llama-server` y compatibilidad con endpoints.

## Casos de uso

- Prototipado local en estacion de trabajo con GPU unica: cargar el GGUF de 23,85 GB con `llama-cli -ngl 99 -c 8192` permite probar un MoE de ~56.000 M de parametros en GPUs de consumo de gama alta (24-48 GB) sin pipeline de conversion ni servidores externos.
- Servicio de generacion de texto autogestionado: `llama-server ... --port 8080` expone un endpoint HTTP compatible con llamadas a la API; el speedup de 4,09x en prefill reduce el coste de prompts largos en aplicaciones conversacionales.
- Despliegue en nodos con VRAM limitada: el pack de 2,75 bits sustituye a un BF16 de mas de 100 GB, por lo que un nodo con una sola GPU de 24-48 GB puede atender inferencias que en BF16 exigirian multi-GPU o encapsulamiento.
- Evaluacion comparativa de cuantizaciones: al mantener formatos GGUF nativos, el modelo sirve como punto de referencia frente a cuantizaciones uniformes para medir degradacion de calidad en tareas del usuario.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite integrar el GGUF en servicios o software distribuido, sujeto a los terminos del modelo base Qwen4-35B-A3B.
- Refinado de modelos propios con MACaQ-R: el repositorio GitHub documenta el flujo para refinar pesos GGUF existentes por carga de trabajo, reutilizando la metodologia del paper para otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card unicamente reporta datos de velocidad relativos a BF16:

| Modelo | Speedup prefill | Speedup decode |
|---|---:|---:|
| BF16 | 1,00x | 1,00x |
| MACaQ-R 2,75-bit | 4,09x | 1,50x |

| Metrica operativa | Valor |
|---|---|
| Precision media de decoder | <= 2,75 bits/peso |
| Tamano del fichero | 23,85 GB |
| Tamano del repo en el Hub | 23,9 GB |
| Descargas | 2.834 |
| Likes | 9 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 23,85 GB en disco y en GPU; a ellos hay que sumar cache KV y buffers de inferencia, por lo que se recomienda al menos 32 GB de VRAM para `-c 8192`.
- GPUs recomendadas: H100, A100 40/80 GB, o GPUs de gama alta de estacion de trabajo con 48 GB o mas para margen de contexto largo y batching.
- GPUs de consumo: cabe en RTX 4090 (24 GB) solo al limite, sin margen para cache KV apreciable; en configuraciones duales o en tarjetas de 32-48 GB el despliegue es holgado.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) con una build reciente con soporte Qwen4; no se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos; solo los speedups relativos de 4,09x en prefill y 1,50x en decode frente a BF16.
- CPU y offload parcial: `-ngl 99` descarga todas las capas en GPU; la ejecucion en CPU no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF | 56.376.690.560 totales | no disponible | 2,75 bits, GGUF mixto | Apache 2.0 | Cuantizacion oficial de Huawei-CSL con speedup 4,09x/1,50x |
| Qwen/Qwen4-35B-A3B (BF16) | 56.376.690.560 totales | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere ~100 GB+ de VRAM |
| Alternativas de la misma familia y tamano | no disponible | no disponible | no disponible | no disponible | No hay datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no puede cuantificarse la degradacion provocada por la cuantizacion a 2,75 bits.
- Las rafagas y errores introducidos por MACaQ-R estan concebidos para mantener formatos GGUF nativos, pero no hay datos publicos sobre precision en tareas especificas.
- El modelo no declara idiomas soportados; se desconoce su cobertura multilingue y el comportamiento fuera del ingles/chino.
- La model card no detalla tool calling, agentes, vision ni modo think, por lo que su uso en esos escenarios requiere validacion previa.
- Los sesgos, la tendencia a la alucinacion y la contaminacion del dataset no estan documentados en la informacion disponible.
- Requiere una build reciente de llama.cpp con soporte Qwen4; versiones antiguas no cargaran el GGUF.
- La licencia es Apache 2.0 para el paquete de cuantizacion, pero el uso comercial debe heredar tambien los terminos del modelo base Qwen/Qwen4-35B-A3B.
- La ejecucion en una GPU de 24 GB es ajustada: sin margen para cache KV amplia, la longitud de contexto practica puede ser muy inferior a la nominal.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper arXiv 2611.10649: https://arxiv.org/abs/2611.10649
- Coleccion MACaQ en el Hub: https://huggingface.co/collections/huawei-csl/macaq
- Sitio de Huawei-CSL: https://huawei-csl.com
