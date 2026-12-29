# kleinbem/Qwen3-4B-MoA-Distill-GGUF

## Resumen

`kleinbem/Qwen3-4B-MoA-Distill-GGUF` es un fine-tune de Qwen3-4B, desarrollado por el usuario kleinbem, destilado a partir de capturas de un comité de agentes ("Mixture-of-Agents") y pares de preferencia DPO generados por trabajadores. El objetivo declarado es mejorar el razonamiento reproducible orientado a consultas SQLite verificadas por ejecución, un nicho concreto dentro de flujos de agentes en nodos locales o edge.

El modelo se publica principalmente como un GGUF cuantizado en `Q4_K_M` (2,53 GiB) acompañado de los adaptadores LoRA en SafeTensors, con licencia Apache 2.0 y uso orientado a inglés. Su relevancia inmediata radica en que está verificado end-to-end en hardware modesto (NVIDIA Jetson Orin Nano de 8 GB y NVIDIA A10G de 24 GB) mediante `mesh-llm`, y en que eleva la tasa de éxito estricta en su tarea objetivo del 2,0 % al 36,0 % respecto al base, sin regresiones en el conjunto de control.

La arquitectura subyacente es la de Qwen3-4B (transformer denso de 4.000 millones de parámetros, con etiquetas think para modo razonamiento), aunque el autor no detalla cambios arquitectónicos y el recuento de parámetros del repositorio aparece marcado como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-4B); el pipeline de destilación usa Mixture-of-Agents como profesor |
| Parametros totales | No disponible (recuento del repositorio sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; entrenamiento con `max_seq_len=2048` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (artefacto principal); adaptador LoRA en SafeTensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-4B-v41-dpo-Q4_K_M.gguf`, 2.53 GiB) y SafeTensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con `lm_head.weight` atado. El autor fusionó los pesos LoRA en SafeTensors BF16 (manteniendo paridad de 399 tensores y el `output.weight` en `Q6_K`), convirtió a GGUF mediante `convert_hf_to_gguf.py` de llama.cpp y cuantizó con `llama-quantize Q4_K_M`.

El entrenamiento consta de dos etapas ejecutadas en NVIDIA L4:

- Etapa 1 (QLoRA SFT): 146 filas, 0 descartadas con `max_seq_len=2048`, rango `r=16`/`alpha=32`, 76 pasos en 559,53 s, VRAM pico 3.718,2 MiB, pérdida final 0,3837.
- Etapa 2 (DPO sobre borradores `#3298`): 118 pares, `beta=0.25`, `lr=5e-6`, 1 época, 15 pasos en 316,45 s, VRAM pico 4.584,3 MiB, pérdida final 0,5370.

El dataset de destilación (`kleinbem/mesh-moa-distill-v0`) recoge capturas verificadas por ejecución y pares de preferencia. El profesor MoA obtuvo 58,0 % de éxito estricto en `eval` (n=50) frente al 36,0 % del estudiante ajustado y el 2,0 % del base, lo que delimita la brecha de destilación restante.

## Capacidades

- Generación de texto orientada a inglés, con razonamiento en modo pensamiento (etiquetas think heredadas de Qwen3).
- Razonamiento sobre consultas SQLite verificadas por ejecución, con bajas tasas de violaciones de grounding (0,0 % declaradas).
- Primario para integración en `mesh-llm` como nodo local; el autor indica que la inferencia se realizó con `mesh-llm serve` sin modificaciones.
- Soporte de precisión reducida (`Q4_K_M`) apto para ejecución en edge.
- No se declara soporte de tool calling, agentes multi-paso fuera del pipeline de destilación ni capacidades de visión o audio en la información disponible.
- Multilingüe no soportado en la práctica: el modelo declara solo `en`.

## Casos de uso

- Automatización de consultas SQLite locales en agentes: el modelo genera consultas y pasos de razonamiento verificados por ejecución, adecuado en escenarios donde el resultado se valida contra una base de datos real.
- Despliegue en Jetson Orin Nano (8 GB): el GGUF `Q4_K_M` de 2,53 GiB cabe y la latencia p50 verificada en `control` es ~1,09 s y en `eval` ~14,8 s, útil para flujos edge con poca RAM.
- Orquestación Mesh-LLM: el artefacto está pensado para `mesh-llm serve`, por lo que encaja como trabajador en despliegues multi-nodo que reparten tareas entre modelos.
- Evaluación de pipelines de destilación MoA: como estudiante, sirve para medir la brecha frente al profesor en tareas de razonamiento verificado (36,0 % vs. 58,0 % en `eval`).
- Control de calidad y regresión en entrenamientos: los resultados de control (100 % de éxito, 0 % de violaciones de grounding) son útiles como referencia estable para validar nuevas iteraciones del pipeline `mesh-distill`.
- Prototipado de agentes con requisitos de estilo/formato estrictos: mantiene 40,0/40 de formato tanto en `control` como en `eval`, útil cuando la salida debe respetar plantillas fijas.
- Investigación sobre DPO a pequeña escala: los datos de telemetría (118 pares, 15 pasos, beta 0,25) permiten reproducir ajustes preferenciales con presupuestos computacionales bajos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Split (n) | Metrica | Base | Tuned (v4.1) | Delta | Profesor MoA |
|---|---|---:|---:|---:|---:|
| control (10) | Task success (%) | 100,0 | 100,0 | +0,0 pp | 100,0 |
| control (10) | Style / format (0-40) | 40,0 | 40,0 | +0,0 | 40,0 |
| control (10) | Reasoning / CLI (0-60) | 60,0 | 60,0 | +0,0 | 60,0 |
| control (10) | Grounding violations (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| control (10) | Latency p50 (ms) | 1026,1 | 1088,3 | +62,2 ms | 4105,7 |
| control (10) | Latency p95 (ms) | 2433,0 | 3349,6 | +916,6 ms | 22364,0 |
| eval (50) | Task success (%) | 2,0 | 36,0 | +34,0 pp | 58,0 |
| eval (50) | Style / format (0-40) | 40,0 | 40,0 | +0,0 | 35,2 |
| eval (50) | Reasoning / CLI (0-60) | 7,6 | 29,6 | +22,0 | 42,4 |
| eval (50) | Grounding violations (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| eval (50) | Local escalation rate (%) | 70,0 | 28,0 | -42,0 pp | 20,0 |
| eval (50) | Latency p50 (ms) | 15311,5 | 14841,8 | -469,7 ms | 26281,0 |
| eval (50) | Latency p95 (ms) | 22922,5 | 23109,9 | +187,4 ms | 32950,8 |

Repetición cruzada de hardware (mesh-llm 0.81.0, `Q4_K_M`):

| Artefacto | A10G (24 GB) Strict / Reasoning / Esc | Jetson Orin Nano (8 GB) Strict / Reasoning / Esc | Orin p50 |
|---|---|---|---:|
| Base Qwen3-4B | 8,0 % (4/50) / 10,0 / 66,0 % | 2,0 % (1/50) / 7,2 / 68,0 % | 13,3 s |
| v4.1 DPO (main) | 36,0 % (18/50) / 28,4 / 32,0 % (GO 5/5) | 36,0 % (18/50) / 26,4 / 42,0 % (GO 5/5) | 14,8 s |
| v0.8 DPO (repro A10G) | 40,0 % (20/50) / 31,2 / 28,0 % (GO 5/5) | 26,0 % (13/50) / 25,6 / 30,0 % (NO-GO frente a v4.1) | 14,4 s |

Emparejado `eval` (Tuned vs. Base): 31W / 4L / 15T. Veredicto: GO (mejora de razonamiento, mejora de éxito estricto, sin regresión de control, sin regresión de grounding). No constan resultados MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el GGUF `Q4_K_M` ocupa 2,53 GiB; con overhead de contexto, cabe holgadamente en 8 GB.
- Hardware verificado: NVIDIA Jetson Orin Nano (8 GB unified RAM, `sm_87`) y NVIDIA A10G (24 GiB, `sm_86`).
- Entrenamiento verificado: NVIDIA L4 (VRAM pico 3.718,2 MiB en SFT y 4.584,3 MiB en DPO).
- Consumidor: el tamaño del cuantizado permite ejecución en GPUs consumer con ≥4 GB de VRAM, aunque no se aportan mediciones específicas para RTX 4090 ni similares.
- Despliegue: `llama.cpp`, `llama-quantize` y `mesh-llm serve` como referencia; no se ha verificado en vLLM, TGI ni Ollama.
- Latencia: p50 ~1,09 s y p95 ~3,35 s en `control`; p50 ~14,8 s y p95 ~23,1 s en `eval` (Jetson Orin Nano). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Qwen/Qwen3-4B | ~4 B (no verificado) | No disponible | 2,0 % strict en `eval`; 100 % en `control` | Apache 2.0 | Hugging Face |
| `kleinbem/Qwen3-4B-MoA-Distill-GGUF` (este) | ~4 B (no verificado) | No disponible | 36,0 % strict en `eval`; 100 % en `control` | Apache 2.0 | Hugging Face, GGUF `Q4_K_M` |
| Profesor MoA (`mesh`) | No disponible | No disponible | 58,0 % strict en `eval` | No disponible | Solo interno |
| `kleinbem/Qwen3-4B-Edge-GGUF` | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

Otros modelos de 4 B abiertos no constan en la información proporcionada, por lo que no se incluyen en la comparativa.

## Limitaciones y advertencias

- Rendimiento absoluto bajo fuera del nicho: 36 % de éxito estricto en la propia tarea de evaluación; no es un modelo generalista de alta fiabilidad.
- Sesgos y cobertura: la model card declara únicamente inglés y entrenamiento sobre 146 filas de SFT y 118 pares DPO, muy escalares y especializados en `#3298` y SQLite.
- Riesgo de alucinación: aunque se declaran 0 % de violaciones de grounding en los conjuntos citados, la tarea de evaluación es específica y el modelo puede fallar en escenarios fuera de distribución.
- Recuento de parámetros del repositorio marcado como no verificado: no debe inferirse uso de VRAM a partir de él; usar el tamaño del fichero (2,53 GiB).
- Reproducibilidad: el autor marca las métricas como no verificadas externamente (`verified: false`). La repetición `v0.8` resultó NO-GO frente a `v4.1` en Jetson Orin Nano (26,0 % frente a 36,0 %), por lo que el artefacto publicado en `main` es `v4.1`.
- Uso comercial: permitido bajo Apache 2.0, pero el autor no garantiza el comportamiento del pipeline `mesh-llm` ni los datos derivados del profesor MoA.
- No se declaran capacidades de tool calling, visión, audio ni soporte multi-idioma; evaluar cada caso antes de integrarlo en producción.

## Enlaces

- Modelo: https://huggingface.co/kleinbem/Qwen3-4B-MoA-Distill-GGUF
- Dataset: https://huggingface.co/datasets/kleinbem/mesh-moa-distill-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Suite edge GGUF: https://huggingface.co/kleinbem/Qwen3-4B-Edge-GGUF
- Plugin entrenador en Rust: https://github.com/kleinbem/mesh-distill-plugin
- Mesh-LLM issue #2575: https://github.com/Mesh-LLM/mesh-llm/issues/2575
- Mesh-LLM issue #1923: https://github.com/Mesh-LLM/mesh-llm/issues/1923
- Mesh-LLM pull #3298: https://github.com/Mesh-LLM/mesh-llm/pull/3298
