# IteraCompute/gemma-4-26B-A4B-it-NVFP4

## Resumen

IteraCompute/gemma-4-26B-A4B-it-NVFP4 es una cuantizacion en formato NVFP4 (compressed-tensors, esquema W4A16) del modelo multimodal google/gemma-4-26B-A4B-it, un MoE disperso con 128 expertos y 4B de parametros activos por token. La publica IteraCompute, un tercero especializado en cuantizacion reproducible de pesos abiertos para inferencia en NVIDIA, a partir del checkpoint oficial de Google con revision fijada en `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`.

El problema que resuelve es de memoria: el checkpoint BF16 original ocupa 48,07 GiB (dos shards) y no cabe en GPU de consumo, mientras que esta version reduce el artefacto a 15,29 GiB (cuatro shards, -68,2%) y permite servir el modelo en una unica GPU de 24 GB (RTX 3090, RTX 4090, L4 o A10G) con 4B de parametros activos por token.

Es relevante para quien necesite un VLM MoE de gama 26B con licencia Apache 2.0 y despliegue autocontenido en hardware modesto, manteniendo el encoder de vision, los routers MoE y las normas en BF16 nativo para no degradar el enrutamiento de los 128 expertos ni la ruta multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE disperso (128 expertos, top-k) y torre de vision; cuantizacion NVFP4 (E2M1) con escala de grupo 16, escala de bloque FP8 E4M3 y escala global FP32, esquema W4A16 |
| Parametros totales | 26B (denominacion del checkpoint base; recuento no verificado) |
| Parametros activos | 4B (según el nombre del checkpoint base) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A16 (compressed-tensors, `nvfp4-pack-quantized`); matrices lineales cuantizadas en bloques de grupo 16; torre de vision, puente multimodal, routers MoE, `layer_scalar`, embeddings y normas en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards, 15,29 GiB / 16,42 GB; repo de 16,5 GB), libreria transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es una arquitectura transformer multimodal (image-text-to-text) de tipo Mixture of Experts disperso: 128 expertos por capa con top-k y aproximadamente 4B de parametros activos por token sobre un total de 26B. La cuantizacion afecta a 7.885 matrices lineales del decodificador y de los expertos MoE (12,83 GiB empaquetados) y deja 2,46 GiB en BF16 nativo, incluyendo `model.vision_tower.*`, `model.embed_vision.*`, los routers (`router.proj`, `router.scale`, `per_expert_scale`), `layer_scalar`, embeddings y todas las normas.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se empleo RLHF o DPO, ya que la ficha del repositorio no detalla el entrenamiento del modelo base. La innovacion tecnica del artefacto es la cuantizacion: formato NVFP4 de dos niveles (E2M1 con FP8 E4M3 por bloque de grupo 16 y escala global FP32), orientado a kernels Marlin en Ampere, Ada, Hopper y Blackwell. El autor declara una reconstruccion de pesos con SQNR medio de 20,462 dB (minimo 20,01 dB, RMSE equivalente 9,48%) medida sobre 1.543 tensores de salida frente a la revision indicada, con verificacion de divisibilidad de escalas de grupo, ausencia de NaN/Inf y sumas SHA256 (`SHA256SUMS`).

## Capacidades

- Generacion de texto y razonamiento conversacional en modo instrucciones (sufijo `-it`).
- Entrada multimodal imagen-texto: clasificacion, VQA y descripcion de imagenes mediante la torre de vision en BF16 nativo.
- Soporte multilingue, con enfasis declarado en ingles y chino.
- Enrutamiento fino mediante 128 expertos top-k, con los routers preservados en BF16 para evitar degradacion del despacho.
- No se especifican en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento con etiquetas think, audio ni decodificacion especulativa.

## Casos de uso

- Inferencia de un VLM en una GPU de consumo: el artefacto de 15,29 GiB entra en una RTX 4090 o RTX 3090 de 24 GB, permitiendo desplegar un modelo de 26B totales con 4B activos por token sin tocar hardware de centro de datos.
- Documento-a-texto y extraccion estructurada: al conservar la torre de vision en BF16, se puede usar el modelo para leer facturas, formularios y capturas y devolver campos estructurados.
- Asistente visual de soporte: conversaciones multi-turno con imagenes de errores o pantallas, aprovechando la ventana declarada en el ejemplo de despliegue (32.768 tokens con `--max-model-len`).
- Prototipado en Colab y entornos de laboratorio: el autor publica un notebook de reproduccion, util para validar la cuantizacion en una GPU rentada de 24 GB.
- Servicio con vLLM: el checkpoint es compatible con `compressed-tensors` (`nvfp4-pack-quantized`), por lo que puede exponerse como servidor OpenAI-compatible con `vllm serve` y gestionar concurrencia con decodificacion batching.
- Evaluacion de cuantizacion: investigadores pueden comparar NVFP4 frente a la edicion MXFP4 del mismo autor y frente al BF16 original para medir el impacto del esquema W4A16 en tareas de vision y lenguaje.
- Despliegue en hardware profesional de gama media (L4/A10G): con 24 GB y 4B activos, encaja en entornos donde no hay H100 disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card aparece con la lista `results` vacia.

Los unicos datos cuantitativos declarados por el autor son de reconstruccion de pesos, no de calidad en tareas:

| Metrica | Valor |
|---|---|
| Huella del artefacto (BF16, referencia) | 48,07 GiB (51,61 GB), 2 shards |
| Huella del artefacto (NVFP4) | 15,29 GiB (16,42 GB), 4 shards, -68,2% |
| Matrices cuantizadas | 7.885 matrices lineales (12,83 GiB empaquetados) |
| Pesos protegidos en BF16 | 2,46 GiB (vision tower, embed_vision, routers, layer_scalar, embeddings, normas) |
| SQNR de reconstruccion | 20,462 dB medio (minimo 20,01 dB); RMSE equivalente 9,48% sobre 1.543 tensores |

## Requisitos de hardware

- VRAM para inferencia: el autor indica que el checkpoint cabe en 1x 24 GB (RTX 3090, RTX 4090, L4, A10G); el artefacto pesa 15,29 GiB, por lo que el margen restante se destina a KV cache y activaciones.
- GPU necesarias: la ruta W4A16 Marlin soporta Ampere, Ada, Hopper y Blackwell. El BF16 original requiere 1x 80 GB (A100/H100) segun la tabla del autor.
- Compatibilidad con GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: `vLLM` (>= 0.8.5 con `transformers>=4.51.0` y `compressed-tensors`), con ejemplo de arranque `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo ni tiempos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-26B-A4B-it-NVFP4 | 26B totales, 4B activos | No disponible (ejemplo con 32.768) | NVFP4 W4A16, 15,29 GiB | Apache 2.0 | Hugging Face; exige vLLM y `compressed-tensors` |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales, 4B activos | No disponible | Sin cuantizar, 48,07 GiB | Apache 2.0 | Hugging Face; requiere 80 GB |
| IteraCompute/gemma-4-26B-A4B-it-MXFP4 | 26B totales, 4B activos | No disponible | MXFP4 | Apache 2.0 | Hugging Face; datos de tamano no disponibles |

No se dispone de resultados de calidad en tareas que permitan comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados; la unica evidencia numerica es el SQNR de reconstruccion (20,462 dB, RMSE 9,48%), que no equivale al rendimiento en tareas reales y debe validarse en el caso de uso concreto.
- El autor advierte explicitamente de que la validacion de calidad en servido GPU es distinta del SQNR de reconstruccion.
- El recuento de parametros no esta verificado y aproximadamente el 68,2% de los pesos esta en 4 bits, lo que puede amplificar errores en razonamiento numerico y en dominios sensibles a precision.
- La cobertura de idiomas declarada es ingles, chino y multilingue; no hay detalle del nivel de soporte de castellano ni de otras lenguas.
- Riesgos conocidos de los modelos de lenguaje: alucinacion y sesgos heredados del checkpoint base; no se documentan evaluaciones de sesgo en esta ficha.
- Restricciones de uso: licencia Apache 2.0 heredada, sin clausula adicional explícita en el repositorio; aun asi, conviene revisar los terminos del modelo base de Google antes de produccion.
- Dependencia fuerte de vLLM con derechos `compressed-tensors`; no hay rutas de ejecucion documentadas para llama.cpp, Ollama o TGI.
- El modelo esta etiquetado como `image-text-to-text`; las rutas sin vision no se documentan de forma separada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Edicion MXFP4 del autor: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-it-MXFP4
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/63_colab_gemma_4_26b_a4b_it_nvfp4_mxfp4.ipynb
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Coleccion de cuantizaciones del autor: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Sitio del autor: https://iteracompute.com/
- Catalogo de modelos del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Pagina de subprocesadores: https://platform.iteracompute.com/subprocessors/
