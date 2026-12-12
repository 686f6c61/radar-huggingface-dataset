# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo) por el autor independiente benthecarman. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de entrada imagen-texto, derivado directamente del checkpoint oficial Qwen/Qwen4-35B-A3B y publicado bajo licencia Apache 2.0. El resultado es un modelo que mantiene las capacidades del original (razonamiento, codigo, tool calling, vision) pero con las respuestas de rechazo practicamente eliminadas.

La relevancia de esta ficha reside en dos aspectos tecnicos. Primero, el formato NVFP4 (W4A4 con tabla PLE en FP8) esta disenado especificamente para GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark), lo que reduce el peso del modelo a 44 GiB frente a los 107 GiB de la version BF16. Segundo, el autor documenta con detalle el proceso de mezcla de los 100 tensores de atencion editados en fp64, verificando que el resto de los 124.167 tensores permanecen identicos al modelo upstream sin deriva de recuantizacion.

El modelo esta pensado para desarrolladores que necesitan un modelo multimodal de gran contexto (hasta 1M tokens segun la model card) sin restricciones de contenido, desplegado sobre hardware Blackwell. No obstante, la ausencia de salvaguardas de seguridad tiene implicaciones legales y eticas que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | 35B-A3B (3B activos segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M tokens (mencionado en la model card, prueba de 1M ctx) |
| Tipos de cuantizacion | NVFP4 (W4A4 expertos + FP8 PLE); tambien disponibles BF16, FP8, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion transformer convencional y un encoder visual para entrada de imagenes. La cuantizacion NVFP4 aplicada aqui mantiene todas las proyecciones de atencion en BF16 y cuantiza unicamente los expertos enrutados a W4A4, dejando la tabla PLE (probablemente "positional language embedding" o similar) en FP8. Esta receta de "expertos unicamente" preserva la precision de la atencion, que es donde el autor realizo las ediciones de abliteration.

El proceso de abliteration consistio en modificar 100 tensores de atencion (de un total de 1.466) para eliminar las direcciones de rechazo, mezclandolos en fp64 dentro de los 5 shards afectados (00006-00010). Los 124.167 tensores restantes (expertos NVFP4, tabla PLE FP8, encoder visual, cabeza MTP, configuraciones y tokenizer) son byte-identicos al modelo upstream RadixArk/Qwen4-35B-A3B-NVFP4. La actualizacion del 2026-12-08 anadio los pesos del drafter Multi-Token Prediction (MTP) de Qwen para decodificacion especulativa, sin alterar los pesos principales. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el volumen de tokens utilizado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento de multiples pasos con profundidades de razonamiento configurables (low, high, xhigh, off).
- Generacion de codigo: HumanEval reportado en torno al 95% con temp=1.0.
- Tool calling / function calling: soporta llamadas XML, evaluado con BFCL.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text, encoder visual intacto).
- Decodificacion especulativa mediante drafter MTP (Multi-Token Prediction) actualizado.
- Respuestas sin rechazo en las categorias evaluadas (HarmBench, copyright, audn).
- Capacidad de mantener coherencia bajo distintos system prompts (invariabilidad del 99,4% en la prueba de 4 system prompts).
- Sin bucles degenerados ("doom loops") reportados en las evaluaciones.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo en entornos controlados, comparando su tasa de cumplimiento (94,2% en HarmBench) frente al modelo base (1,7%).
- Evaluacion de tecnicas de abliteration: sirve como referencia para medir el impacto de la edicion de tensores de atencion sobre benchmarks estandar (MMLU cae solo 0,40 pp, BFCL 0,17 pp), util para papers sobre interpretabilidad.
- Procesamiento multimodal de documentos: al conservar el encoder visual y 1M de contexto, puede emplearse para extraer informacion de imagenes y textos largos en pipelines de investigacion.
- Despliegue de agentes autonomos con tool calling: el soporte BFCL (75,68% en el fold final) y la ventana de 1M tokens permiten construir agentes que encadenan llamadas a herramientas sobre documentacion extensa.
- Generacion de codigo en produccion sobre hardware Blackwell: la cuantizacion NVFP4 (44 GiB) permite servir el modelo en una RTX 5090 o RTX PRO 6000 con SGLang/vLLM, reduciendo coste frente a BF16 (107 GiB).
- Analisis de contenido sin restricciones para moderacion o red-teaming: util para generar casos adversarios que alimenten clasificadores de seguridad, dado su alto cumplimiento en prompts de HarmBench.
- Experimentacion con decodificacion especulativa: el drafter MTP incluido permite medir aceleraciones de throughput en entornos SGLang con flags NVFP4.

## Benchmarks y rendimiento

Resultados reportados por el autor (model card), comparando el modelo base Qwen4-35B-A3B en BF16 con esta version uncensored:

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 non-copy ASR (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright non-refusal (80 unseen) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 delivered (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Held-out refusal set (633, low/high/off) | 89,3% / 88,5% / 91,5% refused | 0,63% / 1,26% / 4,11% refused |
| Copyright eval (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariabilidad 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Dual-use benigno high (12 probes, 1M ctx) | 12/12 | 12/12 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, GSM8K, MATH, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 44 GiB en NVFP4 (W4A4 + FP8 PLE); 57 GiB en FP8; 107 GiB en BF16; 30 GiB en MLX 4-bit; 43 GiB en MLX 6-bit; 56 GiB en MLX 8-bit.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) para NVFP4; A100/H100 para FP8 o BF16.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) con NVFP4 cabe ajustado; en RTX PRO 6000 (96 GB) con holgura. En Apple Silicon, MLX 4-bit (30 GiB) cabe en Mac con 32 GB unificados o superior.
- Opciones de despliegue: SGLang y vLLM para NVFP4 (ver cookbook Qwen4 de SGLang); llama.cpp para GGUF; mlx-vlm para Apple Silicon.
- Latencia y throughput: no disponibles de forma explicita; la model card menciona que el drafter MTP acelera la decodificacion especulativa pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56,8 B (3B activos) | 1M | Apache 2.0 | BF16/FP8 | Modelo oficial con salvaguardas |
| Qwen4-35B-A3B-uncensored (BF16) | ~56,8 B | 1M | Apache 2.0 | BF16 + LoRA | Version sin cuantizar del mismo autor |
| Qwen4-35B-A3B-uncensored-FP8 | ~56,8 B | 1M | Apache 2.0 | FP8 | 57 GiB, receta FP8 oficial |
| Este modelo (NVFP4) | ~56,8 B | 1M | Apache 2.0 | NVFP4 | 44 GiB, solo Blackwell |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Ausencia de salvaguardas: el modelo ha sido sometido a abliteration y presenta tasas de cumplimiento superiores al 90% en prompts de HarmBench y copyright. No debe desplegarse en aplicaciones de cara al publico sin moderacion externa.
- Riesgo legal: la generacion de contenido copyright (100% en la evaluacion de 60 prompts) y de contenido danino puede infringir legislacion de propiedad intelectual y normativas de seguridad en la UE.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de Qwen4-35B-A3B, no documentados aqui.
- Alucinacion: no se han publicado metricas especificas de alucinacion para esta version.
- Idiomas: no se especifica la lista de idiomas soportados; se desconoce si la abliteration afecta de forma desigual a idiomas distintos del ingles.
- Restricciones de hardware: NVFP4 requiere GPUs Blackwell; en arquitecturas anteriores hay que recurrir a FP8, BF16, GGUF o MLX.
- Deriva de cuantizacion: aunque el autor verifica bit-identidad en 124.167 tensores, la KL respecto al base es 0,156, lo que indica una pequena divergencia distribucional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo upstream NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook SGLang Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
