# BrightyBrainiac/Glimmer-Triton-30B

## Resumen

Glimmer-Triton-30B es un adaptador LoRA de rango 64 sobre el modelo base `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`), desarrollado por BrightyBrainiac para la competición White Circle Halo en la pista `ft-meta`. Su propósito es transformar una función de referencia en PyTorch (`ref_fn`) en un kernel de OpenAI Triton (`triton_fn` con `@triton.jit`), mediante SFT (supervised fine-tuning). El adaptador pesa 731,35 MiB y se exporta con escala 1,0 (`r=64, lora_alpha=64`) desde el checkpoint de época 2 (`sft_v3_ep2`, originalmente `r=64, lora_alpha=128`).

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning especializado en generación de kernels GPU; por otro, es un ejemplo poco habitual de model card que reporta resultados negativos con rigor estadístico. El autor declara explícitamente que el adaptador no se presenta como una mejora sobre el modelo base, sino porque las reglas de la competición exigen incluir un checkpoint o adaptador en el envío.

El adaptador mejora la tasa de compilación de kernels (`compile@1`) en tareas fuera de distribución (+20,83 pp en `eval_ood3`) pero degrada el seguimiento de instrucciones (−21,0 pp en una guarda tipo IFEval) y empeora el `correct@1` en dichas tareas (−6,25 pp). El modelo base tiene 30B parámetros según su denominación, aunque la información disponible no detalla su arquitectura interna.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; arquitectura interna del base no disponible |
| Parámetros totales | 30B en el modelo base (según denominación); adaptador LoRA: no disponible el recuento exacto, peso 731,35 MiB |
| Parámetros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base admite las de su ecosistema, no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, `r=64`, `lora_alpha=64`, escala 1,0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y `lora_alpha=64` exportado desde un checkpoint entrenado con `lora_alpha=128` (época 2 de `sft_v3`), reescalado mediante `merge_lora_concat.py` para fijar la escala efectiva en 1,0. La verificación de equivalencia (`results/v3x/equivalence_sft_v3.json`) reporta cero diferencia de delta de pesos y cero diferencia de logits en 2.332 posiciones y 8/8 prompts (`argmax_agreement: 1.0`, `pass: true`).

El entrenamiento es SFT sobre pares `ref_fn` (PyTorch) → `triton_fn` (Triton con `@triton.jit`), con datos que incluyen 160 tareas sintéticas en formato `ModelNew` con familias de operadores solapadas con KernelBench L1 (lo que invalida KernelBench L1 como test externo ciego para esta versión). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. El autor aplicó un protocolo de pre-registro por amendmentos (tags `ft-meta-prereg`, `-v2`, `-v3`, `-v4-scale`) con reglas de selección fijadas antes de ver resultados, incluyendo un barrido de escala (`s = 0.50` y `s = 0.25`) para intentar recuperar el seguimiento de instrucciones.

## Capacidades

- Generación de kernels de OpenAI Triton (`@triton.jit`) a partir de funciones de referencia en PyTorch.
- Razonamiento sobre operadores GPU: reducciones globales, empaquetado int4, stencils 2D, `embedding_bag`, `segment_reduce`, `transpose_epilogue`.
- Generación de código compilable: `compile@1` sube del 32,64% al 53,47% en `eval_ood3`.
- Razonamiento matemático heredado del base: GSM8K test 86,05% (greedy, 1.319 ítems).
- Seguimiento de instrucciones: presente pero degradado respecto al base (70,0% vs 91,0% en guarda estricta de 100 prompts).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Generación asistida de kernels Triton en investigación: dado un `ref_fn` en PyTorch, el adaptador produce un `triton_fn` candidato que el investigador revisa y compila; la tasa de compilación del 53,47% en tareas OOD lo hace útil como generador de borradores, no como sustituto de validación manual.
- Prototipado de stencils 2D: el adaptador mejora notablemente en esta familia (21/31 compilados frente a 10/10 del base en `eval_ood3`), por lo que es adecuado para generar variantes de stencils que luego se perfilan con `ncu` o `nsys`.
- Optimización de `embedding_bag`: en `eval_ood2` pasa de 3/3 a 26/32 compilados, lo que lo hace útil para generar implementaciones alternativas de operaciones de embedding dispersas.
- Docencia y formación en programación GPU: el par `ref_fn`/`triton_fn` sirve como material didáctico para mostrar la traducción de semántica PyTorch a Triton, con la advertencia de que el adaptador falla en reducciones de tensor completo (2/48 frentes a 17/48 del base).
- Benchmarking de pipelines de compilación: integrar el adaptador en un pipeline que mida `compile@1` y `correct@1` sobre un conjunto propio de kernels para evaluar la madurez del modelo base en generación de código GPU.
- Estudio de degradación por fine-tuning: el adaptador es un caso documentado de cómo el SFT especializado puede mejorar una métrica (compilación) y degradar otra (seguimiento de instrucciones), útil para diseñar guardas de regresión en pipelines de fine-tuning.
- Generación de tests de equivalencia numérica: usar el `triton_fn` generado como entrada para suites de verificación de tolerancia numérica frente a la referencia PyTorch.

## Benchmarks y rendimiento

Todas las cifras: 1x NVIDIA H200, base y adaptador en la misma GPU y ajustes (pass@1, temperatura 0,2, `reasoning effort` bajo, 3.072 tokens nuevos, batch 48, semillas 42, 100 y 2026; media sobre semillas con IC bootstrap pareado al 95% sobre tareas). GSM8K e IFEval son greedy, una ejecución.

| Test | Ítems | Base | `sft_v3` | Diferencia (IC 95%) | Estado |
|---|---:|---:|---:|---:|---|
| Guarda tipo IFEval, prompt acc estricta | 100 | 91,0% | 70,0% | −21,0 pp [−31,0, −12,0] | exploratorio |
| `eval_ood3` correct@1 | 48 | 30,56% | 24,31% | −6,25 pp [−17,36, +4,17] | exploratorio / post-selección |
| `eval_ood3` compile@1 | 48 | 32,64% | 53,47% | +20,83 pp [+8,33, +33,33] | exploratorio / post-selección |
| GSM8K test, todos los ítems | 1.319 | 85,37% | 86,05% | +0,68 pp [−1,59, +2,96] | limpio |
| GSM8K test, ítems 51-1.319 | 1.269 | 85,26% | 86,21% | +0,95 pp [−1,42, +3,23] | limpio |
| `eval_ood2` correct@1 | 48 | 15,28% | 18,75% | +3,47 pp [−8,33, +15,28] | conjunto de selección v3 |
| `eval_ood2` compile@1 | 48 | 22,22% | 43,75% | +21,53 pp [+11,11, +32,64] | conjunto de selección v3 |
| `eval_id` correct@1 | 30 | 8,89% | 63,33% | +54,44 pp [+37,78, +70,00] | in-distribution, casi duplicado |
| `eval_id` compile@1 | 30 | 11,11% | 74,44% | +63,33 pp [+45,56, +78,89] | in-distribution, casi duplicado |

Por arquetipo en `eval_ood3` (correctos/compilados sobre 48 ejecuciones): base `global_reduce` 17/19, `int4_pack` 17/18, `stencil2d` 10/10; `sft_v3` 2/31, 12/15, 21/31. En `eval_ood2`: base `embedding_bag` 3/3, `segment_reduce` 2/2, `transpose_epilogue` 17/27; `sft_v3` 26/32, 0/2, 1/29. Aceleración sobre PyTorch eager en pares resueltos por ambos: `eval_ood3` media geométrica 7,70x (base) vs 6,96x (`sft_v3`); `eval_id` 4,77x vs 4,77x; `eval_ood2` con solo 2 pares, no reportable.

## Requisitos de hardware

- GPU de referencia en las evaluaciones: 1x NVIDIA H200. No se documentan requisitos mínimos.
- VRAM estimada para el modelo base de 30B: aproximadamente 60 GB en FP16/BF16, unos 30 GB en int8 y unos 15-18 GB en int4 (estimación genérica por tamaño; no confirmada en la información disponible).
- El adaptador LoRA añade 731,35 MiB sobre el modelo base.
- GPU recomendadas: H200 (usada en los benchmarks), A100 80 GB, H100 80 GB para FP16/BF16. En consumer GPU, un 30B en int4 podría caber en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización agresiva, aunque no está verificado.
- Opciones de despliegue: PEFT sobre el base con Transformers; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información proporcionada.
- Latencia y throughput: no disponibles; los benchmarks reportan pass@1 con temperatura 0,2, batch 48 y 3.072 tokens nuevos, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-Triton-30B (`sft_v3`) | 30B base + LoRA r=64 | no disponible | Generación de kernels Triton vía SFT | Apache-2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-30B` (base) | 30B | no disponible | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de generación de kernels (p. ej. modelos especializados en CUDA/Triton) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al par base/adaptador de la tabla de benchmarks.

## Limitaciones y advertencias

- El propio autor declara que el adaptador no se presenta como una mejora; se envía solo porque las reglas de la competición exigen un checkpoint o adaptador.
- Degradación severa del seguimiento de instrucciones: −21,0 pp en una guarda estricta tipo IFEval (de 91,0% a 70,0%), con fallos reales en recuentos de palabras, restricciones de comas, frecuencia de palabras clave y secciones resaltadas.
- Peor `correct@1` en tareas OOD: −6,25 pp en `eval_ood3`, con fallo casi total en reducciones de tensor completo (2/48 frente a 17/48 del base) y en `transpose_epilogue` (1/29 frente a 17/27 en `eval_ood2`).
- La mejora en `eval_id` (+54,44 pp) es sobre un conjunto casi duplicado del de entrenamiento y no es evidencia de generalización.
- Los resultados de `eval_ood3` son post-selección y exploratorios; los de `eval_ood2` corresponden al conjunto de selección de la v3.
- KernelBench L1 no es un test ciego para esta versión por solapamiento de familias de operadores con los datos de entrenamiento.
- Riesgo de alucinación en la generación de kernels: un `triton_fn` puede compilar pero producir resultados numéricamente incorrectos; es obligatoria la verificación de equivalencia frente a `ref_fn`.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `Muse-Glimmer-30B` tiene su propia licencia no detallada aquí; verificar antes de producción.
- El adaptador se entrenó con `reasoning effort` bajo y 3.072 tokens nuevos; su comportamiento fuera de esa configuración no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrightyBrainiac/Glimmer-Triton-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup de la competición: https://huggingface.co/spaces/BrightyBrainiac/halo-ft-meta-writeup
- Repositorio de resultados (referenciado en la model card): `competition/ft_meta/results/{v3,v3x,v4,final}/`
- Verificación de equivalencia (referenciada): `results/v3x/equivalence_sft_v3.json`
- Script de exportación (referenciado): `merge_lora_concat.py`
- Pre-registro (referenciado): `PREREGISTRATION.md`, tag `ft-meta-prereg-v5-artifact`
