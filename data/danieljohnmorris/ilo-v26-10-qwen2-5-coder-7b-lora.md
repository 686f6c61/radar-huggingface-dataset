# danieljohnmorris/ilo-v26.10-qwen2.5-coder-7b-lora

## Resumen

`ilo-v26.10-qwen2.5-coder-7b-lora` es un adaptador LoRA de PEFT desarrollado por danieljohnmorris sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Su propósito es especializar un modelo de generación de código de 7.000 millones de parámetros en la escritura de programas en `ilo`, un lenguaje de programación con sintaxis de superficie `.@` (versión `26.10.0`). El adaptador se entrenó con un presupuesto de API de 0,00 USD en una NVIDIA DGX Spark (GB10), con un pico de VRAM de 19,66 GB.

El checkpoint publicado (`lora-7b-wave3-bal-wiseft50`) es una fusión lineal en el espacio de pesos mediante WiSE-FT con `α=0.5` fijo, precomprometido y no ajustado sobre el conjunto de evaluación. Combina la Wave 2 (`ilo-v26.9-qwen2.5-coder-7b-lora`) con la Wave 3, un SFT balanceado con 1.123 filas `.@` verificadas por compilador y stdout, sin avisos, repartidas en 18 familias de habilidades generales, más trazas de reparación de compilador. La verificación anti-fuga reporta 0 solapamientos en las 14 tareas congeladas de held-out.

Es relevante porque documenta un flujo completo de especialización de bajo coste con evaluación honesta y contabilidad de tokens de 5 términos (spec, generación, contexto, feedback de error y reintentos), además de servir como referencia para adaptar modelos de código a lenguajes de nicho sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=32, lora_alpha=64, en bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base Qwen/Qwen2.5-Coder-7B-Instruct) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El adaptador LoRA usa rango `r=32` y `lora_alpha=64` en bf16, y se carga mediante `PeftModel.from_pretrained`. El checkpoint es una fusión WiSE-FT en el espacio de pesos con `α=0.5`, combinando la Wave 2 (SFT con enfoque err-first, `v26.9`) y la Wave 3 (SFT balanceado con warm start).

El entrenamiento de la Wave 3 utilizó 1.123 filas `.@` verificadas por compilador y stdout sin avisos, cubriendo 18 familias de habilidades generales y trazas de reparación de compilador. La auditoría anti-fuga comprobó 0 solapamientos en las 14 tareas congeladas de held-out (4 de `gold-pack-v1` y 10 de `feat/ilo-bench`) mediante coincidencia exacta, literales prohibidos, Jaccard de palabras, solapamiento y n-gramas de 5. El coste de entrenamiento fue de 0,00 USD en local, con un pico de VRAM de 19,66 GB en una NVIDIA DGX Spark GB10. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de código en el lenguaje `ilo` (sintaxis de superficie `.@`), con salida de código crudo sin bloques markdown ni explicaciones cuando se indica en el prompt de sistema.
- Reparación de código a partir de trazas de compilador (compiler-repair traces incluidas en el entrenamiento).
- Generación de programas verificables por compilador y stdout, orientada a tareas de tipo `gold-pack-v1` y `feat/ilo-bench`.
- Soporte de chat mediante plantilla de chat del modelo base (`apply_chat_template`).
- Capacidad multilingüe limitada: el adaptador está etiquetado solo para inglés (`en`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think ausentes en la información disponible).

## Casos de uso

- Generación de programas `ilo` a partir de especificaciones en lenguaje natural: el adaptador produce código `.@` listo para compilar con `ilo v26.10.0`, útil para automatizar tareas de scripting en este lenguaje de nicho.
- Reparación automática de errores de compilación: dado un fragmento `.@` y la traza del compilador, el modelo puede proponer una corrección, aprovechando las trazas de reparación incluidas en el entrenamiento.
- Integración en pipelines de evaluación con contabilidad de tokens: el modelo está pensado para medirse con contabilidad de 5 términos (spec, generación, contexto, feedback de error y reintentos), lo que facilita comparar coste y precisión frente al modelo base.
- Investigación en especialización de bajo coste: sirve como caso reproducible de adaptación LoRA con fusión WiSE-FT y auditoría anti-fuga, útil para investigadores que quieran replicar el flujo en otros lenguajes o dominios.
- Benchmarking de modelos de código en lenguajes de nicho: el adaptador y sus tareas held-out (`gold-pack-v1`, `feat/ilo-bench`) permiten evaluar si un modelo generalista de código puede transferirse a un lenguaje nuevo con SFT ligero.
- Generación de ejemplos de entrenamiento verificados: el modelo puede producir candidatos `.@` que luego se filtran por compilación y stdout, alimentando futuras rondas de SFT.

## Benchmarks y rendimiento

Evaluación held-out honesta con `temp=0`, `retry_cap=2` y prompt de especificación de 0 tokens, sobre 10 tareas congeladas (4 de `gold-pack-v1` y 6 de `feat/ilo-bench`), con contabilidad de 5 términos y `thinking_tokens = 0` en todos los brazos:

| Brazo (Qwen2.5-Coder-7B-Instruct) | All-10 Pass | Att-1 Pass | Retry Rec | Mean 5t Cached | Mean 5t Billed | GP4 Pass | GP4 5t Cached | IB6 Pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `base_python` (control) | 9/10 | 6/10 | 3/4 | 367.1 | 549.7 | 4/4 | 478.2 | 5/6 |
| `base_ilo_compact_spec` (sin entrenar) | 1/10 | 1/10 | 0/9 | 2.119,0 | 5.342,5 | 0/4 | 2.269,5 | 1/6 |
| `lora_7b_wave2_sft` (`v26.9`, err-first) | 8/10 | 7/10 | 1/3 | 472,0 | 831,6 | 3/4 | 622,5 | 5/6 |
| `lora_7b_wave3_bal_wiseft50` (este adaptador) | 9/10 | 7/10 | 2/3 | 435,2 | 703,5 | 3/4 | 599,2 | 6/6 |

Veredicto del autor: en el gate estricto Gate G sobre 7B el resultado es `FAIL` (3/4 frente a 4/4 en `gold-pack-v1`; superó `schedule-window` y `record-normalize` en el primer intento con 576 tokens frente a 874 de Python, y también `typed-rollup`, pero falló `csv-sales-summary`). El adaptador empata con el control Python en All-10 (9/10), lo supera en aciertos a primer intento (7/10 frente a 6/10) y en `feat/ilo-bench` (6/6 frente a 5/6, incluido `grade-calculator` a primer intento), y mejora estrictamente a la Wave 2 (9/10 frente a 8/10; 435,2 frente a 472,0 en 5t cached). Para un `PASS` estricto de Gate G con 4/4 en `gold-pack-v1`, el autor remite al adaptador de 14B `danieljohnmorris/ilo-v26.10-qwen2.5-coder-14b-lora`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó con un pico de 19,66 GB en una DGX Spark (GB10). La inferencia en bf16 del modelo base de 7B requiere aproximadamente 14-16 GB de VRAM, más el adaptador LoRA (el repositorio ocupa 0,3 GB).
- GPU recomendadas: NVIDIA DGX Spark (GB10) para entrenamiento; para inferencia, cualquier GPU con al menos 16 GB de VRAM en bf16 (A100, H100, RTX 4090, RTX 3090). No se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16 (RTX 4090, RTX 3090) o en tarjetas de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`) con `device_map="auto"`. No se documentan opciones de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilo-v26.10-qwen2.5-coder-7b-lora` (este) | 7B base + LoRA r=32 | no disponible | 9/10 All-10, 7/10 Att-1, 6/6 IB6 en tareas ilo | apache-2.0 | Hugging Face (adaptador PEFT) |
| `Qwen/Qwen2.5-Coder-7B-Instruct` (base) | 7B | no disponible | 9/10 All-10, 6/10 Att-1, 5/6 IB6 en tareas ilo | apache-2.0 | Hugging Face |
| `ilo-v26.10-qwen2.5-coder-14b-lora` | 14B base + LoRA | no disponible | 4/4 GP4 (PASS en Gate G) según el autor | apache-2.0 | Hugging Face |
| `ilo-v26.9-qwen2.5-coder-7b-lora` (Wave 2) | 7B base + LoRA | no disponible | 8/10 All-10, 7/10 Att-1, 5/6 IB6 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador está etiquetado únicamente para inglés (`en`); no hay evidencia de soporte multilingüe.
- El veredicto del autor en el gate estricto Gate G sobre 7B es `FAIL` (3/4 en `gold-pack-v1`), por lo que no alcanza el umbral de aprobación estricto en tareas de tipo `gold-pack-v1`.
- La especialización es muy concreta: sintaxis `.@` de `ilo v26.10.0`; fuera de ese lenguaje o versión el adaptador puede degradar el comportamiento del modelo base.
- Riesgo de alucinación de APIs o construcciones del lenguaje no verificadas: el propio flujo de evaluación usa reintentos (`retry_cap=2`) y feedback de error.
- El adaptador requiere cargar el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`; no es un modelo autónomo.
- La fusión WiSE-FT con `α=0.5` se precomprometió y no se ajustó sobre el conjunto de evaluación; no hay barrido de `α` publicado.
- El repositorio tiene pocas descargas (9) y 0 likes en el momento de la consulta; no hay validación comunitaria amplia.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del compilador `ilo` por separado.

## Enlaces

- Hugging Face: https://huggingface.co/danieljohnmorris/ilo-v26.10-qwen2.5-coder-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Adaptador Wave 2: https://huggingface.co/danieljohnmorris/ilo-v26.9-qwen2.5-coder-7b-lora
- Adaptador 14B (Gate G PASS): https://huggingface.co/danieljohnmorris/ilo-v26.10-qwen2.5-coder-14b-lora
- Compilador `ilo` v26.10.0: https://github.com/ilo-lang/ilo
