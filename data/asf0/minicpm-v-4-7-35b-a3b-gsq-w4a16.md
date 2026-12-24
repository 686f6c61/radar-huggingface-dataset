# asf0/MiniCPM-V-4.7-35B-A3B-GSQ-W4A16

## Resumen
MiniCPM-V-4.7-35B-A3B-GSQ-W4A16 es una cuantizacion mixta del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B realizada por asf0, publicada el 23 de diciembre de 2026. La familia MiniCPM-V-4.7 de OpenBMB es un modelo vision-lenguaje de arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa y un bloque MoE de 256 expertos enrutados mas un experto compartido, acompanado de un tower de vision SigLIP. Este modelo concreto parte del checkpoint de 35B parametros totales con aproximadamente 3B activos.

La cuantizacion emplea el formato `compressed-tensors` pack-quantized (uint4b8 y uint8b128) compatible con vLLM sin kernels personalizados, con pesos textuales en W4A16 y una promocion guiada por sensibilidad del 15% superior a W8A16. El resultado ocupa 20,28 GiB de VRAM en modo solo texto frente a 37,73 GiB de la version FP8, lo que permite servirlo en una unica GPU de 24 GB manteniendo los pesos de vision y merger en BF16.

Es relevante porque reduce a la mitad el requisito de VRAM del checkpoint en FP8 con una perdida de perplejidad de solo +0,36% en WikiText-2 y un empate estadistico en GSM8K (96,4% frente a 96,8%, p = 1,000), habilitando despliegue multimodal en hardware consumer y en APUs de memoria unificada como AMD Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + Gated Attention, MoE con 256 expertos enrutados y 1 compartido, tower de vision SigLIP |
| Parametros totales | 35B (nombre del modelo; no verificado en la model card) |
| Parametros activos | A3B, aproximadamente 3B (nombre del modelo; no verificado en la model card) |
| Longitud de contexto | 262.144 tokens (segun el comando de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | W4A16-g32 mayoritario, W8A16-g128 en el 15% de proyecciones mas sensibles, BF16 sin cuantizar en vision_tower, merger, embed_tokens, lm_head, mlp.gate, shared_expert_gate e in_proj_a/in_proj_b |
| Idiomas soportados | no disponible (los datos de calibracion incluyen Wikipedia en frances y espanol) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con `compressed-tensors` pack-quantized |

## Arquitectura y entrenamiento
El modelo base emplea 40 capas que alternan Gated DeltaNet (GDN) y atencion completa con modulo de atencion Gated Attention, un bloque MoE de 256 expertos enrutados por capa mas un experto compartido, y un tower de vision SigLIP con proyector `merger`. La cuantizacion se ha realizado en tres etapas sobre esta arquitectura.

La etapa 1 aplico Gradient-Steered Quantization (GSQ) diferenciable con 150 pasos y tasa de aprendizaje 0,03 sobre 64 secuencias de 1024 tokens de dominios diversos (WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol) a todas las lineales densas de texto, incluidas las proyecciones GDN (`in_proj_qkvz`, `out_proj`), la atencion completa (`qkv_proj`, `o_proj`) y el MLP del experto compartido. Los 40 x 256 expertos enrutados se calibraron con GPTQ en orden de activacion (Act-Order GPTQ, W4A16-g32) usando Hessianas de entrada exactas por experto mediante Cholesky.

La etapa 2 promovio el 15% superior del presupuesto de bytes extra (49 proyecciones lineales densas) a W8A16-g128, alineado con los limites de modulos fusionados de vLLM. La etapa 3 ajusto escalas por grupo y pesos RMSNorm durante 160 pasos contra logprobs top-64 cacheados del profesor BF16 (256 secuencias de 1024 tokens), restaurando la instantanea con menor KL de validacion. No se modificaron el tower de vision, el merger, embeddings, lm_head ni las puertas de MoE.

## Capacidades
- Generacion de texto y razonamiento conversacional en modo pensamiento (etiquetas think) activable mediante `enable_thinking`.
- Comprension imagen-texto: entrada de imagenes procesada por el tower SigLIP y fusionada a traves del merger, con pesos mantenidos en BF16.
- Tool calling y function calling, verificado con el parser `qwen3_coder` en vLLM.
- Razonamiento multi-paso con parser de razonamiento `minicpmv`.
- Matematicas: GSM8K con 241/250 aciertos (96,4%) en modo greedy sin thinking.
- Generacion de codigo (dominio presente en la calibracion; no hay benchmark publico de codigo en la informacion disponible).
- Decodificacion especulativa compatible con el modelo borrador DSpark (`openbmb/MiniCPM-V-4.7-35B-A3B-DSpark`), con 4 tokens especulativos y 3,37-3,38 tokens por paso.
- Servicio en vLLM upstream con Marlin (NVIDIA), ROCm (AMD) y GPUs de memoria unificada.

## Casos de uso
- Atencion con imagenes en produccion sobre una sola GPU de 24 GB: el perfil en W4A16 de 20,28 GiB permite servir un modelo multimodal de 35B en RTX 4090 o A5000, habilitando clasificacion, extraccion de datos y descripcion de imagenes sin cluster.
- Analisis de documentos extensos: con 262.144 tokens de contexto verificados en el comando de despliegue y prefill largo validado (5251 tokens), permite procesar contratos, informes o expedientes completos en una sola peticion.
- Agentes con uso de herramientas: el soporte de tool calling con parser `qwen3_coder` y razonamiento `minicpmv` lo hace adecuado para pipelines de agentes que consultan APIs y ejecutan pasos intermedios.
- Asistente de razonamiento matematico: el 96,4% en GSM8K con decodificacion greedy y sin thinking lo posiciona para tutoria o resolucion de problemas de nivel escolar en entornos con restricciones de VRAM.
- Despliegue en APUs de memoria unificada: en AMD Strix Halo (Radeon 8060S) con libstrix alcanza 81,38 tok/s de decodificacion en modo plano y 141,8 tok/s con DSpark a concurrencia 1, viable para asistentes locales en portatiles.
- Servicio de alto rendimiento con decodificacion especulativa: el borrador DSpark mantiene 3,4 tokens por paso, util para reducir latencia en aplicaciones interactivas de chat multimodal.
- Evaluacion comparativa y research: al ser una cuantizacion reproducible con pipeline documentado (GSQ, RCO, KL-QAD), sirve de base para estudios de compresion de MoE y su impacto en tareas multimodales.

## Benchmarks y rendimiento

Evaluados en vLLM V1 con WikiText-2 de validacion (profundidad 2048 con BOS) y GSM8K emparejado (n = 250, greedy, thinking desactivado), frente al checkpoint FP8 del mismo modelo:

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD vs FP8 | Top-1 vs FP8 | PPL vs FP8 (3,714) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| MiniCPM-V-4.7-35B-A3B-FP8 | 36 GB | 37,73 GiB | 0,000 | 100,0% | 3,714 | 242/250 (96,8%) |
| GSQ-W4A16 | 21 GB | 20,28 GiB | 0,06484 | 90,73% (91,10% strix) | 3,728 (+0,36%) | 241/250 (96,4%) |

- GSM8K emparejado: solo 3 desacuerdos en 250 preguntas (solo FP8 = 2, solo GSQ = 1), McNemar bilateral exacto p = 1,000.
- DSpark con SPEC_TOKENS=4: 3,37 / 3,38 tok/step (aceptacion [79,2%, 64,4%, 51,4%, 42,3%] / [80,8%, 64,7%, 50,7%, 42,2%]) frente a 3,49 / 3,44 de FP8.
- Rendimiento en AMD Strix Halo (Radeon 8060S, imagen `ghcr.io/asf0/strix-vllm`), profundidad 2048: 81,38 tok/s decodificacion (+86,5% frente a stock 43,63; +31,5% frente a FP8 61,88) y 2.415 tok/s de prefill. Con DSpark, int8 KV y cabezas w4rescore: 141,8 tok/s a c=1 y 238,9 tok/s a c=4.
- Pruebas end-to-end superadas: texto, prefill largo (5251 tokens), imagen/vision, tool calling `qwen3_coder` y parser de razonamiento `minicpmv`.

## Requisitos de hardware
- VRAM para inferencia solo texto: 20,28 GiB segun la model card (frente a 37,73 GiB del FP8). El repositorio ocupa 22,2 GB en disco.
- Cabe en una GPU consumer de 24 GB: RTX 4090, A5000 o equivalentes, segun el propio autor.
- En AMD Strix Halo con `GPU_UTIL=0.80`: 23,05 GiB de pesos (incluyendo vision, DSpark y w4rescore) y 66,03 GiB de KV en int8 (4,27M tokens).
- Compatibilidad declarada con NVIDIA (Marlin) y AMD ROCm en vLLM upstream; los backends recomendados en Strix son `TRITON_ATTN`, `TRITON_ATTN` para encoder multimodal y `kv-cache-dtype=int8_per_token_head`.
- Despliegue: vLLM upstream (comando documentado con `--max-model-len 262144`, `--enable-auto-tool-choice`, parsers y configuracion generativa); no se documenta uso con llama.cpp, Ollama ni TGI.
- Throughput: en Strix Halo, 81,38 tok/s de decodificacion y 2.415 tok/s de prefill en modo plano; 141,8 tok/s a c=1 con DSpark. En NVIDIA/ROCm no se publican cifras de throughput.
- Se recomienda activar decodificacion especulativa con `openbmb/MiniCPM-V-4.7-35B-A3B-DSpark` y `num_speculative_tokens: 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-GSQ-W4A16 | 35B (A3B) | 262.144 | GSM8K 96,4%; PPL 3,728 | Apache 2.0 | Hugging Face, vLLM |
| MiniCPM-V-4.7-35B-A3B-FP8 | 35B (A3B) | 262.144 | GSM8K 96,8%; PPL 3,714 | Apache 2.0 | Hugging Face, vLLM (37,73 GiB VRAM) |
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 35B (A3B) | no disponible | Profesor BF16; sin cifras en la fuente | Apache 2.0 | Hugging Face |

Frente al FP8, la variante W4A16 reduce VRAM un 46% (20,28 frente a 37,73 GiB) y disco de 36 a 21 GB a cambio de +0,36% de perplejidad y un punto porcentual en GSM8K sin significancia estadistica. No hay datos publicados en la fuente sobre modelos comparables de otros fabricantes.

## Limitaciones y advertencias
- Riesgo de alucinacion no evaluado especificamente en la model card: solo hay metricas de KL y GSM8K frente al checkpoint FP8, no frente al BF16 original.
- La calibracion solo cubrio dominios concretos (WikiText-103, Python, GSM8K y Wikipedia en frances y espanol); el rendimiento en otros dominios o idiomas no esta verificado.
- Los idiomas soportados no se declaran; no se han publicado evaluaciones multilingues del modelo cuantizado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: es una publicacion reciente sin validacion independiente de la comunidad.
- Los recuentos de parametros del nombre del modelo no estan verificados (la fuente indica literalmente que el alcance del recuento de parametros no se ha verificado y que no se infiera tamano de pesos ni VRAM a partir de el).
- Los 40 x 256 expertos enrutados cuantizados con GPTQ en orden de activacion y las proyecciones W8A16 pueden mostrar degradacion en tareas no cubiertas por GSM8K y perplejidad; Top-1 frente a FP8 es 90,73%, no 100%.
- Requiere vLLM reciente con soporte de `compressed-tensors` pack-quantized; no hay confirmacion de funcionamiento en llama.cpp, Ollama o TGI.
- En GPUs de memoria unificada, el autor recomienda un fork especifico de vLLM (`ghcr.io/asf0/strix-vllm`) y variables STRIX_*; sin esas optimizaciones el rendimiento cae a 43,63 tok/s frente a 81,38.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM-V-4.7-35B-A3B y de los modelos borrador DSpark.
- El contexto maximo declarado de 262.144 tokens consume 66,03 GiB de KV int8 en Strix Halo bajo el perfil medido, por lo que el contexto efectivo dependera del hardware disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asf0/MiniCPM-V-4.7-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Modelo borrador DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen Docker para Strix Halo: ghcr.io/asf0/strix-vllm:latest
