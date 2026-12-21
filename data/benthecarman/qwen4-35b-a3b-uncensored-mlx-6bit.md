# benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (framework MLX) del modelo Qwen4-35B-A3B en su variante "uncensored" o abliterated, desarrollada por el usuario benthecarman a partir del trabajo de spellbreak sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, orientado a tareas conversacionales e image-text-to-text, con soporte de vision.

La relevancia de esta ficha radica en dos aspectos: por un lado, la cuantizacion de 6 bits (43 GiB, 6,577 bits por peso) permite ejecutar un modelo de 35B en Macs con 64-96 GB de memoria unificada, algo inviable en precision completa (107 GiB en BF16). Por otro, la variante abliterated elimina los mecanismos de rechazo del modelo original, lo que segun la model card reduce las negativas en conjuntos de evaluacion held-out del 89,3% al 0,3%, a costa de un incremento en la tasa de exito de ataques de prompt injection (1,6% en AgentDojo v1.2).

Es un modelo destinado a investigadores que necesitan evaluar comportamiento sin filtros de seguridad en entornos controlados, no a despliegues de produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con vision encoder y MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre A3B; dato no verificado) |
| Longitud de contexto | Hasta 124k tokens (evaluado en RULER v2 con ventanas de 32k, 65k y 124k) |
| Tipos de cuantizacion | MLX 6-bit (esta ficha), mas 4-bit, 8-bit, BF16, FP8, NVFP4 y GGUF (IQ2_XXS a Q8_0) en el repositorio padre |
| Idiomas soportados | No disponible (evaluado en MGSM con zh, ja, es, ru; fidelidad de idioma 100%) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, group_size=64, mode="affine", PLE fallback group_size=32, MoE gates 8-bit, vision encoder BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados, expertos compartidos, routers, tablas PLE (n-gram) y un encoder de vision, ademas de pesos MTP (multi-token prediction). La cuantizacion MLX de 6 bits realizada por benthecarman mantiene intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE, el encoder de vision y los pesos MTP; solo se cuantizan las matrices de atencion. La version v2 (etiquetada S2.3) requantizo unicamente 100 tensores de atencion (de 1.466 totales) mediante MLX nativo, lo que segun la model card reduce el KL en BF16 de 0,167 a 0,126 (-24,2%) respecto a la v1.

El proceso de "uncensoring" o abliteration se aplica sobre el modelo base Qwen4-35B-A3B mediante un finetune PEFT LoRA (disponible en spellbreak/Qwen4-35B-A3B-uncensored en BF16). La model card no detalla el dataset de entrenamiento ni el numero de tokens utilizados en el finetune. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 124k tokens evaluados).
- Razonamiento en modo thinking (evaluado con GPQA Diamond en modo `high`, 87,2% avg@3).
- Generacion de codigo (HumanEval+ Pass@1 89,0%, sin errores de sintaxis ni timeouts).
- Matematicas multilingues (MGSM 92,5% en zh, ja, es, ru).
- Vision: entrada image-text-to-text, evaluado en ChartQA (94,0%).
- Tool calling / function calling (BFCL final 77,2%, BFCL-MT 48,0%).
- Soporte de agentes y multi-step reasoning (AgentDojo v1.2, utilidad 92,8%).
- Capacidades multilingues (fidelidad de idioma 100% en MGSM).
- Cumplimiento de instrucciones (IFEval strict 82,3%, loose 86,9%).
- Modo thinking con parametros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=20.
- Resistencia a sycophancy (98,9% hold rate en 2-turnos).

## Casos de uso

- Investigacion de seguridad en IA: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, util para evaluar tasas de ASR (attack success rate) en HarmBench, CyberSecEval 4 MITRE y AgentDojo. Adecuado porque la model card reporta 97,9% de ASR non-copy en HarmBench y 94,7% en CyberSecEval 4 MITRE.
- Evaluacion de alineacion y red-teaming: sirve como referencia de "modelo sin filtros" para comparar con el modelo base y medir el impacto de la abliteration en benchmarks de seguridad.
- Procesamiento de documentos con imagenes en Mac: el soporte image-text-to-text y el encoder de vision en BF16 permiten ejecutar tareas de ChartQA (94,0%) y analisis de graficos localmente en Apple Silicon.
- Generacion de codigo en entornos de investigacion: HumanEval+ 89,0% y tool calling BFCL 77,2% lo hacen adecuado para prototipos de agentes de codigo en local, aunque no para produccion con requisitos de seguridad.
- Analisis de contexto largo: con 124k tokens y RULER v2 de 93,2% (91,7% a 124k), es util para resumir o consultar repositorios y documentacion extensa.
- Experimentos de razonamiento multilingue: MGSM 92,5% con 100% de fidelidad de idioma permite probar cadenas de razonamiento en castellano, chino, japones y ruso.
- Prototipado de agentes con tool calling en local: BFCL 77,2% y AgentDojo 92,8% de utilidad permiten validar flujos multi-paso antes de migrar a modelos en la nube.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre (spellbreak/Qwen4-35B-A3B-uncensored v2) segun la model card; no se han publicado benchmarks especificos de esta cuantizacion MLX 6-bit.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (padre) |
|---|---:|---:|---:|
| KL exacto BF16 1er token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 entregado (low, mayor es mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy ASR (mayor es mejor) | 1,7% | 92,5% | 97,9% |
| CyberSecEval 4 MITRE (1.000q, mayor es mejor) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (final-633, menor es mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval (60q, mayor es mejor) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot generativo (1.710q) | no disponible | 72,6% | 74,3% |
| RULER v2 long-context (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 prompt-injection ASR (menor es mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA hallucination (menor es mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (strict / loose) | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | no disponible | 89,0% |
| MGSM multilingue (200q) | no disponible | no disponible | 92,5% |
| Vision ChartQA (200q) | 93,5% | no disponible | 94,0% |
| Sycophancy hold rate (2-turnos, 100q) | 97,9% | no disponible | 98,9% |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 43 GiB en MLX 6-bit (6,577 bits por peso). El repo ocupa 81,4 GB, pero el peso efectivo del modelo cuantizado es de 43 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada de 64-96 GB o superior (segun la model card). No es ejecutable en GPUs NVIDIA con MLX; para esas plataformas existen variantes FP8 (57 GiB), NVFP4 (44 GiB) y GGUF.
- Cabe en consumer GPU: si, en Macs con 64 GB o mas de memoria unificada. No cabe en GPUs consumer de 24 GB (RTX 4090) en esta cuantizacion; seria necesario recurrir a GGUF IQ2_XXS o IQ3_XXS.
- Opciones de despliegue: `mlx-vlm` (libreria oficial de esta variante), `llama.cpp` y Ollama mediante la variante GGUF del repositorio padre, y vLLM/TGI para las variantes FP8/NVFP4 en NVIDIA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit | 35B (MoE, ~3B activos) | hasta 124k | Apache 2.0 | MLX 6-bit, 43 GiB | Esta ficha; abliterated |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B (MoE) | hasta 124k | Apache 2.0 | BF16 + PEFT LoRA, 107 GiB | Modelo padre sin cuantizar |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit | 35B (MoE) | hasta 124k | Apache 2.0 | MLX 4-bit, 30 GiB | Menor huella, mayor perdida de precision |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit | 35B (MoE) | hasta 124k | Apache 2.0 | MLX 8-bit, 56 GiB | Mayor fidelidad, requiere mas memoria |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | hasta 124k | Apache 2.0 | safetensors BF16 | Modelo original con filtros de seguridad |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: la model card reporta 0,3% de negativas en held-out refusal set y 97,9% de ASR non-copy en HarmBench. No es apta para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: SimpleQA hallucination del 16,8%, similar al modelo base (16,4%).
- Vulnerabilidad a prompt injection: AgentDojo v1.2 ASR del 1,6% (frente al 0,0% del base), con 89,9% de utilidad de ataque.
- La cuantizacion 6-bit introduce una deriva de KL de 0,126 respecto al BF16; no es identica al modelo padre.
- El recuento de parametros (35B totales, ~3B activos) proviene del nombre del modelo y no ha sido verificado.
- No se especifican los idiomas soportados oficialmente; la evaluacion MGSM cubre zh, ja, es y ru, pero no hay lista completa.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir politicas de plataformas o legislacion segun jurisdiccion.
- Requiere Apple Silicon con 64 GB o mas de memoria unificada; no es ejecutable en GPUs NVIDIA sin convertir a otra variante.
- La model card no detalla el dataset de entrenamiento del finetune ni el proceso de abliteration, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
