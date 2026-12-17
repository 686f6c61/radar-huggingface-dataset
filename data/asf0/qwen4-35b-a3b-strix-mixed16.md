# asf0/Qwen4-35B-A3B-Strix-Mixed16

## Resumen

Qwen4-35B-A3B-Strix-Mixed16 es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con capacidad multimodal image-text-to-text. Lo desarrolla el usuario asf0 y esta disenado especificamente para ejecutarse en GPUs AMD Strix Halo (gfx1151) mediante la libreria libstrix y un fork propio de vLLM (strix-vllm). No es un modelo nuevo: es un checkpoint derivado del modelo oficial de Qwen, con pesos comprimidos capa a capa.

La propuesta tecnica combina dos esquemas de cuantizacion sobre las 40 capas MoE: las 16 capas con mayor error (segun GPTQ down_rel_mse) se mantienen en int8 con transformada Hadamard H128, mientras que las 24 restantes usan W4A16-G16-H128-LUT16. Las capas de atencion y GDN permanecen en bf16, y los embeddings PLE n-gram se toman de los shards oficiales float8_e4m3fn del modelo FP8 de Qwen. El objetivo es conservar casi intacta la calidad del BF16 oficial liberando VRAM para una cache KV muy grande (35,52 GiB libres, hasta 2,40M tokens).

Es relevante porque demuestra que la cuantizacion mixta consciente del error por capa permite servir un MoE de 35B en hardware consumer AMD con perdidas de calidad minimas (+0,22% de PPL en WikiText-2 8k) y throughput de hasta 178 tok/s en decode con MTP=2. La contrapartida es una dependencia fuerte de un stack no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas de atencion/GDN en bf16 y 40 capas MoE cuantizadas |
| Parametros totales | 35B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | 3B (designacion A3B del modelo base) |
| Longitud de contexto | No disponible en la model card; el benchmark NIAH se evaluo hasta 120k tokens y la cache KV reportada soporta 2,40M tokens |
| Tipos de cuantizacion | Precision mixta: int8 + H128 (16 capas MoE), W4A16-G16-H128-LUT16 (24 capas MoE), bf16 (atencion/GDN), float8_e4m3fn (embeddings PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, mas un modulo de embeddings PLE n-gram. La cuantizacion se aplica de forma selectiva: las 16 capas MoE con mayor error relativo de reconstruccion segun GPTQ (identificadas como capas 15, 16, 20, 21, 23, 25, 27-34, 36 y 37) se calibran en int8 por canal con transformada Hadamard H128, mientras que las 24 capas restantes usan GPTQ W4A16 con grupo 16, transformada H128 y tablas de busqueda LUT16. Las capas de atencion y GDN quedan en bf16, y los embeddings PLE se importan directamente del checkpoint FP8 oficial.

No se dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica destacable de este checkpoint es el despacho mixto de expertos MoE en libstrix, que combina kernels W8A16 y W8A8 sobre AMD Strix Halo, junto con la seleccion de capas a promover basada en metricas de error por capa en lugar de un criterio uniforme.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (los benchmarks de MATH-500 se ejecutaron con thinking activado, 4096 tokens).
- Capacidad multimodal image-text-to-text (pipeline declarado).
- Generacion de codigo (HumanEval evaluado con 164 problemas).
- Matematicas y razonamiento numerico (GSM8K y MATH-500 evaluados).
- Seguimiento de instrucciones (IFEval evaluado).
- Comprension de contexto largo: NIAH con 100% de acierto hasta 120k tokens.
- Multilingue: no disponible (no se especifican idiomas).
- Tool calling y uso en agentes: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con MTP=2.

## Casos de uso

- Servicio local de un MoE de 35B en AMD Strix Halo: el checkpoint esta optimizado para gfx1151 con libstrix y strix-vllm, permitiendo ejecutar el modelo en un unico nodo consumer AMD con 35,52 GiB de cache KV libre y decodificacion de hasta 178 tok/s con MTP=2.
- Atencion al cliente de contexto largo: con 2,40M tokens de cache KV disponible (18,30x el contexto de 131k) y NIAH al 100% hasta 120k, es adecuado para conversaciones multi-turno con historiales extensos o documentos largos adjuntos.
- Generacion de codigo asistida: HumanEval al 91,5% (150/164), comparable al BF16 oficial dentro del margen estadistico, permite integrarlo en asistentes de programacion o pipelines de revision.
- Razonamiento matematico con modo thinking: MATH-500 al 68,0% y GSM8K al 98,0% con decodificacion greedy, util para tutoria o resolucion de problemas paso a paso.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite flujos de extraccion de informacion de documentos escaneados o descripcion de imagenes, aunque no se detallan benchmarks multimodales.
- Evaluacion de cuantizacion en investigacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta por capa frente al BF16 y FP8 oficiales, con metricas KLD y PPL publicadas para WikiText-2 y multi-dominio.
- Despliegue en entornos con restricciones de memoria: la combinacion W4/W8 reduce el repo a 53,8 GB frente a los pesos BF16, permitiendo servir el modelo donde el BF16 no cabe.

## Benchmarks y rendimiento

Resultados publicados en la model card (AMD Strix Halo, cache KV fp8):

| Metrica | BF16 oficial | FP8 oficial | Mixed-16 |
|---|---|---|---|
| WikiText-2 8k KLD / PPL | Ref / 3,166 | 0,01939 / +0,70% | 0,02294 / +0,22% (3,173) |
| WikiText-2 32k KLD / PPL | Ref / 3,334 | 0,01555 / +0,29% | 0,01930 / -1,00% (3,301, modo W8A8) |
| Multi-Domain 8k KLD / PPL | Ref / 1,460 | 0,01088 / -0,23% | 0,01401 / -0,22% (97,83% Top-1) |
| GSM8K (n=250, greedy) | 240/250 (96,0%) | 239/250 (95,6%) | 245/250 (98,0%, p=0,125) |
| HumanEval (n=164) | 151/164 (92,1%) | 152/164 (92,7%) | 150/164 (91,5%, p=1,000) |
| IFEval (541 prompt / 834 inst) | 78,7% / 85,5% | 80,4% / 86,6% | 78,4% / 84,8% (p=0,908) |
| MATH-500 (thinking ON, 4096 tok) | 343/500 (68,6%) | 344/500 (68,8%) | 340/500 (68,0%, p=0,690) |
| NIAH (32k / 64k / 120k x 5) | 15/15 (100%) | 15/15 (100%) | 15/15 (100%) |

Rendimiento de inferencia reportado: 78,2 / 139,9 / 178,0 tok/s en decode con MTP=2 para n=1 / 4 / 8. Cache KV libre: 35,52 GiB con GPU_UTIL=0,80 (2,40M tokens, 18,30x a 131k).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 53,8 GB y la model card reporta 35,52 GiB de cache KV libre con GPU_UTIL=0,80 en Strix Halo.
- GPU recomendadas: AMD Strix Halo (gfx1151) es el unico hardware soportado segun la model card.
- Consumer GPU: el checkpoint esta pensado para el iGPU de Strix Halo; no se indica compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: exclusivamente strix-vllm (imagen Docker ghcr.io/asf0/strix-vllm:0.3.4 o latest) con libstrix; no funciona en vLLM CUDA estandar ni en ROCm upstream.
- Variables y flags recomendados: STRIX_MOE_INT8_W8A16=1, STRIX_LM_HEAD_W8=w4rescore, MTP=2, --kv-cache-dtype=fp8, --trust-remote-code, --engram-config={"disk_offload": false, "cpu_offload": false}.
- Latencia y throughput: 78,2 / 139,9 / 178,0 tok/s en decode con MTP=2 (n=1/4/8); latencia no reportada.
- Receta de arranque: docker compose -f qwen4-35b-a3b-mixed16.yaml up -d desde libstrix/docker/recipes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Referencia | Apache 2.0 | Hugging Face oficial |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | No disponible | +0,70% PPL en WikiText-2 8k | Apache 2.0 | Hugging Face oficial |
| asf0/Qwen4-35B-A3B-Strix-W4-G16 | 35B totales / 3B activos | No disponible | 4-bit uniforme, mayor KV y mas rapido | Apache 2.0 | Hugging Face |
| asf0/Qwen4-35B-A3B-Strix-W8 | 35B totales / 3B activos | No disponible | 8-bit casi sin perdida | Apache 2.0 | Hugging Face |
| asf0/Qwen4-35B-A3B-Strix-Mixed16 | 35B totales / 3B activos | No disponible | +0,22% PPL en WikiText-2 8k | Apache 2.0 | Hugging Face |

La serie Strix del mismo autor cubre tres puntos del espacio de compromiso: W4-G16 prioriza velocidad y cache KV, W8 prioriza fidelidad, y Mixed16 busca el equilibrio entre ambos.

## Limitaciones y advertencias

- Dependencia critica de libstrix y strix-vllm: el checkpoint no funciona en vLLM CUDA estandar ni en ROCm upstream, lo que limita su portabilidad y su uso en produccion fuera de Strix Halo.
- Hardware restringido: disenado para AMD Strix Halo (gfx1151); no hay soporte declarado para NVIDIA ni otras GPUs AMD.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o tasas de alucinacion para este checkpoint.
- Sesgos: no disponibles; no se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de las dependencias (libstrix, strix-vllm) antes de desplegar en produccion.
- Repo de 53,8 GB: requiere espacio en disco considerable y una descarga completa antes de servir.
- Recuento de parametros sin verificar: los datos de tamano provienen del nombre del modelo, no de un recuento auditado.
- El checkpoint es una cuantizacion derivada, no un modelo entrenado: cualquier limitacion del modelo base Qwen4-35B-A3B se hereda, con el error adicional de la cuantizacion mixta.
- Adopcion muy baja (62 descargas, 0 likes en el momento de la consulta): comunidad limitada y poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial (origen de los embeddings PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante W4-G16: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Variante W8: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Libreria libstrix: https://github.com/asf0/libstrix
- Imagen Docker strix-vllm: ghcr.io/asf0/strix-vllm:0.3.4 (y :latest)
