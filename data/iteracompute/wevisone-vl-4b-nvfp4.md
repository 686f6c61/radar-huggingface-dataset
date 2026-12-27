# IteraCompute/WeVisOne-VL-4B-NVFP4

## Resumen

WeVisOne-VL-4B-NVFP4 es una cuantizacion NVFP4 (formato de 4 bits con escalas de bloque FP8) del modelo multimodal tencent/WeVisOne-VL-4B, realizada por IteraCompute y publicada en Hugging Face. El modelo base es un VLM denominado "Unified Visual Perception" que unifica percepcion a nivel de objeto (deteccion, grounding referencial, conteo, pointing, OCR) y percepcion densa a nivel de pixel mediante una arquitectura Qwen3-VL (24 bloques de ViT y un backbone de texto de 36 capas).

IteraCompute aplica `compressed-tensors` en modo `nvfp4-pack-quantized` (W4A16) sobre las 252 matrices lineales del decodificador, manteniendo en BF16 nativo el encoder visual completo, los DeepStack mergers, embeddings, `lm_head` y todas las normas. El resultado es un artefacto de 4,13 GiB frente a los 9,00 GiB del modelo original (reduccion del 54,1%), lo que permite ejecutarlo en una GPU de consumo de 6-8 GB (RTX 3060, 4060 o versiones de portatil) con vLLM.

Su relevancia actual reside en que es, segun el autor, la primera cuantizacion NVFP4 publicada para este modelo, con licencia Apache-2.0 y un perfil de despliegue pensado para entornos con VRAM limitada sin renunciar a las capas que controlan la precision de las coordenadas de bounding box y la localizacion OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`): ViT de 24 bloques (hidden_size 1024, deepstack_visual_indexes [5,11,17]) + backbone de texto Qwen3-VL de 36 capas (hidden_size 2560, intermediate_size 9728, GQA 32 cabezas / 8 KV, vocab_size 152.680) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del ID no esta verificado). El artefacto pesa 4,13 GiB (4,44 GB, un solo shard) tras la cuantizacion |
| Parametros activos | No aplica (no es MoE; denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 (`E2M1`) de dos niveles, grupo 16, escala de bloque FP8 (`E4M3`) + escala global FP32, esquema W4A16 (`nvfp4-pack-quantized`, Marlin/Blackwell). 252 matrices lineales cuantizadas (1,90 GiB empaquetados); 2,23 GiB preservados en BF16 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`compressed-tensors`, un shard de 4,44 GB); el `mask_decoder.pt` auxiliar del modelo base se excluye del repositorio |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3VLForConditionalGeneration, que combina un encoder visual ViT de 24 bloques con un modelo de lenguaje Qwen3-VL de 36 capas y atencion agrupada (GQA) con 32 cabezas de consulta y 8 de clave/valor. La vision integra `deepstack_visual_indexes` en los bloques 5, 11 y 17, que inyectan representaciones visuales a distintas profundidades del backbone de texto; esto permite resolver tareas de localizacion fina como coordenadas de bounding box (`<0>`-`<1000>`), tokens de instancia `<OBJ>` y OCR localizado.

La cuantizacion aplicada por IteraCompute conserva el comportamiento de estas capas: los 24 bloques de `model.visual.*`, los `deepstack_merger_list`, `merger`, `patch_embed`, `pos_embed`, los 152K `embed_tokens`, `lm_head` y todas las RMSNorm permanecen en BF16 nativo. Las matrices `q/k/v/o` y `gate/up/down` se cuantizan a NVFP4, con fusiado conjunto de `weight_global_scale` para los grupos (q,k,v) y (gate, up) alineandose con los loaders fusionados de vLLM. No se dispone de informacion sobre los datos de entrenamiento, numero de tokens o metodo de ajuste (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Deteccion de objetos y grounding referencial, incluida la salida de coordenadas de bounding box en el rango `<0>`-`<1000>`.
- Conteo de objetos y pointing.
- OCR y localizacion de texto en imagenes.
- Segmentacion densa a nivel de pixel. Nota: el head `FullCanvasAlphaCascadeHead` requiere descargar por separado el `mask_decoder.pt` (36,75 MiB) desde el modelo base.
- Razonamiento conversacional multimodal multi-turno.
- Representaciones de instancia mediante tokens `<OBJ>`.
- Multilingue en ingles y chino.
- Compatible con tool calling/function calling segun los tags del modelo, aunque no hay detalle de su implementacion en la model card.
- Tensiones de "thinking mode" o agentes multi-paso no documentadas en la informacion proporcionada.

## Casos de uso

- **Deteccion de objetos en bordes y camaras IP**: el modelo devuelve bounding boxes con tokens `<OBJ>` y coordenadas en el rango `<0>`-`<1000>`, lo que permite integrar una pasarela de vision en dispositivos con 6-8 GB de VRAM sin depender de la nube.
- **OCR localizado en documentos**: al preservar en BF16 el ViT de 24 bloques y los DeepStack mergers, la cuantizacion mantiene la precision en la localizacion de texto, adecuada para pipelines de digitalizacion de facturas, formularios o tickets.
- **Grounding referencial para asistentes visuales**: preguntas del tipo "senala el semaforo mas cercano" se responden con coordenadas y descripciones, util en interfaces conversacionales con imagen.
- **Conteo de objetos en inventario o retail**: el modelo puede contar productos en una estanteria y devolver las instancias detectadas, aprovechando el contexto de 16K del ejemplo de despliegue para imagenes o lotes mas grandes.
- **Segmentacion enmascarada en produccion**: con el `mask_decoder.pt` auxiliar descargado aparte, se pueden generar mascaras por instancia para tareas de edicion o analisis. Este head no esta incluido en el repo cuantizado.
- **Asistente multimodal en portatil**: el artefacto cabe en una RTX 4060 Laptop GPU y permite ejecutar vLLM o transformers localmente con cuantizacion NVFP4, reduciendo costes de tokenizacion en la nube.
- **Validacion automatizada de imagenes en CI/CD de contenidos**: el modelo puede revisar que una captura cumpla una lista de comprobaciones visuales (presencia de elementos, posiciones) dentro de un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del autor aparece con la lista `results` vacia.

Unica metrica publicada de calidad de cuantizacion: SQNR medio de reconstruccion de pesos de 20,454 dB (min 20,42 dB; RMSE equivalente 9,49%), calculado sobre 1.218 tensores de salida frente a `tencent/WeVisOne-VL-4B@6b44a458`.

## Requisitos de hardware

- **VRAM estimada**: el artefacto cuantizado ocupa 4,13 GiB (4,44 GB) en pesos; el autor indica que encaja en una GPU de consumo de 6-8 GB. El modelo original BF16 ocupa 9,00 GiB (9,66 GB).
- **GPU recomendadas**: Blackwell, Hopper, Ada y Ampere son compatibles con el esquema `nvfp4-pack-quantized` de compressed-tensors/vLLM. Para consumo, RTX 3060 / 4060 / versiones de portatil con 6-8 GB.
- **Cabe en GPU de consumo**: si, segun el autor, en GPUs de 6-8 GB (RTX 3060, RTX 4060 y equivalentes portatiles).
- **Opciones de despliegue**: vLLM (>= 0.8.5) con `compressed-tensors`; Transformers (>= 4.53.0). No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion proporcionada.
- **Ejemplo de lanzamiento**: `vllm serve IteraCompute/WeVisOne-VL-4B-NVFP4 --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Artefacto (pesos) | Licencia | Idiomas | Cuantizacion disponible |
|---|---|---|---|---|---|
| IteraCompute/WeVisOne-VL-4B-NVFP4 | Qwen3-VL VLM 4B cuantizado | 4,13 GiB | Apache-2.0 | en, zh | NVFP4 (W4A16) |
| tencent/WeVisOne-VL-4B | Qwen3-VL VLM 4B base | 9,00 GiB | Apache-2.0 | en, zh | BF16 |
| IteraCompute/WeVisOne-VL-4B-MXFP4 | Qwen3-VL VLM 4B en OCP MXFP4 | No disponible | Apache-2.0 | en, zh | MXFP4 |
| Otros VLM de tamano similar (Qwen2.5-VL-3B/7B, etc.) | VLM | No disponible en la informacion | No disponible | No disponible | No disponible |

La comparativa mas directa es consigo mismo: frente al base BF16 reduce el peso un 54,1% a cambio de un SQNR de reconstruccion de 20,45 dB. Existe tambien una edicion MXFP4 publicada por IteraCompute para el mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error de reconstruccion (RMSE equivalente 9,49%, SQNR 20,45 dB sobre 1.218 tensores de salida); tareas sensibles a precision, como segmentacion densa, pueden degradarse. No hay medidas de impacto en benchmarks de tarea.
- El head `mask_decoder.pt` necesario para segmentacion a nivel de pixel no esta incluido; debe descargarse aparte desde `tencent/WeVisOne-VL-4B`.
- Idiomas limitados a ingles y chino; rendimiento en espanol o castellano no documentado.
- No se han publicado resultados de benchmarks en la model card; no es posible validar mejoras frente a otros VLMs.
- Sin datos oficiales de sesgos, riesgo de alucinacion hacia supuestos no verificables desde la informacion disponible, pero deben considerarse inherentes a un modelo de 4B sin evaluacion publicada.
- La licencia Apache-2.0 permite uso comercial, con las obligaciones habituales de atribucion y distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 27 de diciembre de 2026) y no hay validacion de la comunidad.
- Requiere vLLM >= 0.8.5 y `compressed-tensors`; entornos no compatibles con NVFP4 (por ejemplo, GPUs sin soporte de FP4) pueden no ejecutarlo.
- El ejemplo de despliegue limita el contexto a 16.384 tokens; la longitud maxima del modelo base no esta documentada en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/WeVisOne-VL-4B-NVFP4
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Coleccion NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Edicion MXFP4: https://huggingface.co/IteraCompute/WeVisOne-VL-4B-MXFP4
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio `compressed-tensors` (vLLM): https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/45_colab_wevisone_vl_4b_nvfp4_mxfp4.ipynb
- Revision del modelo base citada: `tencent/WeVisOne-VL-4B@6b44a458`
- Paper citado en la model card: `2610.31329` (no se proporciona URL)
