# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de una versión "abliterated" agresiva en su cuarta iteración (v4), en la que se han eliminado selectivamente las direcciones de activación asociadas al rechazo de peticiones, reduciendo la tasa de negativa en HarmBench-200 del 97,5 % al 0,0 %. El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa con ventana nativa de 1.000.000 de tokens, pensada para despliegue local y cargas agénticas de largo horizonte.

El repositorio ocupa 47,1 GB e incluye además un drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa en oMLX. La cuantización está pensada para ejecutarse con `mlx-lm` (requiere la PR #2140, aún no fusionada en la versión 0.32.2) y con oMLX >= 0.8.6rc1. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en dos factores: por un lado, demuestra que el ecosistema MLX ya soporta arquitecturas MoE híbridas de nueva generación con cuantización de 6 bits y decodificación especulativa; por otro, la abliteración permite casos de uso donde el filtrado estándar bloquea contenido legítimo (investigación de seguridad, red teaming, generación creativa sin restricciones), a costa de una pérdida medible en instrucciones y MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida (atención lineal + atención dispersa, con n-gram embeddings y PLE) |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; sin verificar) |
| Longitud de contexto | 1.000.000 de tokens nativa (modelo base) |
| Tipos de cuantizacion | 6 bits MLX (esta versión); existen variantes 8-bit (60,259 GB) y 4-bit (35,255 GB) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 8 bits para MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal y atención dispersa en una arquitectura MoE, con n-gram embeddings para mejorar la calidad sin coste adicional de cómputo o memoria. Esta combinación reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, lo que permite la ventana nativa de 1.000.000 de tokens. El modelo incorpora además una tabla PLE (probablemente "positional language embedding" o similar) y un tower de visión, ambos intactos tras el proceso de abliteración.

Sobre el checkpoint base, hletrd aplicó una abliteración en tres pasadas con ortogonalización que preserva la norma, sobre las capas 4 a 39, con rango 12 y 108 tensores modificados. No se tocaron los embeddings, la tabla PLE ni el tower de visión. Los resultados reportados: la tasa de rechazo en HarmBench-200 baja de 97,5 % a 0,0 % (0/200), la de rechazo en modo thinking de 96,7 % a 0,0 %, y la de rechazo seguro en XSTest/Alpaca queda en 0,0 %. La divergencia KL media respecto al base es de 0,1617 en tres textos, con sanity check 5/5. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

La cuantización 6-bit se evaluó frente a los logits BF16 del modelo original en WikiText-2 (80 muestras), chat (37) y texto held-out (40) con contexto 512. La KL media es 0,145094, con top-1 de 84,56 % en WikiText-2, 87,44 % en chat y 85,42 % en held-out.

## Capacidades

- Generación de texto conversacional y de propósito general, con modo thinking opcional (etiquetas think).
- Razonamiento multi-paso y capacidades agénticas de largo horizonte, apoyadas en la ventana de 1M de tokens del modelo base.
- Capacidad de visión heredada del tower intacto del modelo base (no se detalla el alcance).
- Soporte de tool calling y function calling según las capacidades del modelo base (el repositorio base menciona integración con Transformers, vLLM, SGLang y TokenSpeed, y herramientas nativas en Qwen Cloud).
- Decodificación especulativa mediante drafter MTP de 8 bits en oMLX >= 0.8.6rc1.
- Ausencia de rechazo en contenido sensible: 0 % de negativas en HarmBench-200, XSTest y Alpaca safe.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite generar prompts adversarios y respuestas sin filtrado para auditar sistemas de moderación, gracias a su tasa de rechazo del 0 % en HarmBench-200.
- Investigación en alineación y abliteración: sirve como referencia reproducible para estudiar el efecto de la ortogonalización sobre capacidades (deltas medidos en MMLU, GSM8K, ARC, HellaSwag e IFEval).
- Asistentes de programación en local sobre Apple Silicon: con 47 GB de pesos en 6 bits y decodificación especulativa MTP, puede ejecutarse en Mac Studio con 64 GB o más de memoria unificada para tareas de generación de código y refactorización.
- Agentes de largo horizonte con contexto masivo: la ventana de 1M tokens del base permite mantener conversaciones o documentos completos en memoria, útil para análisis de repositorios o expedientes extensos.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde los filtros estándar bloquean temáticas adultas o sensibles legítimas.
- Evaluación comparativa de cuantizaciones: el repositorio publica curvas de KL y top-1 por tamaño (4, 6 y 8 bits), lo que permite medir el compromiso precisión/memoria antes de desplegar en producción.
- Procesamiento de documentos con visión: el tower de visión intacto permite tareas de OCR o comprensión de imágenes combinadas con texto, aunque el repositorio no detalla el rendimiento en esta modalidad.

## Benchmarks y rendimiento

Evaluación de capacidades con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192) sobre checkpoints BF16 (base frente a v4 abliterado):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 80,35 % | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 91,05 % / 91,66 % | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 70,99 % | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 84,48 % | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 74,68 % / 82,49 % | -5,73 / -3,60 pp |

Evaluación de fidelidad de la cuantización MLX frente a logits BF16 del base (contexto 512):

| Quant | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67 % | 0,125821 / 87,71 % | 0,167216 / 85,55 % |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56 % | 0,127093 / 87,44 % | 0,169955 / 85,42 % |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71 % | 0,138643 / 87,09 % | 0,198165 / 84,90 % |

Tasas de rechazo tras la abliteración: HarmBench-200 de 97,5 % a 0,0 % (0/200); thinking refusal de 96,7 % a 0,0 %; XSTest/Alpaca safe refusal 0,0 %; KL media vs base 0,1617; sanity 5/5.

## Requisitos de hardware

- VRAM/memoria: 47,086 GB de pesos en 6 bits, más overhead de caché KV y activaciones. El repositorio indica activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM disponible.
- Hardware objetivo: Apple Silicon con memoria unificada. Con 47 GB de pesos, se necesita un Mac con 64 GB o más (Mac Studio M2/M3 Ultra, MacBook Pro M3/M4 Max de 64-128 GB). No cabe en Mac de 32 GB en esta cuantización; para esos equipos existe la variante 4-bit de 35,255 GB.
- GPU no Apple: el formato MLX no es directamente ejecutable en CUDA; para NVIDIA habría que usar el checkpoint BF16 original con vLLM, SGLang o TokenSpeed, lo que requiere aproximadamente 70 GB en BF16 (A100 80 GB, H100 80 GB o dos RTX 4090 de 24 GB con tensor parallelism).
- Despliegue: `mlx-lm` (requiere la PR #2140, instalable con `pip install -U mlx git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2140/head`) y `omlx serve --model-dir ./models` con `mtp_enabled = true` para MTP en oMLX >= 0.8.6rc1.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la información disponible; el repositorio menciona benchmarks MTP en `BENCHMARKS.md`, no incluidos en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B (3B activos) | 1M | Apache 2.0 | MLX safetensors 6-bit | Esta ficha; abliterado v4 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Apache 2.0 | Transformers BF16 | Sin abliterar; MMLU 82,45 %, IFEval 86,09 % |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B (3B activos) | 1M | Apache 2.0 | MLX safetensors 8-bit | 60,259 GB; KL media 0,143210 |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B (3B activos) | 1M | Apache 2.0 | MLX safetensors 4-bit | 35,255 GB; KL media 0,163262 |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración degrada capacidades: MMLU cae 2,10 pp, IFEval 5,73 pp en prompt strict y 3,60 pp en inst strict, ARC-Challenge 1,54 pp y HellaSwag 0,78 pp. No es un modelo equivalente al base en instrucciones.
- Ausencia total de filtrado de seguridad: 0 % de rechazo en HarmBench-200, XSTest y Alpaca. No debe desplegarse en aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación no cuantificado en el repositorio; el modelo base es un LLM de 35B con los riesgos habituales.
- Idiomas soportados no declarados; no hay garantía de rendimiento multilingüe.
- El formato MLX limita el despliegue a Apple Silicon; para producción en CUDA hay que recurrir al checkpoint BF16 original.
- `mlx-lm` 0.32.2 no soporta el modelo; requiere instalar la PR #2140 desde un fork, lo que introduce riesgo de inestabilidad.
- El drafter MTP es opcional y solo funciona en oMLX >= 0.8.6rc1; sin él se pierde la aceleración por decodificación especulativa.
- El recuento de parámetros (35B totales, 3B activos) procede de la nomenclatura del modelo base y está marcado como no verificado en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en entornos regulados.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 completa: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Versión MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks del autor: ./BENCHMARKS.md (relativo al repositorio)
- Datos de precisión por tamaño: ./accuracy-by-size.csv (relativo al repositorio)
