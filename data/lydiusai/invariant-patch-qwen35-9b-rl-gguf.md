# LydiusAI/invariant-patch-qwen35-9b-rl-gguf

## Resumen

`LydiusAI/invariant-patch-qwen35-9b-rl-gguf` es la distribucion en formato GGUF del checkpoint post-entrenado `invariant-patch-qwen35-9b-rl`, un agente de reparacion de codigo Python y sintesis de tests mutantes desarrollado por LydiusAI sobre pesos base Qwen3.5-9B (Apache-2.0). El modelo esta especializado en tareas de reparacion de codigo multi-turno con verificacion determinista (invariant patching y mutation testing), y se ha entrenado con un pipeline de RLVR (Reinforcement Learning with Verifiable Rewards) en dos etapas: un cold start SFT con Value-of-Information causal y un ajuste posterior con Dr.GRPO multi-turno online.

Con 8.953.803.264 parametros y una arquitectura hibrida que combina capas recurrentes GatedDeltaNet (`ssm_*`) con atencion clasica, el modelo esta disenado para ejecutarse en una sola GPU (L4 24 GB o A100 40 GB) durante el entrenamiento y en hardware consumer durante la inferencia. Su relevancia actual radica en que demuestra que el RL con recompensas verificables sobre dominios de ingenieria de software produce mejoras medibles en retencion general (95.99% en una suite de 274 tareas, +40.52 pp sobre el base zero-shot) sin degradar capacidades como tool calling o generacion de codigo.

La advertencia principal es la sensibilidad a la cuantizacion: la model card reporta que `Q8_0` (9.09 GB) mantiene paridad exacta con BF16 (84.38% == 84.38%), mientras que `Q4_K_M` (5.42 GB) cae a 31.25% (-53.13 pp) por la sensibilidad de las capas recurrentes GatedDeltaNet. Se recomienda desplegar siempre `Q8_0` o BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: capas recurrentes GatedDeltaNet (`ssm_*`) + atencion (base Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en `llama-server -c 16384`) |
| Tipos de cuantizacion | Q8_0 (9,09 GB) y Q4_K_M (5,42 GB); se recomienda Q8_0 o BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp / llama-server) |

## Arquitectura y entrenamiento

El modelo parte de los pesos Qwen3.5-9B, una arquitectura hibrida que intercala capas recurrentes GatedDeltaNet (etiquetadas `ssm_*` en los tensores) con capas de atencion clasica. Esta combinacion reduce el coste de memoria del estado recurrente frente a un transformer puro de igual tamano, pero introduce una sensibilidad particular a la cuantizacion agresiva: la model card reporta una caida de 53,13 pp en `Q4_K_M` frente a BF16 sobre trayectorias multi-turno de 32 episodios con `ctx_size=16384`, mientras que `Q8_0` mantiene paridad exacta (0,00 pp de deriva).

El post-entrenamiento se realizo en dos etapas sobre el entorno `invariant-patch-env` v1.0.0. La etapa 1 (`colab/sft_coldstart.py`) es un SFT de cold start con Causal-Prefix Value-of-Information estrictamente sobre el split `train` (topologias core T1..T6, cuatro dominios sinteticos clean-room solo de entrenamiento y alias de esquemas de herramientas, con `ood_leakage_verified_zero: true`), intercalado con replay generalista de seis familias ponderado por tokens BPE del asistente sin enmascarar (28,02% en el 4B, 27,38% en el 9B, 0 ejemplos truncados). La etapa 2 (`colab/train_grpo.py`) aplica Dr.GRPO multi-turno online con `lora_dropout=0.0` tras fusionar el LoRA de etapa 1 (`lora_dropout=0.05`) en BF16, paridad de log-probabilidades muestreadas entre vLLM y PyTorch con MAE de 8e-6 en el 9B, chunks de `lm_head` de 128 tokens con gradient checkpointing, KL exacta con `disable_adapter()` sin VRAM y un curriculum de back-off sobre grupos degenerados de fallos. El checkpoint 9B se entreno durante 36 pasos de etapa 2 con la configuracion `arm4_5gate_full`.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno y tool calling (compatible con `--jinja` en `llama-server`).
- Reparacion de codigo Python con verificacion determinista: el modelo produce parches que deben satisfacer invariantes y eliminar mutantes en un entorno de ejecucion.
- Sintesis de tests mutantes (mutant-killing test synthesis) como parte del ciclo de reparacion.
- Razonamiento multi-paso con trayectorias de uso de herramientas de hasta 16.384 tokens de contexto.
- Cumplimiento de politicas de uso de herramientas: la model card reporta 99,5% de policy compliance en el 9B y 97,0% en el holdout criptografico privado.
- Capacidades generalistas retenidas tras el RL: tool calling (100,0% BFCL), codigo Python (100,0%), matematicas (97,14% GSM8K) e instrucciones estrictas (87,84% IFEval).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reparacion automatica de bugs en CI/CD: el modelo recibe un fallo de test y el codigo fuente, y devuelve un parche que debe pasar los tests existentes y matar mutantes generados; encaja en pipelines donde la verificacion es determinista y no se requiere juicio humano por parche.
- Sintesis de tests de regresion: dado un modulo Python y un conjunto de mutantes, el modelo genera tests que detectan cada mutacion, util para elevar cobertura en codebases legados sin tests.
- Agente de mantenimiento de dependencias: con tool calling y 16.384 tokens de contexto, puede inspeccionar un repositorio, aplicar un cambio de version y validar que la suite de tests sigue en verde en varios turnos.
- Asistente de revision de parches en entornos con invariantes formales: el modelo razona sobre pre/postcondiciones y produce parches que las respetan, adecuado para dominios donde un test unitario no basta.
- Generacion de codigo asistida en IDE con verificacion local: al ser GGUF Q8_0 de 9,09 GB, puede servirse con `llama-server` en una estacion de trabajo con GPU consumer y usarse como backend de un plugin de edicion con feedback de ejecucion.
- Evaluacion de agentes de codigo: el checkpoint y el dataset `invariant-patch-bench` permiten reproducir las cifras de la model card (public_eval, ood_lexical, ood_price_shift, unseen_tools_nl, private_holdout) como baseline para nuevos metodos de RLVR.
- Enrutado de tareas de ingenieria en produccion: por su retencion en BFCL (100%) y Python (100%), puede usarse como modelo unico para tareas de codigo y tool calling en ingles sin necesitar un modelo generalista adicional.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint 9B (`qwen35-9b-invpatch-rl`, BF16 y GGUF Q8_0):

| Benchmark | 9B RL (BF16) | 9B RL (Q8_0 GGUF) | Referencia |
|---|---|---|---|
| `public_eval` | 87,50% (reward 0,8714, 99,5% policy compliance) | no disponible | — |
| `ood_lexical` | 82,50% (+5,00 pp sobre 9B-SFT) | no disponible | 9B-SFT |
| `ood_price_shift` | 77,50% | no disponible | 9B-SFT: 82,50% |
| `unseen_tools_nl` | 72,50% | no disponible | — |
| `external_bugbench_40` | 12,50% (0,00 pp vs 9B-Base) | no disponible | 9B-Base: 12,50% |
| `private_holdout` (criptografico ciego) | 50,00% (97,0% policy compliance) | no disponible | — |
| Suite de retencion (274 tareas) | 95,99% (+40,52 pp sobre 9B-Base) | no disponible | 9B-Base zero-shot |
| BFCL (tool calling) | 100,0% | no disponible | — |
| Codigo Python | 100,0% | no disponible | — |
| GSM8K | 97,14% | no disponible | — |
| IFEval estricto | 87,84% | no disponible | — |
| `val` 32 episodios multi-turno | 84,38% | 84,38% (0,00 pp deriva) | BF16 |
| `val` 32 episodios Q4_K_M | — | 31,25% (-53,13 pp) | BF16 |

No se han publicado resultados de benchmarks generalistas adicionales (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,1 GB con Q8_0 (archivo de 9,09 GB) mas overhead de contexto; ~5,4 GB con Q4_K_M (archivo de 5,42 GB), aunque Q4_K_M degrada el rendimiento de forma severa segun la model card.
- GPU recomendadas: NVIDIA L4 24 GB o A100 40 GB para reproducir el entrenamiento; para inferencia, cualquier GPU con al menos 12 GB de VRAM para Q8_0 con contexto de 16.384 tokens.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) usando Q8_0; en 8 GB solo cabria Q4_K_M, no recomendado por la caida de rendimiento.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando de la model card: `llama-server -hf LydiusAI/invariant-patch-qwen35-9b-rl-gguf:Q8_0 -c 16384 --temp 0.0 --jinja`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). Para BF16, vLLM es compatible segun la model card (se uso para paridad de log-probabilidades).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El checkpoint esta pensado para decodificacion greedy (`--temp 0.0`) en tareas de reparacion verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| `invariant-patch-qwen35-9b-rl-gguf` (este) | 8,95 B | 16.384 | Apache-2.0 | GGUF (Q8_0, Q4_K_M) | 87,50% public_eval, 95,99% retencion 274 tareas |
| `invariant-patch-qwen35-4b-rl-gguf` | no disponible (4B) | 16.384 | Apache-2.0 | GGUF (Q8_0, Q4_K_M) | 90,00% public_eval, 78,12% val Q8_0 |
| `invariant-patch-qwen35-9b-rl` (BF16) | 8,95 B | 16.384 | Apache-2.0 | safetensors | Identico al GGUF Q8_0 en val (84,38%) |
| Qwen3.5-9B base | 8,95 B | no disponible | Apache-2.0 | safetensors | Referencia zero-shot en la model card |

La comparativa con modelos de proposito general de tamano similar no esta disponible en la informacion proporcionada; la model card solo compara contra sus propios checkpoints SFT y base.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantizacion: `Q4_K_M` cae a 31,25% frente a 84,38% de BF16 en la validacion multi-turno; no desplegar en 4 bits.
- El modelo esta especializado en reparacion de codigo Python y sintesis de tests; su rendimiento fuera de ese dominio no esta documentado y el `external_bugbench_40` solo alcanza 12,50% (igual que el base), lo que sugiere poca generalizacion a bugs fuera del generador de entrenamiento.
- Solo soporta ingles (`language: en`); no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion en parches: aunque el entorno de verificacion filtra parches incorrectos, en uso libre sin ejecucion el modelo puede generar codigo plausible pero incorrecto; la model card reporta 0/220 fugas de herramientas canary, pero no cubre todos los modos de fallo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el dataset `invariant-patch-bench` (CC-BY-4.0) tienen sus propias condiciones que deben respetarse.
- El checkpoint se entreno sobre un entorno especifico (`invariant-patch-env` v1.0.0); el formato de herramientas y el protocolo de verificacion deben replicarse para obtener las cifras reportadas.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se recomienda validacion adicional antes de uso en produccion con usuarios finales.
- El contexto de 16.384 tokens es la configuracion recomendada; no se documenta si el modelo soporta ventanas mayores sin degradacion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl-gguf
- Hugging Face (BF16): https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl
- Hugging Face (4B BF16): https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl
- Hugging Face (4B GGUF): https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl-gguf
- Dataset de benchmark: https://huggingface.co/datasets/LydiusAI/invariant-patch-bench
- Codigo y verificador 5-Gate: https://github.com/LydiusAI/rl-foundry/tree/main/products/invariant-patch-env
- Paper interactivo y leaderboard: https://lydius.ai/research/invariant-patch-rl.html
- Checkpoints SFT staging: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-sft-staging y https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-sft-staging
