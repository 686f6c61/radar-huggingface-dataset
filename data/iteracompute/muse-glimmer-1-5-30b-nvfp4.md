# IteraCompute/Muse-Glimmer-1.5-30B-NVFP4

## Resumen
Muse-Glimmer-1.5-30B-NVFP4 es una version cuantizada en formato NVFP4 (W4A16, `compressed-tensors`) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por IteraCompute. El modelo original, de Meta Superintelligence Labs, combina un codificador visual ViT-G/14 de aproximadamente 1.800 millones de parametros con un decodificador hibrido de 52 capas y 29.600 millones de parametros totales, orientado a tareas image-text-to-text con ventanas de contexto de mas de 1 millon de tokens.

La relevancia de esta release es practica: reduce el peso del artefacto de 55,46 GiB (BF16) a 21,77 GiB, lo que permite ejecutar el modelo en una sola GPU de 24 GB (RTX 4090, RTX 3090 o L4) o de 32 GB (RTX 5090), donde la version original exigia 48-80 GB. La cuantizacion solo afecta a las 416 matrices lineales del decodificador (pesos en FP4, activaciones en BF16), mientras que el torre de vision, el adaptador multimodal, los embeddings de vocabulario de 202.048 entradas, el `lm_head` y todas las LayerNorm se mantienen en BF16 nativo.

Al estar publicada bajo licencia Apache 2.0 y con soporte para vLLM y Transformers, la ficha resulta relevante para desarrolladores que necesitan desplegar un VLM de rango 30B con contexto largo en hardware de consumo o en nodos compactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 52 capas (atencion local con SWA de 2048 tokens + capas globales) + codificador visual ViT-G/14; clase `MuseGlimmerForConditionalGeneration` (`muse_glimmer`) |
| Parametros totales | 29,6 mil millones (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (E2M1), grupo de 16, escala de bloque FP8 E4M3 + escala global FP32, esquema W4A16; lineales del decodificador en FP4 y resto en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, 6 shards (21,77 GiB / 23,38 GB) |

Detalles adicionales del decodificador: `hidden_size=6656`, `intermediate_size=19968`, 32 cabezas Q y 2 cabezas KV, atencion con puerta de salida (`self_attn.gate_proj`), `final_logit_softcapping=20.0` y vocabulario de 202.048 tokens. El codificador visual ViT-G/14 tiene 50 capas, anchura 1536 y `fc1=8960`; el adaptador (`vision_adapter`) mapea 6144 -> 4096 -> 4096 y la proyeccion multimodal 4096 -> 6656.

## Arquitectura y entrenamiento
El modelo es un VLM con percepcion visual separada del decodificador de lenguaje. La torre de vision ViT-G/14 (aproximadamente 1.800 millones de parametros) procesa las imagenes, y sus representaciones pasan por el `vision_adapter` y el `vision_projection` antes de entrar en el decodificador. El decodificador de 52 capas alterna capas de atencion local con ventana deslizante de 2048 tokens y capas globales segun el patron repetido `[Local 2048 SWA, Local, Local, Global]`, lo que permite extender el contexto hasta 1M+ tokens sin un coste cuadratico en todas las capas. Cada bloque de atencion incorpora una puerta de salida (`self_attn.gate_proj`), y el modelo usa bloques SwiGLU (`gate_proj`, `up_proj`, `down_proj`) con `intermediate_size=19968`.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la documentacion disponible. La release de IteraCompute no reentrena el modelo: solo reempaqueta los pesos del checkpoint oficial (`meta-models/Muse-Glimmer-1.5-30B@4bc2b405`) mediante reglas de compilacion que cuantizan unicamente las 416 matrices lineales del decodificador (13,18 GiB empaquetados) y protegen 8,59 GiB en BF16 nativo, incluidos `embed_tokens`, `lm_head` y las normas QK y LayerNorm. La fidelidad declarada de reconstruccion de pesos es de 20,486 dB de SQNR media (minima 20,43 dB, RMSE equivalente del 9,46 %) medida sobre 2.268 tensores de salida, con auditoria offline de integridad (SHA256SUMS) y ausencia de NaN o Inf.

## Capacidades
- Generacion de texto y comprension de imagenes en tareas image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento multimodal con contexto de 1M+ tokens gracias al esquema hibrido de atencion local/global.
- Conversacion multi-turno seccionada en los tags de la release: `conversational`, `vision-language`, `multimodal`, `long-context`.
- Procesamiento de documentos e imagenes extensas: la combinacion de ViT-G/14 de 50 capas y ventana de un millon de tokens permite manejar entradas visuales largas en un unico contexto.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Soporte de despliegue con vLLM (donde se aplican los kernels Marlin FP4) y con Transformers.
- No disponible: soporte de tool calling, function calling, uso de agentes o modo de razonamiento explicito, al no figurar en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos con imagenes: informes con tablas, diagramas y capturas integrados en un contexto de un millon de tokens; el modelo puede referirse simultaneamente al texto y a las figuras sin recortar el documento.
- Atencion al cliente multimedia: un asistente que recibe capturas de pantalla o fotos del problema del usuario y responde en ingles o chino, aprovechando la ventana larga para mantener el historial completo de la conversacion.
- Extraccion estructurada de informacion de imagenes: conversion de recibos, formularios o etiquetas a texto estructurado; el codificador visual completo en BF16 preserva la calidad de percepcion en tareas de OCR.
- Revision de interfaces y contenidos visuales: verificacion automatizada de capturas de UI contra especificaciones textuales, usando la combinacion de codificacion visual y generacion de texto del decodificador.
- Generacion de descripciones y resumenes de documentos multiformato: catalogacion de archivos con imagenes y texto que aprovecha el contexto largo para resumir lotes de entradas en una sola pasada.
- Despliegue en hardware de consumo: inferencia en una RTX 4090, RTX 3090, L4 o RTX 5090 para prototipos y demos locales gracias a los 21,77 GiB del artefacto cuantizado, sin necesidad de A100 o H100.
- Evaluacion comparativa de cuantizacion: uso del artefacto como referencia para medir el impacto de NVFP4 frente al BF16 original en pipelines propios de vision-lenguaje, con los datos de SQNR publicados como linea base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` oficial del modelo declara una lista de resultados vacia. Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR media de reconstruccion de pesos | 20,486 dB |
| SQNR minima | 20,43 dB |
| RMSE equivalente | 9,46 % |
| Tensores auditados | 2.268 |
| Reduccion de tamano del artefacto | -60,7 % (55,46 GiB -> 21,77 GiB) |

## Requisitos de hardware
- VRAM para inferencia: el artefacto pesa 21,77 GiB (23,38 GB) en disco; el minimo single-GPU objetivo declarado por el autor es de 24 GB, con margen ajustado para cache KV y activaciones. En GPUs de 32 GB (RTX 5090 o Blackwell) el margen aumenta.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB) y RTX 5090 (32 GB) como objetivo principal; tambien es compatible con Ampere, Ada, Hopper y Blackwell mediante los kernels Marlin FP4. Con el modelo original en BF16 hacian falta 2x 48 GB o 1x 80 GB (H100/A100), por lo que la version NVFP4 reduce sustancialmente el requisito.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con 24 GB, y con mayor holgura en RTX 5090 de 32 GB.
- Opciones de despliegue: vLLM (recomendado, `vllm>=0.8.5` segun la guia de inicio rapido) y Transformers; no se menciona soporte para llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: frente a las versiones W4A4 de ModelOpt, esta release W4A16 no cuantiza activaciones y funciona en todas las arquitecturas soportadas por Marlin FP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (IteraCompute) | 29,6B | 1M+ tokens | NVFP4 W4A16, safetensors, 21,77 GiB | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (meta-models, BF16) | 29,6B | 1M+ tokens | BF16, safetensors, 55,46 GiB | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-MXFP4 (IteraCompute) | 29,6B | 1M+ tokens | MXFP4 (formato OCP), safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes ni de modelos externos equivalentes en la informacion disponible; la unica diferencia documentada es el formato de cuantizacion y el tamano resultante del artefacto.

## Limitaciones y advertencias
- La model card solo declara soporte para ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- El `model-index` no incluye resultados de benchmarks, por lo que no existe evidencia publicada del impacto de la cuantizacion NVFP4 en tareas de evaluacion estandar; la unica metrica es el SQNR de reconstruccion de pesos (20,49 dB).
- La cuantizacion W4A16 elimina la cuantizacion de activaciones, pero los 416 lineales del decodificador operan en FP4; puede haber degradaciones en tareas sensibles a precision numerica que no son visibles en el SQNR de pesos.
- El artefacto de 21,77 GiB entra justo en GPUs de 24 GB; la cache KV para contexto de 1M+ tokens no cabe en ese margen, por lo que contextos muy largos requeriran hardware de mayor capacidad o reducir la longitud.
- Riesgo de alucinacion presente, como en cualquier VLM de este rango: no hay datos publicados de evaluacion de factibilidad ni de calibracion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de desplegar en produccion.
- No se documenta soporte de tool calling, function calling ni de modo de razonamiento explicito, lo que limita su uso en pipelines basados en agentes.
- El modelo se situa en un pipeline `image-text-to-text`; el despliegue en vLLM requiere versiones >= 0.8.5 para los kernels FP4, lo que condiciona el entorno de produccion.

## Enlaces
- Hugging Face (modelo cuantizado): https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion MXFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-MXFP4
- Coleccion de cuantizaciones NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/34_colab_muse_glimmer_1_5_30b_nvfp4_mxfp4.ipynb
