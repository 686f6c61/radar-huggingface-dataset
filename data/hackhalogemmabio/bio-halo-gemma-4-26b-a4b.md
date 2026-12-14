# hackhalogemmabio/bio-halo-gemma-4-26b-a4b

## Resumen

Bio-Halo 26B-A4B es un ajuste fino de parámetros completos del modelo `google/gemma-4-26B-A4B-it` de Google, desarrollado por el equipo `@codcordance` (junto a `@ludocomito`, `@thecolorblue` y `@Just1777`) para la competición White Circle Halo, en la pista `ft-gemma`. El modelo parte de una arquitectura MoE (mezcla de expertos) con 25.805.936.206 parámetros totales y aproximadamente 4B activos por token, y se ha post-entrenado en `bf16` sobre entornos verificables de biología computacional, biología sintética, retrosíntesis y razonamiento científico.

El objetivo es especializar un modelo generalista en tareas de química y biología donde la verificabilidad es clave: retrosíntesis con validación por RDKit, diseño de experimentos de laboratorio y razonamiento multi-paso con uso de herramientas. Para ello se combina un SFT de parámetros completos (Stage 1) con 150 pasos acumulados de Online Environment-GRPO (aprendizaje por refuerzo con recompensas verificables), distribuidos en varias etapas (Stage 3, 6 y 7).

La relevancia actual reside en que demuestra que un MoE de 26B con solo 4B activos puede superar a modelos cerrados mucho mayores en benchmarks de retrosíntesis (RetroBench-150: 30.00% frente a 10.67% del base y 22.67% de GPT-6-Luna en configuración `low`), manteniendo un coste de inferencia contenido. El checkpoint campeón (`stage7-step55`) se distribuye en `bf16` con 12 shards safetensors y 51.64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), basada en Gemma 4 |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | ~4B por token (MoE A4B) |
| Longitud de contexto | 65.536 tokens (configurado en vLLM con `--max-model-len 65536`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bf16`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license:gemma`) |
| Formato de pesos | safetensors (`bf16`, 12 shards, 51.64 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4: 26B parámetros totales con ~4B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. El post-entrenamiento se realizó con Halo 1.3.0 (`hopper-1.3.0`) en tres fases encadenadas: un SFT de parámetros completos (Stage 1, publicado en `hackhalogemmabio/gemma-4-26b-a4b-bio-halo`), seguido de Online Environment-GRPO en Stage 3 (55 pasos), Stage 6 (40 pasos, `EP=4`) y Stage 7 V8 Multi-Effort (55 pasos, `EP=5`), sumando 150 pasos acumulados de RL online. Los entornos de RL son verificables y cubren biología computacional multi-turno, biología sintética, retrosíntesis y razonamiento científico.

La innovación principal es el uso de recompensas verificables (validación con RDKit en retrosíntesis, entornos de laboratorio simulados) en lugar de preferencias humanas, lo que permite un bucle de RL online estable sobre tareas científicas. El modelo incorpora además un modo de razonamiento con etiquetas think y un parser de razonamiento específico para vLLM (`--reasoning-parser gemma4`), junto con soporte de tool calling nativo (`--tool-call-parser gemma4`). Los datasets y pools de tareas RL están publicados en `hackhalogemmabio/halo-ft-gemma-bio-datasets`.

## Capacidades

- Generación de texto y razonamiento científico multi-paso en dominios de biología y química.
- Retrosíntesis química con validación de rutas (RetroGen, RetroBench-150, RetroEnv-150).
- Razonamiento de laboratorio y diseño experimental (BioLab, LAB-Bench).
- Biología molecular y tareas de MolBio.
- Modo de razonamiento con etiquetas think y esfuerzo de razonamiento configurable (chat template `gemma4-reasoning-effort.jinja`).
- Tool calling / function calling nativo (parser `gemma4` en vLLM).
- Soporte de agentes y razonamiento multi-turno en entornos verificables.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Retrosíntesis asistida por ordenador: el modelo propone rutas sintéticas y las valida con RDKit en un bucle de herramientas, adecuado porque fue entrenado con recompensas verificables de retrosíntesis (85.19% en RetroGen).
- Diseño de experimentos de laboratorio: genera protocolos y condiciones experimentales en entornos simulados (BioLab 81.48%), útil como borrador previo a validación humana.
- Agente científico multi-turno: integrado en pipelines con tool calling para consultar bases de datos químicas y encadenar pasos de razonamiento.
- Asistencia en biología sintética: construcción y verificación de circuitos genéticos y rutas metabólicas en entornos de RL.
- Evaluación y anotación de literatura científica: razonamiento sobre LAB-Bench (41.85% sin CoT) para preguntas de biología.
- Docencia e investigación educativa: exploración de rutas de retrosíntesis y explicación de mecanismos con modo de razonamiento visible.
- Prototipado de pipelines de descubrimiento: al ser MoE con 4B activos, permite servir en 2 GPUs con tensor parallelism y coste contenido.

## Benchmarks y rendimiento

| Modelo | Params (activos) | BioLab (54) | MolBio (54) | RetroGen (54) | 3-Suite held-out | RetroBench-150 | RetroEnv-150 | LAB-Bench 1.460 (no-CoT) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bio-Halo 26B-A4B | 26B (4B) | 81.48% | 57.41% | 85.19% | 74.69% | 30.00% | 10.00% (11.33% med) | 41.85% (42.39% mac) |
| Base Gemma-4-26B-A4B-it | 26B (4B) | 74.07% | 51.85% | 68.52% | 64.81% | 10.67% | 0.67% | 37.95% (36.11% mac) |
| Qwen4-35B-A3B | 35B (3B) | 70.37% | 85.19% | 96.30% | 83.95% | no disponible | no disponible | 44.04% (42.93% mac) |
| GLM-5.3-Flash | 320B (18B) | 24.07% | 62.96% | 81.48% | 56.17% | 28.67% | 0.67% | 47.12% (44.24% mac) |
| DeepSeek-V4.1-Flash | 552B (16B) | 38.89% | 90.74% | 90.74% | 73.46% | 51.33% | 25.33% | 49.11% (49.88% mac) |
| GPT-6-Luna (low) | Cerrado | 75.93% | 59.26% | 88.89% | 74.69% | 22.67% | 12.00% | 36.71% (35.56% mac) |
| GPT-5.6-Terra (low) | Cerrado | 96.30% | 79.63% | 96.30% | 90.74% | 39.33% | 36.67% | 52.88% (53.33% mac) |
| GPT-6.1-Terra (low) | Cerrado | 79.63% | 94.44% | 100.00% | 91.36% | 54.00% | 62.00% | 54.86% (59.26% mac) |

Ganancias frente al base: +7.41 pp en BioLab, +5.56 pp en MolBio, +16.67 pp en RetroGen, +9.88 pp en el agregado de 3 suites, 2.81× en RetroBench-150, 15.0× en RetroEnv-150 y +3.90 pp en LAB-Bench.

## Requisitos de hardware

- VRAM estimada en `bf16`: ~52 GB de pesos, más KV cache; requiere al menos 2 GPUs de 40-80 GB.
- Configuración recomendada: `--tensor-parallel-size 2` con A100 80GB, H100 80GB o L40S.
- En consumer GPU: no cabe en una sola RTX 4090 (24 GB) en `bf16`; requeriría cuantización (no publicada en la información disponible).
- Despliegue: vLLM es la opción documentada por el autor, con `--dtype bfloat16`, `--max-model-len 65536`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y chat template `gemma4-reasoning-effort.jinja`.
- Otras opciones (llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params (activos) | Contexto | 3-Suite held-out | RetroBench-150 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Bio-Halo 26B-A4B | 26B (4B) | 65.536 | 74.69% | 30.00% | Gemma | Pesos abiertos |
| Base Gemma-4-26B-A4B-it | 26B (4B) | no disponible | 64.81% | 10.67% | Gemma | Pesos abiertos |
| Qwen4-35B-A3B | 35B (3B) | no disponible | 83.95% | no disponible | no disponible | Pesos abiertos |
| GLM-5.3-Flash | 320B (18B) | no disponible | 56.17% | 28.67% | no disponible | Pesos abiertos |
| DeepSeek-V4.1-Flash | 552B (16B) | no disponible | 73.46% | 51.33% | no disponible | Pesos abiertos |

Bio-Halo destaca en BioLab y RetroGen frente a modelos de mayor tamaño, aunque Qwen4-35B-A3B y DeepSeek-V4.1-Flash lo superan en MolBio y RetroBench-150 respectivamente.

## Limitaciones y advertencias

- Entrenado para investigación y flujos educativos de biología y química computacional; las salidas deben verificarse experimentalmente antes de ejecución en laboratorio húmedo.
- Sujeto a los Gemma Terms of Use; revisar restricciones de uso comercial antes de desplegar.
- Riesgo de alucinación en rutas sintéticas y protocolos experimentales; la validación con RDKit o equivalente es imprescindible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Contexto máximo de 65.536 tokens; tareas que excedan esa ventana requerirán truncado o fragmentación.
- El checkpoint publicado es solo `bf16`; no se ofrecen cuantizaciones oficiales, lo que limita el despliegue en hardware consumer.
- El rendimiento en benchmarks se ha medido en configuraciones específicas (`low` effort para modelos cerrados); las comparaciones con modelos propietarios pueden no ser directamente extrapolables a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackhalogemmabio/bio-halo-gemma-4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint SFT Stage 1: https://huggingface.co/hackhalogemmabio/gemma-4-26b-a4b-bio-halo
- Datasets de entrenamiento: https://huggingface.co/datasets/hackhalogemmabio/halo-ft-gemma-bio-datasets
- Repositorio de la competición (código, recetas, entornos y harness de evaluación): `bio_posttrain/` en el repositorio de White Circle Halo Competition (no se proporciona URL directa)
- Paper, blog o demo: no disponible
