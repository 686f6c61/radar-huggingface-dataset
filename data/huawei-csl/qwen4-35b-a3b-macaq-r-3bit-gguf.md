# huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-GGUF es una cuantizacion oficial del modelo Qwen4-35B-A3B realizada por HUAWEI Computing Systems Lab (huawei-csl) mediante su metodologia MACaQ-R, un procedimiento de refinamiento de pesos calibrado y agnostico al modelo. El modelo base es un mixture-of-experts (MoE) de Qwen con 35B parametros totales y 3B activos por token, tal como indica su nomenclatura A3B. El resultado se distribuye en formato GGUF de 3 bits (24,98 GB) compatible con llama.cpp estandar.

La relevancia practica de esta ficha radica en que reduce el peso efectivo del modelo a una media de 3,00 bits por peso, lo que permite ejecutar un MoE de 35B parametros en hardware consumer de gama alta. La model card reporta un speedup de 3,99x en prefill y 1,48x en decodificacion respecto a BF16, con foco en cargas de trabajo de generacion de texto conversacional.

Los metadatos del Hub indican 56.376.690.560 parametros en pesos completos, un tamano de repositorio de 25,0 GB y 14.544 descargas en menos de tres semanas desde su publicacion (4 de diciembre de 2026), lo que sugiere una adopcion rapida en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun tags del modelo base |
| Parametros totales | 35B nominales (56.376.690.560 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (ejemplo de uso con -c 8192) |
| Tipos de cuantizacion | GGUF 3 bits, formatos nativos mixtos, media de precision de decodificador <= 3,00 bits/peso; refinamiento MACaQ-R |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 24,98 GB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B parametros activos por token. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta distribucion es MACaQ-R (Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations), descrito en el paper arXiv:2611.10649 de Muller et al. (2026). MACaQ-R refina pesos expertos seleccionados de un GGUF ya cuantizado manteniendo sus formatos nativos, de modo que el resultado es directamente consumible por llama.cpp sin kernels personalizados. La cuantizacion cubre pesos y activaciones en baja precision y, segun la model card, acelera el prefill 3,99x y la decodificacion 1,48x respecto a BF16.

## Capacidades

- Generacion de texto conversacional en un unico archivo GGUF con llama.cpp estandar (llama-cli y llama-server).
- Razonamiento y generacion de codigo inherentes al modelo base Qwen4, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Ejecucion local con offload completo a GPU (-ngl 99) desde una sola tarjeta o en configuracion hibrida CPU+GPU.
- Servido como API HTTP mediante llama-server con puerto configurable.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con una GPU de 24 GB: el archivo de 24,98 GB con precision media de 3 bits se puede cargar con offload casi total en una RTX 4090 o similar, habilitando un MoE de 35B para prototipos y desarrollo sin coste de API.
- Servicio conversacional on-premise: llama-server expone el modelo como API HTTP, adecuado para desplegar un asistente de texto interno en entornos donde no se permite enviar datos a servicios en la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para comparar MACaQ-R frente a BF16 u otras cuantizaciones GGUF en tareas propias, usando el script de refinamiento de MACaQ-R.
- Procesamiento por lotes en CPU+GPU hibrido: en maquinas sin GPU de gran VRAM se puede descargar parte de las capas a CPU y mantener las capas activas mas usadas en GPU, aprovechando la esparsidad del MoE.
- Asistentes de programacion locales en IDE: la ventana de 8.192 tokens empleada en los ejemplos de la model card es suficiente para completado de codigo y chat tecnico en ficheros individuales.
- Investigacion sobre cuantizacion de pesos y activaciones: el modelo permite medir el impacto de una media de 3,00 bits/peso en la calidad de salida frente al BF16 en el mismo backbone Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta datos de velocidad relativa a BF16:

| Modelo | Speedup prefill | Speedup decode |
|---|---:|---:|
| BF16 | 1,00x | 1,00x |
| MACaQ-R 3-bit | 3,99x | 1,48x |

## Requisitos de hardware

- VRAM estimada: 24,98 GB de archivo GGUF; con KV cache para un contexto de 8.192 tokens se recomienda al menos 28-32 GB de memoria total (GPU o GPU+RAM) para una ejecucion fluida, aunque la model card no ofrece cifras exactas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio; una RTX 4090 (24 GB) permite cargar el modelo con offload parcial de las capas de KV cache o de algunas capas del transformer.
- Consumer GPU: viable en RTX 4090, RTX 5090 o configuraciones multi-GPU de 24 GB; en GPUs de 16 GB es necesario mayor offload a CPU y el rendimiento caera.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), cualquier frontend compatible con GGUF (Ollama, llama-cpp-python, LM Studio); vLLM y TGI no se mencionan en la informacion disponible para este archivo.
- Latencia y throughput: no disponibles en valores absolutos; solo se publican los speedups relativos a BF16 (3,99x prefill, 1,48x decode).

## Comparativa con modelos similares

| Modelo | Parametros | Formato / precision | Contexto | Licencia | Notas |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (BF16) | 35B MoE, 3B activos | BF16 | No disponible | Apache 2.0 | Referencia de calidad; 1,00x velocidad base |
| Qwen4-35B-A3B-MACaQ-R-3bit-GGUF | 35B MoE, 3B activos | GGUF, media <= 3,00 bits/peso | No disponible | Apache 2.0 | 24,98 GB; 3,99x prefill y 1,48x decode frente a BF16 |
| Otras cuantizaciones GGUF del mismo base (p. ej. 4 bits) | 35B MoE, 3B activos | GGUF 4 bits | No disponible | Apache 2.0 | No disponibles en la informacion proporcionada |

Comparativa frente a modelos de otros proveedores no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de pesos y activaciones a una media de 3,00 bits introduce perdida de precision; la model card no incluye evaluaciones de calidad, por lo que la degradacion frente a BF16 no esta cuantificada.
- Sesgos conocidos del modelo base Qwen4-35B-A3B: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado para esta version cuantizada.
- Idiomas soportados: no disponibles; se recomienda verificar el comportamiento en castellano frente al modelo base.
- Longitud de contexto maxima nativa no documentada; los ejemplos de la model card usan -c 8192.
- Requiere una version reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden fallar al cargar el GGUF.
- Licencia Apache 2.0: permite uso comercial manteniendo aviso de licencia y atribucion al autor del modelo base y de la cuantizacion.
- El tamano de 24,98 GB no cabe en GPUs de 24 GB con KV cache significativo; prevea offload a CPU o GPUs de mayor VRAM.
- Los metadatos del Hub reportan 56,376B parametros en pesos completos frente a los 35B nominales de la nomenclatura A3B; conviene verificar el conteo real con las herramientas de llama.cpp antes de planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia de MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper MACaQ (arXiv:2611.10649): https://arxiv.org/abs/2611.10649
- Coleccion HF de modelos MACaQ: https://huggingface.co/collections/huawei-csl/macaq
- Web de HUAWEI Computing Systems Lab: https://huawei-csl.com
