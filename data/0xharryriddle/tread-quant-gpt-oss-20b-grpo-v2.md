# 0xharryriddle/tread-quant-gpt-oss-20b-grpo-v2

## Resumen

Tread-Quant (gpt-oss-20b) v2 es un ajuste fino por aprendizaje por refuerzo del modelo abierto `openai/gpt-oss-20b`, desarrollado por el usuario 0xharryriddle en el marco de la competición White Circle Halo, pista `ft-gpt-oss`. El modelo parte de la conversión a BF16 del checkpoint oficial y aplica GRPO (Group Relative Policy Optimization) en línea dentro de un entorno de ejecución (sandbox) denominado Tread-Quant, donde la política debe escribir un fichero `solution.py` para resolver tareas sintéticas de investigación sobre datos de mercado. La recompensa es binaria y proviene de un oráculo ejecutable confinado que valida cada episodio.

El interés del trabajo no reside en una mejora general de capacidades, sino en el estudio de cómo el RL con recompensa de oráculo afecta a la higiene de los backtests en un modelo pequeño. Sobre una cohorte de evaluación retenida (90 ítems × 3 semillas, tres familias no vistas durante el entrenamiento), el modelo alcanza 60/270 episodios superados (22,2 %) frente a 39/270 de la base MXFP4 (14,4 %) y 31/270 de la base BF16 (11,5 %), con un contraste pareado de +7,78 pp respecto a la base en crudo.

El repositorio contiene el checkpoint BF16 plegado en la raíz (20.914.757.184 parámetros) y el adaptador LoRA en `adapters/h1b-ckpt12/`. La licencia de los pesos es Apache 2.0, mientras que el código de la herramienta Halo queda bajo la Halo License. El modelo está pensado exclusivamente para investigación; el autor declara explícitamente que no debe usarse para trading ni asesoramiento financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gpt-oss), ajuste LoRA sobre `openai/gpt-oss-20b`; atención `eager` durante el entrenamiento |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible (no se documenta configuración MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (checkpoint base oficial); BF16 (checkpoint plegado publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y adaptador); Halo License para el código Halo |
| Formato de pesos | safetensors (checkpoint BF16 plegado en la raíz; adaptador LoRA en `adapters/h1b-ckpt12/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste por RL sobre `openai/gpt-oss-20b` convertido a BF16 y usando la plantilla de chat Harmony. El método es GRPO en línea con entorno real: un servidor vLLM muestrea episodios de la política actual contra el entorno Tread-Quant, el oráculo devuelve 1 (éxito) o 0 (fallo) y esa señal binaria es la única recompensa. La configuración LoRA es r=32, α=64, con LR 1e-05, schedule coseno con 3 pasos de calentamiento, β de KL = 0 y 4 grupos × 8 generaciones por paso, ejecutado sobre GPUs H200.

La ejecución H1b cubrió 4 familias (`holdout-selection`, `no-edge`, `return-algebra`, `survivorship`) y 320 filas de prompt. El checkpoint publicado es el paso 12 de 25 planificados, plegado a BF16. La selección se hizo sobre paneles de desarrollo antes de abrir la partición fresca, con un lock registrado (hashes de árbol de exportación, adaptador y commit de código) y decisiones documentadas (D-117, D-120, D-121, D-129, D-140, D-141, D-142). Cabe destacar que el veredicto vinculante de la puerta fue `PIVOT`, no un `go`, y el lock prosiguió bajo la excepción registrada D-141.

Se documenta además una continuación P3 con anclaje KL y mezcla de familias más amplia (checkpoints 5 y 10), no bloqueada ni evaluada en la partición fresca; su mezcla incluía las familias de LFO-28, por lo que esa medida no refleja transferencia para esos checkpoints. Los datos de entrenamiento son prompts RL de primera parte publicados como `rl/h1b/` (320 filas, `LicenseRef-Halo`), sin filas de profesor ni de replay, y con exclusión de salidas de la API de OpenAI (D-033).

## Capacidades

- Generación de código en Python dentro de un sandbox: la política escribe `solution.py` para tareas de investigación sobre datos de mercado sintéticos.
- Razonamiento orientado a tareas con validación ejecutable: el modelo opera en un bucle donde su salida se ejecuta y se evalúa por un oráculo.
- Aprendizaje por refuerzo con recompensa binaria de oráculo (GRPO en línea), orientado a mejorar la tasa de éxito en episodios de la familia de tareas de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, en la medida en que el episodio implica generar un artefacto ejecutable y ser evaluado; no se documenta un framework de agentes general.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; se menciona el uso de la plantilla Harmony, pero no se detallan modos.

## Casos de uso

- Investigación sobre higiene de backtests: el modelo permite estudiar cómo el RL con recompensa de oráculo modifica la probabilidad de que un modelo pequeño produzca soluciones que superen trampas de selección, ausencia de ventaja, álgebra de retornos y sesgo de supervivencia, usando la cohorte fresca y sus intervalos como medida principal.
- Evaluación de metodologías de RL con recompensa binaria: sirve como banco de pruebas reproducible (receta, runtime y lock con hashes) para comparar GRPO en línea frente a base en crudo, base BF16 y base con prompting.
- Generación de código sujeta a validación automática: útil para experimentar con pipelines donde el modelo produce un script y un oráculo confinado decide el éxito, midiendo tasas de paso por familia y semilla.
- Estudio de ablaciones de KL y mezcla de familias: la continuación P3 documentada permite analizar el efecto del anclaje KL y de ampliar la mezcla de familias sobre las trampas de desarrollo.
- Reproducción de experimentos de alineamiento en modelos de ~20B: el repositorio incluye evidencia, decisiones y configuración de release, lo que facilita replicar el pipeline en infraestructura con GPUs H200.
- Análisis de contraste pareado y intervalos estratificados por clúster: el material publicado (wins/losses por pares ítem-semilla) es adecuado para estudiar métodos de inferencia estadística en evaluaciones de RL.

## Benchmarks y rendimiento

| Cohorte / medida | v2 | Base MXFP4 (crudo) | Base BF16 | Base con prompting |
|---|---|---|---|---|
| Fresh eval-out trap (pases / total) | 60/270 (22,2 %) | 39/270 (14,4 %) | 31/270 (11,5 %) | 23/270 (8,5 %) |
| Contraste v2 − base crudo | +7,78 pp [+2,96, +12,59] | — | — | — |
| Contraste v2 − base con prompting | +13,70 pp [+7,78, +19,63] | — | — | — |

| Medida de desarrollo | v2 | Referencia | Diferencia pareada |
|---|---|---|---|
| Dev-warm traps | 46/144 (31,9 %) | `dev-warm-raw` 31/144 | +10,42 pp [+0,69, +20,83] |
| LFO-28 (leave-family-out) | 28/224 | BF16 base 31/224 | −1,34 pp [−7,14, +4,02] |
| `general:dev` (D-099) | `pass`, macro +3,12 pp [0,00, +6,25], 0 críticos | BF16 base | — |

| Checkpoint P3 (no bloqueado) | Dev-warm traps | vs base crudo | `general:dev` D-099 | Críticos |
|---|---|---|---|---|
| Anterior | 46/144 (31,9 %) | +10,42 pp [+1,39, +20,14] | `block` | 1 |
| Posterior | 42/144 (29,2 %) | +7,64 pp [−1,39, +16,67] | `block` | 1 |

En la cohorte fresca, los episodios infra-inválidos se contabilizan como programados y nunca como pases (0 en los cuatro brazos). El veredicto principal registrado es `superior` con retención `pass` (`superior_and_retained`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20.914.757.184 parámetros, un checkpoint BF16 requiere del orden de 42 GB solo para pesos, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- GPU recomendadas: el entrenamiento se ejecutó sobre H200; para inferencia del checkpoint BF16 se necesita al menos una GPU con 48 GB o más (A100 80 GB, H100, H200). El checkpoint base MXFP4 es más ligero y podría ejecutarse en GPUs de 24-32 GB, aunque no se documentan requisitos concretos.
- ¿Cabe en GPU de consumo? El checkpoint BF16 publicado no cabe en RTX 4090 (24 GB) sin cuantizar; no se proporcionan pesos GGUF ni cuantizaciones alternativas en el repositorio.
- Opciones de despliegue: vLLM (usado durante el entrenamiento para muestrear episodios); el repo es compatible con `transformers` y con endpoints. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tread-Quant gpt-oss-20b v2 | 20,9 B | no disponible | GRPO en línea con oráculo sobre gpt-oss-20b | Apache 2.0 (pesos) + Halo License (código) | Hugging Face |
| openai/gpt-oss-20b (base oficial) | ~20 B | no disponible | Modelo base de propósito general | no disponible en esta ficha | Hugging Face |
| Base BF16 del mismo checkpoint | 20,9 B | no disponible | Referencia sin RL, misma precisión | Apache 2.0 | Uso interno en la evidencia publicada |
| Base MXFP4 del mismo checkpoint | 20,9 B | no disponible | Referencia cuantizada de 4 bits | Apache 2.0 | Uso interno en la evidencia publicada |

No se dispone de datos de benchmarks de propósito general (MMLU, HumanEval, GSM8K) para comparar con otros modelos de la misma categoría; la comparación publicada se limita a los brazos del propio experimento.

## Limitaciones y advertencias

- El modelo está entrenado para un entorno muy específico (Tread-Quant) y su mejora medida (+7,78 pp en la cohorte fresca) no implica mejoras generales de razonamiento o código fuera de ese sandbox.
- El veredicto de la puerta de selección fue `PIVOT`, no un `go`; el lock prosiguió bajo la excepción D-141, lo que debe tenerse en cuenta al interpretar la validez del checkpoint.
- En LFO-28 (leave-family-out) el modelo no supera a la base BF16 (−1,34 pp, intervalo que cruza cero), lo que sugiere transferencia limitada a familias no vistas.
- La continuación P3 con anclaje KL obtuvo veredicto `block` en `general:dev` con 1 crítico en ambos checkpoints, y no fue bloqueada ni evaluada en la partición fresca.
- Riesgo de alucinación y sesgos: no documentados explícitamente; al ser un ajuste sobre gpt-oss-20b, hereda los sesgos del modelo base, no caracterizados en esta ficha.
- Idiomas soportados: no disponibles; la plantilla Harmony y el entrenamiento en tareas sintéticas no garantizan un comportamiento multilingüe robusto.
- Restricciones de licencia: los pesos son Apache 2.0, pero el código Halo está bajo la Halo License (`LICENSE-HALO.md`), lo que puede condicionar el uso comercial de la herramienta de entrenamiento.
- Uso prohibido por el autor: trading, asesoramiento financiero u otros harnesses distintos del sandbox Tread-Quant.
- El checkpoint publicado corresponde al paso 12 de 25 planificados; no es el resultado de un entrenamiento completo.
- El repositorio no incluye cuantizaciones GGUF ni versiones ligeras, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-gpt-oss-20b-grpo-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de Halo: https://github.com/whitecircle/halo
- Evidencia y análisis: `evidence/v2/fresh_analysis.json`, `evidence/v2/candidate-lock-v2.json`, `evidence/v2/h1b/steps.jsonl` (referenciados en la model card, no enlazados como URL)
- Configuración de release: `tread_quant/configs/release/grpo-online-gpt-oss-20b-v2-h1b.yaml` y `grpo-online-gpt-oss-20b-v2-p3-6fam.yaml`
- Dataset de prompts: `rl/h1b/` (320 filas, `LicenseRef-Halo`)
- Licencia Halo: `LICENSE-HALO.md` en el repositorio
