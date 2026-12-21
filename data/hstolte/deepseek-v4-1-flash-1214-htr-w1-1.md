# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1 es una cuantización de precisión mixta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario hstolte bajo licencia MIT. Se trata de un empaquetado modular de tipo HTR-W1.1 (trellis fraccional de cuarto de bit) diseñado específicamente para caber al 100 % en memoria de GPU y RAM (~111,6 GiB) en una única APU AMD Strix Halo de 128 GB (`gfx1151`), incluyendo sidecars Engram `lm4` comprimidos en NVMe (~104 GB).

El modelo base es una arquitectura Mixture-of-Experts (MoE) con 15.360 expertos enrutados, bloques de atención con proyecciones `wq_a`, `wq_b`, `wkv`, `wo_a` (8 grupos) y `wo_b`, expertos compartidos, capas MTP (DSpark-5) y tablas Engram de n-gramas en L1 y L14. La cuantización aplica un esquema de asignación global por knapsack convexo con precisión media de 1,5518 bpw en los expertos enrutados (~98,50 GiB), repartiendo entre K1.00, K1.25, K1.50, K2.00 y K2.50.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de gama alta (APU con memoria unificada) sin recurrir a múltiples GPUs, manteniendo una fidelidad medible frente al profesor FP8/FP4 original mediante métricas de divergencia KL sobre un conjunto de evaluación de 6 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con expertos compartidos, atención multi-cabeza con proyecciones desacopladas, capas MTP DSpark-5 y tablas Engram de n-gramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa ventanas de 2k, 4k y 8k) |
| Tipos de cuantizacion | HTR-W1.1 (trellis fraccional de cuarto de bit); expertos enrutados en K1.00/K1.25/K1.50/K2.00/K2.50 (media 1,5518 bpw); backbone en K5/K4; draft MTP en K2.00; Engram en `lm4` (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (backbone, expertos enrutados, draft, sidecars Engram `lm4`, `hessians_dense/`, `alloc_plan.json`, `routing_stats.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15.360 expertos enrutados, expertos compartidos (`shared_experts.{w1,w2,w3}`), bloques de atención con proyecciones separadas (`attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_a` en 8 grupos, `attn.wo_b`), capas de predicción multi-token DSpark-5 (`mtp_00..02`, 128 expertos cada una a K2.00) y tablas Engram de n-gramas en las capas L1 y L14. La cuantización no reentrena el modelo, sino que asigna precisión por componente mediante un knapsack convexo global sobre los expertos enrutados, con precisión media de 1,5518 bpw y un reparto de K1.00 (4.256 expertos), K1.25 (2.032), K1.50 (3.751), K2.00 (3.779) y K2.50 (1.542).

La calibración se realizó con un pack MaCa de 8.001.536 tokens (proporciones 2K/4K/8K = 0,50/0,28/0,22) que incluye 3.497 completaciones autogeneradas por el propio DeepSeek-V4.1 en política (`allow_tf32=False`), más una Fisher `H_out` de bloques diagonales 128x128 muestreada por etiquetas sobre `moe_residual`, `shared_experts.{w1,w2,w3}` y `attn.wo_b`. El backbone usa un split bloqueado K5/K4 (`scale_refit=False`), con K5 en `head`, `shared_experts`, `attn.{wq_a,wkv,wo_b}` y `engram.wkv`, y K4 en `attn.wq_b` y los 8 grupos de `attn.wo_a`. Los expertos enrutados aplican Fisher bilateral `H_out` sobre `w2`, `shared_layer_su=True`, `scale_refit=True` y estabilización de cola `softp_sq_blend`. Las tablas Engram se comprimen a `lm4` (4 bits) con ~55,3 GB por tabla y 20,15 dB de SQNR frente a los ~101,5 GB en FP8 crudo. Se conservan `hessians_dense/`, `alloc_plan.json` y `routing_stats.safetensors` para permitir swaps modulares `SO4`/`K3+` sin recalibración.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214 (las capacidades concretas del base no están detalladas en la información proporcionada).
- Evaluación de fidelidad sobre dominios agentic, código, factual, razonamiento, documentos largos y multilingüe, lo que indica soporte para esas tareas en el modelo base.
- Soporte de decodificación especulativa mediante las capas MTP DSpark-5 incluidas en `draft/`.
- Capacidades multilingües: el dominio "Multilingual 2k" está presente en la evaluación, aunque no se detallan los idiomas concretos.
- Capacidades de agente: el dominio "Agentic 4k" se evalúa explícitamente.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el empaquetado está dimensionado para residir al 100 % en ~111,6 GiB de memoria unificada de una APU de 128 GB, con sidecars Engram `lm4` en NVMe (~104 GB), lo que permite ejecutar un MoE grande sin GPU discreta.
- Evaluación de fidelidad de cuantizaciones: el repo incluye `kld4_report.json` y métricas KL/Top-1/Top-5 frente al profesor FP8/FP4, útil para investigadores que comparan esquemas de cuantización sobre el mismo harness y conjunto de tokens.
- Sustitución modular de precisión: al conservar `hessians_dense/`, `alloc_plan.json` y `routing_stats.safetensors`, se pueden generar variantes `SO4` o `K3+` sin recalibrar, adecuado para pipelines de experimentación con distintos presupuestos de bits.
- Despliegue con decodificación especulativa: las capas MTP DSpark-5 en `draft/` permiten acelerar la generación en el mismo dispositivo, útil en entornos con latencia interactiva.
- Procesamiento de documentos largos: la evaluación cubre ventanas de 8k ("Long-doc 8k") con KL medio de 0,1009 en la vista estándar, lo que respalda su uso en tareas de resumen y QA sobre documentos extensos.
- Tareas de código asistido: el dominio "Code 4k" obtiene Top-1 del 96,03 % frente al profesor, indicando que la cuantización preserva bien la distribución del modelo base en generación de código.
- Investigación en cuantización de precisión mixta: el diseño de knapsack convexo por experto y la Fisher bilateral sobre `w2` sirven como referencia metodológica para otros MoE.

## Benchmarks y rendimiento

Evaluación teacher-forced con divergencia KL en float64 sobre vocabulario completo (129.280 tokens) frente al profesor FP8/FP4, conjunto `eval_6domain_disjoint.npz` (196.608 tokens, 68 pasadas). Vista estándar (todas las posiciones puntuadas, 196.540 tokens):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 32.760 | 0,3508 | 1,8205 | 82,65 | 95,06 | 8,101 → 7,681 |
| Code 4k | 32.760 | 0,0532 | 0,2596 | 96,03 | 99,75 | 1,359 → 1,406 |
| Factual 2k | 32.752 | 0,2158 | 1,0124 | 84,54 | 98,01 | 3,716 → 4,348 |
| Reasoning 2k | 32.752 | 0,0266 | 0,1036 | 95,14 | 99,90 | 2,133 → 2,132 |
| Long-doc 8k | 32.764 | 0,1009 | 0,4604 | 87,67 | 98,04 | 3,022 → 3,223 |
| Multilingual 2k | 32.752 | 0,4743 | 1,6924 | 70,11 | 93,22 | 10,103 → 14,099 |
| 5-domain estándar | 163.780 | 0,1741 | 0,8737 | 86,70 | 97,78 | 3,187 → 3,585 |
| 6-domain global | 196.540 | 0,2036 | 0,9979 | 86,02 | 97,33 | 3,723 → 4,071 |

Vista libre de solapamiento (182.043 tokens, descartando posiciones dentro de spans ≥32 tokens compartidos con el pack de calibración):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 22.537 | 0,4081 | 2,1733 | 81,52 | 94,40 | 8,970 → 8,469 |
| Code 4k | 30.117 | 0,0561 | 0,2791 | 95,75 | 99,74 | 1,379 → 1,431 |
| Factual 2k | 32.145 | 0,2168 | 1,0217 | 84,52 | 97,98 | 3,697 → 4,333 |
| Reasoning 2k | 32.651 | 0,0258 | 0,1014 | 95,18 | 99,91 | 2,094 → 2,091 |
| Long-doc 8k | 32.078 | 0,1017 | 0,4633 | 87,61 | 98,00 | 3,030 → 3,232 |
| Multilingual 2k | 32.515 | 0,4751 | 1,6924 | 70,04 | 93,21 | 10,218 → 14,269 |
| 5-domain estándar | 159.506 | 0,1769 | 0,8864 | 86,49 | 97,74 | 3,229 → 3,640 |
| 6-domain global | 182.043 | 0,2055 | 1,0022 | 85,88 | 97,33 | 3,664 → 4,041 |

Comparativa de la familia de releases (mismo conjunto, mismo harness):

| Variante | bpw MoE enrutado | KL 6-domain (estándar / libre solapamiento) | Top-1 % | Top-5 % |
|---|---:|---:|---:|---:|
| 1.55 bpw (base, este repo) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 |
| 1.55 bpw v2 | 1,5518 | 0,2247 / 0,2250 | 85,23 | 97,05 |
| 1.65 bpw | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 |
| K3Plus 3.125 bpw | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria objetivo: ~111,6 GiB residentes al 100 % en GPU/RAM en una única APU AMD Strix Halo de 128 GB (`gfx1151`).
- Almacenamiento: sidecars Engram `lm4` comprimidos en NVMe, ~104 GB (dos tablas de ~55,3 GB cada una frente a ~101,5 GB en FP8 crudo); el repo completo ocupa 269,7 GB.
- GPU recomendadas: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada. No hay datos de despliegue en A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en una APU Strix Halo de 128 GB; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: no se especifican en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Variante | bpw MoE enrutado | KL 6-domain (estándar / libre solapamiento) | Top-1 % | Top-5 % | Licencia |
|---|---:|---:|---:|---:|---|
| 1.55 bpw (base, este repo) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 | MIT |
| 1.55 bpw v2 | 1,5518 | 0,2247 / 0,2250 | 85,23 | 97,05 | MIT |
| 1.65 bpw | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 | MIT |
| K3Plus 3.125 bpw | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 | MIT |

Todas las variantes comparten modelo base, profesor, conjunto de evaluación y harness. La variante base de 1,55 bpw ofrece mejor fidelidad que la v2 con el mismo presupuesto de bits, mientras que 1,65 bpw y K3Plus sacrifican tamaño a cambio de menor KL y mayor Top-1. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,55 bpw introduce degradación medible: el dominio Multilingual 2k muestra KL medio de 0,4743 y Top-1 del 70,11 %, y Agentic 4k KL de 0,3508 con Top-1 del 82,65 %, los peores resultados de la evaluación.
- La perplejidad del estudiante empeora frente al profesor en Factual (3,716 → 4,348) y Multilingual (10,103 → 14,099), lo que indica mayor riesgo de imprecisión en conocimiento factual e idiomas distintos del inglés.
- El conjunto de evaluación tiene 196.608 tokens y 68 pasadas; los resultados son indicativos de fidelidad distribucional, no de rendimiento en tareas downstream estándar.
- El despliegue está dimensionado para una APU Strix Halo concreta (`gfx1151`); no hay garantía de portabilidad a otras GPUs ni de soporte en frameworks de inferencia habituales.
- Los sidecars Engram en NVMe (~104 GB) introducen dependencia de almacenamiento rápido y de la ruta de acceso a disco durante la inferencia.
- La licencia MIT del repo de cuantización no necesariamente cubre los términos de uso del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`; conviene verificar la licencia del base antes de uso comercial.
- No se detallan sesgos conocidos, idiomas soportados ni restricciones específicas del modelo base en la información proporcionada.
- El repo tiene 74 descargas y 0 likes, sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 1.55 bpw v2: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2
- Variante 1.65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Variante K3Plus 3.125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
- Informe de evaluación KL: `kld4_report.json` (en el repositorio)
