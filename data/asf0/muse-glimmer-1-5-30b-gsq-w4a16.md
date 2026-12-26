# asf0/Muse-Glimmer-1.5-30B-GSQ-W4A16

## Resumen

Muse-Glimmer-1.5-30B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por asf0 el 23 de diciembre de 2026. El checkpoint resuelve un problema practico de despliegue: el formato propietario `fractional_q4` de la version oficial INT4 exige kernels personalizados, mientras que esta variante usa `compressed-tensors` (`pack-quantized`) estandar y se ejecuta directamente en vLLM upstream tanto en NVIDIA (Marlin) como en AMD ROCm y GPUs de memoria unificada.

Con 30.000 millones de parametros nominales y 52 capas densas de texto, el modelo cuantizado pesa 24 GB en disco y ocupa 20,23 GiB de VRAM solo para texto, lo que permite servirlo en una unica GPU de 24 GB. Los pesos de percepcion de imagen y video, `embed_tokens` y `lm_head` se conservan intactos en BF16. Frente al INT4 oficial de Meta, reduce la perdida de perplejidad a la mitad (de +3,84% a +1,67%), baja un 17,0% la divergencia KL y gana 6,8 puntos en GSM8K emparejado (p = 0,005).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 capas de texto) con codificador de percepcion de imagen y video |
| Parametros totales | 30B (nominal, segun el identificador del modelo) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 131.072 tokens (`--max-model-len 131072` en la receta de vLLM) |
| Tipos de cuantizacion | `pack-quantized` `compressed-tensors`: W4A16-g32 simetrico (`uint4b8`) mayoritario, W8A16-g128 (`uint8b128`) en el 15% de proyecciones (104 proyecciones lineales fusionadas); BF16 en vision, `embed_tokens` y `lm_head` |
| Idiomas soportados | No disponible (no se declaran idiomas; el calibrado incluyo wikis en frances y espanol) |
| Licencia | Apache-2.0 (heredada del modelo base, pesos de Meta Superintelligence Labs) |
| Formato de pesos | Safetensors (`compressed-tensors`, `pack-quantized`); repo de 25,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con codificador de vision y soporte de video, especializado en tareas image-text-to-text y con modo de razonamiento y tool calling propios del parser `muse_glimmer`. La cuantizacion se aplica exclusivamente a las proyecciones lineales densas de texto de las 52 capas (`qkv_proj`, `output_gate_proj`, `o_proj`, `gate_up_proj`, `down_proj`), dejando sin tocar el codificador `vision.*`, los embeddings y la cabeza de salida.

El proceso de cuantizacion consta de tres etapas. La primera es una GSQ (Gradient-Steered Quantization) por bloques con estimador straight-through y 150 pasos de calibrado (W4A16-g32, lr = 0,03) sobre 64 secuencias multitermino de 1024 tokens (WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol). La segunda es un RCO guiado por sensibilidad que promociona al 15% del presupuesto extra de bytes, es decir, 104 proyecciones lineales fusionadas, a W8A16-g128. La tercera congela las rejillas enteras y ajusta durante 160 pasos todas las escalas por grupo y los pesos de RMSNorm contra logprobs top-64 del profesor BF16, con 256 secuencias de 1024 tokens, restaurando el mejor snapshot por KL de validacion.

## Capacidades

- Generacion de texto y conversacion multiturno con ventana de 131.072 tokens.
- Comprension de imagen: pipeline `image-text-to-text`, con el codificador de vision intacto en BF16 y comprobacion end-to-end de inferencia con imagen marcada como PASS.
- Percepcion de video: los pesos de video estan presentes y habilitados (verificado en el recuento de memoria con video activado).
- Razonamiento y modo thinking mediante el parser `muse_glimmer` (`--reasoning-parser muse_glimmer`).
- Tool calling / function calling con parser dedicado (`--tool-call-parser muse_glimmer`) y soporte de eleccion automatica de herramienta.
- Razonamiento matematico: rendimiento medido en GSM8K.
- Generacion de codigo: incluida como dominio de calibracion, aunque sin benchmark especifico publicado.
- Decodificacion especulativa compatible con `dflash` y el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (hasta 7 tokens especulativos, 3,86 tokens/step de aceptacion).
- Multi-turno y prefill largo: comprobado con prefill de mas de 4.000 tokens.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: con 20,23 GiB de VRAM en texto y 25,1 GB de disco, cabe en una RTX 4090, L4, A5000 o Radeon con 24 GB, manteniendo el modelo original de 30B sin sharding ni cuantizacion adicional.
- Atencion al cliente multimodal: el modelo acepta imagenes junto al texto (p. ej. capturas de error o documentos) y sostiene conversaciones largas gracias a los 131.072 tokens de contexto, con tool calling para consultar APIs internas.
- Agentes con herramientas: el parser `muse_glimmer` de tool calling y el de razonamiento permiten construir agentes multi-paso en vLLM con eleccion automatica de herramienta, sin kernels personalizados que rompan actualizaciones de la libreria.
- Aceleracion de inferencia con decodificacion especulativa: integrado con `meta-models/Muse-Glimmer-1.5-30B-assistant` y `SPEC_TOKENS=7`, alcanza 3,86 tokens aceptados por paso, un 7,2% mas que el INT4 oficial (3,60).
- Servicio de matematicas y resolucion de problemas: GSM8K emparejado con 192/250 (76,8%), adecuado para pipelines de resolucion de problemas de palabra con verificacion por lotes.
- Despliegue en AMD Strix Halo y GPUs de memoria unificada: con la imagen `ghcr.io/asf0/strix-vllm:latest` se miden 11,83 tok/s en decodificacion y 620,9 tok/s de prefill (depth 2048); con DFlash2, 35,4 tok/s para concurrencia 1 y 102,9 tok/s para c=4.
- Analisis de video en el borde: el soporte de video habilitado junto con la compresion a 24 GB permite clasificacion y resumen de clips en un nodo con 64 GB de memoria unificada.
- Sustitucion directa del formato `fractional_q4` de Meta: cualquier despliegue vLLM upstream (NVIDIA Marlin, ROCm) puede usar ese checkpoint sin operadores personalizados, con menos perdida de perplejidad.

## Benchmarks y rendimiento

Evaluado en vLLM V1, WikiText-2 retenido con `depth=2048` y `<bos>`, GSM8K emparejado (n=250, greedy, thinking desactivado):

| Checkpoint | Disco | VRAM (vLLM estandar) | BOS-KLD @2k (menor es mejor) | p95 KLD | PPL frente a BF16 (4,001) | GSM8K emparejado (n=250) |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16 ref) | 56 GB | 52,4 GiB | 0,000 | 0,000 | 4,001 | No disponible |
| Meta Official INT4 (`fractional_q4`) | 15 GB | 14,2 GiB | 0,04568 | 0,1679 | 4,155 (+3,84%) | 175/250 (70,0%) |
| GSQ-W4A16 (este checkpoint) | 24 GB | 20,23 GiB | 0,03791 (-17,0%) | 0,1446 | 4,068 (+1,67%) | 192/250 (76,8%) |

- GSM8K emparejado: +6,8 puntos sobre el INT4 oficial, con McNemar bilateral exacto p = 0,005 (solo Meta INT4 acierta 8; solo GSQ-W4A16 acierta 25).
- Aceptacion DFlash2 con `SPEC_TOKENS=7`: 3,86 tok/step frente a 3,60 del INT4 de Meta.
- Rendimiento en AMD Strix Halo (Radeon 8060S): decodificacion 11,83 tok/s y prefill 620,9 tok/s en modo simple; 2,71x sobre BF16 (4,37 tok/s) y +88% de prefill frente a vLLM estandar (330,6); con DFlash2, 35,4 tok/s (c=1) y 102,9 tok/s (c=4).

## Requisitos de hardware

- VRAM: 20,23 GiB en vLLM estandar para texto; 30,13 GiB en el perfil de Strix Halo con vision, DFlash2 y cabezas `w4rescore` activados (GPU_UTIL=0,80), mas 59,49 GiB para cache KV int8 (5,72M tokens, 43,6x a 131k).
- GPU recomendadas: una unica GPU NVIDIA con 24 GB o mas (RTX 4090, L4, A5000, RTX A6000, A100 40/80 GB, H100); AMD ROCm; GPUs de memoria unificada como Strix Halo (Radeon 8060S).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 (20,23 GiB solo texto; el margen se reduce si se amplia el contexto, siendo necesario el cache KV int8 en Strix Halo para 131k).
- Opciones de despliegue: vLLM upstream con `compressed-tensors` estandar; imagen `ghcr.io/asf0/strix-vllm:latest` para Strix Halo; soporte de `transformers` en el repo; los tags declaran compatibilidad con endpoints.
- Latencia y throughput: en Strix Halo, 11,83 tok/s de decodificacion y 620,9 tok/s de prefill en simple; 35,4 tok/s (c=1) y 102,9 tok/s (c=4) con DFlash2. Datos de latencia en NVIDIA: no disponibles.
- Configuracion recomendada: `--max-model-len 131072`, `--enable-auto-tool-choice`, parsers `muse_glimmer`, y `temperature 1.0, top_p 0.95, top_k 64`; en Strix Halo, `TRITON_ATTN`, `kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore` y `STRIX_DRAFT_HEAD_W4=128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / VRAM | Calidad (PPL, GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GSQ-W4A16 (este checkpoint) | 30B | 131.072 | `compressed-tensors` W4A16/W8A16, 24 GB disco, 20,23 GiB texto | PPL 4,068 (+1,67%), GSM8K 76,8% (n=250) | Apache-2.0 | vLLM upstream (NVIDIA/ROCm), Strix Halo |
| Meta Official INT4 (`fractional_q4`) | 30B | No disponible | Formato propietario, 15 GB disco, 14,2 GiB texto | PPL 4,155 (+3,84%), GSM8K 70,0% (n=250) | Apache-2.0 | Requiere kernels personalizados de Meta |
| Muse-Glimmer-1.5-30B BF16 (referencia) | 30B | 131.072 | BF16, 56 GB disco, 52,4 GiB | PPL 4,001 (referencia) | Apache-2.0 | vLLM y transformers; requiere multi-GPU o 80 GB |

No se dispone de datos de otros modelos de 30B multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La comparativa de calidad se limita a perplejidad en WikiText-2 y GSM8K emparejado (n=250); no hay evaluaciones publicadas de MMLU, HumanEval, tareas de vision ni video.
- El calibrado incluyo dominios en frances y espanol, pero el autor no declara la lista de idiomas soportados; el comportamiento fuera de los dominios calibrados (ingles, codigo, matematicas, wiki FR/ES) es incierto.
- Riesgo de alucinacion inherente a un modelo de 30B cuantizado a 4 bits: la cuantizacion anade +1,67% de perplejidad y un KLD BOS de 0,03791 frente al BF16, con p95 de 0,1446 en las colas.
- Los modos de razonamiento y tool calling dependen de los parsers `muse_glimmer`; usar otros parsers o versiones antiguas de vLLM puede degradar el formateo de llamadas a herramientas.
- Con 20,23 GiB en una GPU de 24 GB queda poco margen para cache KV a contextos largos; el modo int8 del cache KV solo se documento en el perfil de Strix Halo.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero se recomienda mantener la atribucion a Meta Superintelligence Labs como autor de los pesos base.
- El checkpoint declara `region:us` y compatibilidad con endpoints, con 75 descargas y 0 likes: es una publicacion reciente (23-24 de diciembre de 2026) sin validacion comunitaria extensa.
- Los datos de rendimiento en GPU NVIDIA (Marlin) no se reportan numericamente; solo se verifican comprobaciones funcionales (texto, prefill 4k+, vision, tool calling y parser de razonamiento).

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Muse-Glimmer-1.5-30B-GSQ-W4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del stack para Strix Halo: https://github.com/asf0/libstrix
- Imagen de contenedor: ghcr.io/asf0/strix-vllm:latest
