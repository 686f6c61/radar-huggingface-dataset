# AegeanWorks/ForgeBench-GRPO-3B-V1-2412

## Resumen

ForgeBench-GRPO-3B-V1-2412 es un ajuste fino del modelo Qwen2.5-Coder-3B-Instruct desarrollado por AegeanWorks, obtenido mediante GRPO/RLVR (Group Relative Policy Optimization con aprendizaje por refuerzo verificable) y regularización KL. El modelo se distribuye como pesos fusionados en safetensors y como GGUF cuantizado en Q8_0, e incluye los adaptadores LoRA originales en el repositorio.

El objetivo del ajuste es mejorar el rendimiento en generación de código Python verificable (HumanEval y MBPP) sin degradar la diversidad de la política, un problema observado en experimentos previos de GRPO sin KL. Con 3B parámetros y una ventana de contexto heredada de la familia Qwen2.5, el modelo está pensado para ejecutarse en hardware modesto y para combinarse con búsqueda en tiempo de inferencia (stacked search con reparación de código).

Es relevante porque documenta de forma transparente el barrido de coeficientes KL y muestra que una regularización intermedia (`beta_kl=0.005`) mejora tanto el pass@1 como las rescates en tiempo de test, a diferencia de configuraciones sin KL que provocaron olvido catastrófico en HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-Coder-3B; el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF); LoRA GGUF en F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0), LoRA PEFT y LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-3B-Instruct` y aplica un adaptador LoRA con `r=16`, `lora_alpha=24` tras escalado para la release (entrenado con `alpha=32`, escala efectiva 0.75), dropout 0 y objetivos en las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El adaptador se fusiona en los pesos bf16 publicados en `model.safetensors` y también se distribuye por separado en `lora/v35-final/`.

El algoritmo es GRPO/RLVR con regularización KL online: G=8 rollouts on-policy por prompt (temperatura 0.8, top-k 50, `max_new_tokens=384`), recompensa densa por test individual, normalización de ventaja relativa al grupo (se omiten grupos uniformes) y penalización KL Schulman k3 con `beta_kl=0.005`. El barrido de KL documentado en la model card muestra que `beta_kl=0.0` (`v33b`, `max_new=192`) produjo un olvido de -11.0 pp en HumanEval, que `beta_kl=0.04` (`v34`) congeló la política (KL=0.004, sin mejora) y que prolongar `v35` de 50 a 100 actualizaciones (`v35b`) degradó -2 en ambos conjuntos. El punto óptimo de la receta es `v35-final` con 50 actualizaciones.

## Capacidades

- Generación de código Python orientada a resolución de problemas tipo HumanEval y MBPP.
- Razonamiento de un solo paso con plan corto seguido de bloque de código, según el prompt de sistema del ejemplo.
- Cumplimiento de formato de salida (bloque `python` en Markdown) mediante chat template.
- Compatibilidad con tooling de inferencia estándar: transformers, text-generation-inference, endpoints compatibles y llama.cpp.
- Composición con búsqueda en tiempo de inferencia: el autor reporta que el modelo combina aditivamente con "Entropy-Tree" (4 ramas, umbral 0.8) y "Amnesiac Repair" sobre `llama-server`.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.
- No se documentan capacidades de visión, audio, tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Generación de funciones Python en pipelines de evaluación automática: el modelo produce código verificable contra tests unitarios, que es exactamente el dominio de entrenamiento (HumanEval/MBPP), por lo que encaja en flujos de síntesis de código con validación posterior.
- Autocompletado y asistencia de código en IDE local: con 3B parámetros y GGUF Q8_0 (3.28 GB) puede ejecutarse en portátiles con GPU consumer o incluso en CPU con llama.cpp, ofreciendo generación de funciones con un plan breve y código en bloque.
- Servicio de inferencia self-hosted en entornos con restricciones de privacidad: el modelo se sirve con `llama-server` o TGI sin dependencias de APIs externas, y la licencia Apache-2.0 permite uso comercial.
- Búsqueda en tiempo de inferencia sobre código: combinado con Entropy-Tree y Amnesiac Repair, el autor reporta 90.2% en HumanEval-164 y 51.0% en MBPP-200, lo que lo hace adecuado para sistemas que generan varias candidatas y reparan las fallidas.
- Investigación en RLVR y regularización KL: el repositorio incluye los adaptadores LoRA (`v35-final`) y documenta el barrido de `beta_kl`, lo que permite reproducir o extender el experimento con PEFT sobre el modelo base.
- Fine-tuning adicional sobre el adaptador: al publicarse el LoRA en PEFT y en GGUF F16 (59.9 MB), es posible aplicar el adaptador sobre el base con `--lora-scaled` en llama.cpp o con `PeftModel` en transformers para experimentos de ajuste incremental.
- Evaluación comparativa de cuantización: la disponibilidad de bf16 y Q8_0 permite medir la degradación de precisión entre formatos en tareas de código.

## Benchmarks y rendimiento

Resultados single-shot (bf16, greedy) publicados en la model card:

| Slice | Qwen2.5-Coder-3B-Instruct | ForgeBench-GRPO-3B-V1-2412 | Δ vs base | Gains / losses | McNemar p |
|---|---:|---:|---:|---:|---:|
| HumanEval-164 (clean) | 130/164 (79.3%) | 135/164 (82.3%) | +3.05 pp | 7 / 2 | 0.180 |
| Locked MBPP-200 | 69/200 (34.5%) | 75/200 (37.5%) | +3.00 pp | 9 / 3 | 0.146 |
| Strictly unseen MBPP-140 | 49/140 (35.0%) | 53/140 (37.9%) | +2.86 pp | — | — |
| Combined locked (n=364) | 199/364 (54.7%) | 210/364 (57.7%) | +3.02 pp | 16 / 5 | 0.0266 |

Resultados con stacked search (Q4_K_M + LoRA @0.75, Entropy-Tree 4 ramas umbral 0.8 + Amnesiac Repair en llama-server):

| Suite | 3B base + stacked | 3B v35@0.75 + stacked | Δ vs base + stacked | Gains / losses | McNemar p |
|---|---:|---:|---:|---:|---:|
| HumanEval-164 | 143/164 (87.2%) | 148/164 (90.2%) | +3.05 pp | 9 / 4 | 0.267 |
| Locked MBPP-200 | 96/200 (48.0%) | 102/200 (51.0%) | +3.00 pp | 8 / 2 | 0.109 |
| Combined (n=364) | 239/364 (65.7%) | 250/364 (68.7%) | +3.02 pp | 17 / 6 | 0.0347 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 6 GB solo para pesos más overhead de activaciones; en GGUF Q8_0 (3.28 GB en disco) el consumo ronda 4-5 GB con contexto moderado; en Q4_K_M (usado en los experimentos de stacked search) cabe en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más para bf16 (RTX 3070/4060 Ti, RTX 4090); A100/H100 no son necesarias para un modelo de 3B, pero permiten mayor throughput y batch.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más con Q8_0 y en 4-6 GB con cuantizaciones Q4.
- Opciones de despliegue: transformers, text-generation-inference, llama.cpp (`llama-server`), Ollama (a partir del GGUF), y servidores compatibles con endpoints de Hugging Face. El ejemplo del autor usa `llama-server -m ... -np 1 -t 8 -c 4096`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForgeBench-GRPO-3B-V1-2412 | 3B | no disponible | 82.3% single-shot / 90.2% stacked | 37.5% single-shot / 51.0% stacked | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible | 79.3% | 34.5% | Apache-2.0 | HF |
| ForgeBench 1.5B v16c (KL-free) | 1.5B | no disponible | no disponible | no disponible | no disponible | citado en la model card |
| ForgeBench 3B v33b (KL=0) | 3B | no disponible | 112/164 (68.3%) | no disponible | no disponible | citado en la model card |

La comparativa directa más fiable es contra el propio modelo base Qwen2.5-Coder-3B-Instruct, con una mejora de +3.02 pp en el conjunto combinado bloqueado (n=364) y significancia estadística en ese agregado. Los checkpoints previos de la propia serie ForgeBench (1.5B v16c, 3B v33b) se mencionan únicamente como referencia del barrido de KL.

## Limitaciones y advertencias

- Potencia estadística por suite: cada suite individual muestra una mejora de +3.0 pp con p entre 0.11 y 0.27; la significancia (p < 0.05) solo se alcanza en el agregado combinado de n=364 (p=0.0266 single-shot, p=0.0347 stacked).
- Riesgo de olvido catastrófico si se continúa el entrenamiento: el autor documenta que `beta_kl=0.0` causó -11.0 pp en HumanEval y que prolongar `v35` a 100 actualizaciones degradó -2 en ambos conjuntos.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen2.5-Coder-3B-Instruct hereda los del modelo base, no evaluados en esta ficha.
- Alucinación: el modelo genera código que puede ser sintácticamente válido pero incorrecto; los benchmarks muestran tasas de fallo del 17.7% en HumanEval y del 62.5% en MBPP en single-shot, por lo que requiere validación con tests.
- Idioma: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en la model card; el ejemplo de despliegue usa 4096 tokens.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones heredadas del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el checkpoint es reciente (creado el 24 de diciembre de 2026 según los metadatos) y no ha sido validado por terceros.
- El archivo bajo `lora/gguf/` es un adaptador LoRA GGUF, no un modelo autónomo; debe emparejarse con el GGUF base mediante `--lora-scaled`.

## Enlaces

- Hugging Face: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-3B-V1-2412
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GGUF Q8_0: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-3B-V1-2412/blob/main/gguf/ForgeBench-GRPO-3B-V1-2412-Q8_0.gguf
- Adaptador LoRA GGUF: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-3B-V1-2412/blob/main/lora/gguf/forgebench-grpo-3b-v35-final-f16.gguf
- Adaptador PEFT: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-3B-V1-2412/tree/main/lora/v35-final
