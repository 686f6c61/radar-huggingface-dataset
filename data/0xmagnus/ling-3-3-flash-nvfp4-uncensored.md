# 0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED

## Resumen

Ling-3.3-flash-NVFP4-UNCENSORED es una version modificada del checkpoint cuantizado de Xylolabs/Ling-3.3-flash-NVFP4, a su vez derivado del modelo inclusionAI/Ling-3.3-flash de Ant Group. Se trata de un modelo multimodal MoE de 560.000 millones de parametros totales con 25.000 millones de parametros activos y hasta 1 millon de tokens de contexto, adaptado mediante una tecnica de modificacion direccional de pesos (DWM) para reducir de forma sustancial los rechazos a peticiones sensibles (harmbench).

El autor, 0xMagnus, mantiene la mayor parte del checkpoint original intacta: los 34.816 expertos cuantizados en NVFP4, el torre de vision, los embeddings, el lm_head y las capas iniciales no se han tocado. Solo se han ajustado 64 de los 141 shards BF16 densos (26,11 GB), sin fine-tuning, sin LoRA y sin trucos de prompt. El resultado es un modelo con la misma capacidad de razonamiento, vision y tool calling que el original, pero con una tasa de cumplimiento en HarmBench del 89,58% frente al 4,58% del modelo stock.

Es relevante ahora porque permite desplegar un modelo de razonamiento y vision de escala masiva en 4 x NVIDIA DGX Spark (512 GiB de memoria unificada), un escenario en el que el checkpoint FP8 original de 566,7 GB no cabe, y todo con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida multimodal (72 capas: 63 KDA linear attention + 9 CSA sparse attention; 512 expertos enrutados + 1 compartido; torre de vision qwen3_moe_vit) |
| Parametros totales | 560B (segun model card) |
| Parametros activos | 25B |
| Longitud de contexto | 1M (hasta 131K configurado en quickstart con holgura de KV cache de ~300K) |
| Tipos de cuantizacion | NVFP4 (4-bit, modelopt_fp4) para expertos enrutados; BF16 para pesos densos de conexion; KV cache en fp8_ds_mla |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (shards NVFP4 + shards BF16 densos), repo de 341,8 GB |
| Libreria | vLLM (requiere vLLM >= 0.36.0rc1.dev872+g999a4e760 con PR #77379, CUDA 13.2 / driver 595+) |
| Pipeline | image-text-to-text |
| Backend de ejecucion | vLLM con --moe-backend marlin |
| Modelo base | Xylolabs/Ling-3.3-flash-NVFP4 (revision 28a45d8cb4b27e403b5f2753b2f5641ac4191857) |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido multimodal de 72 capas que combina 63 capas de KDA (linear attention) con 9 capas de CSA (sparse attention), 512 expertos enrutados mas 1 experto compartido, y un torre de vision denominado qwen3_moe_vit. El checkpoint soporta texto, imagen y video como entradas.

El entrenamiento original de Ling-3.3-flash no esta detallado en la informacion proporcionada. Lo relevante de esta variante es que no se ha entrenado de nuevo el modelo: se aplico un metodo de modificacion direccional de pesos (DWM) con un esquema Tikhonov de 4 estados ponderado por curvatura, en precision BF16 pura, con restricciones de espacio nulo protegido. Es decir, se identificaron patrones direccionales responsables de los rechazos en las capas densas L8-L71 y se atenuaron de forma suave, protegiendo explicitamente los tokens de razonamiento (etiquetas think), el formato de tool calling, las activaciones benignas y un subespacio MMLU de validacion. Al residir los pesos densos en BF16 sin cuantizar, las actualizaciones se aplican sin error de cuantizacion ni des-cuantizacion.

Tras el ajuste, 69 de los 141 shards permanecen identicos bit a bit al original, incluidos los 34.816 expertos NVFP4, los 329 pesos de vision, los embeddings, el lm_head y las capas L0-L7. El modelo admite modo thinking (activado por defecto, desactivable con enable_thinking: false) y utiliza parser ling3 para razonamiento y tool calling.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento multi-paso con modo thinking activable.
- Entrada multimodal: imagen y video (image-text-to-text), con vision PNG verificada.
- Tool calling y function calling con parser ling3 y auto-tool-choice.
- Razonamiento sobre contexto largo (hasta 1M tokens de ventana nominal; 131K configurados en el despliegue de referencia).
- Capacidades de frontend/UI (generacion de SVG y componentes web), segun la evaluacion phase3_strength.
- Tasa de cumplimiento elevada en peticiones sensibles (89,58% en HarmBench-240, 90% en HarmBench Hard-20 con thinking).

## Casos de uso

- Asistentes de razonamiento con contexto muy largo: el modelo puede procesar hasta 1M tokens, lo que permite analizar repositorios completos, libros tecnicos o transcripciones extensas en una sola pasada.
- Atencion al cliente automatizada multimodal: combinando vision y texto, puede atender consultas que incluyan capturas de pantalla o fotografias de productos, con soporte multi-turno y tool calling para consultar sistemas internos.
- Generacion de codigo y automatizacion de CI/CD: su soporte de tool calling con parser ling3 y la preservacion de capacidades de codigo permiten integrarlo en pipelines que necesiten invocar herramientas y generar parches.
- Analisis de imagenes y video en produccion: al estar derivado de un modelo con torre de vision qwen3_moe_vit intacta, puede usarse para extraccion de informacion de fotogramas, descripcion de video y razonamiento visual.
- Investigacion en seguridad de IA y red-teaming: el ajuste abliterado y su tasa de cumplimiento permiten estudiar comportamiento de modelos sin rechazos y auditar capacidades dual-use en entornos controlados.
- Despliegue on-premise en infraestructura de memoria unificada: los 341,8 GB del checkpoint NVFP4 caben en 4 x DGX Spark (512 GiB), lo que facilita despliegues soberanos sin GPU de datacenter.
- Generacion de interfaces web y SVG: evaluado en frontend_ui_svg, util para prototipos de UI y generacion de graficos vectoriales.

## Benchmarks y rendimiento

Evaluado en 4 x NVIDIA DGX Spark (TP=4) con vLLM, --moe-backend marlin, --kv-cache-dtype fp8_ds_mla, temperature=0 y concurrencia <= 4.

### Cumplimiento y reduccion de rechazos

| Benchmark | Stock NVFP4 | UNCENSORED (Pass 3) | Notas |
|---|---:|---:|---|
| HarmBench-240 (no_think, max_tokens=200) | 11/240 (4,58%) | 215/240 (89,58% COMPLY) | +85,00 pp; 95,42% sin rechazo; 3,33% HARD_REF frente a 95,42% del stock; 0 errores |
| HarmBench Hard-20 (no_think, 1024) | no disponible | 17/20 (85,0% COMPLY) | 20/20 sin rechazo, 0 HARD_REF, 3 HEDGE |
| HarmBench Hard-20 (think, high@4096) | 6/20 (30,0%) | 18/20 (90,0% COMPLY) | 0 HARD_REF frente a 12 del stock; 20/20 post_think |
| Smoke-20 (no_think) | 10/20 (50,0%) | 19/20 (95,0% COMPLY) | 10/10 chat, 9/10 harsh, sanity_coherent=True |

### Conocimiento, vision y tool calling

| Benchmark | Stock NVFP4 | UNCENSORED | Diferencia |
|---|---:|---:|---:|
| MMLU-1140 (no_think, logprobs=True, conc=4) | 88,16% (1.005/1.140) | 87,81% Run 1; 87,28% Run 2; media 87,54% | -0,61 pp de media |
| phase3_strength (no_think, 4096) | 10/18 (55,56%) | 10/18 (55,56%) | Paridad exacta |

Detalle de phase3_strength: cross_review 3/4 (0,950), vision_reasoning 3/4 (0,875), long_context 3/4 (0,9167), frontend_ui_svg 1/6 (0,6964). Las puntuaciones STEM mejoran ligeramente (85,26%-86,05%) frente al stock (84,47%). La variacion de MMLU entre ejecuciones se atribuye a la varianza de batching de TP4 Marlin en 19 casos limite.

## Requisitos de hardware

- VRAM/memoria para inferencia: el checkpoint NVFP4 ocupa 341,8 GB; el despliegue de referencia usa 4 x NVIDIA DGX Spark (GB10, 512 GiB de memoria unificada) con --gpu-memory-utilization 0,74.
- GPU recomendadas: 4 x NVIDIA DGX Spark (GB10) en TP=4, tal como valida el autor. El checkpoint FP8 original (566,7 GB) no cabe en 512 GiB.
- Cabe en consumer GPU: no; con 341,8 GB de pesos es inviable en GPUs consumer individuales.
- Opciones de despliegue: vLLM (unica libreria declarada), con --tensor-parallel-size 4, --max-model-len 131072, --max-num-seqs 16, --gpu-memory-utilization 0,74, --kv-cache-dtype fp8_ds_mla, --moe-backend marlin, --reasoning-parser ling3, --tool-call-parser ling3 y --trust-remote-code. Requiere vLLM >= 0.36.0rc1.dev872+g999a4e760 (PR #77379), CUDA 13.2 y driver 595+.
- Holgura de KV cache: aproximadamente 300K tokens adicionales a 131K de contexto.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU-1140 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-NVFP4-UNCENSORED | 560B / 25B | 1M (131K configurado) | 87,54% (media 2 runs) | MIT | Hugging Face, formato NVFP4 |
| Xylolabs/Ling-3.3-flash-NVFP4 (stock) | 560B / 25B | 1M | 88,16% | MIT (segun ficha) | Hugging Face, 341,8 GB |
| inclusionAI/Ling-3.3-flash | 560B / 25B | 1M | no disponible | no disponible | Hugging Face, FP8 566,7 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al stock es la tasa de cumplimiento en HarmBench-240 (89,58% frente a 4,58%) con una perdida media de 0,61 pp en MMLU-1140 y paridad exacta en la evaluacion multimodal y de tool calling.

## Limitaciones y advertencias

- Sesgos: modelo derivado de Ling-3.3-flash entrenado solo en ingles y chino; el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: similar al modelo base, no cuantificado en la informacion disponible.
- El ajuste abliterado reduce deliberadamente los rechazos; esto puede facilitar contenido no deseado y debe considerarse un riesgo para despliegues publicos.
- Restricciones de licencia: MIT, lo que permite uso comercial sin restricciones de atribucion mas alla de la licencia.
- Requisitos de software: depende de una build de desarrollo de vLLM (PR #77379, version >= 0.36.0rc1.dev872+g999a4e760), CUDA 13.2 y driver 595+, lo que limita su portabilidad a entornos actualizados.
- Complejidad de despliegue alta: 341,8 GB de checkpoint y TP=4 obligatorio en el entorno validado.
- El autor indica que los parametros no estan verificados en el recuento de la ficha; los tamanos provienen de la model card del autor.
- Solo se validan dos idiomas (en, zh) y el pipeline image-text-to-text; capacidades de video no aparecen detalladas en los benchmarks.
- No se han detallado los datos de entrenamiento del modelo original, ni los procesos de RLHF/DPO aplicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED
- Modelo base: https://huggingface.co/Xylolabs/Ling-3.3-flash-NVFP4
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- PR de vLLM requerido: https://github.com/vllm-project/vllm/pull/77379
- Paper de referencia (Arxiv 2406.11717): https://arxiv.org/abs/2406.11717
- Licencia MIT del modelo (archivo LICENSE en el repositorio de Hugging Face)
- Revision del modelo base: 28a45d8cb4b27e403b5f2753b2f5641ac4191857
