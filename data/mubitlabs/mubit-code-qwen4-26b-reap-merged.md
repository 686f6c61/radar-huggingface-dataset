# MubitLabs/Mubit-Code-Qwen4-26B-REAP-Merged

## Resumen

Mubit-Code-Qwen4-26B-REAP-Merged es un modelo de lenguaje especializado en programación y tareas de SRE (Site Reliability Engineering) derivado de Qwen/Qwen4-35B-A3B mediante la técnica de "weight-space programming" de Mubit. El modelo reduce el número de expertos del MoE original de 256 a 192 (de 35,02B a 26,96B parámetros core), lo que se traduce en una reducción de 16,12 GB de VRAM en BF16 manteniendo prácticamente el mismo throughput de decodificación. El resultado es un modelo más ligero especializado en Rust verificado por compilador, infraestructura como código (IaC) y TypeScript/React.

La propuesta de valor es un modelo que mejora sustancialmente la fiabilidad en dominios concretos de ingeniería: +14 puntos porcentuales en Rust con `cargo test`, +18 pp en Rust estricto con clippy, +12 pp en SRE/IaC con checkov/shellcheck/hadolint y +2,5 pp en TypeScript/React con `tsc --strict`. Estas mejoras se consiguen sin regresión en razonamiento general (matemáticas/lógica se mantiene en 90,0%), aunque con un empeoramiento notable en Python (-6 pp en pytest y -14 pp en pytest+ruff).

El modelo mantiene compatibilidad estándar con `transformers` y `vLLM` (`trust_remote_code=False`), lo que facilita su despliegue en infraestructuras existentes. Está publicado bajo licencia Apache-2.0 y el repositorio ocupa 94,9 GB. La fecha de creación del repositorio es el 12 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) qwen4_moe_text, derivada de Qwen4-35B-A3B |
| Parámetros totales | 47.459.759.232 (según safetensors); 26,96B parámetros core reportados por el autor |
| Parámetros activos | no disponible (el modelo base es A3B, pero el número de activos tras REAP no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referenciado en la model card); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible (la ficha de Hugging Face indica "no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE (Mixture of Experts) heredada de Qwen4-35B-A3B, que originalmente cuenta con 256 expertos. Mediante la técnica REAP (referida en el nombre del modelo) y el proceso de "weight-space programming" de Mubit, se reduce el número de expertos a 192, eliminando 8,06B de parámetros core (de 35,02B a 26,96B) y 16,12 GB de VRAM en BF16. No se especifica en la información proporcionada el número de parámetros activos por token tras esta reducción.

El entrenamiento se realiza mediante "weight-space programming", que según el autor permite compilar políticas, habilidades de dominio y guardrails directamente en los pesos del modelo con "zero forgetting matemáticamente acotado". Los datos de entrenamiento y evaluación se declaran exclusivamente de licencias permisivas (MIT, Apache-2.0) con solapamiento train/eval nulo (`train_eval_overlap=0`). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento general (preservado al 90,0% en tareas de matemáticas/lógica).
- Generación de código en Rust con verificación por compilador (`cargo test`, `cargo clippy -D warnings`).
- Generación de infraestructura como código (IaC) y configuraciones SRE validadas con checkov, shellcheck, hadolint y safety.
- Generación de TypeScript/React validada con `tsc --strict` y ejecución en node.
- Generación de código Python (aunque con regresión respecto al base).
- Conversacional (tag `conversational`).
- Compatibilidad con tooling estándar de transformers y vLLM sin hooks de runtime personalizados.
- No se mencionan explícitamente capacidades de tool calling, function calling, agentes multi-paso, visión o audio en la información disponible.

## Casos de uso

- Generación de código Rust en producción: el modelo mejora un +14 pp en `cargo test` y +18 pp en `cargo test + clippy -D warnings` frente al base, lo que lo hace adecuado para pipelines de CI que exigen código que compile y pase linters estrictos sin intervención manual.
- Automatización de infraestructura como código: con un 98,0% de éxito en tareas SRE/IaC (checkov, shellcheck, hadolint, safety), puede generar Dockerfiles, scripts de shell y configuraciones de seguridad que pasan validadores automáticos.
- Desarrollo frontend con TypeScript/React: alcanza un 97,5% en `tsc --strict + node`, útil para generar componentes tipados que compilan en modo estricto y se ejecutan correctamente.
- Revisión y corrección de código en CI/CD: integrado en pipelines que ejecutan compiladores y linters, el modelo puede proponer parches que superan las comprobaciones automáticas, reduciendo iteraciones de revisión.
- Asistente de SRE para guardrails de configuración: la compilación de guardrails en pesos permite generar configuraciones que cumplen políticas de seguridad sin necesidad de post-procesado complejo.
- Migración y refactorización de código legacy hacia Rust o TypeScript: el modelo puede reescribir lógica existente en lenguajes con verificación estricta, apoyándose en su especialización en estos dominios.
- Despliegue en infraestructura con VRAM limitada: al reducir 16,12 GB de VRAM en BF16 respecto al base (94,92 GB frente a 111,04 GB), permite servir el modelo en configuraciones de GPU más ajustadas manteniendo throughput similar (9,47 tok/s en b=1 y 136,53 tok/s en b=16).

## Benchmarks y rendimiento

Resultados de evaluación held-out sobre 210 tareas disjuntas, comparados con el modelo base Qwen4-35B-A3B:

| Métrica | Base (256E) | Mubit-Code-Qwen4-26B (192E) | Delta |
|---|---|---|---|
| Parámetros core no-PLE | 35,02B | 26,96B | -8,06B |
| VRAM GPU asignada (BF16) | 111,04 GB | 94,92 GB | -16,12 GB |
| Throughput decodificación (b=1 / b=16) | 9,43 / 135,62 tok/s | 9,47 / 136,53 tok/s | +0,4% / +0,7% |
| Rust (`cargo test`, n=50) | 52,0% | 66,0% | +14,0 pp |
| Rust estricto (`cargo test + clippy -D warnings`) | 40,0% | 58,0% | +18,0 pp |
| SRE/IaC (`checkov + shellcheck + hadolint + safety`, n=50) | 86,0% | 98,0% | +12,0 pp |
| TypeScript/React (`tsc --strict + node`, n=40) | 95,0% | 97,5% | +2,5 pp |
| Python (`pytest`, n=50) | 64,0% | 58,0% | -6,0 pp |
| Python estricto (`pytest + ruff`) | 54,0% | 40,0% | -14,0 pp |
| Media macro Coding + SRE (190 tareas) | 74,2% | 79,9% | +5,6 pp |
| Preservación matemáticas/lógica (n=20) | 90,0% | 90,0% | 0,0 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: 94,92 GB asignados en GPU según la model card.
- El modelo base requiere 111,04 GB en BF16; la reducción de 16,12 GB permite configuraciones más ajustadas.
- GPU recomendadas: no se especifican modelos concretos, pero los 94,92 GB en BF16 requieren múltiples GPU de alta gama (por ejemplo, configuraciones multi-GPU con tensor parallelism). El quickstart de vLLM sugiere `--tensor-parallel-size 2`, lo que implica al menos 2 GPU con suficiente VRAM agregada.
- No cabe en GPU consumer individual en BF16 (RTX 4090 tiene 24 GB). No se proporcionan datos de cuantización a 4/8 bits que permitan estimar despliegue en consumer.
- Opciones de despliegue: vLLM (soportado explícitamente con `vllm serve`), transformers (`AutoModelForCausalLM` con `trust_remote_code=False`). No se mencionan llama.cpp, Ollama ni TGI.
- Throughput: 9,47 tok/s en batch=1 y 136,53 tok/s en batch=16 (medido en la evaluación del autor).
- Latencia: no disponible de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Code-Qwen4-26B-REAP-Merged | 26,96B core (47,46B safetensors) | no disponible | Rust 66,0%, SRE 98,0%, TS 97,5%, Python 58,0% | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35,02B core, MoE 256E | no disponible | Rust 52,0%, SRE 86,0%, TS 95,0%, Python 64,0% | Apache-2.0 | Hugging Face |
| MubitLabs/Mubit-Code-Qwen4-26B-SkillBanks | no disponible (adaptadores PEFT) | no disponible | Adaptadores modulares por dominio | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Regresión significativa en Python: -6 pp en `pytest` y -14 pp en `pytest + ruff` respecto al base. No recomendado para tareas Python que requieran máxima fiabilidad.
- El número de parámetros activos tras la reducción de expertos no se especifica, lo que dificulta estimar coste computacional por token.
- Longitud de contexto no documentada; no se puede garantizar soporte para contextos largos.
- Idiomas soportados no documentados; la ficha de Hugging Face indica "no disponibles", por lo que el soporte multilingüe no está verificado.
- Riesgo de alucinación no cuantificado; no se publican tasas de alucinación ni evaluaciones de factualidad.
- Sesgos conocidos no documentados en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), se debe verificar la atribución al modelo base Qwen y el cumplimiento de sus términos.
- El uso de "weight-space programming" y REAP no está detallado técnicamente en la model card; la reproducibilidad del proceso no está garantizada.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Code-Qwen4-26B-REAP-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptadores PEFT por dominio: https://huggingface.co/MubitLabs/Mubit-Code-Qwen4-26B-SkillBanks
- Plataforma Mubit (beta): https://beta.mubit.ai
- Resumen de benchmarks: `benchmark_summary.json` (en el repositorio del modelo)
- Manifiesto SHA-256: `sha256_manifest.json` (en el repositorio del modelo)
