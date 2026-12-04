# kutup-project/Qwen4-35B-A3B-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-Quark-MXFP4 es una cuantizacion del modelo multimodal Qwen/Qwen4-35B-A3B realizada por el usuario kutup-project mediante AMD Quark, la herramienta de cuantizacion de AMD. El modelo base es un transformer MoE (mixture of experts) con arquitectura qwen4_moe, disenado para tareas de image-text-to-text, es decir, generacion de texto a partir de entradas multimodales. La cuantizacion convierte los pesos de los expertos MoE de BF16 a OCP MXFP4, un formato de coma flotante de 4 bits con escalas por grupo, manteniendo en BF16 los componentes sensibles a la precision.

El checkpoint resultante ocupa aproximadamente 62 GiB, de los cuales unos 20-22 GB corresponden al backbone MoE cuantizado, unos 40 GB a la tabla BF16 de Per-Layer N-gram Embeddings (PLE) y unos 4 GB a la cabeza de Multi-Token Prediction (MTP). El modelo conserva la licencia Apache 2.0 del modelo base. Es relevante para quienes necesitan desplegar un modelo MoE multimodal de gran tamano con requisitos de memoria reducidos en el backbone, aprovechando el formato MXFP4 soportado por hardware AMD.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; los detalles sobre entrenamiento, benchmarks y capacidades del modelo base no estan publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion dispersa, atencion lineal Gated DeltaNet, hiper-conexiones y cabeza MTP |
| Parametros totales | 40.654.219.923 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, scale_format=e8m0, round_method=half_even, static, pack_method=reorder) para pesos de expertos MoE; activaciones MXFP4 dinamicas; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de lenguaje, cada una con 256 expertos enrutados y un experto compartido. Incorpora atencion dispersa (Qwen Sparse Attention con indexador index_qk_proj), atencion lineal Gated DeltaNet, mezcladores de hiper-conexion, una cabeza de Multi-Token Prediction (MTP) y una torre de vision para entrada multimodal. Ademas incluye Per-Layer N-gram Embeddings (PLE) distribuidas en 128 shards en la capa 1, con unos 20B parametros, pensadas para offload a RAM del host o mmap.

La cuantizacion realizada por kutup-project aplica AMD Quark siguiendo la receta oficial de AMD para Qwen4 en MXFP4 (equivalente a amd/Qwen3.8-Flash-Next-Quark-MXFP4). Solo se cuantizan los pesos de los 256 expertos enrutados y el experto compartido de las 40 capas; se mantienen en BF16 la atencion (incluido el indexador de atencion dispersa), la atencion lineal Gated DeltaNet, los routers y gates del MoE, los mezcladores de hiper-conexion, las PLE, la cabeza MTP, la torre de vision y el lm_head. El script de reproduccion usa SplitFusedExperts para separar gate_up_proj y down_proj antes de cuantizar. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM MoE de gran escala; se espera capacidad de razonamiento, codigo y matematicas, aunque no se detalla en la informacion disponible.
- Entrada multimodal image-text-to-text: incluye torre de vision (model.visual) mantenida en BF16, por lo que acepta imagenes junto con texto.
- Multi-Token Prediction: cabeza MTP conservada en BF16, orientada a decodificacion especulativa o prediccion de multiples tokens.
- Atencion dispersa y lineal: combina Qwen Sparse Attention y Gated DeltaNet para eficiencia en contextos largos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en hardware AMD: el formato MXFP4 esta disenado para aprovechar las unidades de computo de baja precision de GPUs AMD (por ejemplo, arquitecturas con soporte OCP MX), reduciendo el peso del backbone MoE a unos 20-22 GB.
- Servicio de image-text-to-text con memoria contenida: al mantener la torre de vision y la atencion en BF16 y cuantizar solo los expertos, se preserva la calidad multimodal mientras se reduce el footprint del backbone.
- Inferencia con offload de PLE a RAM: la tabla de n-gram embeddings (unos 40 GB en BF16) esta pensada para mmap u offload a memoria del host, permitiendo ejecutar el modelo en configuraciones con VRAM limitada pero RAM abundante.
- Decodificacion especulativa: la cabeza MTP en BF16 puede emplearse para acelerar la generacion mediante prediccion de multiples tokens en pipelines de serving.
- Investigacion en cuantizacion MXFP4: util como referencia reproducible (script incluido) para estudiar el impacto de MXFP4 en modelos MoE multimodales con componentes hibridos de atencion.
- Prototipado de asistentes multimodales en entornos con licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone MoE cuantizado ocupa unos 20-22 GB; la tabla PLE (unos 40 GB) y la cabeza MTP (unos 4 GB) se mantienen en BF16 y estan pensadas para offload a RAM del host o mmap, por lo que la VRAM efectiva depende de la estrategia de offload.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MXFP4 sugiere GPUs AMD con soporte OCP MX, aunque no se especifican modelos concretos.
- Cabe en consumer GPU: no confirmado; con offload de PLE a RAM, el backbone de 20-22 GB podria caber en GPUs de 24 GB, pero no se aporta confirmacion.
- Opciones de despliegue: transformers (libreria indicada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4 | 40.654.219.923 totales | no disponible | MXFP4 (expertos) + BF16 | Apache 2.0 | Hugging Face (kutup-project) |
| Qwen/Qwen4-35B-A3B (base) | 40.654.219.923 totales | no disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| amd/Qwen3.8-Flash-Next-Quark-MXFP4 | no disponible | no disponible | MXFP4 | no disponible | Hugging Face (AMD) |

La comparativa se limita al modelo base y a la receta de referencia de AMD citada en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La cuantizacion MXFP4 solo afecta a los pesos de los expertos MoE; el resto del modelo permanece en BF16, por lo que el ahorro de memoria se concentra en el backbone y no en la tabla PLE ni en la cabeza MTP.
- La tabla PLE (unos 40 GB en BF16) requiere estrategias de offload a RAM o mmap; sin ellas, el requisito de memoria total es elevado.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma del modelo base en la informacion proporcionada.
- No se confirma el soporte de tool calling, agentes o modo thinking; debe verificarse contra la model card del modelo base.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar las condiciones del modelo Qwen/Qwen4-35B-A3B para uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion comunitaria; el checkpoint no ha sido verificado por terceros segun la informacion disponible.
- El formato MXFP4 puede requerir hardware o kernels especificos; la compatibilidad con frameworks de serving comunes no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AMD Quark (repositorio): https://github.com/amd/Quark
- Receta de referencia citada: amd/Qwen3.8-Flash-Next-Quark-MXFP4 (mencionada en la model card, sin URL directa en la informacion)
